# Księga kodowa mapowania UoKSC na ISO/IEC 27001:2022

Reguły, według których powstały dane w katalogu `dane/`. Wersja reguł: 1.2, wersja danych: 1.1. Opis metodyki jest w rozdziale 3 pracy.

Oznaczenia reguł (np. A3, R1c, P6) występują w polach `uwagi`, `uzasadnienie`, `luka_opis` i `uzasadnienie_pokrycia`. Oznaczenia decyzji (D1-D10) są takie same jak w tabeli 3.2 pracy.

W danych są tylko identyfikatory zabezpieczeń i klauzul (np. `A.5.24`, `KL.6.1.2`), krótkie nazwy zabezpieczeń i własna parafraza. Treści norm nie ma.

## 1. Zakres

Stan prawny: tekst ujednolicony UoKSC (Kancelaria Sejmu) na 8.10.2026 r. oraz przepisy przejściowe ustawy z 23.01.2026 r. (Dz.U. 2026 poz. 252).

Zakres wyznacza katalog obowiązków z art. 8c ust. 1 UoKSC: art. 7b ust. 4, 7c, 7f ust. 3, 8, 8d, 8e, 8f ust. 1 i 2, 9-12b, 14 i 15. Dodatkowo: art. 8b ust. 1, 8c, 8f ust. 4, 8g, 8h, 12c, 13, 16, art. 46 ust. 6-7, art. 53c i załącznik nr 4.

## 2. Atomizacja (`wymogi.csv`)

Wymóg elementarny = 1 adresat + 1 czynność + 1 przedmiot (+ termin lub częstotliwość).

| Reguła | Treść |
|---|---|
| A1 | Każdy punkt i każda litera wyliczenia to odrębny wymóg, jeśli ma samodzielny przedmiot. |
| A2 | Wprowadzenie do wyliczenia nie jest wymogiem. Jego adresat i czynność przechodzą na wymogi podrzędne. |
| A2a | Wyjątek od A2: wprowadzenie jest wymogiem, gdy zawiera samodzielną czynność z odrębną sankcją lub dowodem. Nie dotyczy wyliczeń otwartych („w szczególności”). |
| A3 | Jednostkę z kilkoma czynnościami lub przedmiotami dzieli się, gdy części mają różne przedmioty, terminy lub adresatów. Przyrostek w identyfikatorze: `.a1`, `.a2`. |
| A3a | Różne przedmioty to różne cele albo odrębne dokumenty. Sam typ dowodu nie przesądza o podziale. |
| A4 | Odesłanie wewnętrzne rozwija się w uwagach. Wymogu już zapisanego nie powiela się. |
| A5 | Wyjątek lub wyłączenie to atrybut, a nie osobny wymóg. |
| A6 | Przepisy adresowane do organów, kompetencje i definicje nie są wymogami, chyba że wynika z nich czynność podmiotu. |
| A7 | Niejednoznaczność oznacza się typem, a przyjęty odczyt opisuje w uwagach. |
| A8 | Wyliczenie informacji bez odrębnych dowodów to jeden wymóg. |
| A9 | Odrębnych jednostek redakcyjnych nie łączy się, nawet przy wspólnym dowodzie. |
| A10 | Wyjątek opisuje się przepisem, który go ustanawia, a nie przepisem karnym. Reżim `R-PW-pub` tylko wtedy, gdy przepis stosuje się do podmiotu ważnego publicznego bez wyłączenia. |
| A11 | Przepis, który przypisuje odpowiedzialność za katalog obowiązków (art. 8c ust. 1), to jeden wymóg. |
| A12 | Przepis, który wyznacza tylko termin dla innych obowiązków (art. 16 pkt 1), nie jest wymogiem. Przepisy o samej odpowiedzialności (art. 8c ust. 2-3) to atrybuty wymogu z art. 8c ust. 1. |

