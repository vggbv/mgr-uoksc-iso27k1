"""Liczy metryki pokrycia i rozstrzyga tezę oraz hipotezy H1-H3 (reguły: tabela 3.12 pracy).

Wejście: dane/wymogi.csv, mapowanie.csv, pokrycie.csv, dowody.csv.
Wyjście: wyniki/metryki.json (komplet) i pliki wyniki/metryki_*.csv.
Uruchomienie: python skrypty/metryki.py [--dane KATALOG] [--wyniki KATALOG]

Zasady:
- profil bazowy: bez załącznika nr 4, uprawnień, art. 8b ust. 1 (D3a) i art. 8 ust. 3;
- przyczyna luki pochodzi z celu głównego albo z wiersza bez celu;
- H3 liczy elementy obecne tylko w jednym z profili R-PK i R-PW: cele mapowania w warstwie
  zabezpieczeń, a typy dowodów, wpisy różnic i wymogi audytu w warstwie dowodów i nadzoru;
- analiza wrażliwości: bez wymogów obszarowych (P6), bez luk z reguły R3 albo z takimi lukami
  jako pokryciem pełnym, bez celów o sile 1.

Z funkcji wczytujących korzystają pozostałe skrypty.
"""
import argparse
import csv
import json
import re
import sys
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

KATALOG_GLOWNY = Path(__file__).resolve().parents[1]
DANE_DOMYSLNE = KATALOG_GLOWNY / "dane"
WYNIKI_DOMYSLNE = KATALOG_GLOWNY / "wyniki"

POKRYCIE = ["pelne", "czesciowe", "brak"]
RELACJE = ["equal", "subset_of", "superset_of", "intersects", "no_relation"]
PELNE_REL = {"equal", "subset_of"}
CZESC_REL = {"superset_of", "intersects"}
MERYTORYCZNE = {"ZA", "KL"}
KOLEJNOSC_PRZYCZYN = ["organ", "osobowy", "termin", "dokumentacyjny", "inny"]
PRZYCZYNY_TEZY = ["organ", "osobowy", "termin", "dokumentacyjny"]
REZIMY = ["R-PK", "R-PW", "R-8b", "R-PW-pub"]
TYPY_DOWODOW = ["E1", "E2", "E3", "E4", "E5", "E6", "E7"]
ART_H2 = {"8c", "8d", "8e", "8f", "9", "10", "11", "12", "12a", "12b", "15"}
ART_AUDYT_NADZOR = {"15", "16", "53c"}
WYLACZONE_D3A = {"UKSC.8b.1"}
PREFIKS_H1 = "UKSC.8.1.2."
RE_P6 = re.compile(r"^\s*P6:")
RE_R3 = re.compile(r"^\s*(?:P6:\s*)?R3:")
RE_PK = re.compile(r"\bPK\b|podmiot\w* kluczow", re.IGNORECASE)
NAZWY_POKRYCIA = {"pelne": "pełne", "czesciowe": "częściowe", "brak": "brak", "": "-"}
GRUPY_ZA = {"5": "A.5 organizacyjne", "6": "A.6 osobowe", "7": "A.7 fizyczne", "8": "A.8 technologiczne"}


# ---------------------------------------------------------------- w c z y t y w a n i e E

