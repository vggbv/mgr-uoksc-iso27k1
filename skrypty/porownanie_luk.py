"""Porównuje macierz z niezależną analizą luk i rozstrzyga H4 (4.6, część B).

Wejście: dane mapowania i dwa arkusze z konsultacji zestawienia z art. 45 ust. 3 UoKSC:
  zrodla/GAP2_KSC_bez_ISO.xlsx, zrodla/GAP1_ISO_bez_KSC.xlsx (zob. README.md).
Wyjście: wyniki/porownanie_luk.json.
Uruchomienie: python skrypty/porownanie_luk.py

Reguła H4 jest w dane/ksiega_kodowa.md, pkt 9.
"""
import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path

import openpyxl

sys.path.insert(0, str(Path(__file__).resolve().parent))
from metryki import DANE_DOMYSLNE as D, KATALOG_GLOWNY, WYNIKI_DOMYSLNE, przyczyna_wymogu  # noqa: E402

PLIK_GAP2 = KATALOG_GLOWNY / "zrodla" / "GAP2_KSC_bez_ISO.xlsx"
PLIK_GAP1 = KATALOG_GLOWNY / "zrodla" / "GAP1_ISO_bez_KSC.xlsx"
# przepis z arkusza -> początek identyfikatora wymogu
GAP2 = {"Art. 8c": ["8c"], "Art. 8e": ["8e"], "Art. 8f": ["8f"], "Art. 9 ust. 1 pkt 1": ["9.1.1"], "Art. 9 ust. 1 pkt 4": ["9.1.4"],
        "Art. 11 ust. 1 pkt 4": ["11.1.4"], "Art. 11 ust. 1 pkt 4a": ["11.1.4a"], "Art. 11 ust. 1 pkt 4b–4c": ["11.1.4b", "11.1.4c"],
        "Art. 11 ust. 1 pkt 5": ["11.1.5"], "Art. 11 ust. 1 pkt 6": ["11.1.6"], "Art. 11 ust. 2a–2b": ["11.2a", "11.2b"],
        "Art. 12 / Art. 12a": ["12", "12a"], "Art. 13": ["13"], "Art. 14": ["14"], "Art. 15": ["15"], "Art. 15 ust. 1a": ["15.1a"],
        "Art. 15 ust. 1b": ["15.1b"], "Art. 15 ust. 2": ["15.2"], "Art. 16": ["16"], "Zał. 4 § I pkt 6": ["Z4.I.6"],
        "Zał. 4 § I pkt 9": ["Z4.I.9"], "Zał. 4 § III": ["Z4.III"]}
# wariant węższy: wymogi, których treści arkusz nie opisuje, a obejmuje je tylko przepis nadrzędny
SZERSZE = ["UKSC.12.5", "UKSC.12.6", "UKSC.12.7", "UKSC.12.8", "UKSC.13.3", "UKSC.15.7", "UKSC.Z4.I.6.a1"]
PROG = 0.80


def rd(f):
    with open(D / f, encoding="utf-8", newline="") as h:
        return list(csv.DictReader(h))


def pasuje(rid, p):
    r = rid.replace("UKSC.", "", 1)
    return r == p or r.startswith(p + ".")


def zakres(rid):
    r = rid.replace("UKSC.", "", 1)
    return r.startswith("Z4.") or bool(re.match(r"(8|9|1[0-6])(?!\d)", r))


def grupa(ids, pok):
    n = len(ids)
    ile = {k: sum(pok[i] == k for i in ids) for k in ("pelne", "czesciowe", "brak")}
    luka = ile["czesciowe"] + ile["brak"]
    return {"n": n, **ile, "luka": luka, "odsetek_luk": luka / n, "odsetek_brak": ile["brak"] / n}


def rozstrzygnij(a, c):
    """H4: odsetek luk co najmniej 80% i wyższy niż w grupie porównawczej."""
    return "potwierdzona" if a["odsetek_luk"] >= PROG and a["odsetek_luk"] > c["odsetek_luk"] else "niepotwierdzona"


