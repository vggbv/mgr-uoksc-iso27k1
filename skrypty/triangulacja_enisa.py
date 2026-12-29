"""Porównuje mapowanie z tabelą ENISA według liter art. 21 ust. 2 dyrektywy NIS2 (4.6, część A).

Wejście: dane mapowania i zrodla/enisa_mapping_table_1.2.xlsx (zob. README.md).
Wyjście: wyniki/triangulacja.json, triangulacja_enisa.csv, triangulacja_enisa_punkty.csv.
Uruchomienie: python skrypty/triangulacja_enisa.py [--enisa PLIK.xlsx] [--z-zal4] [--r2690 PLIK.txt]
  --z-zal4 dołącza załącznik nr 4 do wariantu podstawowego,
  --r2690 sprawdza przypisanie sekcji do liter z polskim tekstem rozp. 2024/2690.

Zasady:
- zbiór A: zabezpieczenia z mapowania wymogów, których odpowiednikiem jest dana litera;
- zbiór B: zabezpieczenia z tabeli ENISA dla sekcji rozp. 2024/2690 przypisanych tej literze;
- z B usuwa się A.5.31 (D4), a klauzule porównuje osobno;
- miara: współczynnik Jaccarda; przy pustym zbiorze A lub B nie oblicza się go.

Litery sekcji pochodzą z nagłówków załącznika do rozporządzenia. Sekcję 13 dzieli się według
zdań „Do celów art. 21 ust. 2 lit. …”, a pkt 11.7 przypisano literze j według przedmiotu.
"""
import argparse
import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from metryki import (DANE_DOMYSLNE, KATALOG_GLOWNY, WYNIKI_DOMYSLNE, klucz_celu, klucz_req, wczytaj_dane,  # noqa: E402
                     zapisz_csv, zapisz_json)

ENISA_DOMYSLNA = KATALOG_GLOWNY / "zrodla" / "enisa_mapping_table_1.2.xlsx"
LITERY = list("abcdefghij")
# sekcja załącznika do rozp. 2024/2690 -> litera art. 21 ust. 2 NIS2
PRZYPISANIE_SEKCJI = {"1": "a", "2": "a", "3": "b", "4": "c", "5": "d", "6": "e", "7": "f", "8": "g",
                      "9": "h", "10": "i", "11": "ij", "12": "i", "13": "cei"}
# punkty sekcji, które obejmują kilka liter
PRZYPISANIE_PUNKTOW = {"11.1": "i", "11.2": "i", "11.3": "i", "11.4": "i", "11.5": "i", "11.6": "i",
                       "11.7": "j", "13.1": "c", "13.2": "e", "13.3": "i"}
KONTROLA_PRZYPISANIA = "przypisanie sekcji do liter sprawdza opcja --r2690"
ZAB = {f"A.5.{i}" for i in range(1, 38)} | {f"A.6.{i}" for i in range(1, 9)} | \
      {f"A.7.{i}" for i in range(1, 15)} | {f"A.8.{i}" for i in range(1, 35)}
KLAUZULE = {"4.1", "4.2", "4.3", "4.4", "5.1", "5.2", "5.3", "6.1", "6.1.1", "6.1.2", "6.1.3", "6.2", "6.3",
            "7.1", "7.2", "7.3", "7.4", "7.5", "7.5.1", "7.5.2", "7.5.3", "8.1", "8.2", "8.3", "9.1", "9.2",
            "9.2.1", "9.2.2", "9.3", "9.3.1", "9.3.2", "9.3.3", "10.1", "10.2"}
META = {"A.5.31"}


def litery_punktu(punkt):
    if punkt in PRZYPISANIE_PUNKTOW:
        return PRZYPISANIE_PUNKTOW[punkt]
    return PRZYPISANIE_SEKCJI.get(punkt.split(".")[0], "")


def normalizuj_iso(tekst):
    """Dzieli komórkę tabeli ENISA na zabezpieczenia, klauzule i zapisy nierozpoznane.
    Tabela ma niejednolite zapisy: grecką literę Α, spacje („A. 7.11”) i brak kropki („A5.7”)."""
    zab, kl, nier = set(), set(), []
    if not tekst:
        return zab, kl, nier
    t = str(tekst).replace("Α", "A").replace("А", "A")
    for tok in t.split(","):
        tok = re.sub(r"\s+", "", tok).rstrip(".")
        if not tok or tok == "-":
            continue
        m = re.match(r"^A\.?(\d+)\.(\d+)$", tok)
        if m:
            cel = f"A.{int(m.group(1))}.{int(m.group(2))}"
            (zab.add(cel) if cel in ZAB else nier.append(tok))
        elif tok in KLAUZULE:
            kl.add("KL." + tok)
        else:
            nier.append(tok)
    return zab, kl, nier