def wczytaj_csv(sciezka):
    """Wiersze pliku CSV jako słowniki. Brak pliku - pusta lista."""
    p = Path(sciezka)
    if not p.exists():
        return []
    with open(p, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def zapisz_csv(sciezka, naglowek, wiersze):
    with open(sciezka, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(naglowek)
        for r in wiersze:
            w.writerow(r)


def zapisz_json(sciezka, obiekt):
    def domyslne(o):
        if isinstance(o, set):
            return sorted(o)
        raise TypeError(type(o))
    with open(sciezka, "w", encoding="utf-8") as f:
        json.dump(obiekt, f, ensure_ascii=False, indent=1, default=domyslne)


def artykul(req_id):
    """'UKSC.8c.1' -> '8c'; 'UKSC.Z4.I.5' -> 'Z4'."""
    czesci = req_id.split(".")
    return czesci[1] if len(czesci) > 1 else req_id


def klucz_artykulu(art):
    """Kolejność artykułów: 7b < 8 < 8b < 9 < 10 < 53c < Z4."""
    m = re.match(r"^(\d+)([a-z]*)$", art)
    if not m:
        return (10**6, art)
    return (int(m.group(1)), m.group(2))


def klucz_req(req_id):
    out = []
    for c in req_id.split(".")[1:]:
        m = re.match(r"^(\d+)(.*)$", c)
        out.append((0, int(m.group(1)), m.group(2)) if m else (1, 0, c))
    return out


def etykieta_artykulu(art):
    return "zał. nr 4" if art == "Z4" else f"art. {art}"


def grupa_celu(cel_id):
    """Grupa Załącznika A albo klauzula główna, np. KL.6.1.2 -> 'klauzula 6'."""
    if cel_id.startswith("A."):
        return GRUPY_ZA.get(cel_id.split(".")[1], "A.?")
    if cel_id.startswith("KL."):
        return "klauzula " + cel_id.split(".")[1]
    return cel_id


def klucz_celu(cel_id):
    czesci = cel_id.split(".")
    pref = 0 if czesci[0] == "A" else 1
    return (pref, [int(c) if c.isdigit() else 0 for c in czesci[1:]])


def wczytaj_dane(katalog=DANE_DOMYSLNE):
    """Łączy pliki w jeden rekord na wymóg: cele, pokrycie, dowody i pola pochodne."""
    k = Path(katalog)
    wym = wczytaj_csv(k / "wymogi.csv")
    mapy = wczytaj_csv(k / "mapowanie.csv")
    pok = {r["req_id"]: r for r in wczytaj_csv(k / "pokrycie.csv")}
    dow = wczytaj_csv(k / "dowody.csv")
    ostrz = []
    mapy_wg = defaultdict(list)
    for r in mapy:
        mapy_wg[r["req_id"]].append(r)
    dow_wg = defaultdict(list)
    for r in dow:
        dow_wg[r["req_id"]].append(r)
    wymogi = {}
    for r in wym:
        rid = r["req_id"]
        wiersze = mapy_wg.get(rid, [])
        mer = [m for m in wiersze if m["cel_typ"] in MERYTORYCZNE]
        p = pok.get(rid)
        if p is None:
            ostrz.append(f"{rid}: brak wiersza pokrycia - pominięty w metrykach pokrycia")
        rek = dict(r)
        rek.update({
            "art": artykul(rid),
            "rezimy": [x.strip() for x in r.get("rezim", "").split(";") if x.strip()],
            "wiersze": wiersze,
            "mer": mer,
            "dowody": dow_wg.get(rid, []),
            "pokrycie": p["pokrycie"] if p else "",
            "uzasadnienie_pokrycia": p.get("uzasadnienie_pokrycia", "") if p else "",
            "uprawnienie": r.get("typ_deontyczny") == "uprawnienie",
            "z4": artykul(rid) == "Z4",
            "d3a": rid in WYLACZONE_D3A,
        })
        rek["bazowy"] = not (rek["z4"] or rek["uprawnienie"] or rek["d3a"] or (r.get("rezim", "").split(";") == ["R-PW-pub"]))  # jedyny reżim R-PW-pub: art. 8 ust. 3
        rek["P6"] = any(RE_P6.match(m.get("luka_opis", "")) for m in wiersze) or \
            bool(RE_P6.match(rek["uzasadnienie_pokrycia"]))
        rek["P6_obszarowy"] = rek["P6"] or bool(re.search(r"\bP6\b", r.get("uwagi", "")))
        rek["R3"] = any(RE_R3.match(m.get("luka_opis", "")) for m in wiersze) or \
            bool(RE_R3.match(rek["uzasadnienie_pokrycia"]))
        rek["przyczyna"], rek["przyczyna_zrodlo"] = przyczyna_wymogu(wiersze, rek["pokrycie"])
        wymogi[rid] = rek
    for rid in set(mapy_wg) - set(wymogi):
        ostrz.append(f"{rid}: wiersze mapowania bez wymogu w wymogi.csv")
    return {"wymogi": wymogi, "mapowanie": mapy, "dowody": dow,
            "ostrzezenia": ostrz}


# ---------------------------------------------------------------- reguły

def pierwsza_przyczyna(wiersze):
    """Pierwsza przyczyna według ustalonej kolejności."""
    obecne = {w.get("luka_przyczyna", "") for w in wiersze}
    for p in KOLEJNOSC_PRZYCZYN:
        if p in obecne:
            return p
    return ""


def przyczyna_wymogu(wiersze, pokrycie):
    """Zwraca przyczynę luki i jej źródło: 'glowny', 'BRAK' albo 'inny_cel'."""
    if pokrycie not in ("czesciowe", "brak"):
        return "", ""
    if pokrycie == "brak":
        brak = [w for w in wiersze if w["cel_typ"] == "BRAK"]
        p = pierwsza_przyczyna(brak)
        return (p, "BRAK") if p else (pierwsza_przyczyna(wiersze), "inny_cel")
    mer = [w for w in wiersze if w["cel_typ"] in MERYTORYCZNE]
    gl = [w for w in mer if w.get("glowny") == "t"]
    if gl and gl[0].get("luka_przyczyna"):
        return gl[0]["luka_przyczyna"], "glowny"
    p = pierwsza_przyczyna(mer)
    return (p, "inny_cel") if p else ("", "")


def pokrycie_bez_wierszy(mer, pokrycie, usuniete):
    """Pokrycie po usunięciu części celów (analiza wrażliwości).
    'pelne' zostaje tylko wtedy, gdy nadal jest cel equal lub subset_of."""
    if not usuniete:
        return pokrycie
    pozostale = [m for m in mer if m not in usuniete]
    if not pozostale:
        return "brak"
    if any(m["relacja"] in PELNE_REL for m in pozostale):
        return "pelne"
    return "czesciowe"


def wynik_tekst(warunek):
    if warunek is None:
        return "nierozstrzygalna"
    return "potwierdzona" if warunek else "niepotwierdzona"


def iloraz(a, b):
    return a / b if b else None


def ocen_teze_h1_h2(populacja, pokrycie, przyczyna):
    """Rozstrzyga obie części tezy oraz H1 i H2 dla podanej populacji."""
    pop = [w for w in populacja if pokrycie.get(w["req_id"]) in POKRYCIE]
    n = len(pop)
    rozk = Counter(pokrycie[w["req_id"]] for w in pop)
    t1 = iloraz(rozk["pelne"] + rozk["czesciowe"], n)
    luki = [w for w in pop if pokrycie[w["req_id"]] in ("czesciowe", "brak")]
    prz = Counter(przyczyna.get(w["req_id"], "") or "(brak przyczyny)" for w in luki)
    t2_udzial = iloraz(sum(prz[p] for p in PRZYCZYNY_TEZY), len(luki))
    t2_kazda = {p: prz[p] for p in PRZYCZYNY_TEZY}
    t2 = None if t2_udzial is None else (t2_udzial > 0.5 and all(v >= 1 for v in t2_kazda.values()))
    h1_kat = [w for w in pop if w["req_id"].startswith(PREFIKS_H1)]
    h1_poz = [w for w in pop if not w["req_id"].startswith(PREFIKS_H1)]
    def odsetek_pokrytych(zb):
        return iloraz(sum(pokrycie[w["req_id"]] != "brak" for w in zb), len(zb))
    h1_a, h1_b = odsetek_pokrytych(h1_kat), odsetek_pokrytych(h1_poz)
    h1 = None if h1_a is None or h1_b is None else h1_a > h1_b
    h2_n = sum(w["art"] in ART_H2 for w in luki)
    h2_udzial = iloraz(h2_n, len(luki))
    h2 = None if h2_udzial is None else h2_udzial > 0.5
    return {
        "n": n, "pokrycie": {k: rozk[k] for k in POKRYCIE},
        "teza1": {"wartosc": t1, "prog": "> 0,5", "wynik": wynik_tekst(None if t1 is None else t1 > 0.5),
                  "licznik": rozk["pelne"] + rozk["czesciowe"], "mianownik": n},
        "teza2": {"wartosc": t2_udzial, "prog": "> 0,5 i każda z czterech przyczyn >= 1",
                  "wynik": wynik_tekst(t2), "luki": len(luki), "przyczyny": dict(prz),
                  "kazda_przyczyna": t2_kazda},
        "H1": {"wartosc": h1_a, "porownanie": h1_b, "prog": "odsetek w art. 8 ust. 1 pkt 2 > odsetek w pozostałych",
               "wynik": wynik_tekst(h1), "n_katalog": len(h1_kat), "n_pozostale": len(h1_poz)},
        "H2": {"wartosc": h2_udzial, "prog": "> 0,5", "wynik": wynik_tekst(h2), "luki": len(luki),
               "luki_w_przepisach_H2": h2_n,
               "wg_artykulu": dict(Counter(w["art"] for w in luki))},
    }


def profil(wymogi, rezim):
    """Zwraca osobno wymogi i uprawnienia danego reżimu."""
    wsz = [w for w in wymogi.values() if rezim in w["rezimy"]]
    return [w for w in wsz if not w["uprawnienie"]], [w for w in wsz if w["uprawnienie"]]


def cele_profilu(zb):
    return {m["cel_id"] for w in zb for m in w["mer"]}


def typy_dowodow(zb):
    return {d["typ_dowodu"] for w in zb for d in w["dowody"]}


def porownanie_pk_pw(wymogi):
    """H3: elementy obecne tylko w jednym z profili R-PK i R-PW."""
    pk, _ = profil(wymogi, "R-PK")
    pw, _ = profil(wymogi, "R-PW")
    ids_pk, ids_pw = {w["req_id"] for w in pk}, {w["req_id"] for w in pw}
    tylko = ids_pk ^ ids_pw
    cele_pk, cele_pw = cele_profilu(pk), cele_profilu(pw)
    zab = sorted(cele_pk ^ cele_pw, key=klucz_celu)
    typy_pk, typy_pw = typy_dowodow(pk), typy_dowodow(pw)
    typy = sorted(typy_pk ^ typy_pw)
    wpisy, wpisy_inne = [], []
    for rid in sorted(ids_pk | ids_pw, key=klucz_req):
        for d in wymogi[rid]["dowody"]:
            t = d.get("roznica_PK_PW", "").strip()
            if not t:
                continue
            (wpisy if RE_PK.search(t) else wpisy_inne).append([rid, d["typ_dowodu"], t])
    audyt = sorted((r for r in tylko if wymogi[r]["art"] in ART_AUDYT_NADZOR), key=klucz_req)
    inne_tylko = sorted((r for r in tylko if wymogi[r]["art"] not in ART_AUDYT_NADZOR), key=klucz_req)
    l_zab = len(zab)
    # wpis przy wymogu audytu obecnym tylko w jednym profilu liczy się raz, jako wymóg
    wpisy_bez_powt = [w for w in wpisy if w[0] not in set(audyt)]
    l_dow = len(typy) + len(audyt) + len(wpisy_bez_powt)
    return {
        "n_PK": len(pk), "n_PW": len(pw),
        "wymogi_tylko_PK": sorted(ids_pk - ids_pw, key=klucz_req),
        "wymogi_tylko_PW": sorted(ids_pw - ids_pk, key=klucz_req),
        "warstwa_zabezpieczen": {"liczba": l_zab, "cele_tylko_PK": sorted(cele_pk - cele_pw, key=klucz_celu),
                                 "cele_tylko_PW": sorted(cele_pw - cele_pk, key=klucz_celu)},
        "warstwa_dowodow_nadzoru": {"liczba": l_dow, "typy_dowodow": typy, "wpisy_roznica_PK_PW": wpisy,
                                    "wpisy_bez_powtorzen": wpisy_bez_powt,
                                    "wymogi_audytu_nadzoru": audyt},
        "pominiete_wpisy_innych_kategorii": wpisy_inne,
        "pozostale_wymogi_tylko_w_jednym_profilu": inne_tylko,
        "H3": {"wartosc": l_dow, "porownanie": l_zab, "prog": "różnice dowodów i nadzoru > różnice zabezpieczeń",
               "wynik": wynik_tekst(None if not (pk and pw) else l_dow > l_zab)},
    }


# ---------------------------------------------------------------- obliczenia

def rozklad_pokrycia(zb):
    c = Counter(w["pokrycie"] for w in zb if w["pokrycie"])
    n = sum(c[k] for k in POKRYCIE)
    return {"n": n, **{k: c[k] for k in POKRYCIE},
            "odsetek_pokrytych": iloraz(c["pelne"] + c["czesciowe"], n),
            "odsetek_pelnych": iloraz(c["pelne"], n)}


def oblicz(dane):
    W = dane["wymogi"]
    wsz = sorted(W.values(), key=lambda w: klucz_req(w["req_id"]))
    baz = [w for w in wsz if w["bazowy"]]
    z4 = [w for w in wsz if w["z4"] and not w["uprawnienie"]]
    upr = [w for w in wsz if w["uprawnienie"]]
    wyn = {"meta": {
        "data_obliczen": date.today().isoformat(),
        "liczba_wymogow": len(wsz), "profil_bazowy": len(baz), "zal4_bez_uprawnien": len(z4),
        "uprawnienia": [w["req_id"] for w in upr], "wylaczone_D3a": [w["req_id"] for w in wsz if w["d3a"]],
        "bazowy_tylko_R-PW-pub": [w["req_id"] for w in baz if w["rezimy"] == ["R-PW-pub"]],
        "pw_pub_poza_zal4": [w["req_id"] for w in wsz if not (w["z4"] or w["uprawnienie"] or w["d3a"]) and not w["bazowy"]],
        "ostrzezenia": dane["ostrzezenia"],
    }}

    # przebieg i liczności (4.1)
    mapy = dane["mapowanie"]
    wyn["przebieg"] = {
        "wymogi": len(wsz),
        "typ_deontyczny": dict(Counter(w["typ_deontyczny"] for w in wsz)),
        "wiersze_mapowania": len(mapy), "cel_typ": dict(Counter(m["cel_typ"] for m in mapy)),
        "wiersze_pokrycia": sum(1 for w in wsz if w["pokrycie"]),
        "wiersze_dowodow": len(dane["dowody"]),
        "wersje": dict(Counter(m.get("wersja", "") for m in mapy)),
    }

    # inwentarz (4.2)
    arty = sorted({w["art"] for w in wsz}, key=klucz_artykulu)
    inw = []
    for a in arty:
        zb = [w for w in wsz if w["art"] == a]
        inw.append({"art": a, "n": len(zb),
                    "obowiazek": sum(w["typ_deontyczny"] == "obowiazek" for w in zb),
                    "zakaz": sum(w["typ_deontyczny"] == "zakaz" for w in zb),
                    "uprawnienie": sum(w["uprawnienie"] for w in zb),
                    "z_sankcja": sum(w.get("sankcja", "brak") not in ("", "brak") for w in zb),
                    "niejednoznacznosc": sum(bool(w.get("niejednoznacznosc")) for w in zb),
                    "charakter": dict(Counter(w["charakter"] for w in zb))})
    wyn["inwentarz"] = {
        "wg_artykulu": inw,
        "charakter": dict(Counter(w["charakter"] for w in wsz)),
        "sankcja": dict(Counter(w.get("sankcja", "") for w in wsz)),
        "niejednoznacznosc": dict(Counter(w.get("niejednoznacznosc", "") or "brak" for w in wsz)),
        "adresat": dict(Counter(w.get("adresat", "") for w in wsz)),
    }
    zr = []
    for z in ["NIS2", "NIS2+UoKSC", "UoKSC", "2024/2690"]:
        zb_all = [w for w in wsz if w["zrodlo_wymogu"] == z]
        zb = [w for w in baz if w["zrodlo_wymogu"] == z]
        zr.append({"zrodlo": z, "n_wszystkie": len(zb_all), "n_bazowy": len(zb), **rozklad_pokrycia(zb)})
    wyn["zrodlo_wymogu"] = zr
    krajowe = [w for w in baz if w["zrodlo_wymogu"] in ("UoKSC", "NIS2+UoKSC")]
    wyn["krajowa_nadwyzka"] = {"UoKSC": sum(w["zrodlo_wymogu"] == "UoKSC" for w in baz),
                               "NIS2+UoKSC": sum(w["zrodlo_wymogu"] == "NIS2+UoKSC" for w in baz),
                               "udzial_w_bazowym": iloraz(len(krajowe), len(baz))}

    # relacje, siła, cele, grupy (4.3)
    def rozklad_rel(wiersze):
        rel = Counter(m["relacja"] for m in wiersze if m["cel_typ"] in MERYTORYCZNE or m["cel_typ"] == "BRAK")
        sila = Counter(m["sila"] for m in wiersze if m["cel_typ"] in MERYTORYCZNE)
        krz = Counter((m["relacja"], m["sila"]) for m in wiersze if m["cel_typ"] in MERYTORYCZNE)
        return {"relacje": {r: rel[r] for r in RELACJE}, "sila": {s: sila[s] for s in ["1", "2", "3"]},
                "relacja_x_sila": {f"{r}|{s}": krz[(r, s)] for r in RELACJE[:4] for s in ["1", "2", "3"]},
                "n_merytoryczne": sum(1 for m in wiersze if m["cel_typ"] in MERYTORYCZNE),
                "n_META": sum(1 for m in wiersze if m["cel_typ"] == "META"),
                "n_BRAK": sum(1 for m in wiersze if m["cel_typ"] == "BRAK")}
    ids_baz = {w["req_id"] for w in baz}
    wyn["relacje"] = {"wszystkie": rozklad_rel(mapy),
                      "profil_bazowy": rozklad_rel([m for m in mapy if m["req_id"] in ids_baz]),
                      "glowne": rozklad_rel([m for m in mapy if m.get("glowny") == "t"])}
    cele = defaultdict(lambda: {"wymogi": set(), "glowny": 0, "relacje": Counter(), "sila": Counter()})
    for m in mapy:
        if m["cel_typ"] not in MERYTORYCZNE:
            continue
        c = cele[m["cel_id"]]
        c["wymogi"].add(m["req_id"])
        c["glowny"] += m.get("glowny") == "t"
        c["relacje"][m["relacja"]] += 1
        c["sila"][m["sila"]] += 1
    wyn["cele"] = sorted(({"cel": k, "grupa": grupa_celu(k), "wymogi": len(v["wymogi"]), "glowny": v["glowny"],
                           "relacje": dict(v["relacje"]), "sila": dict(v["sila"])} for k, v in cele.items()),
                         key=lambda x: (-x["wymogi"], -x["glowny"], klucz_celu(x["cel"])))
    grupy = defaultdict(lambda: {"wiersze": 0, "wymogi": set(), "relacje": Counter(), "sila": Counter(), "cele": set()})
    for m in mapy:
        if m["cel_typ"] not in MERYTORYCZNE:
            continue
        g = grupy[grupa_celu(m["cel_id"])]
        g["wiersze"] += 1
        g["wymogi"].add(m["req_id"])
        g["cele"].add(m["cel_id"])
        g["relacje"][m["relacja"]] += 1
        g["sila"][m["sila"]] += 1
    pok_gl = defaultdict(Counter)
    for w in wsz:
        gl = [m for m in w["mer"] if m.get("glowny") == "t"]
        if gl and w["pokrycie"] and not w["uprawnienie"]:
            pok_gl[grupa_celu(gl[0]["cel_id"])][w["pokrycie"]] += 1
    wyn["grupy"] = [{"grupa": k, "wiersze": v["wiersze"], "wymogi": len(v["wymogi"]), "rozne_cele": len(v["cele"]),
                     "relacje": dict(v["relacje"]), "sila": dict(v["sila"]),
                     "pokrycie_gdy_cel_glowny": {p: pok_gl[k][p] for p in POKRYCIE}}
                    for k, v in sorted(grupy.items())]
    wyn["tylko_META"] = [w["req_id"] for w in wsz if not w["mer"] and any(m["cel_typ"] == "META" for m in w["wiersze"])]

    # pokrycie i luki (4.4)
    pok_art = []
    for a in arty:
        if a == "Z4":
            continue
        zb = [w for w in baz if w["art"] == a]
        if zb:
            pok_art.append({"art": a, **rozklad_pokrycia(zb)})
    wyn["pokrycie"] = {
        "profil_bazowy": rozklad_pokrycia(baz),
        "zal4": rozklad_pokrycia(z4),
        "uprawnienia_informacyjnie": rozklad_pokrycia(upr),
        "wg_artykulu": pok_art,
        "wg_rezimu": [{"rezim": r, **rozklad_pokrycia([w for w in profil(W, r)[0] if not w["d3a"]])} for r in REZIMY],
        "art_8_1_2": rozklad_pokrycia([w for w in baz if w["req_id"].startswith(PREFIKS_H1)]),
    }
    luki_baz = [w for w in baz if w["pokrycie"] in ("czesciowe", "brak")]
    wyn["przyczyny"] = {
        "profil_bazowy": {p: sum(w["przyczyna"] == p for w in luki_baz) for p in KOLEJNOSC_PRZYCZYN + [""]},
        "zal4": {p: sum(w["przyczyna"] == p for w in z4 if w["pokrycie"] in ("czesciowe", "brak"))
                 for p in KOLEJNOSC_PRZYCZYN + [""]},
        "wiersze_mapowania": dict(Counter(m.get("luka_przyczyna", "") for m in mapy
                                          if m["relacja"] in CZESC_REL | {"no_relation"})),
        "zrodlo_przyczyny": dict(Counter(w["przyczyna_zrodlo"] for w in luki_baz)),
    }
    wyn["luki_krajowe"] = [{"req_id": w["req_id"], "jednostka": w["jednostka"], "zrodlo": w["zrodlo_wymogu"],
                            "pokrycie": w["pokrycie"], "przyczyna": w["przyczyna"],
                            "opis": opis_luki(w)} for w in luki_baz if w["zrodlo_wymogu"] in ("UoKSC", "NIS2+UoKSC")]

    # dowody i profile (4.5)
    dow = dane["dowody"]
    ids_wsz = {w["req_id"] for w in wsz}
    wyn["dowody"] = {
        "typy": [{"typ": t, "wiersze": sum(d["typ_dowodu"] == t for d in dow),
                  "wymogi": len({d["req_id"] for d in dow if d["typ_dowodu"] == t}),
                  "udzial_wymogow": iloraz(len({d["req_id"] for d in dow if d["typ_dowodu"] == t}), len(ids_wsz)),
                  "metody": dict(Counter(d["metoda_weryfikacji"] for d in dow if d["typ_dowodu"] == t)),
                  "wymogi_z_luka": len({w["req_id"] for w in wsz if w["pokrycie"] in ("czesciowe", "brak")
                                        and any(d["typ_dowodu"] == t for d in w["dowody"])})}
                 for t in TYPY_DOWODOW],
        "metody": dict(Counter(d["metoda_weryfikacji"] for d in dow)),
        "wymogi_bez_dowodu": sorted(ids_wsz - {d["req_id"] for d in dow}, key=klucz_req),
        "srednio_typow_na_wymog": iloraz(len({(d["req_id"], d["typ_dowodu"]) for d in dow}), len(ids_wsz)),
    }
    prof = []
    d3a = [w for w in W.values() if w["d3a"]]
    zestawy = [(r, *profil(W, r)) for r in REZIMY]
    # podmiot z art. 8b ust. 1: reżim PK albo PW i wymóg z art. 8b ust. 1
    zestawy += [(f"{r} + R-8b", profil(W, r)[0] + d3a, profil(W, r)[1]) for r in ("R-PK", "R-PW")]
    for r, zb, up in zestawy:
        prof.append({"rezim": r, "wymogi": len(zb), "uprawnienia": len(up),
                     "w_tym_zal4": sum(w["z4"] for w in zb), "D3a": [w["req_id"] for w in zb if w["d3a"]],
                     "cele": len(cele_profilu(zb)), "typy_dowodow": sorted(typy_dowodow(zb)),
                     "pokrycie": rozklad_pokrycia([w for w in zb if not w["d3a"]]),
                     "luki_wg_przyczyny": dict(Counter(w["przyczyna"] for w in zb
                                                       if w["pokrycie"] in ("czesciowe", "brak")))})
    wyn["profile"] = prof
    wyn["porownanie_PK_PW"] = porownanie_pk_pw(W)

    # rozstrzygnięcia
    pok = {w["req_id"]: w["pokrycie"] for w in wsz}
    prz = {w["req_id"]: w["przyczyna"] for w in wsz}
    podst = ocen_teze_h1_h2(baz, pok, prz)
    wyn["rozstrzygniecia"] = {**podst, "H3": wyn["porownanie_PK_PW"]["H3"]}

    # analizy wrażliwości
    wr = {"podstawowa": podst}
    wr["bez_P6_czesciowe"] = ocen_teze_h1_h2(
        [w for w in baz if not (w["P6"] and w["pokrycie"] == "czesciowe")], pok, prz)
    wr["bez_P6_wszystkie"] = ocen_teze_h1_h2([w for w in baz if not w["P6_obszarowy"]], pok, prz)
    wr["bez_R3_wykluczenie"] = ocen_teze_h1_h2([w for w in baz if not w["R3"]], pok, prz)
    pok_r3, prz_r3 = dict(pok), dict(prz)
    reklas = []
    for w in baz:
        czesc = [m for m in w["mer"] if m["relacja"] in CZESC_REL]
        if w["pokrycie"] == "czesciowe" and czesc and all(RE_R3.match(m.get("luka_opis", "")) for m in czesc):
            pok_r3[w["req_id"]], prz_r3[w["req_id"]] = "pelne", ""
            reklas.append(w["req_id"])
    wr["R3_reklasyfikacja"] = {**ocen_teze_h1_h2(baz, pok_r3, prz_r3), "zmienione": reklas}
    pok_s1, prz_s1, zmien_s1 = dict(pok), dict(prz), []
    for w in baz:
        usun = [m for m in w["mer"] if m.get("sila") == "1"]
        if not usun:
            continue
        nowe = pokrycie_bez_wierszy(w["mer"], w["pokrycie"], usun)
        pozost = [m for m in w["wiersze"] if m not in usun]
        p, _ = przyczyna_wymogu(pozost, nowe)
        if nowe in ("czesciowe", "brak") and not p:
            p = pierwsza_przyczyna(usun)
        pok_s1[w["req_id"]], prz_s1[w["req_id"]] = nowe, p
        if nowe != w["pokrycie"]:
            zmien_s1.append(f'{w["req_id"]}: {w["pokrycie"]} -> {nowe}')
    wr["bez_sily_1"] = {**ocen_teze_h1_h2(baz, pok_s1, prz_s1), "zmienione": zmien_s1,
                        "usuniete_wiersze": sum(1 for w in baz for m in w["mer"] if m.get("sila") == "1")}
    wr["bez_P6_czesciowe"]["wykluczone"] = [w["req_id"] for w in baz if w["P6"] and w["pokrycie"] == "czesciowe"]
    wr["bez_P6_wszystkie"]["wykluczone"] = [w["req_id"] for w in baz if w["P6_obszarowy"]]
    wr["bez_R3_wykluczenie"]["wykluczone"] = [w["req_id"] for w in baz if w["R3"]]
    wyn["wrazliwosc"] = wr
    return wyn


def opis_luki(w):
    gl = [m for m in w["mer"] if m.get("glowny") == "t"]
    brak = [m for m in w["wiersze"] if m["cel_typ"] == "BRAK"]
    zrodlo = brak or gl or w["mer"]
    for m in zrodlo:
        if m.get("luka_opis"):
            return m["luka_opis"]
    return w.get("uzasadnienie_pokrycia", "")


# ---------------------------------------------------------------- jak to jest być skrybą, dobrze, niedobrze?

def zapisz(wyn, dane, katalog):
    k = Path(katalog)
    k.mkdir(parents=True, exist_ok=True)
    zapisz_json(k / "metryki.json", wyn)
    W = dane["wymogi"]
    zapisz_csv(k / "metryki_wymogi.csv",
               ["req_id", "art", "zrodlo_wymogu", "rezim", "typ_deontyczny", "profil_bazowy", "zal4", "D3a",
                "pokrycie", "przyczyna", "przyczyna_zrodlo", "P6", "P6_obszarowy", "R3", "cele_merytoryczne", "cel_glowny",
                "typy_dowodow"],
               [[w["req_id"], w["art"], w["zrodlo_wymogu"], w.get("rezim", ""), w["typ_deontyczny"],
                 int(w["bazowy"]), int(w["z4"]), int(w["d3a"]), w["pokrycie"], w["przyczyna"],
                 w["przyczyna_zrodlo"], int(w["P6"]), int(w["P6_obszarowy"]), int(w["R3"]),
                 "; ".join(f'{m["cel_id"]}:{m["relacja"]}:{m["sila"]}' for m in w["mer"]),
                 next((m["cel_id"] for m in w["mer"] if m.get("glowny") == "t"), ""),
                 "; ".join(sorted({d["typ_dowodu"] for d in w["dowody"]}))]
                for w in sorted(W.values(), key=lambda x: klucz_req(x["req_id"]))])
    p = wyn["pokrycie"]
    wiersze = [["profil bazowy", "ogółem", *[p["profil_bazowy"][x] for x in ["n"] + POKRYCIE]],
               ["zał. nr 4", "ogółem", *[p["zal4"][x] for x in ["n"] + POKRYCIE]]]
    wiersze += [["artykuł (profil bazowy)", etykieta_artykulu(a["art"]), *[a[x] for x in ["n"] + POKRYCIE]]
                for a in p["wg_artykulu"]]
    wiersze += [["reżim", r["rezim"], *[r[x] for x in ["n"] + POKRYCIE]] for r in p["wg_rezimu"]]
    wiersze += [["źródło wymogu (profil bazowy)", z["zrodlo"], *[z[x] for x in ["n"] + POKRYCIE]]
                for z in wyn["zrodlo_wymogu"]]
    wiersze += [["grupa celu głównego", g["grupa"], sum(g["pokrycie_gdy_cel_glowny"].values()),
                 *[g["pokrycie_gdy_cel_glowny"][x] for x in POKRYCIE]] for g in wyn["grupy"]]
    zapisz_csv(k / "metryki_pokrycie.csv", ["wymiar", "wartosc", "n", *POKRYCIE], wiersze)
    rel = wyn["relacje"]
    zapisz_csv(k / "metryki_relacje.csv", ["populacja", "zmienna", "kategoria", "liczba"],
               [[pop, "relacja", r, rel[pop]["relacje"][r]] for pop in rel for r in RELACJE] +
               [[pop, "sila", s, rel[pop]["sila"][s]] for pop in rel for s in ["1", "2", "3"]])
    zapisz_csv(k / "metryki_grupy.csv", ["grupa", "wiersze", "wymogi", "rozne_cele", *RELACJE[:4], "sila_1", "sila_2", "sila_3"],
               [[g["grupa"], g["wiersze"], g["wymogi"], g["rozne_cele"], *[g["relacje"].get(r, 0) for r in RELACJE[:4]],
                 *[g["sila"].get(s, 0) for s in "123"]] for g in wyn["grupy"]])
    zapisz_csv(k / "metryki_cele.csv", ["cel", "grupa", "wymogi", "jako_glowny", *RELACJE[:4]],
               [[c["cel"], c["grupa"], c["wymogi"], c["glowny"], *[c["relacje"].get(r, 0) for r in RELACJE[:4]]]
                for c in wyn["cele"]])
    zapisz_csv(k / "metryki_przyczyny.csv", ["populacja", "przyczyna", "liczba_wymogow"],
               [[pop, p or "(brak przyczyny)", v] for pop in ("profil_bazowy", "zal4")
                for p, v in wyn["przyczyny"][pop].items()])
    zapisz_csv(k / "metryki_dowody.csv", ["typ", "wiersze", "wymogi", "udzial_wymogow", "wymogi_z_luka", "metody"],
               [[t["typ"], t["wiersze"], t["wymogi"], round(t["udzial_wymogow"] or 0, 4), t["wymogi_z_luka"],
                 "; ".join(f"{a}:{b}" for a, b in sorted(t["metody"].items()))] for t in wyn["dowody"]["typy"]])
    pkpw = wyn["porownanie_PK_PW"]
    zapisz_csv(k / "metryki_profile.csv", ["rezim", "wymogi", "uprawnienia", "w_tym_zal4", "cele", "typy_dowodow",
                                            "n_pokrycie", *POKRYCIE],
               [[r["rezim"], r["wymogi"], r["uprawnienia"], r["w_tym_zal4"], r["cele"], " ".join(r["typy_dowodow"]),
                 r["pokrycie"]["n"], *[r["pokrycie"][x] for x in POKRYCIE]] for r in wyn["profile"]] +
               [["H3: zabezpieczenia", pkpw["warstwa_zabezpieczen"]["liczba"], "", "", "",
                 " ".join(pkpw["warstwa_zabezpieczen"]["cele_tylko_PK"] + pkpw["warstwa_zabezpieczen"]["cele_tylko_PW"]),
                 "", "", "", ""],
                ["H3: dowody i nadzór", pkpw["warstwa_dowodow_nadzoru"]["liczba"], "", "", "",
                 " ".join(pkpw["warstwa_dowodow_nadzoru"]["typy_dowodow"] + pkpw["warstwa_dowodow_nadzoru"]["wymogi_audytu_nadzoru"]),
                 "", "", "", ""]])
    r = wyn["rozstrzygniecia"]
    hip = [["teza cz. 1", r["teza1"]["wartosc"], r["teza1"]["prog"], r["teza1"]["wynik"]],
           ["teza cz. 2", r["teza2"]["wartosc"], r["teza2"]["prog"], r["teza2"]["wynik"]],
           ["H1", r["H1"]["wartosc"], f'{r["H1"]["prog"]} ({r["H1"]["porownanie"]})', r["H1"]["wynik"]],
           ["H2", r["H2"]["wartosc"], r["H2"]["prog"], r["H2"]["wynik"]],
           ["H3", r["H3"]["wartosc"], f'{r["H3"]["prog"]} ({r["H3"]["porownanie"]})', r["H3"]["wynik"]]]
    zapisz_csv(k / "metryki_hipotezy.csv", ["hipoteza", "wartosc", "prog", "wynik"], hip)
    zapisz_csv(k / "metryki_wrazliwosc.csv", ["wariant", "n", "teza1", "teza1_wynik", "teza2", "teza2_wynik",
                                               "H1_katalog", "H1_pozostale", "H1_wynik", "H2", "H2_wynik"],
               [[nazwa, v["n"], v["teza1"]["wartosc"], v["teza1"]["wynik"], v["teza2"]["wartosc"], v["teza2"]["wynik"],
                 v["H1"]["wartosc"], v["H1"]["porownanie"], v["H1"]["wynik"], v["H2"]["wartosc"], v["H2"]["wynik"]]
                for nazwa, v in wyn["wrazliwosc"].items()])


def proc(x):
    return "-" if x is None else f"{100 * x:.1f}%".replace(".", ",")


def main(argv=None):
    ap = argparse.ArgumentParser(description="Metryki pokrycia i rozstrzygnięcie tezy oraz H1-H3")
    ap.add_argument("--dane", default=str(DANE_DOMYSLNE))
    ap.add_argument("--wyniki", default=None, help="domyślnie wyniki/")
    a = ap.parse_args(argv)
    dane = wczytaj_dane(a.dane)
    if not dane["wymogi"]:
        print("Brak wymogów w wymogi.csv - nie ma czego liczyć.")
        return 1
    wyn = oblicz(dane)
    wyniki = a.wyniki or str(WYNIKI_DOMYSLNE)
    zapisz(wyn, dane, wyniki)
    r = wyn["rozstrzygniecia"]
    print(f"Wymogi: {wyn['meta']['liczba_wymogow']} (profil bazowy: {wyn['meta']['profil_bazowy']}, "
          f"zał. nr 4: {wyn['meta']['zal4_bez_uprawnien']}, uprawnienia: {len(wyn['meta']['uprawnienia'])})")
    pb = wyn["pokrycie"]["profil_bazowy"]
    print(f"Pokrycie (profil bazowy): pełne {pb['pelne']}, częściowe {pb['czesciowe']}, brak {pb['brak']}")
    for h in ["teza1", "teza2", "H1", "H2", "H3"]:
        print(f"  {h}: {proc(r[h]['wartosc']) if h != 'H3' else r[h]['wartosc']} -> {r[h]['wynik']}")
    for o in dane["ostrzezenia"]:
        print("  ostrzeżenie:", o)
    print(f"Wyniki: {wyniki}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
