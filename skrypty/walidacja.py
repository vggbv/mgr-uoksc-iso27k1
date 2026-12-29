"""Sprawdza dane względem schematu i księgi kodowej.

Kontrola składniowa: słowniki, wzorce identyfikatorów, pola wymagane, powtórzenia, brak pliku.
Kontrola semantyczna: cel pomocniczy (D4), limit czterech celów (D5), przyczyna luki (D10),
siła tylko dla zabezpieczeń i klauzul, zgodność pokrycia z relacjami, dowód dla każdego wymogu.
Uruchomienie: python skrypty/walidacja.py. Kod wyjścia 0 oznacza brak błędów.
"""
import csv, json, re, sys
from collections import defaultdict
from pathlib import Path

D = Path(__file__).resolve().parents[1] / "dane"
SCHEMA = json.loads((D / "schema.json").read_text(encoding="utf-8"))
ZAB = {f"A.5.{i}" for i in range(1, 38)} | {f"A.6.{i}" for i in range(1, 9)} | \
      {f"A.7.{i}" for i in range(1, 15)} | {f"A.8.{i}" for i in range(1, 35)}
KLAUZULE = set("""4.1 4.2 4.3 4.4 5.1 5.2 5.3 6.1 6.1.1 6.1.2 6.1.3 6.2 6.3 7.1 7.2 7.3 7.4 7.5 7.5.1 7.5.2 7.5.3
8.1 8.2 8.3 9.1 9.2 9.2.1 9.2.2 9.3 9.3.1 9.3.2 9.3.3 10.1 10.2""".split())
META = {"A.5.31"}  # KL.6.1.3 może być META albo KL (R5b)
CZESC = {"superset_of", "intersects", "no_relation"}
PELNE = {"equal", "subset_of"}
bledy = []

def wczytaj(nazwa):
    p = D / nazwa
    w = list(csv.DictReader(open(p, encoding="utf-8"))) if p.exists() else []
    if not w: bledy.append(f"{nazwa}: brak pliku albo danych")
    return w

def sprawdz(rek, typ, nazwa, nr):
    s = SCHEMA["properties"][typ]
    for pole in s["required"]:
        if not rek.get(pole):
            bledy.append(f"{nazwa}:{nr}: brak pola {pole}")
    for pole, reg in s["properties"].items():
        w = rek.get(pole, "")
        if "enum" in reg and w not in reg["enum"] and not (w == "" and pole not in s["required"]):
            bledy.append(f"{nazwa}:{nr}: {pole}='{w}' spoza słownika")
        ref = reg.get("$ref")
        if ref and w:
            wz = SCHEMA["$defs"][ref.split("/")[-1]]["pattern"]
            if not re.match(wz, w):
                bledy.append(f"{nazwa}:{nr}: {pole}='{w}' niezgodny z wzorcem")

wym = wczytaj("wymogi.csv"); dow = wczytaj("dowody.csv")
mapy = [("mapowanie.csv", r) for r in wczytaj("mapowanie.csv")]
pok = wczytaj("pokrycie.csv")

ids = set()
for i, r in enumerate(wym, 2):
    sprawdz(r, "wymog", "wymogi.csv", i)
    if r["req_id"] in ids: bledy.append(f"wymogi.csv:{i}: zdublowany req_id {r['req_id']}")
    ids.add(r["req_id"])