Identyfikator: `UKSC.<art>.<ust>.<pkt>.<lit>`, np. `UKSC.8.1.2.e`. Załącznik nr 4: `UKSC.Z4.<część>.<pkt>.<lit>`.

## 3. Atrybuty wymogu

| Pole | Wartości |
|---|---|
| `typ_deontyczny` | `obowiazek`, `zakaz`, `uprawnienie` |
| `adresat` | `PK`, `PW`, `PK+PW`, `PW-pub`, `8b`, `osoba`, `kierownik` |
| `rezim` | `R-PK`, `R-PW`, `R-8b`, `R-PW-pub`; kilka wartości oddziela średnik |
| `charakter` | `organizacyjny`, `techniczny`, `formalno-proceduralny`, `sprawozdawczy`, `osobowy` |
| `zrodlo_wymogu` | `NIS2`, `UoKSC`, `NIS2+UoKSC`, `2024/2690` (reguła D8, pkt 4) |
| `nis2_odpowiednik` | przepis dyrektywy, np. `21.2.d` = art. 21 ust. 2 lit. d; puste dla `UoKSC` |
| `termin_czestotliwosc` | np. 24 h od wykrycia, raz w roku kalendarzowym |
| `sankcja` | `podmiot`, `kierownik`, `oba`, `brak` |
| `sankcja_podstawa` | np. `73.1.11; 73a.1.14` = art. 73 ust. 1 pkt 11 i art. 73a ust. 1 pkt 14 |
| `niejednoznacznosc` | puste albo typ: `leksykalna`, `skladniowa`, `semantyczna`, `nieostrosc`, `niekompletnosc`, `referencyjna`, `inna` |

PK - podmiot kluczowy, PW - podmiot ważny, PW-pub i „PW publiczny” - podmiot ważny publiczny, 8b - podmiot z art. 8b ust. 1.

**Sankcja.** Obowiązek objęty karą z art. 73 ust. 1 ma wartość `oba`, ponieważ karę można nałożyć także na kierownika (art. 73a ust. 3). Kara wyłącznie z art. 73 ust. 1a to `podmiot`, a wyłącznie z art. 73a ust. 1 - `kierownik`.

**SP - sankcja pośrednia.** Przepis, który doprecyzowuje treść, formę, kanał albo wykonawcę czynności objętej karą, dziedziczy jej sankcję z zapisem „(pośr.)”. Nie dotyczy czynności na żądanie ani terminów alternatywnych.

## 4. Źródło wymogu (D8)

- `NIS2` - ten sam obowiązek występuje w dyrektywie.
- `NIS2+UoKSC` - obowiązek pochodzi z dyrektywy, a ustawa coś do niego dodaje.
- `UoKSC` - obowiązku nie ma w dyrektywie.
- `2024/2690` - tylko wymóg z art. 8b ust. 1.

| Reguła | Treść |
|---|---|
| R1a | Obowiązek podmiotu odpowiada uprawnieniu organu z art. 32-33 dyrektywy: `NIS2+UoKSC` z tym przepisem. |
| R1b | Element nazwany tylko w rozp. 2024/2690, w sekcji przypisanej literze art. 21 ust. 2: `NIS2+UoKSC` z tą literą. |
| R1c | Ustawa dodaje przedmiot, termin, częstotliwość, formę, liczbę, dokument lub adresata: `NIS2+UoKSC`. |
| R1d | Wybór adresata spośród wariantów z dyrektywy (np. CSIRT albo organ) nie jest dodaniem elementu: `NIS2`. |

D8 zapisuje elementy dodane przez ustawę, a nie pominięte. Porównanie z polskim tekstem dyrektywy.

## 5. Relacje (`mapowanie.csv`)

`map_id` to techniczny identyfikator wiersza. Jego litera (M, G, P, V) nie oznacza reguły.

Typologia STRM z NIST IR 8477. Kierunek zawsze ten sam: wymóg [relacja] cel (D6).