def wczytaj_enisa(sciezka):
    import openpyxl
    wb = openpyxl.load_workbook(sciezka, read_only=True, data_only=True)
    ws = wb["Mapping table"]
    wiersze = list(ws.iter_rows(values_only=True))
    naglowek_idx = next(i for i, r in enumerate(wiersze) if r and r[0] == "Point No")
    naglowek = [str(x).strip() if x else "" for x in wiersze[naglowek_idx]]
    k_iso = next(i for i, x in enumerate(naglowek) if x.startswith("ISO standard 27001"))
    punkty = []
    for r in wiersze[naglowek_idx + 1:]:
        if not r or r[0] is None:
            continue
        nr = str(r[0]).strip()
        zab, kl, nier = normalizuj_iso(r[k_iso])
        punkty.append({"punkt": nr, "tytul": (r[1] or "").strip(), "litery": litery_punktu(nr),
                       "ZA": zab, "KL": kl, "nierozpoznane": nier, "surowe": str(r[k_iso] or "").strip()})
    wb.close()
    return punkty


def litery_odpowiednika(wartosc):
    """'21.2.e; 21.2.f' i '21.2.e-f' -> {e, f}. Inne przepisy pomija."""
    out = set()
    for tok in (wartosc or "").split(";"):
        m = re.match(r"^\s*21\.2\.([a-j])(?:-([a-j]))?\s*$", tok)
        if m:
            a, b = m.group(1), m.group(2) or m.group(1)
            out |= {chr(c) for c in range(ord(a), ord(b) + 1)}
    return out


def kontrola_r2690(sciezka):
    """Porównuje przypisanie sekcji do liter z tekstem rozporządzenia. Zwraca rozbieżności."""
    t = Path(sciezka).read_text(encoding="utf-8", errors="replace")
    t = t[t.find("ZAŁĄCZNIK"):] if "ZAŁĄCZNIK" in t else t
    rozb = []
    naglowki = {}
    tj = re.sub(r"\s*\n\s*", " ", t)
    tj = re.sub(r"(\w)\xad ", r"\1", tj)  # wyrazy podzielone na końcu wiersza
    for m in re.finditer(r"(?:^|\s)(\d{1,2})\.\s+([A-ZĄĆĘŁŃÓŚŹŻ][^()]{0,250}?)\(art\. 21 ust\. 2 lit\. (.{0,40}?)dyrektywy", tj):
        naglowki[m.group(1)] = "".join(sorted(set(re.findall(r"([a-j])\)", m.group(3)))))
    for s_, lit in naglowki.items():
        if PRZYPISANIE_SEKCJI.get(s_) != lit:
            rozb.append(f"sekcja {s_}: tekst {lit}, skrypt {PRZYPISANIE_SEKCJI.get(s_)}")
    for s_ in set(PRZYPISANIE_SEKCJI) - set(naglowki):
        rozb.append(f"sekcja {s_}: nie odczytano nagłówka z tekstu")
    for m in re.finditer(r"(?:^|\s)(\d{1,2}\.\d{1,2})\.(?:\d+\.)?\s+Do celów art\. 21 ust\. 2 lit\. ([a-j])\)", tj):
        p_, lit = m.group(1), m.group(2)
        if lit not in litery_punktu(p_):
            rozb.append(f"punkt {p_}: tekst {lit}, skrypt {litery_punktu(p_)}")
    return naglowki, rozb


def oblicz(dane, punkty, z_zal4=False):
    W = dane["wymogi"]
    wym_lit = defaultdict(list)
    nieprzypisane = defaultdict(list)
    for w in sorted(W.values(), key=lambda x: klucz_req(x["req_id"])):
        if w["d3a"] or (w["z4"] and not z_zal4):
            continue
        lit = litery_odpowiednika(w.get("nis2_odpowiednik", ""))
        for l in lit:
            wym_lit[l].append(w)
        if not lit and w.get("nis2_odpowiednik"):
            nieprzypisane[w["nis2_odpowiednik"]].append(w["req_id"])
    wyniki = []
    for l in LITERY:
        zb = wym_lit.get(l, [])
        A = {m["cel_id"] for w in zb for m in w["mer"] if m["cel_typ"] == "ZA"}
        A_kl = {m["cel_id"] for w in zb for m in w["mer"] if m["cel_typ"] == "KL"}
        pkt = [p for p in punkty if l in p["litery"]]
        B_pelny = set().union(*[p["ZA"] for p in pkt]) if pkt else set()
        B = B_pelny - META
        B_kl = set().union(*[p["KL"] for p in pkt]) if pkt else set()
        def jac(x, y):
            return len(x & y) / len(x | y) if x and y else None
        wyniki.append({
            "litera": l, "wymogi": [w["req_id"] for w in zb], "punkty_ENISA": [p["punkt"] for p in pkt],
            "A": sorted(A, key=klucz_celu), "B": sorted(B, key=klucz_celu),
            "A_i_B": sorted(A & B, key=klucz_celu), "A_minus_B": sorted(A - B, key=klucz_celu),
            "B_minus_A": sorted(B - A, key=klucz_celu), "jaccard": jac(A, B),
            "usunieto_z_B_D4": sorted(B_pelny & META),
            "A_KL": sorted(A_kl, key=klucz_celu), "B_KL": sorted(B_kl, key=klucz_celu),
            "jaccard_KL": jac(A_kl, B_kl),
        })
    okr = [x for x in wyniki if x["jaccard"] is not None]
    sA = set().union(*[set(x["A"]) for x in wyniki])
    sB = set().union(*[set(x["B"]) for x in wyniki])
    return {
        "zakres": "z zał. nr 4" if z_zal4 else "bez zał. nr 4 i bez UKSC.8b.1",
        "litery": wyniki,
        "jaccard_sredni_liter": sum(x["jaccard"] for x in okr) / len(okr) if okr else None,
        "liczba_liter_porownanych": len(okr),
        "jaccard_lacznie": len(sA & sB) / len(sA | sB) if sA | sB else None,
        "nieprzypisane_odpowiedniki": {k: v for k, v in sorted(nieprzypisane.items())},
    }