cele = defaultdict(list)
map_id, pary = set(), set()
for i, (plik, r) in enumerate(mapy, 2):
    sprawdz(r, "mapowanie", plik, i)
    if wym and r["req_id"] not in ids: bledy.append(f"{plik}:{i}: req_id spoza wymogi.csv")
    para = (r["req_id"], r["cel_id"])
    if r["map_id"] in map_id: bledy.append(f"{plik}:{i}: zdublowany map_id {r['map_id']}")
    if para in pary: bledy.append(f"{plik}:{i}: powtórzony cel {r['cel_id']} dla {r['req_id']}")
    map_id.add(r["map_id"]); pary.add(para)
    if r["cel_typ"] == "KL" and r["cel_id"][3:] not in KLAUZULE: bledy.append(f"{plik}:{i}: nieznana klauzula {r['cel_id']}")
    if r["cel_typ"] in ("ZA", "KL") and not r["uzasadnienie"]: bledy.append(f"{plik}:{i}: brak uzasadnienia")
    if r["cel_typ"] == "ZA" and r["cel_id"] not in ZAB: bledy.append(f"{plik}:{i}: nieznane zabezpieczenie {r['cel_id']}")
    if r["cel_id"] in META and r["cel_typ"] != "META" and "R5c" not in r.get("uzasadnienie", ""):
        bledy.append(f"{plik}:{i}: {r['cel_id']} wymaga cel_typ=META (D4) albo oznaczenia R5c w uzasadnieniu")
    if (r["cel_typ"] == "META") != (r["relacja"] == ""):
        bledy.append(f"{plik}:{i}: relacja pusta wtedy i tylko wtedy, gdy cel_typ=META (R5a)")
    if (r["cel_typ"] == "BRAK") != (r["relacja"] == "no_relation"):
        bledy.append(f"{plik}:{i}: no_relation wyłącznie z cel_typ=BRAK")
    if r.get("sila") and r["cel_typ"] not in ("ZA", "KL"): bledy.append(f"{plik}:{i}: siła tylko dla ZA/KL")
    if r["cel_typ"] in ("ZA", "KL") and not r.get("sila"): bledy.append(f"{plik}:{i}: brak siły dla celu merytorycznego")
    if r["relacja"] in CZESC and r["cel_typ"] != "META" and not r.get("luka_przyczyna"):
        bledy.append(f"{plik}:{i}: relacja {r['relacja']} wymaga luka_przyczyna (D10)")
    if r["relacja"] == "equal" and len(r.get("uzasadnienie", "")) < 20:
        bledy.append(f"{plik}:{i}: equal wymaga uzasadnienia (D10)")
    cele[r["req_id"]].append(r)

for rid, rs in cele.items():
    mer = [r for r in rs if r["cel_typ"] in ("ZA", "KL")]
    if not mer and not any(r["cel_id"] == "A.5.31" for r in rs):
        bledy.append(f"{rid}: wymóg bez celu merytorycznego wymaga wiersza META A.5.31 (R5a)")
    if len(mer) > 4: bledy.append(f"{rid}: {len(mer)} celów merytorycznych > 4 (D5)")
    if mer and sum(r["glowny"] == "t" for r in mer) != 1: bledy.append(f"{rid}: wymagany dokładnie 1 cel główny (D5)")

klucze = set()
for i, r in enumerate(pok, 2):
    sprawdz(r, "pokrycie", "pokrycie.csv", i)
    k = r["req_id"]
    if k in klucze: bledy.append(f"pokrycie.csv:{i}: zdublowane pokrycie {k}")
    klucze.add(k)
    mer = [m for m in cele.get(k, []) if m["cel_typ"] in ("ZA", "KL")]
    rel = {m["relacja"] for m in mer}
    if r["pokrycie"] == "brak" and mer: bledy.append(f"pokrycie.csv:{i}: 'brak' przy celach merytorycznych")
    if r["pokrycie"] != "brak" and not mer: bledy.append(f"pokrycie.csv:{i}: '{r['pokrycie']}' bez celów merytorycznych")
    if rel & PELNE and r["pokrycie"] != "pelne": bledy.append(f"pokrycie.csv:{i}: equal/subset_of wymaga pokrycia 'pelne'")
    if r["pokrycie"] == "pelne" and not rel & PELNE and len(r.get("uzasadnienie_pokrycia", "")) < 20:
        bledy.append(f"pokrycie.csv:{i}: 'pelne' z sumy superset_of wymaga uzasadnienia")
for k in cele:
    if pok and k not in klucze: bledy.append(f"{k}: brak wiersza w pokrycie.csv")

for i, r in enumerate(dow, 2):
    sprawdz(r, "dowod", "dowody.csv", i)
    if wym and r["req_id"] not in ids: bledy.append(f"dowody.csv:{i}: req_id spoza wymogi.csv")
if wym and dow:
    for rid in ids - {r["req_id"] for r in dow}: bledy.append(f"{rid}: brak dowodu (W4)")

print(f"wymogi: {len(wym)}, mapowania: {len(mapy)}, pokrycie: {len(pok)}, dowody: {len(dow)}, błędy: {len(bledy)}")
for b in bledy[:200]: print(" -", b)
sys.exit(1 if bledy else 0)