| Kod | Nazwa w pracy | Znaczenie |
|---|---|---|
| `equal` | równoważny | wymóg i cel są takie same; tylko z uzasadnieniem (D10), w danych nie wystąpił |
| `subset_of` | węższy | cel obejmuje cały wymóg, czyli wystarcza |
| `superset_of` | szerszy | cel obejmuje tylko część wymogu |
| `intersects` | częściowo wspólny | cel obejmuje część wymogu, a zarazem wymaga czegoś, czego ustawa nie wymaga |
| `no_relation` | brak relacji | wymóg bez żadnego celu w normie |

**Kolejność pytań:**

1. Czy cel dotyczy przedmiotu wymogu? Nie - pary się nie mapuje. Wymóg bez żadnego celu: `no_relation`.
2. Czy wdrożenie celu zawsze spełnia cały wymóg? Tak - `subset_of`.
3. Czy cel mieści się w wymogu, a wymóg dodaje inne elementy? Tak - `superset_of`.
4. Pozostałe przypadki z częścią wspólną: `intersects`.

**Reguła zakresu.** Cel porównuje się z wymogiem tylko w granicach przedmiotu wymogu. Element celu spoza przedmiotu nie wpływa na kod.

| Reguła | Treść |
|---|---|
| U29c | Element celu leży w granicach przedmiotu, gdy dotyczy tej samej czynności wobec tego samego obiektu i w tym samym wyzwalaczu lub okresie. |
| R2 | Elementy przepisu zapisanego jako osobny wymóg nie tworzą luki wymogu macierzystego. |
| R3 | Podstawą oceny jest treść Załącznika A i klauzul. Wytycznych ISO/IEC 27002 nie uwzględnia się. Lukę, która wynika tylko z tej reguły, oznacza przedrostek „R3:”. Gdy wymóg ma kilka celów, a brakuje mu tylko takiego elementu, przedrostek ma opis luki każdego celu. Gdy z R3 wynika tylko część luki, przedrostek stoi przy tej części. |
| P3 | `A.5.5` tylko dla osób i kanałów kontaktu z organami. Zgłoszenia do CSIRT: `A.5.24` i `A.5.26`. Samodzielne obowiązki wobec organu: `no_relation`. |

`uzasadnienie_typ` = `semantyczne` (podobieństwo znaczenia) we wszystkich wierszach poza `META`.

## 6. Cele mapowania

| `cel_typ` | Znaczenie |
|---|---|
| `ZA` | zabezpieczenie Załącznika A |
| `KL` | klauzula 4-10; w PN-EN ISO/IEC 27001:2023-08 „rozdział” |
| `META` | cel pomocniczy, nie liczy się do pokrycia (D4) |
| `BRAK` | wymóg bez celu |

| Reguła | Treść |
|---|---|
| D5 | Najbardziej specyficzny cel, najwyżej 4 cele merytoryczne, dokładnie 1 główny (`glowny` = `t`), jeśli wymóg ma cel merytoryczny. |
| R5a | `META` bez relacji i siły. `A.5.31` jako `META` przy każdym wymogu bez celu merytorycznego. |
| R5b | `KL.6.1.3` jest celem merytorycznym wymogów o postępowaniu z ryzykiem, a `META` tylko wtedy, gdy łączy się z wymogiem wyłącznie przez Deklarację Stosowania. |
| R5c | `A.5.31` jest celem merytorycznym, gdy przedmiotem wymogu jest sama zgodność z prawem (art. 8d pkt 5). `A.5.32` i `A.5.34` są zawsze celami merytorycznymi. |
| D3a | Wymóg z art. 8b ust. 1 nie ma celu merytorycznego i pozostaje poza metrykami. Ocenia się go tylko przez tabelę ENISA. Rozporządzenia 2024/2690 nie atomizuje się (D3). |

**Siła** (tylko `ZA` i `KL`):