def main(argv=None):
    ap = argparse.ArgumentParser(description="Triangulacja z tabelą ENISA v1.2 (art. 21 ust. 2 lit. a-j)")
    ap.add_argument("--dane", default=str(DANE_DOMYSLNE))
    ap.add_argument("--wyniki", default=None)
    ap.add_argument("--enisa", default=str(ENISA_DOMYSLNA))
    ap.add_argument("--r2690", default=None)
    ap.add_argument("--z-zal4", action="store_true")
    a = ap.parse_args(argv)
    if not Path(a.enisa).exists():
        print(f"Brak pliku tabeli ENISA: {a.enisa}")
        return 1
    wyniki = Path(a.wyniki or WYNIKI_DOMYSLNE)
    wyniki.mkdir(parents=True, exist_ok=True)
    punkty = wczytaj_enisa(a.enisa)
    dane = wczytaj_dane(a.dane)
    wyn = oblicz(dane, punkty, a.z_zal4)
    wyn["wariant_z_zal4"] = {k: v for k, v in oblicz(dane, punkty, True).items() if k != "litery"} \
        if not a.z_zal4 else None
    wyn["enisa"] = {"plik": Path(a.enisa).name, "punkty": len(punkty),
                    "punkty_bez_liter": [p["punkt"] for p in punkty if not p["litery"]],
                    "nierozpoznane": {p["punkt"]: p["nierozpoznane"] for p in punkty if p["nierozpoznane"]}}
    if a.r2690:
        nagl, rozb = kontrola_r2690(a.r2690)
        wyn["kontrola_r2690"] = {"naglowki": nagl, "rozbieznosci": rozb}
    else:
        wyn["kontrola_r2690"] = {"stan": KONTROLA_PRZYPISANIA}
    zapisz_json(wyniki / "triangulacja.json", wyn)
    zapisz_csv(wyniki / "triangulacja_enisa.csv",
               ["litera", "wymogi", "punkty_ENISA", "n_A", "n_B", "n_AiB", "jaccard", "A_minus_B", "B_minus_A",
                "A_KL", "B_KL", "jaccard_KL"],
               [[x["litera"], " ".join(x["wymogi"]), " ".join(x["punkty_ENISA"]), len(x["A"]), len(x["B"]),
                 len(x["A_i_B"]), "" if x["jaccard"] is None else round(x["jaccard"], 4), " ".join(x["A_minus_B"]),
                 " ".join(x["B_minus_A"]), " ".join(x["A_KL"]), " ".join(x["B_KL"]),
                 "" if x["jaccard_KL"] is None else round(x["jaccard_KL"], 4)] for x in wyn["litery"]])
    zapisz_csv(wyniki / "triangulacja_enisa_punkty.csv",
               ["punkt", "tytul", "litery", "zabezpieczenia", "klauzule", "nierozpoznane", "zapis_ENISA"],
               [[p["punkt"], p["tytul"], ",".join(p["litery"]), " ".join(sorted(p["ZA"], key=klucz_celu)),
                 " ".join(sorted(p["KL"], key=klucz_celu)), " ".join(p["nierozpoznane"]), p["surowe"]] for p in punkty])
    print(f"Tabela ENISA: {len(punkty)} punktów; nierozpoznane zapisy: {wyn['enisa']['nierozpoznane'] or 'brak'}")
    for x in wyn["litery"]:
        j = "-" if x["jaccard"] is None else f"{x['jaccard']:.2f}"
        print(f"  lit. {x['litera']}: wymogi {len(x['wymogi'])}, |A|={len(x['A'])}, |B|={len(x['B'])}, "
              f"wspólne={len(x['A_i_B'])}, J={j}")
    js = wyn["jaccard_sredni_liter"]
    print(f"  Jaccard średni ({wyn['liczba_liter_porownanych']} liter): {'-' if js is None else f'{js:.2f}'}")
    if a.r2690:
        print("  kontrola z tekstem rozp. 2024/2690:", wyn["kontrola_r2690"]["rozbieznosci"] or "zgodne")
    return 0


if __name__ == "__main__":
    sys.exit(main())
