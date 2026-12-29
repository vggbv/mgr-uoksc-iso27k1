# Mapowanie wymogów UoKSC na ISO/IEC 27001:2022

Macierz łączy 150 wymogów ustawy z zabezpieczeniami Załącznika A i klauzulami 4-10 normy. Dla każdego wymogu podaje typ relacji, pokrycie, przyczynę luki i dowody zgodności.

Stan prawny na 8.10.2026 r. Mapowanie jest interpretacją

| Plik | Zawartość |
|---|---|
| `wyniki/macierz.md` | gotowa macierz - od tego warto zacząć |
| `wyniki/tabele_rozdzial_4.md` | wyniki obliczeń, numery tabel jak w pracy |
| `dane/ksiega_kodowa.md` | reguły kodowania i znaczenie oznaczeń |
| `dane/wymogi.csv` | 150 wymogów z atrybutami |
| `dane/mapowanie.csv` | 299 wierszy: relacje wymóg - cel |
| `dane/pokrycie.csv` | pokrycie łączne każdego wymogu |
| `dane/dowody.csv` | 210 wierszy: typy dowodów i metody weryfikacji |
| `dane/schema.json` | dopuszczalne wartości pól |
| `skrypty/walidacja.py` | kontrola danych |
| `skrypty/metryki.py` | metryki pokrycia, teza i hipotezy H1-H3 |
| `skrypty/triangulacja_enisa.py` | porównanie z tabelą ENISA |
| `skrypty/porownanie_luk.py` | porównanie z niezależną analizą luk, hipoteza H4 |

Są tu tylko najważniejsze pliki. Pominięto skrypty pomocnicze: ekstrakcję tekstu ustawy, scenariusze, eksport tabel i testy.

## Uruchomienie

Python 3.10 lub nowszy

```
python skrypty/walidacja.py
python skrypty/metryki.py
```

Dwa porównania wymagają biblioteki openpyxl (`pip install openpyxl`) i plików, które trzeba pobrać i zapisać w katalogu `zrodla/` pod podaną nazwą:

| Skrypt | Plik | Skąd |
|---|---|---|
| `triangulacja_enisa.py` | `enisa_mapping_table_1.2.xlsx` | [ENISA, Technical Implementation Guidance - Mapping table, wersja 1.2](https://www.enisa.europa.eu/sites/default/files/2025-09/ENISA_Technical_Implementation_Guidance_Mapping_table_version_1.2.xlsx) |
| `porownanie_luk.py` | `GAP2_KSC_bez_ISO.xlsx` | [uwagi osoby fizycznej do zestawienia z art. 45 ust. 3 UoKSC](https://www.gov.pl/attachment/bdb1696b-1329-47e0-8fd3-e85bfe77417d) |
| `porownanie_luk.py` | `GAP1_ISO_bez_KSC.xlsx` | [jak wyżej](https://www.gov.pl/attachment/d5b5101e-80e8-4889-aa41-79e23e8a7640) |


## Prawa

Skrypty są na licencji MIT (plik `LICENSE`). Dane, księga kodowa i wyniki są na licencji [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.pl). Licencje nie obejmują norm ISO i PN, tabeli ENISA ani tekstu ustawy.

Tekst ustawy nie jest przedmiotem prawa autorskiego (art. 4 pkt 1 ustawy o prawie autorskim i prawach pokrewnych). Prawa do norm mają ISO i PKN, a do tabeli użytej w porównaniu - ENISA. Repo nie jest powiązane z tymi instytucjami.