def oblicz():
    ws = openpyxl.load_workbook(PLIK_GAP2)["KSC-bez-ISO"]
    poz = [str(r[0]).strip() for r in ws.iter_rows(min_row=4, values_only=True) if r[0]]
    if set(poz) != set(GAP2):
        raise SystemExit(f"GAP2: pozycje arkusza niezgodne ze słownikiem: {set(poz) ^ set(GAP2)}")
    W = {w["req_id"]: w for w in rd("wymogi.csv")}
    pok = {p["req_id"]: p["pokrycie"] for p in rd("pokrycie.csv")}
    pop = [i for i, w in W.items() if zakres(i) and w["typ_deontyczny"] != "uprawnienie" and i != "UKSC.8b.1"]
    przyp = {k: [i for i in W if any(pasuje(i, p) for p in v)] for k, v in GAP2.items()}
    if any(not v for v in przyp.values()):
        raise SystemExit("GAP2: pozycja bez wymogu")
    wsk = {i for v in przyp.values() for i in v}
    A, C = [i for i in pop if i in wsk], [i for i in pop if i not in wsk]
    a, c = grupa(A, pok), grupa(C, pok)
    mapa = {}
    for m in rd("mapowanie.csv"):
        mapa.setdefault(m["req_id"], []).append(m)
    przycz = lambda ids: dict(Counter(przyczyna_wymogu(mapa[i], pok[i])[0] for i in ids if pok[i] != "pelne"))  # noqa: E731 #prawie jak jelenia gira ale to no quality assurance.......
    z4 = lambda i: ".Z4." in i  # noqa: E731
    warianty = {"bez_zal4": {"wskazane": grupa([i for i in A if not z4(i)], pok), "porownawcza": grupa([i for i in C if not z4(i)], pok)},
                "tylko_zal4": {"wskazane": grupa([i for i in A if z4(i)], pok), "porownawcza": grupa([i for i in C if z4(i)], pok)}}
    a2 = [i for i in A if i not in SZERSZE]
    warianty["wezsze_przypisanie"] = {"wskazane": grupa(a2, pok), "porownawcza": grupa(C + SZERSZE, pok)}
    ws1 = openpyxl.load_workbook(PLIK_GAP1)["ISO-bez-KSC"]
    cele1 = []
    for r in ws1.iter_rows(min_row=4, values_only=True):
        m = re.match(r"^(A\.)?(\d+\.\d+)$", str(r[0] or "").strip())
        if m:
            cele1.append(("A." if m[1] else "KL.") + m[2])
    uzyte = {}
    for m in rd("mapowanie.csv"):
        if m["cel_typ"] in ("ZA", "KL") and m["req_id"] in pop:
            uzyte.setdefault(m["cel_id"], []).append((m["req_id"], m["glowny"] == "t", m["relacja"], m["sila"]))
    traf = {k: [x for c2, v in uzyte.items() if c2 == k or c2.startswith(k + ".") for x in v] for k in cele1}
    return {"regula": f"luka >= {PROG:.0%} i odsetek wyższy niż w grupie porównawczej", "pozycje_GAP2": len(poz),
            "przypisanie": przyp, "wskazane": a, "porownawcza": c,
            "H4": rozstrzygnij(a, c),
            "warianty": warianty, "przyczyny_luk": {"wskazane": przycz(A), "porownawcza": przycz(C)},
            "rozbieznosci_wskazane_pelne": [i for i in A if pok[i] == "pelne"],
            "niewskazane_brak": [i for i in C if pok[i] == "brak"],
            "niewskazane_z_luka": [i for i in C if pok[i] != "pelne"],
            "poza_populacja_wskazane": sorted(wsk - set(pop)),
            "GAP1": {"n": len(cele1), "nieuzyte": [k for k in cele1 if not traf[k]], "uzyte": {k: traf[k] for k in cele1 if traf[k]}}}


if __name__ == "__main__":
    if not (PLIK_GAP1.exists() and PLIK_GAP2.exists()):
        sys.exit("Brak arkuszy GAP1 i GAP2 (zob. README.md)")
    w = oblicz()
    WYNIKI_DOMYSLNE.mkdir(exist_ok=True)
    (WYNIKI_DOMYSLNE / "porownanie_luk.json").write_text(json.dumps(w, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Wskazane w arkuszu: {w['wskazane']['luka']} z {w['wskazane']['n']} z luką; "
          f"porównawcza: {w['porownawcza']['luka']} z {w['porownawcza']['n']}; H4: {w['H4']}")
