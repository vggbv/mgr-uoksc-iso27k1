# Macierz mapowania

Dane w wersji 1.1. Reguły i oznaczenia w dane/ksiega_kodowa.md

**Tabela 3.15.** Macierz mapowania wymogów UoKSC na zabezpieczenia i klauzule ISO/IEC 27001:2022

| Wymóg | Źródło i reżim | Cele (relacja, siła) | Pokrycie | Co uzupełnić (przyczyna luki) | Dowody |
|---|---|---|---|---|---|
| UKSC.7b.4 - uzupełnienie danych w wykazie po wpisie z urzędu | NIS2+UoKSC; PK, PW, 8b, PW-pub | brak celu (A.5.31 - cel pomocniczy) | brak | wniosek do ministra w ustawowym terminie (organ) | E6 |
| UKSC.7c.1 - wniosek o wpis do wykazu | NIS2+UoKSC; PK, PW, 8b, PW-pub | brak celu (A.5.31 - cel pomocniczy) | brak | wniosek do ministra w terminie 6 miesięcy (organ) | E6 |
| UKSC.7c.2 - dane we wniosku o wpis | NIS2+UoKSC; PK, PW, 8b, PW-pub | brak celu (A.5.31 - cel pomocniczy) | brak | dane wymagane ustawą we wniosku do ministra (organ) | E6 |
| UKSC.7c.3 - zmiana danych w wykazie | NIS2+UoKSC; PK, PW, 8b, PW-pub | brak celu (A.5.31 - cel pomocniczy) | brak | wniosek do ministra w terminie 14 dni (organ) | E2 E6 |
| UKSC.7c.4 - treść wniosku o zmianę wpisu | UoKSC; PK, PW, 8b, PW-pub | brak celu (A.5.31 - cel pomocniczy) | brak | elementy wniosku do ministra (organ) | E6 |
| UKSC.7c.5 - oświadczenie kierownika we wniosku | UoKSC; PK, PW, 8b, PW-pub | brak celu (A.5.31 - cel pomocniczy) | brak | oświadczenie pod rygorem odpowiedzialności karnej (organ) | E5 |
| UKSC.7c.6 - forma i podpis wniosku | UoKSC; PK, PW, 8b, PW-pub | brak celu (A.5.31 - cel pomocniczy) | brak | podpis lub pieczęć elektroniczna i złożenie wniosku w systemie ministra (organ) | E6 |
| UKSC.7f.3 - wniosek o wykreślenie z wykazu | NIS2+UoKSC; PK, PW, 8b, PW-pub | brak celu (A.5.31 - cel pomocniczy) | brak | wniosek złożony w systemie ministra (organ) | E6 |
| UKSC.8.1 - wdrożenie SZBI w systemie usługi | NIS2+UoKSC; PK, PW, 8b | **KL.4.4 ⊃ 3**; KL.4.3 ⊃ 2 | częściowe | zakres SZBI wyznaczony przez ustawę (inna) | E1 |
| UKSC.8.1.1.a1 - systematyczne szacowanie ryzyka | NIS2; PK, PW, 8b | **KL.6.1.2 ⊃ 3**; KL.8.2 ⊃ 3 | pełne (suma celów) | - | E1 E2 |
| UKSC.8.1.1.a2 - zarządzanie ryzykiem | NIS2; PK, PW, 8b | **KL.6.1.3 ⊂ 3**; KL.8.3 ⊂ 3 | pełne | - | E1 E2 |
| UKSC.8.1.2.a1 - polityki szacowania ryzyka | NIS2; PK, PW, 8b | **KL.6.1.2 ⊂ 3** | pełne | - | E1 |
| UKSC.8.1.2.a2 - polityki bezpieczeństwa, w tym tematyczne | NIS2; PK, PW, 8b | **A.5.1 ⊂ 3**; KL.5.2 ⊃ 2 | pełne | - | E1 |
| UKSC.8.1.2.b - bezpieczne nabywanie, rozwój, utrzymanie, eksploatacja i testowanie systemu | NIS2+UoKSC; PK, PW, 8b | **A.8.26 ⊃ 3**; A.8.9 ⊃ 2; A.8.29 ⊃ 2; A.8.32 ⊃ 2 | pełne (suma celów) | - | E1 E2 |
| UKSC.8.1.2.c - bezpieczeństwo fizyczne i środowiskowe | NIS2; PK, PW, 8b | **A.7.2 ⊃ 3**; A.7.4 ⊃ 2; A.7.5 ⊃ 2; A.7.11 ⊃ 2 | pełne (suma celów) | - | E3 E4 |
| UKSC.8.1.2.d - bezpieczeństwo zasobów ludzkich | NIS2; PK, PW, 8b | **A.6.1 ⊃ 2**; A.6.2 ⊃ 2; A.6.4 ⊃ 2; A.6.5 ⊃ 2 | pełne (suma celów) | - | E1 E5 |
| UKSC.8.1.2.e - bezpieczeństwo i ciągłość łańcucha dostaw | NIS2+UoKSC; PK, PW, 8b | **A.5.21 ⊃ 3**; A.5.19 ⊃ 3; A.5.20 ⊃ 2; A.5.22 ⊃ 2 | częściowe | ciągłość dostaw (inna) | E1 E5 |
| UKSC.8.1.2.f - plany ciągłości działania, awaryjne i odtworzenia | NIS2+UoKSC; PK, PW, 8b | **A.5.30 ⊃ 3**; A.5.29 ⊃ 2; A.8.13 ⊃ 2; A.8.14 ⊃ 1 | częściowe | wszystkie rodzaje planów wskazane w ustawie (ciągłości, awaryjne i odtworzenia) oraz ich cele (inna) | E1 E2 |
| UKSC.8.1.2.g - monitorowanie systemu w trybie ciągłym | NIS2+UoKSC; PK, PW, 8b | **A.8.16 ⊃ 3**; A.8.15 ⊃ 2 | częściowe | tryb ciągły monitorowania (termin) | E3 E4 |
| UKSC.8.1.2.h - polityki i procedury oceny skuteczności środków | NIS2; PK, PW, 8b | **KL.9.1 ⊂ 3**; A.5.36 ⊃ 2 | pełne | - | E1 E2 |
| UKSC.8.1.2.i - edukacja personelu | NIS2; PK, PW, 8b | **A.6.3 ⊂ 3**; KL.7.3 ⊃ 2 | pełne | - | E2 |
| UKSC.8.1.2.j - podstawowe zasady cyberhigieny | NIS2; PK, PW, 8b | **A.6.3 ∩ 2**; A.5.10 ∩ 2 | częściowe | ustalenie treści zasad, której ustawa nie określa (inna) | E1 E4 |
| UKSC.8.1.2.k - polityki i procedury stosowania kryptografii, w tym szyfrowania | NIS2; PK, PW, 8b | **A.8.24 ⊂ 3** | pełne | - | E1 E4 |
| UKSC.8.1.2.l - bezpieczna komunikacja elektroniczna | NIS2+UoKSC; PK, PW, 8b | **A.5.14 ⊃ 3**; A.8.5 ⊃ 2; A.8.20 ⊃ 2 | częściowe | uwierzytelnianie wieloskładnikowe [R3] (inna) | E1 E4 |
| UKSC.8.1.2.m - zarządzanie aktywami | NIS2; PK, PW, 8b | **A.5.9 ⊃ 3**; A.5.10 ⊃ 2; A.5.11 ⊃ 2; A.5.12 ⊃ 2 | pełne (suma celów) | - | E2 |
| UKSC.8.1.2.n - polityki kontroli dostępu | NIS2; PK, PW, 8b | **A.5.15 ⊂ 3** | pełne | - | E1 |
| UKSC.8.1.3 - zbieranie informacji o cyberzagrożeniach i podatnościach | NIS2+UoKSC; PK, PW, 8b | **A.5.7 ∩ 2**; A.8.8 ⊃ 2 | pełne (suma celów) | - | E2 |
| UKSC.8.1.4 - zarządzanie incydentami | NIS2; PK, PW, 8b | **A.5.27 ⊃ 3**; A.5.24 ⊃ 2; KL.10.2 ∩ 1 | częściowe | wyszukiwanie powiązań między incydentami (inna) | E1 E2 |
| UKSC.8.1.5.a - poufność, integralność, dostępność i autentyczność danych | NIS2; PK, PW, 8b | **A.8.24 ⊃ 2**; A.8.13 ⊃ 2; A.8.14 ⊃ 1 | pełne (suma celów) | - | E4 |
| UKSC.8.1.5.b - regularne aktualizacje oprogramowania z analizą ich wpływu na usługę | NIS2+UoKSC; PK, PW, 8b | **A.8.8 ⊃ 3**; A.8.19 ⊃ 2; A.8.32 ⊃ 2 | częściowe | regularność i zgodność z zaleceniami producenta (termin) | E2 E4 |
| UKSC.8.1.5.c - ochrona przed nieuprawnioną modyfikacją | NIS2; PK, PW, 8b | **A.8.32 ⊃ 2**; A.8.3 ⊃ 2; A.8.7 ⊃ 2; A.8.9 ⊃ 2 | częściowe | ustalenie źródeł modyfikacji, których przepis nie określa (inna) | E3 |
| UKSC.8.1.5.d - działania po dostrzeżeniu podatności lub cyberzagrożenia | NIS2+UoKSC; PK, PW, 8b | **A.8.8 ⊃ 3**; A.8.20 ⊃ 2 | częściowe | niezwłoczność działania (termin) | E2 E3 |
| UKSC.8.2.1 - uwzględnienie podatności związanych z dostawcą | NIS2; PK, PW, 8b | **A.5.19 ⊂ 3**; A.5.21 ⊂ 2 | pełne | - | E2 |
| UKSC.8.2.2 - uwzględnienie jakości produktów i usług dostawcy | NIS2; PK, PW, 8b | **A.5.21 ⊃ 2** | częściowe | ocena jakości wykraczająca poza bezpieczeństwo informacji (inna) | E2 |
| UKSC.8.2.3 - uwzględnienie wyników skoordynowanej oceny Grupy Współpracy | NIS2; PK, PW, 8b | **A.5.21 ⊃ 2** | częściowe | włączenie tych wyników do oceny dostawców (inna) | E2 |
| UKSC.8.2.4 - uwzględnienie wyników postępowania w sprawie dostawcy wysokiego ryzyka (art. 67b) | UoKSC; PK, PW, 8b | **A.5.21 ⊃ 2** | częściowe | włączenie tych wyników do oceny dostawców (inna) | E2 |
| UKSC.8.3 - SZBI podmiotu publicznego według zał. nr 4 | NIS2+UoKSC; PW-pub | **KL.4.4 ⊃ 3**; KL.4.3 ⊃ 2 | częściowe | zakres SZBI wyznaczony przez ustawę (inna) | E1 |
| UKSC.8.4 - systemy dostarczane przez inny podmiot publiczny (tylko podmiot publiczny) | UoKSC; PK, PW, PW-pub | **KL.4.3 ⊃ 2** | częściowe | objęcie takich systemów zakresem SZBI (inna) | E1 |
| UKSC.8b.1 - środki z rozporządzenia 2024/2690 | 2024/2690; 8b | brak celu (A.5.31, KL.6.1.3 - cele pomocnicze) | brak (poza metrykami, D3a) | nie ustala się w macierzy; ocena przez tabelę ENISA (podrozdział 4.6) (inna) | E1 E7 |
| UKSC.8c.1 - odpowiedzialność kierownika | NIS2+UoKSC; PK, PW, 8b, PW-pub | **KL.5.1 ⊃ 1** | częściowe | odpowiedzialność prawna kierownika (osoby) | E5 |
| UKSC.8d.1 - decyzje kierownika dotyczące SZBI | NIS2+UoKSC; PK, PW, 8b, PW-pub | **KL.5.1 ⊃ 3**; KL.9.3 ⊃ 2 | pełne (suma celów) | - | E2 |
| UKSC.8d.2 - planowanie środków finansowych na cyberbezpieczeństwo | UoKSC; PK, PW, 8b, PW-pub | **KL.7.1 ⊂ 3**; KL.5.1 ⊂ 2 | pełne | - | E1 |
| UKSC.8d.3 - przydział zadań i nadzór kierownika | NIS2+UoKSC; PK, PW, 8b, PW-pub | **KL.5.3 ⊃ 3**; A.5.2 ⊃ 2; A.5.4 ⊃ 2 | częściowe | nadzór kierownika nad wykonaniem zadań (osoby) | E2 E5 |
| UKSC.8d.4 - świadomość obowiązków u personelu | NIS2+UoKSC; PK, PW, 8b, PW-pub | **A.6.3 ⊂ 3**; KL.7.3 ⊃ 2 | pełne | - | E2 |
| UKSC.8d.5 - zgodność działania podmiotu z prawem i regulacjami | UoKSC; PK, PW, 8b, PW-pub | **A.5.31 ⊃ 2**; A.5.36 ⊃ 2 | częściowe | zgodność z przepisami i regulacjami spoza bezpieczeństwa informacji (inna) | E2 E7 |
| UKSC.8e.1 - coroczne szkolenie kierownika i osoby, której powierzono jego obowiązki | NIS2+UoKSC; PK, PW, 8b, PW-pub | **A.6.3 ⊃ 2**; KL.7.2 ⊃ 2 | częściowe | szkolenie raz w roku i wskazany adresat (osoby) | E5 |
| UKSC.8e.2 - zakres szkolenia z art. 8e | NIS2+UoKSC; PK, PW, 8b, PW-pub | **KL.7.2 ⊃ 2**; A.6.3 ⊃ 2 | częściowe | zakres szkolenia według katalogu obowiązków z ustawy (osoby) | E1 E5 |
| UKSC.8e.3 - udokumentowanie szkolenia z art. 8e | UoKSC; PK, PW, 8b, PW-pub | **KL.7.2 ⊃ 2** | częściowe | dokument potwierdzający udział w tym szkoleniu (osoby) | E5 |
| UKSC.8f.1.a1 - informacja z KRK przed rozpoczęciem zadań | NIS2+UoKSC; PK, PW, 8b, PW-pub | **A.6.1 ⊃ 3** | częściowe | informacja z KRK i chwila jej przedstawienia (osoby) | E5 |
| UKSC.8f.1.a2 - dopuszczenie do zadań po otrzymaniu informacji z KRK | NIS2+UoKSC; PK, PW, 8b, PW-pub | **A.6.1 ⊃ 2** | częściowe | warunek dopuszczenia do zadań (osoby) | E5 |
| UKSC.8f.2 - wezwanie do ponownego przedstawienia informacji z KRK | NIS2+UoKSC; PK, PW, 8b, PW-pub | **A.6.1 ⊃ 3** | częściowe | wezwanie przy uzasadnionym podejrzeniu (osoby) | E2 E5 |
| UKSC.8f.4 - zakaz realizacji zadań przez osobę skazaną za przestępstwo przeciwko ochronie informacji | NIS2+UoKSC; PK, PW, 8b, PW-pub | **A.6.1 ⊃ 2**; A.5.18 ⊃ 2; A.6.2 ⊃ 1 | częściowe | odsunięcie osoby skazanej od zadań (osoby) | E2 E5 |
| UKSC.8g - informacje na stronie internetowej (dostawca usług zarządzanych w zakresie cyberbezpieczeństwa, który obsługuje incydenty) | UoKSC; PK, 8b | brak celu (A.5.31 - cel pomocniczy) | brak | publikacja informacji wymaganych ustawą (inna) | E4 |
| UKSC.8h.1 - wymiana informacji o cyberbezpieczeństwie | NIS2; PK, PW, 8b, PW-pub | **A.5.6 ⊃ 2**; A.5.7 ⊃ 2 | częściowe (upr.) | wymiana z CSIRT i podmiotami krajowego systemu (organ) | E2 E5 |
| UKSC.8h.4.a1 - oznaczenie zakresu odbiorców informacji | UoKSC; PK, PW, 8b, PW-pub | **A.5.13 ∩ 2**; A.5.14 ⊃ 2 | częściowe | oznaczenie zakresu odbiorców (inna) | E2 |
| UKSC.8h.4.a2 - udostępnianie informacji w zakresie wskazanym przez wytwórcę | UoKSC; PK, PW, 8b, PW-pub | **A.5.14 ⊃ 2**; A.5.10 ⊃ 1 | częściowe | związanie odbiorcy zakresem wytwórcy (inna) | E1 E2 |
| UKSC.8h.5 - zakaz przekazywania danych osobowych przy wymianie informacji z art. 8h przez system ministra | UoKSC; PK, PW, 8b, PW-pub | **A.5.14 ⊃ 2**; A.5.34 ⊃ 1 | częściowe | zakaz dotyczący tego systemu (organ) | E1 E2 |
| UKSC.9.1.1 - co najmniej dwie osoby kontaktowe (jedna: mikro- i mali przedsiębiorcy oraz PW-pub) | UoKSC; PK, PW, 8b, PW-pub | **A.5.5 ⊃ 3**; A.5.2 ⊃ 2 | częściowe | liczba osób i adresat kontaktów (organ) | E5 E6 |
| UKSC.9.1.2 - wiedza o cyberzagrożeniach dla użytkowników usługi | UoKSC; PK, PW, 8b, PW-pub | **KL.7.4 ⊃ 1** | częściowe | informacje dla użytkowników usługi (inna) | E4 |
| UKSC.9.1.3 - zgłoszenia od użytkowników usługi | NIS2+UoKSC; PK, PW, 8b, PW-pub | **A.5.24 ⊃ 2**; A.6.8 ⊃ 1; A.8.8 ⊃ 2 | częściowe | kanał zgłoszeń dla użytkowników (inna) | E1 E4 |
| UKSC.9.1.4 - korzystanie z systemu teleinformatycznego ministra | UoKSC; PK, PW, 8b, PW-pub | brak celu (A.5.31 - cel pomocniczy) | brak | rozpoczęcie korzystania po wpisie do wykazu (organ) | E6 |
| UKSC.10.1 - dokumentacja bezpieczeństwa systemu | UoKSC; PK, PW, 8b, PW-pub | **KL.7.5.2 ⊃ 3**; KL.8.1 ⊃ 2 | pełne (suma celów) | - | E1 E2 |
| UKSC.10.3.1 - dokumentacja SZBI | UoKSC; PK, PW, 8b, PW-pub | **KL.7.5.1 ⊂ 3** | pełne | - | E1 |
| UKSC.10.3.2 - dokumentacja ochrony infrastruktury | UoKSC; PK, PW, 8b, PW-pub | **A.7.1 ⊃ 2**; A.7.4 ⊃ 1; KL.6.1.2 ⊃ 2; KL.6.1.3 ⊃ 2 | częściowe | ujęcie całości w jednej dokumentacji; charakterystyka usługi, ocena stanu ochrony i dane o formacji ochronnej (elementy poza limitem czterech celów) (dokumentacja) | E1 E2 E5 |
| UKSC.10.3.3 - dokumentacja zarządzania ciągłością działania | UoKSC; PK, PW, 8b, PW-pub | **A.5.30 ⊃ 2**; A.5.29 ⊃ 1 | częściowe | elementy dokumentacji systemu zarządzania ciągłością, których nie obejmują wskazane cele (dokumentacja) | E1 |
| UKSC.10.3.4 - dokumentacja techniczna systemu | UoKSC; PK, PW, 8b, PW-pub | **A.8.9 ⊃ 2**; A.5.9 ⊃ 1; A.5.37 ⊃ 2 | częściowe | pełna dokumentacja techniczna (dokumentacja) | E1 |
| UKSC.10.3.5 - dokumentacja sektorowa | UoKSC; PK, PW, 8b, PW-pub | **KL.7.5.1 ⊃ 1**; KL.4.2 ⊃ 1 | częściowe | ustalenie zakresu, którego ustawa nie określa (inna) | E1 |
| UKSC.10.4 - dokumentacja operacyjna | UoKSC; PK, PW, 8b, PW-pub | **KL.8.1 ⊃ 3**; A.8.15 ⊃ 2 | częściowe | zapisy wszystkich czynności wymaganych dokumentacją normatywną (dokumentacja) | E2 E3 |
| UKSC.10.6.1 - dostęp do dokumentacji tylko dla osób upoważnionych | UoKSC; PK, PW, 8b, PW-pub | **KL.7.5.3 ⊃ 3**; A.5.15 ⊃ 2; A.8.3 ⊃ 2 | częściowe | dostęp zgodny z realizowanymi zadaniami [R3] (inna) | E2 E4 |
| UKSC.10.6.2 - ochrona dokumentów przed utratą i uszkodzeniem | UoKSC; PK, PW, 8b, PW-pub | **KL.7.5.3 ⊂ 3**; A.5.33 ⊃ 2 | pełne | - | E1 E2 E4 |
| UKSC.10.6.3 - oznaczanie wersji dokumentów | UoKSC; PK, PW, 8b, PW-pub | **KL.7.5.3 ⊃ 3**; KL.7.5.2 ⊃ 2 | częściowe | obowiązkowe oznaczanie kolejnych wersji (dokumentacja) | E1 |
| UKSC.10.7 - przechowywanie dokumentacji co najmniej 2 lata (bez podmiotów podlegających ustawie archiwalnej) | UoKSC; PK, PW, 8b, PW-pub | **KL.7.5.3 ⊃ 3**; A.5.33 ⊃ 2 | częściowe | okres 2 lat (dokumentacja) | E1 E2 |
| UKSC.10.8.a1 - protokół brakowania dokumentacji | UoKSC; PK, PW, 8b, PW-pub | **KL.7.5.3 ⊃ 2**; A.7.10 ⊃ 1; A.8.10 ⊃ 2 | częściowe | protokół z elementami wymaganymi ustawą (dokumentacja) | E2 |
| UKSC.10.8.a2 - przechowywanie protokołów brakowania | UoKSC; PK, PW, 8b, PW-pub | **KL.7.5.3 ⊃ 2**; A.5.33 ⊃ 2 | częściowe | przechowywanie trwałe (dokumentacja) | E2 |
| UKSC.11.1.1 - obsługa incydentu | NIS2; PK, PW, 8b, PW-pub | **A.5.26 ⊃ 3**; A.5.24 ⊃ 1; A.5.25 ⊃ 2; A.8.16 ⊃ 2 | częściowe | rejestrowanie i nadawanie priorytetów [R3] (inna) | E1 E2 E3 |
| UKSC.11.1.2 - dostęp CSIRT do informacji o incydentach | UoKSC; PK, PW, 8b, PW-pub | brak celu (A.5.31 - cel pomocniczy) | brak | udostępnienie informacji CSIRT (organ) | E2 E6 |
| UKSC.11.1.3 - klasyfikacja incydentu jako poważnego | NIS2+UoKSC; PK, PW, 8b, PW-pub | **A.5.25 ⊃ 3** | częściowe | progi incydentu poważnego z przepisów (inna) | E1 E2 |
| UKSC.11.1.4 - wczesne ostrzeżenie o incydencie poważnym w 24 godziny | NIS2+UoKSC; PK, PW, 8b | **A.5.24 ⊃ 3**; A.5.26 ⊃ 2 | częściowe | termin 24 godzin i zgłoszenie do CSIRT (organ) | E3 E6 |
| UKSC.11.1.4a - zgłoszenie incydentu poważnego w 72 godziny | NIS2+UoKSC; PK, PW, 8b, PW-pub | **A.5.24 ⊃ 3**; A.5.26 ⊃ 2 | częściowe | termin 72 godzin i zgłoszenie do CSIRT (organ) | E3 E6 |
| UKSC.11.1.4b - sprawozdanie okresowe na wniosek CSIRT | NIS2; PK, PW, 8b | **A.5.26 ⊃ 2** | częściowe | sprawozdanie dla CSIRT (organ) | E6 |
| UKSC.11.1.4c - sprawozdanie końcowe w ciągu miesiąca | NIS2; PK, PW, 8b | **A.5.26 ⊃ 2**; A.5.27 ⊃ 1 | częściowe | sprawozdanie dla CSIRT i termin (organ) | E6 |
| UKSC.11.1.5 - współdziałanie z CSIRT podczas obsługi incydentu poważnego lub krytycznego | UoKSC; PK, PW, 8b, PW-pub | **A.5.26 ⊃ 2** | częściowe | współdziałanie z CSIRT (organ) | E6 |
| UKSC.11.1.6.a1 - usunięcie podatności na wezwanie organu | NIS2+UoKSC; PK, PW, 8b, PW-pub | **A.8.8 ⊃ 3** | częściowe | termin wyznaczony przez organ (termin) | E2 E4 |
| UKSC.11.1.6.a2 - informacja o usunięciu podatności | NIS2+UoKSC; PK, PW, 8b, PW-pub | brak celu (A.5.31 - cel pomocniczy) | brak | informacja dla organu (organ) | E6 |
| UKSC.11.1a - zgłoszenie incydentu poważnego w 24 godziny (tylko dostawca usług zaufania) | NIS2+UoKSC; PK, PW | **A.5.24 ⊃ 3**; A.5.26 ⊃ 2 | częściowe | termin 24 godzin i zgłoszenie do CSIRT (organ) | E3 E6 |
| UKSC.11.2 - zgłoszenia i sprawozdania przez system ministra | NIS2+UoKSC; PK, PW, 8b, PW-pub | brak celu (A.5.31 - cel pomocniczy) | brak | korzystanie z obowiązkowego kanału (organ) | E6 |
| UKSC.11.2a - informowanie użytkowników o poważnym cyberzagrożeniu | NIS2; PK, PW, 8b, PW-pub | **KL.7.4 ⊃ 1** | częściowe | informacja dla użytkowników (inna) | E2 |
| UKSC.11.2b - informowanie użytkowników o incydencie poważnym | NIS2; PK, PW, 8b, PW-pub | **KL.7.4 ⊃ 1**; A.5.26 ⊃ 1 | częściowe | informacja dla użytkowników (inna) | E2 |
| UKSC.12.1 - treść wczesnego ostrzeżenia | NIS2+UoKSC; PK, PW, 8b | **A.5.24 ⊃ 2**; A.5.25 ⊃ 1 | częściowe | elementy wymagane ustawą (organ) | E6 |
| UKSC.12.2 - wniosek do CSIRT o wytyczne lub wsparcie | NIS2; PK, PW, 8b | **A.5.26 ⊃ 1** | częściowe (upr.) | wniosek do CSIRT (organ) | E6 |
| UKSC.12.3 - treść zgłoszenia incydentu poważnego | NIS2+UoKSC; PK, PW, 8b, PW-pub | **A.5.24 ⊃ 2**; A.5.25 ⊃ 2; A.5.27 ⊃ 1 | częściowe | elementy wymagane ustawą (organ) | E6 |
| UKSC.12.5 - uzupełnianie zgłoszenia w trakcie obsługi | NIS2+UoKSC; PK, PW, 8b, PW-pub | **A.5.26 ⊃ 2** | częściowe | przekazywanie uzupełnień do CSIRT (organ) | E6 |
| UKSC.12.6 - tajemnice prawnie chronione w zgłoszeniu | UoKSC; PK, PW, 8b, PW-pub | **A.5.14 ⊃ 1** | częściowe | przekazanie ich CSIRT w niezbędnym zakresie (organ) | E6 |
| UKSC.12.7 - uzupełnienie zgłoszenia na żądanie CSIRT | NIS2+UoKSC; PK, PW, 8b, PW-pub | **A.5.26 ⊃ 1**; A.5.14 ⊃ 1 | częściowe | odpowiedź na żądanie CSIRT (organ) | E2 E6 |
| UKSC.12.8 - oznaczanie tajemnic prawnie chronionych w zgłoszeniu | UoKSC; PK, PW, 8b, PW-pub | **A.5.13 ∩ 2**; A.5.12 ⊃ 1 | częściowe | oznaczenie tajemnic w zgłoszeniu (organ) | E6 |
| UKSC.12a - treść sprawozdania końcowego | NIS2; PK, PW, 8b | **A.5.27 ⊃ 2**; A.5.26 ⊃ 1 | częściowe | elementy wymagane ustawą (organ) | E6 |
| UKSC.12b.1 - sprawozdanie z postępu obsługi incydentu poważnego | NIS2; PK, PW, 8b | **A.5.26 ⊃ 2** | częściowe | sprawozdanie dla CSIRT (organ) | E6 |
| UKSC.12b.2 - sprawozdanie końcowe po zakończeniu obsługi | NIS2; PK, PW, 8b | **A.5.26 ⊃ 2** | częściowe | sprawozdanie dla CSIRT i termin (organ) | E2 E6 |
| UKSC.13.1 - dobrowolne przekazywanie informacji do CSIRT | NIS2+UoKSC; PK, PW, 8b, PW-pub | brak celu (A.5.31 - cel pomocniczy) | brak (upr.) | przekazanie informacji do CSIRT (organ) | E6 |
| UKSC.13.3 - oznaczanie tajemnic prawnie chronionych w informacjach dla CSIRT | UoKSC; PK, PW, 8b, PW-pub | **A.5.13 ∩ 2**; A.5.12 ⊃ 2 | częściowe | oznaczenie tajemnic przy przekazaniu (organ) | E2 |
| UKSC.14 - wewnętrzne struktury lub umowa z dostawcą | UoKSC; PK, PW, 8b, PW-pub | **A.5.2 ⊃ 2**; A.5.20 ⊃ 1 | częściowe | powołanie struktur lub zawarcie umowy zgodnie z ustawą (inna) | E5 |
| UKSC.15.1 - audyt co najmniej raz na 3 lata | NIS2+UoKSC; PK | **A.5.35 ⊃ 3**; KL.9.2 ∩ 2 | częściowe | cykl i przedmiot audytu ustawowego (termin) | E7 |
| UKSC.15.1a - kopia raportu z audytu dla organu | NIS2+UoKSC; PK | brak celu (A.5.31 - cel pomocniczy) | brak | przekazanie kopii raportu organowi w terminie 3 dni roboczych (organ) | E6 |
| UKSC.15.1b - audyt na nakaz organu | NIS2+UoKSC; PK, PW, 8b, PW-pub | **A.5.35 ⊃ 2**; KL.9.2 ∩ 2 | częściowe | audyt na nakaz i przekazanie kopii raportu (organ) | E6 E7 |
| UKSC.15.2 - uprawnieni wykonawcy audytu | NIS2+UoKSC; PK, PW, 8b, PW-pub | **A.5.35 ⊃ 2**; KL.9.2 ∩ 1 | częściowe | kwalifikacje audytorów wymagane ustawą (osoby) | E5 |
| UKSC.15.2a - niezależność audytorów | NIS2+UoKSC; PK, PW, 8b, PW-pub | **A.5.35 ⊃ 3**; KL.9.2 ∩ 2 | częściowe | ustawowe kryterium niezależności i roczna karencja (osoby) | E2 E5 |
| UKSC.15.7 - kopia raportu na wniosek Szefa ABW, a od operatora infrastruktury krytycznej także dyrektora RCB | UoKSC; PK, PW, 8b, PW-pub | brak celu (A.5.31 - cel pomocniczy) | brak | przekazanie kopii raportu (organ) | E6 |
| UKSC.16.2 - pierwszy audyt w terminie 24 miesięcy | NIS2+UoKSC; PK | **A.5.35 ⊃ 3**; KL.9.2 ∩ 2 | częściowe | termin 24 miesięcy (termin) | E7 |
| UKSC.46.6 - bezpieczeństwo systemów używanych do korzystania z systemu ministra | UoKSC; PK, PW, 8b, PW-pub | **A.8.1 ⊃ 2**; A.8.8 ⊃ 2; A.8.15 ⊃ 2; KL.9.1 ⊃ 2 | częściowe | ciągłość działania tych systemów (element poza limitem czterech celów) (inna) | E3 E4 |
| UKSC.46.7 - dostosowanie do wymagań minimalnych ministra | UoKSC; PK, PW, 8b, PW-pub | brak celu (A.5.31 - cel pomocniczy) | brak | wymagania ministra i termin 6 miesięcy (organ) | E4 |
| UKSC.53c.1 - dane i dokumenty na żądanie organu | NIS2+UoKSC; PK, PW, 8b, PW-pub | brak celu (A.5.31 - cel pomocniczy) | brak | przekazanie ich organowi (organ) | E6 |
| UKSC.53c.4 - dostęp do danych i dowodów na żądanie organu | NIS2+UoKSC; PK, PW, 8b, PW-pub | brak celu (A.5.31 - cel pomocniczy) | brak | udzielenie dostępu organowi (organ) | E6 |
| UKSC.Z4.I.1 - inwentaryzacja produktów, usług i procesów ICT | NIS2+UoKSC; PW-pub | **A.5.9 ∩ 3** | częściowe | inwentaryzacja procesów ICT (inna) | E2 |
| UKSC.Z4.I.2.a1 - kontrola podstawowych wersji produktów i usług ICT | NIS2+UoKSC; PW-pub | **A.8.9 ⊂ 3** | pełne | - | E2 E4 |
| UKSC.Z4.I.2.a2 - kontrola instalacji produktów i usług ICT na urządzeniach | NIS2+UoKSC; PW-pub | **A.8.19 ⊂ 3**; A.8.1 ⊃ 2 | pełne | - | E4 |
| UKSC.Z4.I.3.a - ochrona fizyczna miejsc przetwarzania | NIS2; PW-pub | **A.7.1 ⊃ 3**; A.7.2 ⊃ 2; A.7.5 ⊃ 2; A.7.11 ⊃ 2 | pełne (suma celów) | - | E1 E4 |
| UKSC.Z4.I.3.b - oprogramowanie zabezpieczające lub zabezpieczenia sprzętowe | NIS2+UoKSC; PW-pub | **A.8.1 ⊃ 2**; A.8.7 ⊃ 2 | częściowe | ustalenie rodzajów zabezpieczeń, których przepis nie określa (inna) | E4 |
| UKSC.Z4.I.3.c - udokumentowanie ochrony w chmurze lub centrum danych | NIS2+UoKSC; PW-pub | **A.5.23 ⊃ 3**; A.5.20 ⊃ 2 | częściowe | udokumentowanie mechanizmów ochrony (dokumentacja) | E1 E5 |
| UKSC.Z4.I.4 - dostęp tylko dla osób uprawnionych | NIS2; PW-pub | **A.8.3 ⊂ 3**; A.5.15 ⊂ 2; A.8.5 ⊃ 2 | pełne | - | E1 E4 |
| UKSC.Z4.I.5 - zasada minimalnych uprawnień | NIS2+UoKSC; PW-pub | **A.5.18 ⊃ 3**; A.5.15 ⊃ 2 | częściowe | zasada minimalnych uprawnień [R3] (inna) | E1 E2 |
| UKSC.Z4.I.6.a1 - bezzwłoczne cofanie uprawnień | NIS2+UoKSC; PW-pub | **A.5.18 ⊃ 3** | częściowe | bezzwłoczność cofnięcia (termin) | E2 |
| UKSC.Z4.I.6.a2 - zawieszanie uprawnień po miesiącu niewykonywania obowiązków | NIS2+UoKSC; PW-pub | **A.5.18 ⊃ 2** | częściowe | przesłanka i okres jednego miesiąca (termin) | E2 |
| UKSC.Z4.I.7 - zmiana zakresu uprawnień | NIS2+UoKSC; PW-pub | **A.5.18 ⊂ 3** | pełne | - | E2 |
| UKSC.Z4.I.8 - praca mobilna i zdalna | NIS2+UoKSC; PW-pub | **A.6.7 ⊂ 3**; A.8.1 ⊃ 2 | pełne | - | E1 |
| UKSC.Z4.I.9 - kontrola usług poczty elektronicznej | NIS2+UoKSC; PW-pub | **A.8.21 ⊃ 3**; A.5.14 ⊃ 2 | częściowe | mechanizmy wskazane w ustawie o zwalczaniu nadużyć w komunikacji elektronicznej (inna) | E4 |
| UKSC.Z4.I.10 - odseparowane kopie zapasowe | NIS2+UoKSC; PW-pub | **A.8.13 ⊃ 3** | częściowe | odseparowanie logiczne i fizyczne [R3] kopii (inna) | E4 |
| UKSC.Z4.I.11 - testowanie kopii zapasowych | NIS2+UoKSC; PW-pub | **A.8.13 ⊂ 3** | pełne | - | E2 |
| UKSC.Z4.I.12 - procedura na wypadek awarii lub incydentu | NIS2+UoKSC; PW-pub | **A.5.30 ⊃ 3**; A.5.24 ⊃ 2 | częściowe | testowanie procedury na wypadek incydentu (inna) | E1 E2 |
| UKSC.Z4.I.13 - oprogramowanie antywirusowe | NIS2+UoKSC; PW-pub | **A.8.7 ⊃ 3** | częściowe | oprogramowanie antywirusowe jako wskazany środek [R3] (inna) | E4 |
| UKSC.Z4.I.14 - cyberhigiena pracowników i kierownika | NIS2+UoKSC; PW-pub | **A.6.3 ∩ 2**; A.5.10 ∩ 2 | częściowe | ustalenie treści zasad, której ustawa nie określa (inna) | E1 E4 |
| UKSC.Z4.I.15 - monitorowanie wydań, źródeł dystrybucji i cyklu życia produktów ICT | NIS2+UoKSC; PW-pub | **A.5.21 ⊃ 2**; A.8.8 ⊃ 2 | częściowe | częstotliwość wydań i cykl życia (inna) | E2 |
| UKSC.Z4.I.16 - stabilne wersje produktów ICT | NIS2+UoKSC; PW-pub | **A.8.8 ⊃ 3**; A.8.32 ⊃ 2 | częściowe | kryterium stabilności wersji (inna) | E2 E4 |
| UKSC.Z4.I.17 - szkolenie osób przetwarzających informacje | NIS2+UoKSC; PW-pub | **A.6.3 ⊃ 3**; A.6.8 ⊃ 1; KL.7.3 ⊃ 2 | częściowe | zagadnienia obowiązkowe z lit. a-c (osoby) | E1 E2 |
| UKSC.Z4.I.18 - procedury na wypadek cyberzagrożenia lub incydentu | NIS2+UoKSC; PW-pub | **A.5.24 ⊃ 3**; A.5.26 ⊃ 2 | częściowe | procedury na wypadek samego cyberzagrożenia (inna) | E1 |
| UKSC.Z4.II.1 - środki ograniczające ryzyko błędów ludzkich | NIS2+UoKSC; PW-pub | **A.5.37 ⊃ 2**; A.6.3 ⊃ 1 | częściowe (upr.) | ustalenie rodzajów środków, których przepis nie określa (inna) | E1 |
| UKSC.Z4.II.2 - dedykowana usługa poczty elektronicznej | UoKSC; PW-pub | brak celu (A.5.31 - cel pomocniczy) | brak (upr.) | forma pozyskania usługi (inna) | E5 |
| UKSC.Z4.II.3.a - określenie czasu dostępu do systemów | NIS2+UoKSC; PW-pub | **A.5.30 ⊃ 2**; A.8.14 ⊃ 1 | częściowe (upr.) | określenie czasu dostępu (inna) | E1 |
| UKSC.Z4.II.3.b - zdolność działania mimo awarii lub incydentu | NIS2+UoKSC; PW-pub | **A.8.14 ⊃ 3**; A.5.30 ⊃ 2 | pełne (suma celów, upr.) | - | E2 E4 |
| UKSC.Z4.II.4.a - zasady korzystania z ogólnodostępnych usług chmury | NIS2+UoKSC; PW-pub | **A.5.23 ⊂ 3** | pełne (upr.) | - | E1 |
| UKSC.Z4.II.4.b - zasady korzystania z generatywnej sztucznej inteligencji | UoKSC; PW-pub | **A.5.23 ⊃ 2**; A.5.10 ⊃ 2 | częściowe (upr.) | zasady dla usług generatywnej sztucznej inteligencji (inna) | E1 |
| UKSC.Z4.II.5 - monitorowanie dostępu i stanu działania systemów | NIS2+UoKSC; PW-pub | **A.8.16 ⊃ 3**; A.8.6 ⊃ 1; A.8.15 ⊃ 2 | częściowe (upr.) | stan działania systemów i forma monitorowania (inna) | E3 E5 |
| UKSC.Z4.II.6.a1 - testowanie poziomu bezpieczeństwa systemów | NIS2+UoKSC; PW-pub | **A.8.8 ∩ 2**; KL.9.1 ∩ 2 | częściowe (upr.) | testy poziomu bezpieczeństwa (inna) | E7 |
| UKSC.Z4.II.6.a2 - testowanie stosowania zasad cyberhigieny | NIS2+UoKSC; PW-pub | **A.5.36 ∩ 2** | częściowe (upr.) | testy zachowań pracowników (inna) | E2 |
| UKSC.Z4.II.7 - bezpieczeństwo w umowach serwisowych | NIS2; PW-pub | **A.5.20 ⊂ 3** | pełne (upr.) | - | E5 |
| UKSC.Z4.II.8 - aktualność produktów i usług ICT | NIS2+UoKSC; PW-pub | **A.8.8 ⊃ 2**; A.8.19 ⊃ 1 | częściowe (upr.) | aktualność jako odrębny cel (inna) | E4 |
| UKSC.Z4.II.9 - dodatkowe środki, jeśli są konieczne | NIS2; PW-pub | **KL.6.1.3 ∩ 2** | częściowe (upr.) | ustalenie, kiedy środki są konieczne (inna) | E2 |
| UKSC.Z4.III.1 - przegląd SZBI co najmniej raz w roku | UoKSC; PW-pub | **KL.9.3 ⊃ 3** | częściowe | częstotliwość roczna (termin) | E2 |
| UKSC.Z4.III.2 - przegląd SZBI po rekomendacji Pełnomocnika | UoKSC; PW-pub | **KL.9.3 ⊃ 3** | częściowe | bezzwłoczny przegląd po rekomendacji (termin) | E2 |
| UKSC.Z4.III.3 - przegląd SZBI po wystąpieniu okoliczności wpływających na ryzyko | UoKSC; PW-pub | **KL.9.3 ⊃ 3**; KL.8.2 ⊃ 2 | częściowe | bezzwłoczny przegląd po wystąpieniu takich okoliczności (termin) | E2 |
| UKSC.Z4.IV - dokumentowanie działań SZBI | UoKSC; PW-pub | **KL.8.1 ⊃ 3**; KL.7.5.1 ⊃ 2 | częściowe | zapisy wszystkich działań (dokumentacja) | E2 |

Źródło: opracowanie własne na podstawie danych z katalogu dane. Oznaczenia relacji: ⊂ węższy (ten cel wystarcza), ⊃ szerszy (ten cel obejmuje tylko część wymogu), ∩ częściowo wspólny (tabela 3.5); brak celu - kod „brak relacji” (∅); siła 1-3; pogrubienie - cel główny; KL - klauzula normy; suma celów - pokrycie pełne wynikające z kilku celów łącznie; [R3] - element obecny tylko w wytycznych ISO/IEC 27002; upr. - uprawnienie (poza mianownikiem pokrycia); E1-E7 - typy dowodów (tab. 3.8). Pokrycie dotyczy treści normy i zakłada wdrożenie w systemie używanym do świadczenia usługi.