- 3 - cel bezpośrednio realizuje istotę wymogu.
- 2 - cel realizuje istotny element wymogu albo obejmuje wymóg mniej bezpośrednio niż cel główny.
- 1 - cel wspiera wymóg pośrednio.

## 7. Pokrycie i luki (`pokrycie.csv`)

- `pelne` - co najmniej jeden cel `equal` lub `subset_of` albo suma celów obejmuje wszystkie elementy wymogu.
- `czesciowe` - tylko `superset_of` lub `intersects`, bez pełnej sumy.
- `brak` - bez celu merytorycznego.

| Reguła | Treść |
|---|---|
| P1 | Pokrycie pełne z sumy wymaga uzasadnienia. Liczą się tylko cele zapisane w danych. |
| P6 | Wymóg obszarowy, czyli taki, którego przedmiotem jest cały obszar (np. zarządzanie aktywami). Elementy ustala się kolejno z brzmienia przepisu, uzasadnienia projektu (druk nr 1955) i rozp. 2024/2690. Pokrycie pełne tylko wtedy, gdy każdy element ma cel w danych. Gdy elementów nie da się ustalić - pokrycie częściowe. Lukę z tej reguły oznacza przedrostek „P6:”. |
| P6a | Źródłem elementów są także definicje z art. 2 UoKSC. |
| R6 | Elementy fakultatywne z cz. II załącznika nr 4 (`uprawnienie`) pozostają poza mianownikiem pokrycia i poza hipotezami. |
| R6a | Uprawnienie spoza załącznika nr 4 zapisuje się tylko wtedy, gdy wywołuje skutek prawny. Treść fakultatywna bez skutku i kanał wykonania uprawnienia to atrybuty. |

**Przyczyna luki (D10).** Gdy pasuje kilka, wybiera się pierwszą w kolejności:

1. `organ` - działanie wobec organu lub w systemie krajowym. Wykorzystanie informacji od organu to `inny`.
2. `osobowy` - kwalifikacje, szkolenie, niekaralność, niezależność lub odpowiedzialność oznaczonych osób.
3. `termin` - termin, częstotliwość lub tryb czasowy.
4. `dokumentacyjny` - obowiązek udokumentowania oraz wymagane elementy, forma lub okres przechowywania dokumentacji.
5. `inny` - pozostałe, w tym zakres samych planów i procedur oraz dokumentacja o zakresie nieokreślonym w ustawie.

Przyczyna luki wymogu pochodzi z celu głównego albo z wiersza bez celu.

**Teza i hipotezy** (pełne reguły: tabela 3.12 pracy):

- teza - SZBI zgodny z normą pokrywa co najmniej częściowo większość wymogów, a luki dotyczą głównie obowiązków wobec organów, wymogów wobec osób, terminów i dokumentacji;
- H1 - pokrycie jest wyższe w art. 8 ust. 1 pkt 2 niż w pozostałych przepisach;
- H2 - ponad połowa luk pochodzi z art. 8c-8f, 9, 10, 11-12b i 15;
- H3 - różnice między PK i PW leżą w warstwie dowodów i nadzoru;
- H4 - lukę mają przepisy wskazane w niezależnej analizie luk (pkt 9).

**Profil bazowy** (populacja tezy, H1 i H2): 107 wymogów. Bez załącznika nr 4, uprawnień, art. 8b ust. 1 i art. 8 ust. 3.

## 8. Dowody (`dowody.csv`)

| Typ | Opis |
|---|---|
| E1 | dokumentacja normatywna: polityka, procedura, plan |
| E2 | dokumentacja operacyjna: rejestr, protokół, raport |
| E3 | zapis automatyczny: dzienniki systemów, alerty |
| E4 | stan techniczny lub konfiguracja, także stan publikacji |
| E5 | dowód formalno-osobowy: informacja z KRK, zaświadczenie, wyznaczenie osoby, umowa |
| E6 | dowód interakcji z systemem krajowym: wpis do wykazu, potwierdzenie zgłoszenia |
| E7 | wynik niezależnej oceny: audyt, test |

Metoda weryfikacji: `przeglad`, `wywiad`, `obserwacja`, `test`.

**PKPW.** `roznica_PK_PW` wypełnia się tylko wtedy, gdy między kategoriami podmiotów różni się obowiązek, adresat albo dowód. Pole zapisuje też wyłączenia dla podmiotów publicznych i mniejszych przedsiębiorców.

## 9. Porównania

**Tabela ENISA.** Dla każdej litery art. 21 ust. 2 dyrektywy NIS2 porównuje się dwa zbiory zabezpieczeń: A - z mapowania, B - z tabeli ENISA. Z B usuwa się `A.5.31` (D4), a klauzule porównuje osobno. Miara: współczynnik Jaccarda (D9).

**Niezależna analiza luk (H4).** Źródło: uwagi osoby fizycznej do zestawienia z art. 45 ust. 3 UoKSC, arkusze „GAP2 KSC bez ISO” i „GAP1 ISO bez KSC”.

- Przepis z arkusza przypisuje się do wymogów tak szczegółowo, jak podaje arkusz. Przepis nadrzędny obejmuje podrzędne.
- Luka = pokrycie częściowe albo brak.
- Grupa porównawcza: pozostałe wymogi z art. 8-16 i załącznika nr 4.
- Poza porównaniem: uprawnienia i art. 8b ust. 1.
- H4 jest potwierdzona, gdy lukę ma co najmniej 80% wymogów wskazanych w arkuszu i odsetek ten jest wyższy niż w grupie porównawczej.

Regułę ustalono, gdy znane były metryki pokrycia i treść arkuszy, ale przed obliczeniem wyniku porównania.

## 10. Wersje danych

| Wersja | Data | Zmiana |
|---|---|---|
| 1.0 | 28.11.2026 | zamrożenie danych: 150 wymogów, 299 wierszy mapowania, 210 wierszy dowodów |
| 1.1 | 29.12.2026 | poprawione oznaczenia 11 wymogów: 8.1.2.f, 8.1.2.l, 8d.4, 11.1.1, 16.2, 53c.1, 53c.4 oraz Z4.I.8, Z4.I.9, Z4.I.13, Z4.I.17; rozstrzygnięcia tezy i hipotez bez zmian |

Kolumna `wersja` podaje wersję, w której ostatnio zmieniono kod wiersza lub opis luki. Opisy poprawiono jeszcze przed publikacją, bez zmiany kodów i wersji.

## 11. Skróty

ABW - Agencja Bezpieczeństwa Wewnętrznego; CSIRT - zespół reagowania na incydenty bezpieczeństwa komputerowego; ICT - technologie informacyjno-komunikacyjne; JOZ - jednostka oceniająca zgodność; KE - Komisja Europejska; KRK - Krajowy Rejestr Karny; KSC - krajowy system cyberbezpieczeństwa; MFA - uwierzytelnianie wieloskładnikowe; MSSP - dostawca usług zarządzanych w zakresie cyberbezpieczeństwa; RCB - Rządowe Centrum Bezpieczeństwa; RM - Rada Ministrów; SCCO - Standardy Cyberbezpieczeństwa Chmur Obliczeniowych; SPF, DKIM, DMARC - mechanizmy uwierzytelniania poczty elektronicznej; STRM - mapowanie relacji teoriomnogościowych (ang. Set Theory Relationship Mapping); SZBI - system zarządzania bezpieczeństwem informacji; TLP - Traffic Light Protocol; UKE - Urząd Komunikacji Elektronicznej; UoKSC - ustawa o krajowym systemie cyberbezpieczeństwa; WIIP - Wspólna Infrastruktura Informatyczna Państwa.
