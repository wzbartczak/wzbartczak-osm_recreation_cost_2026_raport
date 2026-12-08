# Ile kosztowałoby odtworzenie OpenStreetMap?

**Trzy scenariusze kosztów budowy globalnej bazy geograficznej, opracowania wybranego oprogramowania i pięciu lat utrzymania**

| Pole | Wartość |
|---|---|
| Autor | Włodzimierz Bartczak |
| Kontakt | wlodzimierz.bartczak@openstreetmap.pl |
| Konto OpenStreetMap | [Cristoffs](https://www.openstreetmap.org/user/Cristoffs) |
| Data raportu | 3 grudnia 2026 r. |
| Jednostka | EUR w stałych cenach z 2026 r. |
| Licencja tekstu i wykresów | [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/) |
| Wykorzystanie AI | ChatGPT (OpenAI, GPT-6) i GLM-5.3 (Z.ai, za pośrednictwem CloudFerro Sherlock). Zakres wykorzystania opisano w rozdziale 17. |

**Wersja językowa:** polska (tekst źródłowy) · [English translation](report.md) · [Słownik](#18-słownik-pojęć-i-skrótów)

## Streszczenie

Od 2004 r. społeczność wolontariuszy rozwija OpenStreetMap (OSM), globalną bazę danych geograficznych. Raport wykorzystuje OSM jako punkt odniesienia do oszacowania kosztu budowy odrębnej globalnej bazy w warunkach komercyjnych, opracowania wybranego oprogramowania oraz pięciu lat utrzymania po zakończeniu budowy.

Trzy scenariusze różnią się zakresem prac, zakładaną jakością danych i czasem budowy.

- Scenariusz niski zakłada pozyskiwanie danych bez weryfikacji terenowej, z wykorzystaniem teledetekcji, integracji istniejących danych przestrzennych, AI i ML.

- Scenariusz referencyjny przyjęto jako punkt odniesienia. Obejmuje ręczną kontrolę danych i ograniczoną weryfikację terenową.

- Scenariusz wysoki zakłada szersze prace terenowe, w szczególności przy punktach usługowych i małej infrastrukturze.

Koszt wytworzenia wybranego oprogramowania ujęto na etapie budowy. W okresie utrzymania model uwzględnia aktualizację i pozyskiwanie danych, zakup nowych zobrazowań oraz obsługę techniczną. Początkowy zakup zobrazowań oszacowano dla lądów świata na podstawie stawek katalogowych. Brakuje oferty potwierdzającej pokrycie i prawa do otwartej publikacji pochodnych danych wektorowych na taką skalę.

Szacowany łączny koszt realizacji poszczególnych scenariuszy wynosi kolejno:

- **1,058 mld EUR** w scenariuszu niskim,

- **3,143 mld EUR** w referencyjnym,

- **6,380 mld EUR** w wysokim.

Kwoty są wynikami modelu przy założeniach poszczególnych scenariuszy. Porównywalność funkcji i jakości danych z OSM pozostaje niezweryfikowana. W analizie wrażliwości największe zmiany wyniku referencyjnego powodowały zmiany stawek zdalnego pozyskania danych, liczby jednostek budynków i tempa przyrostu bazy. Liczebność małej infrastruktury jest słabiej udokumentowana, a zmiana jej liczebności miała mniejszy wpływ na wynik.

Globalne sumy elementów OSM i publiczne ceny zobrazowań odniesiono do stanu na 30 listopada 2026 r. Liczebności poszczególnych kategorii oparto na odczytach Taginfo z różnych dat i szacunkach opisanych w rozdziale 3. Pełnego pliku Planet PBF nie wykorzystano do weryfikacji liczebności.

## 1. Zamiast wstępu

Z danych OSM korzystają m.in. twórcy aplikacji mapowych i instytucje publiczne. Oprócz ulic i obrysów budynków baza zawiera lokalne nazwy, przejścia, informacje o dostępności obiektów dla osób z niepełnosprawnościami, punkty usługowe, defibrylatory i znaki locji śródlądowej. Do pozyskiwania danych wykorzystuje się wiedzę lokalną, publicznie dostępne źródła oraz zdjęcia lotnicze i satelitarne.

Wolontariusze na całym świecie uzupełniają i weryfikują dane. Jako współtwórca OSM przeanalizowałem, jakich nakładów wymagałaby budowa globalnej bazy geograficznej w warunkach komercyjnych.

OSM odzwierciedla potrzeby, zainteresowania i wiedzę lokalnych społeczności. Pełne odtworzenie tej wiedzy oraz wycena wkładu społeczności i całego ekosystemu narzędzi OSM wykraczają poza zakres analizy.

## 2. Cel i pytania badawcze

Głównym celem analizy jest oszacowanie kosztów budowy globalnej bazy geograficznej, opracowania wybranego oprogramowania i pięcioletniego utrzymania w trzech scenariuszach odnoszących się do danych i zastosowań OpenStreetMap.

Analiza obejmuje trzy cele szczegółowe.

1. Wskazać, które dane najtrudniej i najdrożej odtworzyć oraz jak ich brak ogranicza zastosowania bazy.
2. Porównać trzy scenariusze pod względem kosztów, spodziewanej jakości, kompletności i możliwości wykorzystania danych.
3. Zestawić hipotetyczne nakłady komercyjne z danymi finansowymi OpenStreetMap Foundation (OSMF).

**Pytania badawcze**

- **PB0.** Jakie koszty budowy globalnej bazy geograficznej, opracowania wybranego oprogramowania i pięciu lat utrzymania wynikają z założeń każdego scenariusza?
- **PB1.** Które rodzaje danych najtrudniej i najdrożej odtworzyć? Jak ich brak ogranicza wykorzystanie bazy?
- **PB2.** Jak różnią się koszty, zakładana jakość i kompletność oraz potencjalne zastosowania bazy w trzech scenariuszach?
- **PB3.** Jak oszacowane nakłady na utrzymanie komercyjnej bazy mają się do wykazanych kosztów operacyjnych OSMF?

## 3. Zakres odtwarzania i stan źródeł

### 3.1. Punkt odniesienia

Baza OSM obejmowała **11 028 405 003 węzły**, **1 237 889 020 linii i obszarów** oraz **15 377 534 relacje** według odczytu Taginfo z 30 listopada 2026 r., godz. 00:59 UTC. Są to liczby elementów zapisanych w bazie. Jeden obiekt w terenie, np. budynek, może być zapisany jako obrys złożony z wielu węzłów. W repozytorium zapisano wartości z odczytu. Bieżący widok Taginfo zmienia się wraz z aktualizacją serwisu i nie zastępuje źródłowej kopii odczytu. [Zapis odczytu w danych wejściowych](data/parameters.json), [bieżące statystyki Taginfo](https://taginfo.openstreetmap.org/sources/db).

Co najmniej jeden tag, czyli atrybut opisowy, miało **300 521 015 węzłów (2,72%)**. Pozostałe **10 727 883 988 węzłów (97,28%)** miało współrzędne, lecz nie miało tagów. Wiele z nich wyznacza przebieg linii i granice obszarów. Koszt ich pozyskania mieści się w koszcie tworzenia geometrii danego obiektu.

Do wyceny wykorzystano także statystyki wybranych tagów z 28 listopada 2026 r. oraz dane o tagach małej infrastruktury z 15 października 2026 r. Dla części tagów aktualność danych na 30 listopada 2026 r. pozostaje niepotwierdzona. [Dane wejściowe modelu](data/parameters.json).

### 3.1.1. Stan weryfikacji danych wejściowych

| Dane | Źródło i data | Zakres weryfikacji |
|---|---|---|
| Liczby wszystkich węzłów, linii i relacji | Taginfo, 30.11.2026, 00:59 UTC | Zapisano sumy z odczytu. Repozytorium nie zawiera kopii odpowiedzi źródłowej dla tej daty |
| Liczebność budynków, dróg, punktów zainteresowania (POI) i innych kategorii | Odczyty autora z 28.11.2026 oraz szacunki | Część wartości jest przybliżona. Nie sprawdzono, czy te same elementy występują w kilku kategoriach |
| Jedenaście tagów małej infrastruktury | [Odczyt Taginfo opublikowany przez GSDSI](https://www.gsdsi.com/resources/openstreetmap-amenity-tags-are-not-businesses), 15.10.2026 | Przyjęto liczby wystąpień tagów wymienionych poniżej |
| Szesnaście tagów małej infrastruktury | Taginfo, 03.12.2026, 00:59 UTC | Zapisano globalne liczby wystąpień. Sekcja 3.3 podaje zakres liczników. Repozytorium nie zawiera kopii odpowiedzi źródłowych |
| Zobrazowania satelitarne | Średnie z publicznych cenników sprawdzonych 30.11.2026 | Brak oferty na pokrycie całego świata i potwierdzenia praw do otwartego udostępniania danych wektorowych |
| Koszt pracy, tempo wzrostu i aktualizacje | Wybrane projekty lokalne i szacunki autora | Brak weryfikacji w pilotażu globalnym i w ofertach zakupu |

Poniżej podano pełny wykaz stosowany w taksonomii małej infrastruktury oraz powiązane oznaczenia dotyczące transportu, łączności i dostępności. Odczyt z 15 października obejmuje **9 100 912 wystąpień**, a odczyt z 3 grudnia obejmuje **1 775 368 wystąpień** wykorzystanych w modelu. Przy każdym liczniku podano datę i kategorię, z której przeniesiono jednostki. Kreska oznacza, że w modelu dla danego wiersza brak odrębnego licznika. [Taksonomia i dokumentacja tagów](data/taxonomy.csv), [dane wejściowe modelu](data/parameters.json).

| Tag OSM | Co oznacza | Wystąpienia | Ujęcie w modelu |
|---|---|---:|---|
| `amenity=bench` | Ławka do siedzenia. | 3 437 646 | 2026-10-15 · POI |
| `amenity=waste_basket` | Mały kosz na śmieci dostępny dla pieszych. | 1 264 147 | 2026-10-15 · POI |
| `amenity=bicycle_parking` | Miejsce do parkowania rowerów, np. stojak lub wiata rowerowa. | 948 559 | 2026-10-15 · POI |
| `amenity=shelter` | Niewielka wiata lub schronienie przed niepogodą. | 691 780 | 2026-10-15 · POI |
| `amenity=recycling` | Pojemnik lub punkt zbiórki odpadów do recyklingu. | 590 231 | 2026-10-15 · POI |
| `amenity=toilets` | Toaleta dostępna publicznie, bezpłatna lub płatna. | 525 351 | 2026-10-15 · POI |
| `amenity=post_box` | Skrzynka pocztowa do nadawania listów. | 413 447 | 2026-10-15 · POI |
| `amenity=drinking_water` | Punkt poboru wody pitnej, np. poidełko. | 369 864 | 2026-10-15 · POI |
| `amenity=vending_machine` | Automat samoobsługowy, np. sprzedający bilety, napoje lub przekąski. | 371 887 | 2026-10-15 · POI |
| `amenity=parking_entrance` | Punkt dostępu do parkingu, np. wjazd, wyjazd lub wejście do garażu podziemnego. | 284 864 | 2026-10-15 · POI |
| `amenity=fountain` | Fontanna, np. ozdobna, zabytkowa lub rekreacyjna. | 203 136 | 2026-10-15 · POI |
| `amenity=bicycle_rental` | Wypożyczalnia rowerów, w tym stacja roweru miejskiego. | 94 999 | 2026-12-03 · POI |
| `amenity=bicycle_repair_station` | Samoobsługowa stacja wyposażona w narzędzia do naprawy rowerów. | 24 091 | 2026-12-03 · POI |
| `amenity=charging_station` | Stacja ładowania pojazdów elektrycznych. | 212 592 | 2026-12-03 · POI |
| `amenity=give_box` | Ogólnodostępna szafka lub punkt bezpłatnej wymiany rzeczy. | 1 578 | 2026-12-03 · POI |
| `amenity=taxi` | Postój taksówek. | 52 594 | 2026-12-03 · POI |
| `amenity=telephone` | Telefon dostępny publicznie. | 74 266 | 2026-12-03 · POI |
| `amenity=ticket_validator` | Kasownik lub czytnik do potwierdzania ważności biletów. | 15 508 | 2026-12-03 · POI |
| `emergency=assembly_point` | Wyznaczone miejsce zbiórki w razie ewakuacji lub innego zdarzenia. | 16 754 | 2026-12-03 · Pozostałe punkty |
| `emergency=siren` | Zewnętrzna syrena ostrzegawcza. | 26 296 | 2026-12-03 · Pozostałe punkty |
| `highway=elevator` | Winda łącząca poziomy ciągów komunikacyjnych. | 51 001 | 2026-12-03 · Pozostałe punkty |
| `highway=speed_display` | Tablica elektroniczna pokazująca kierowcy prędkość jego pojazdu. | 5 671 | 2026-12-03 · Pozostałe punkty |
| `leisure=fitness_station` | Stanowisko lub zespół urządzeń do ćwiczeń na zewnątrz. | 64 455 | 2026-12-03 · Pozostałe punkty |
| `man_made=monitoring_station` | Stacja pomiarowa, np. jakości powietrza, hałasu lub poziomu wody. | 59 976 | 2026-12-03 · Pozostałe punkty |
| `railway=level_crossing` | Przejazd, na którym droga i tory kolejowe krzyżują się na tym samym poziomie. | 1 006 610 | 2026-12-03 · Pozostałe punkty |
| `railway=subway_entrance` | Wejście lub wyjście ze stacji metra. | 54 190 | 2026-12-03 · Pozostałe punkty |
| `railway=train_station_entrance` | Wejście na stację kolejową. | 14 787 | 2026-12-03 · Pozostałe punkty |
| `amenity=public_bookcase` | Ogólnodostępna szafka lub półka do wymiany książek. | - | Wykaz typów |
| `amenity=parcel_locker` | Automat do nadawania lub odbioru przesyłek. | - | Wykaz typów |
| `amenity=waste_disposal` | Miejsce ustawienia średnich lub dużych pojemników na odpady. | - | Wykaz typów |
| `emergency=defibrillator` | Automatyczny defibrylator zewnętrzny (AED). | - | Wykaz typów |
| `emergency=fire_hydrant` | Hydrant, z którego straż pożarna może pobierać wodę. | - | Wykaz typów |
| `emergency=life_ring` | Koło ratunkowe przy wodzie. | - | Wykaz typów |
| `highway=street_lamp` | Latarnia oświetlająca ulicę, chodnik lub inną przestrzeń publiczną. | - | Wykaz typów |
| `highway=traffic_signals` | Sygnalizacja świetlna regulująca ruch. | - | Wykaz typów |
| `highway=crossing` | Miejsce, w którym piesi lub rowerzyści mogą przekroczyć jezdnię. | - | Wykaz typów |
| `barrier=bollard` | Słupek ograniczający przejazd pojazdów. | - | Wykaz typów |
| `barrier=stile` | Przełaz lub wąskie przejście dla pieszych w ogrodzeniu albo murze. | - | Wykaz typów |
| `man_made=street_cabinet` | Szafa techniczna przy ulicy, np. z urządzeniami sterującymi lub telekomunikacyjnymi. | - | Wykaz typów |
| `man_made=manhole` | Właz lub studzienka zapewniająca dostęp do podziemnej infrastruktury. | - | Wykaz typów |
| `man_made=water_tap` | Kran lub zawór służący do poboru wody. | - | Wykaz typów |
| `barrier=kerb` | Krawężnik można zapisać osobno przy chodniku lub na przejściu. | - | Opis chodnika lub przejścia |
| `public_transport=platform` | Peron lub miejsce oczekiwania pasażerów na przystanku. | - | Infrastruktura przystanku |
| `traffic_calming=table` | Próg zwalniający o płaskim wierzchu, np. na wyniesionym przejściu. | - | Opis drogi lub przejścia |
| `man_made=manhole` + `manhole=drain` + `inlet=grate` | Studzienka odwodnieniowa z wpustem osłoniętym kratą. | - | Typ i wyposażenie studzienki |
| `passenger_information_display=yes` | Tablica dynamicznej informacji pasażerskiej na przystanku lub stacji. | - | Wyposażenie przystanku lub stacji |
| `highway=busway` | Wydzielona jezdnia dla autobusów. | - | Sieć drogowa |
| `man_made=street_cabinet` + `street_cabinet=traffic_control` | Szafa sterowania ruchem, np. sygnalizacją świetlną. | - | Typ szafy technicznej |
| `amenity=parking` + `park_ride=yes` | Parking P+R umożliwiający przesiadkę do transportu zbiorowego. | - | POI |
| `amenity=parking_space` + `parking_space=disabled` | Stanowisko postojowe zarezerwowane dla osób z niepełnosprawnościami. | - | Opis stanowiska postojowego |
| `restriction=loading_only` | Ograniczenie postoju do załadunku lub rozładunku w wyznaczonym miejscu. | - | Opis miejsca postojowego lub odcinka ulicy |
| `man_made=street_cabinet` + `utility=telecom` | Uliczna szafa telekomunikacyjna. | - | Typ szafy technicznej |
| `internet_access=wlan` | Dostęp do sieci Wi-Fi w danym miejscu. | - | Atrybut obiektu |
| `tactile_paving=*` | Informacja o nawierzchni dotykowej dla osób niewidomych lub słabowidzących. | - | Atrybut przejścia, chodnika lub peronu |
| `kerb=*` | Typ lub przybliżona wysokość krawężnika. | - | Atrybut krawężnika lub przejścia |
| `traffic_signals:sound=*` | Informacja o sygnale dźwiękowym przy sygnalizacji dla pieszych. | - | Atrybut przejścia lub sygnalizacji |

Wyniki można przeliczyć na podstawie opublikowanych parametrów. Przed aktualizacją parametrów należy sprawdzić definicje jednostek, datę odczytu i ewentualne nakładanie się kategorii.

**Rozszerzenie opracowania w 2027 r. - audyt liczebności obiektów**

Do współpracy przy edycji 2027 zapraszam osoby, które mogą pomóc w przetworzeniu pełnego pliku Planet PBF według wspólnych zasad klasyfikacji. Na podstawie pliku można policzyć elementy OSM przypisane do poszczególnych kategorii i wskazać elementy spełniające kryteria kilku kategorii. Rozpoznawanie kilku zapisów tego samego obiektu fizycznego oraz ustalenie liczby potrzebnych operacji wymagałyby osobnych reguł i walidacji na próbie.

### 3.2. Jednostki kosztowe

Jednostka kalkulacyjna odpowiada umownie jednej pozycji do pozyskania lub sprawdzenia w danej kategorii. Liczby jednostek przybliżają zakres pracy. Przykładowo jeden budynek może mieć kilka zapisów, a liczba odcinków drogi zależy od sposobu jej podziału w bazie. Tabela podaje przyjęte liczebności i stawki w poszczególnych scenariuszach.

| Kategoria | Liczba jednostek | Niski [EUR/jedn.] | Referencyjny [EUR/jedn.] | Wysoki [EUR/jedn.] |
|---|---:|---:|---:|---:|
| Budynki | 715 441 914 | 0,30 | 1,55 | 2,81 |
| Drogi | 270 308 197 | 0,30 | 0,90 | 1,80 |
| POI | 33 220 300 | 0,15 | 0,60 | 1,19 |
| Mała infrastruktura | 21 775 368 | 0,15 | 0,73 | 1,19 |
| Pozostałe linie i obszary | 253 500 000 | 0,30 | 1,19 | 2,40 |
| Pozostałe punkty | 245 801 172 | 0,10 | 0,30 | 0,60 |


Przykładowe tagi określają zakres kategorii. Źródła i daty odczytów oraz zakres szacunków podano w sekcji 3.1.1.

| Kategoria | Co obejmuje jednostka kosztowa |
|---|---|
| Budynki | Budynek lub jego obrys, zwykle oznaczony tagiem `building=*`. Kilka elementów z tym tagiem może opisywać ten sam budynek. |
| Drogi | Odcinek ulicy, drogi lub ścieżki, zapisany jako linia z tagiem `highway=*`. Węzły służą do wyznaczenia przebiegu odcinka. |
| POI | Obiekt oznaczony m.in. tagiem `amenity=*` lub `shop=*`, np. szkoła, punkt usługowy lub parking. Może być zapisany jako punkt, obszar lub relacja. Część obiektów `amenity=*` przypisano w obliczeniach do małej infrastruktury. |
| Mała infrastruktura | Pojedyncze urządzenie lub element wyposażenia przestrzeni, np. ławka, kosz, hydrant, AED lub latarnia. Atrybuty wlicza się do jednostki opisującej obiekt. [Wykaz tagów](data/taxonomy.csv). |
| Pozostałe linie i obszary | Oznaczone linie i obszary nienależące do innych kategorii, np. cieki, tereny zielone i granice. Skrypt audytu zalicza tu także pozostałe relacje. |
| Pozostałe punkty | Inne węzły z tagami opisujące odrębne obiekty lub miejsca, np. drzewa i nazwy miejscowości. |

Skrypt audytu przypisuje każdy oznaczony element OSM do jednej kategorii. Pierwszeństwo mają budynki (`building=*` z wyjątkiem `no`), a następnie mała infrastruktura, drogi, POI (`amenity=*` lub `shop=*`) i pozostałe elementy. Do dróg zalicza elementy typu `way` z tagiem `highway=*`, z wyłączeniem `highway=no`, peronów (`highway=platform`) i obszarów oznaczonych `area=yes`. Liczebności w modelu nie pochodzą z tego skryptu. Na potrzeby raportu nie uruchomiono go na pełnym pliku Planet PBF. [Skrypt audytu](scripts/audit_planet.py), [definicja tagu `highway=platform`](https://wiki.openstreetmap.org/wiki/Tag:highway%3Dplatform).

Liczebności budynków i dróg pochodzą z odczytu z 28 listopada 2026 r., a liczebności kategorii „pozostałe” oszacowano. Obiekt mający oba klucze, `amenity` i `shop`, może zostać policzony dwukrotnie. Przyjęta w modelu definicja POI jest szeroka i obejmuje m.in. parkingi.

Model obejmuje **21 775 368 jednostek** małej infrastruktury. Na tę liczbę składają się szacunek **20 000 000 jednostek** oraz **1 775 368 jednostek** przypisanych na podstawie odczytu grudniowego opisanego w sekcji 3.3. Pełne zestawienie przeniesień przedstawiono poniżej.

| Podstawa przeniesienia | Kategoria, od której odjęto jednostki | Liczba jednostek |
|---|---|---:|
| Jedenaście wartości klucza `amenity` z odczytu październikowego | POI | 9 100 912 |
| Pozostała część szacunku 20 000 000 jednostek | Pozostałe punkty | 10 899 088 |
| Wartości klucza `amenity` z odczytu grudniowego | POI | 475 628 |
| Węzły z pozostałymi tagami z odczytu grudniowego | Pozostałe punkty | 1 299 740 |

Przeniesienia zachowują łączną liczbę jednostek we wszystkich kategoriach. Zaliczenie pozostałej części szacunku do puli „Pozostałe punkty” jest założeniem modelu opartym na liczbach zagregowanych. Przypisania odczytanych tagów podano w sekcji 3.1.1. Weryfikacja nakładania się kategorii i identyfikacja zapisów tego samego obiektu wymagają osobnego audytu.

Na potrzeby obliczeń przyjęto, że 3% obiektów małej infrastruktury znajduje się wewnątrz budynków. Warianty niski i referencyjny pomijają te obiekty. W scenariuszu wysokim rozlicza się je w tej samej kategorii i obejmuje założeniem o 50% dodatkowych obiektów identyfikowanych w terenie.

### 3.3. Zakres małej infrastruktury

Do małej infrastruktury zaliczono m.in. ławki, kosze uliczne, stojaki rowerowe, hydranty, automatyczne defibrylatory zewnętrzne (AED), latarnie, słupki, skrzynki pocztowe, szafki techniczne, studzienki, poidełka, automaty biletowe i paczkowe oraz wybrane elementy dostępności. Tagi `tactile_paving=*`, `kerb=*` i `traffic_signals:sound=*` opisują właściwości obiektów. Model ujmuje je w koszcie pozyskania tych obiektów. [Wykaz głównych tagów](data/taxonomy.csv).

Do tej kategorii należą także urządzenia i punkty przydatne w zarządzaniu miastem. W transporcie są to m.in. wejścia na stacje kolejowe i do metra, windy, kasowniki, postoje taksówek, stacje roweru miejskiego, samoobsługowe stacje naprawy rowerów, stacje ładowania, wyświetlacze prędkości i przejazdy kolejowo-drogowe. Inne przykłady to stacje monitoringu środowiska, syreny ostrzegawcze, miejsca zbiórki do ewakuacji, publiczne telefony, szafki do wymiany rzeczy i urządzenia do ćwiczeń na zewnątrz.

Na podstawie odczytu Taginfo z 3 grudnia 2026 r. (00:59 UTC) przypisano tej kategorii **1 775 368 jednostek kalkulacyjnych**. W przypadku `amenity` uwzględniono wszystkie typy elementów OSM, a dla pozostałych kluczy tylko węzły. Liczniki dotyczą całego świata i obejmują także obiekty poza miastami. W modelu odpowiadające im liczby odjęto od POI lub pozostałych punktów zgodnie z tabelą w sekcji 3.1.1. [Dokumentacja API Taginfo](https://taginfo.openstreetmap.org/taginfo/apidoc), [zapis liczników w danych wejściowych](data/parameters.json).

Wyposażenie i atrybuty, takie jak tablica odjazdów na przystanku, sygnalizacja dźwiękowa przy przejściu, wpust w obrębie zinwentaryzowanej studzienki czy dostęp do Wi-Fi w budynku, uwzględnia się przy opisie obiektu, do którego należą. Szafy telekomunikacyjne i szafy sterujące sygnalizacją mieszczą się w istniejącym typie szaf technicznych. Wydzielone jezdnie dla autobusów ujmuje się w sieci drogowej, a parkingi P+R w POI. Oznaczenia miejsc dostępnych i stref załadunku uzupełniają opis miejsc, parkingów lub odcinków ulic. Dane te pomagają m.in. dotrzeć do właściwego wejścia na stację, ocenić dostępność przesiadki i zaplanować obsługę dostaw.

Rejestry specjalistyczne i lokalne obejmują część tych obiektów, a OSM gromadzi wiele ich rodzajów we wspólnej globalnej bazie. Pominięcie tej kategorii ograniczyłoby m.in. analizy dostępności, wyposażenia miast, bezpieczeństwa i ratownictwa. Wiarygodne dane o wyposażeniu wnętrz wymagają źródeł innych niż zobrazowania satelitarne. [OpenStreetMap Wiki, wyposażenie przestrzeni publicznej](https://wiki.openstreetmap.org/wiki/Street_furniture).

## 4. Metoda szacowania kosztów

Model wykorzystuje metodę oddolną (*bottom-up*). W każdej kategorii koszt pozyskania danych to iloczyn liczby operacji i odpowiedniej stawki jednostkowej. Do kosztu danych dolicza się zobrazowania, oprogramowanie i infrastrukturę. Obliczenia obejmują dwa etapy.

1. **Odtworzenie początkowe** trwa 4, 6 albo 8 lat, zależnie od scenariusza. Etap obejmuje również aktualizację danych, które stracą aktualność w trakcie budowy bazy.
2. **Utrzymanie** trwa pięć lat od zakończenia odtwarzania. Koszty oblicza się osobno dla każdego roku.

Wyniki podano w **EUR w stałych cenach z 2026 r.** Kwoty obliczone w USD przeliczono według kursu referencyjnego EBC z 30 listopada 2026 r., gdy 1 EUR odpowiadało 1,0894 USD. Obliczenia pomijają prognozę inflacji i dyskontowanie przyszłych wydatków. [Kursy referencyjne EBC z 30 listopada 2026 r.](https://www.ecb.europa.eu/stats/exchange/eurofxref/shared/pdf/2026/11/20261130.pdf).

Poniższe równanie przedstawia łączny koszt w scenariuszu `s`.

```math
K_s=K_{\mathrm{dane\ pocz},s}+K_{\mathrm{obrazy\ pocz},s}+K_{\mathrm{software},s}+K_{\mathrm{tech\ pocz},s}+\sum_{t=1}^{5}K_{\mathrm{utrzymanie},s,t}.
```

Parametry modelu zależą m.in. od kategorii danych `i`, scenariusza `s` i roku `t`.

| Symbol | Definicja |
|---|---|
| `N[s,i]` | Liczba jednostek kosztowych przypisanych do kategorii |
| `c[s,i]` | Koszt jednostkowy początkowego pozyskania |
| `p_w[s,i]` | Odsetek jednostek wymagających sprawdzenia w terenie |
| `p_n[s,i]` | Odsetek dodatkowych jednostek odkrytych w terenie względem rozpoznanych wcześniej |
| `c_t` | Stały koszt pojedynczej operacji terenowej, 2,57 EUR |
| `g[s]` | Modelowe roczne tempo przyrostu liczby jednostek |
| `r[i]` | Roczny odsetek jednostek wymagających aktualizacji |
| `w[s,i]` | Koszt aktualizacji jako część kosztu pierwszego pozyskania |
| `A[k]`, `P[k]` | Powierzchnia i stawka zobrazowania w klasie terenu |

Koszt odkrycia nowego obiektu wlicza się do prac terenowych. Dla obiektu pozyskanego zdalnie model może uwzględnić koszt pozyskania i późniejszej weryfikacji w terenie. Model rozróżnia koszty zakupu zobrazowań, ich przetwarzania i kontroli terenowej.

Do porównania rzędu wielkości wykorzystano ekstrapolację stawki za km² (*top-down*) i koszty projektów o zbliżonym charakterze. Stawka powierzchniowa słabo odzwierciedla różnice w gęstości i złożoności obiektów, a zakres porównywanych projektów różni się od zakresu tej analizy. Wynik główny pochodzi z modelu oddolnego.

## 5. Trzy scenariusze i oczekiwana jakość

| Obszar | Niski | Referencyjny | Wysoki |
|---|---|---|---|
| Odtworzenie początkowe | 4 lata | 6 lat | 8 lat |
| Główna metoda | Automatyzacja i bezpłatne rejestry | Automatyzacja i praca kartografów | Automatyzacja, praca kartografów i kontrole w wybranych miejscach |
| Pozyskiwanie danych w terenie | Brak | Ograniczone | Szersze prace tam, gdzie brakuje innych wiarygodnych źródeł |
| Budynki | Obrysy pozyskiwane zdalnie, możliwe luki | Szersza kontrola ręczna | Weryfikacja w terenie głównie funkcji budynków |
| Drogi | Możliwe błędy topologii i atrybutów | Częstsze poprawki | Weryfikacja wybranych miejsc problematycznych |
| POI | Istotne braki i nieaktualne informacje | Częściowe uzupełnianie | Szerokie uzupełnianie i kontrola |
| Mała infrastruktura | Ograniczone mapowanie na podstawie dostępnych źródeł | Częściowe odtworzenie, w tym wybrane elementy wyposażenia ulic i dostępu do transportu | Szerszy zakres kontroli, także w wybranych wnętrzach i na węzłach przesiadkowych |
| Obiekty wewnątrz budynków | Poza zakresem | Poza zakresem | Wybrane obiekty |
| Pokrycie geograficzne | Możliwe duże luki w części regionów | Mniejsze luki | Najszersze w ramach dostępnych metod |

Za punkt odniesienia przyjęto **6 lat** budowy bazy. W scenariuszu referencyjnym oprócz pozyskiwania danych zdalnie trzeba uwzględnić ręczną kontrolę, uzupełnianie braków i ograniczoną weryfikację w terenie. Scenariusz niski zakłada **4 lata**, ponieważ opiera się głównie na automatyzacji i integracji dostępnych danych, bez prac terenowych. Scenariusz wysoki zakłada **8 lat**, aby uwzględnić organizację szerszych prac terenowych, włączenie ich wyników do bazy i kontrolę jakości zebranych danych.

Dwuletnie odstępy po obu stronach wariantu referencyjnego przyjęto na potrzeby porównania scenariuszy. Ustalenie rzeczywistych terminów wymagałoby oszacowania wydajności zespołów i określenia, które prace można prowadzić równolegle. Pięcioletnie utrzymanie w każdym wariancie rozpoczyna się po zakończeniu budowy.

Tabela opisuje oczekiwaną jakość w każdym scenariuszu. W wariancie niskim automatycznie wykryte błędy można poprawiać, a luki uzupełniać w miarę pojawiania się nowych źródeł. W wariancie wysokim kontrola terenowa skupia się na obiektach, dla których ryzyko błędu jest duże. Taki dobór nie daje próby reprezentatywnej dla całego świata.

### 5.1. Warunek porównywalności funkcjonalnej

Ocena porównywalności z OSM wymaga wspólnych kryteriów odbioru. W każdej kategorii należałoby ocenić kompletność obiektów i atrybutów względem niezależnych danych terenowych, dokładność położenia, aktualność oraz udział obszarów bez wiarygodnych danych. W przypadku dróg trzeba również sprawdzić ciągłość i topologię sieci. Próba powinna uwzględniać kontynent, gęstość zaludnienia i dostępność źródeł, a wyniki powinny pokazywać różnice między regionami.

Analiza nie obejmowała takiego testu ani ustalenia progów odbioru. Porównanie scenariuszy dotyczy kosztu i zakresu prac przy założonej jakości. W żadnym scenariuszu nie potwierdzono, że baza zapewniłaby zakres zastosowań porównywalny z OSM.

**Rozszerzenie opracowania w 2027 r. - sprawdzenie jakości danych**

Lokalne społeczności OSM i użytkownicy danych mogą pomóc ustalić kryteria odbioru oraz wskazać obszary do porównania. Na wybranych przykładach można sprawdzić, czy kompletność, dokładność i aktualność danych wystarczają do konkretnych zastosowań, takich jak wyznaczanie tras bez barier.

## 6. Zakup zobrazowań satelitarnych

We wszystkich scenariuszach model obejmuje zakup zobrazowań dla **148,94 mln km²** lądów. Ewentualnych obszarów morskich wymagających mapowania nie wyceniono osobno. Na potrzeby wyceny przyjęto, że tereny miejskie zajmują 1% powierzchni lądów, podmiejskie i wiejskie 24%, a słabo zaludnione 75%. Udziały te są założeniami eksperckimi. [CIA World Factbook, powierzchnia lądów](https://www.cia.gov/the-world-factbook/about/archives/2024/static/6c4d9b9a41b27707b6720720df7161d6/Physical_World.pdf).

| Typ obszaru | Powierzchnia [mln km²] | Wielkość piksela do wyceny pojemności [m] | Zobrazowania archiwalne [EUR/km²] | Koszt [mln EUR] |
|---|---:|---:|---:|---:|
| Miejski | 1,49 | 0,49 | 12,43 | 18,51 |
| Podmiejski i wiejski | 35,75 | 0,75 | 5,74 | 205,08 |
| Słabo zaludniony | 111,70 | 3,00 | 1,84 | 205,08 |


Koszt początkowego zakupu zobrazowań wynosi w każdym scenariuszu **428,66 mln EUR**. Dla każdej klasy terenu obliczono nieważoną średnią arytmetyczną, uwzględniając po jednej publicznej ofercie od wybranego dostawcy. Stawki za zobrazowania archiwalne i za standardowe zamówienie nowych zobrazowań obliczono osobno. Średnie ceny nowych zobrazowań wynoszą odpowiednio 20,66 EUR/km² dla obszarów miejskich, 9,18 EUR/km² dla podmiejskich i wiejskich oraz 2,75 EUR/km² dla słabo zaludnionych. [Zestawienie dziesięciu ofert i przeliczeń walutowych](data/imagery_quotes.csv).

W każdej klasie terenu uwzględniono oferty SkyWatch i XRTech. Dla terenów miejskich dodano Geopera KOMPSAT-3A, dla podmiejskich i wiejskich Planet SkySat i Satellogic, a dla słabo zaludnionych LAND INFO SPOT 6. [SkyWatch](https://skywatch.com/data-pricing/), [XRTech](https://xrtechgroup.com/satellite-imagery-pricing-archive-new-tasking-costs/), [Geopera KOMPSAT-3A](https://geopera.com/pricing), [Planet SkySat](https://www.planet.com/pricing/satellite-tasking/), [Satellogic](https://satellogic.com/products/multispectral-imagery/), [LAND INFO SPOT 6](https://landinfo.com/wp-content/uploads/Imagery_LandInfo_202601-1.pdf).

Ceny Geopera w EUR, podane w cenniku w przybliżeniu na podstawie stawek w AUD, przeliczono na USD po kursie z rozdziału 4, aby obliczyć średnie ceny w jednej walucie. Średnie ceny za km² zaokrąglono do centa amerykańskiego przed obliczeniem kosztu dla całej powierzchni danej klasy. Stawki i koszty przedstawiono w EUR.

Produkty różnią się rozdzielczością, warunkami zakupu i zakresem udzielanych praw. Natywna rozdzielczość zobrazowań Satellogic wynosi 70 lub 99 cm. Produkt 50 cm może powstać w wyniku przetwarzania metodą superrozdzielczości. Wielkość piksela w tabeli to założenie przyjęte do oszacowania potrzebnej pojemności dyskowej. Założenie 3 m dla terenów słabo zaludnionych może zaniżać koszt przechowywania, jeżeli trzeba będzie zachować zobrazowania w rozdzielczości 1–2 m.

Na podstawie cen katalogowych nie można potwierdzić kosztu jednorazowego zakupu aktualnych zobrazowań całego świata bez zachmurzenia. Podana cena SkySat w Planet Select dotyczy zamówień punktowych. Większe zamówienia obszarowe Planet wycenia indywidualnie. Ofertę UP42 pominięto ze względu na zmienne stawki. Dostępność scen archiwalnych zależy od obszaru, zachmurzenia i terminu wykonania zdjęć. [Planet](https://www.planet.com/pricing/satellite-tasking/), [UP42](https://docs.sa.up42.com/getting-started/pricing), [dokumentacja zamówień SkyWatch](https://intercom.help/skywatch-ab92e82e1a0a/en/articles/9853374-how-to-place-archive-orders-on-hub).

![Zakup zobrazowań według kategorii obszaru](figures/pl/04-satellite-imagery.png)

Na etapie aktualizacji model uwzględnia zakup nowych zobrazowań tylko dla obszarów, na których wykryto zmiany lub na których są one wysoce prawdopodobne. Do wykrywania zmian przewidziano bezpłatne zobrazowania, rejestry i serwisy zewnętrzne. Model pomija płatne abonamenty na powiadomienia o zmianach. Udział obszarów wymagających nowych zobrazowań oszacowano osobno dla każdego scenariusza.

Rzeczywisty koszt zakupu mogą podnieść braki w archiwach, zachmurzenie, minimalna powierzchnia zamówienia i opłaty za szersze prawa licencyjne. Nadal nie potwierdzono możliwości komercyjnego zakupu zobrazowań dla wszystkich obszarów.

**Warunki licencyjne** zależą od produktu i umowy. Analiza zdjęć, digitalizacja i otwarte udostępnienie pochodnych danych wektorowych mogą wymagać różnych uprawnień. Warunki Google Maps Platform zabraniają digitalizacji obiektów z satelitarnej mapy bazowej. Zobrazowania Google pominięto w porównaniu cen. Podstawowa licencja Satellogic dopuszcza digitalizację i wydobywanie obiektów, ogranicza jednak cel wykorzystania i dystrybucję danych pochodnych. Trenowanie modeli wymaga odrębnej zgody. Warunki Planet Insights Platform ograniczają dalszą dystrybucję produktów pochodnych przez użytkowników końcowych, a inny zakres praw można ustalić w odrębnej umowie. [Google Maps Platform](https://cloud.google.com/maps-platform/terms), [Satellogic](https://satellogic.com/license-agreement/), [Planet Insights Platform](https://www.planet.com/terms-of-use/).

Stawki katalogowe stanowią podstawę kalkulacji. Dla projektu o takim zasięgu cena i wykonalność zakupu wymagają oferty określającej pokrycie, aktualność, rozdzielczość i dopuszczalne zachmurzenie, a także warunki digitalizacji i publikacji danych wektorowych na docelowej licencji. Dostępne cenniki nie pozwalają oszacować kosztu uzyskania tych praw. [Zasady korzystania ze źródeł w OSM](https://wiki.openstreetmap.org/wiki/Editing_FAQ).

**Rozszerzenie opracowania w 2027 r. - ceny i licencje zobrazowań**

Do kolejnej edycji przydadzą się porównywalne oferty dla obszarów różniących się zachmurzeniem, wiekiem zobrazowań i dostępnością scen archiwalnych. Współpraca z dostawcami i użytkownikami zobrazowań pozwoliłaby sprawdzić koszty, dostępność aktualnych zdjęć oraz warunki otwartego publikowania danych powstałych na ich podstawie.

## 7. Koszty tworzenia i weryfikacji danych

Koszt zdalnego pozyskania danych obliczono dla sześciu kategorii. Dla budynków podstawą stawek są koszty i wydajność z pilotaży Humanitarian OpenStreetMap Team. Dla pozostałych kategorii stawka wynika z czasu pracy przypadającego na jednostkę oraz wynagrodzenia kartografa. Obliczenia dla poszczególnych kategorii podano w sekcji 7.3. Weryfikację i identyfikację w terenie wyceniono osobno na **2,57 EUR** za operację.

### 7.1. Koszt weryfikacji terenowej

W modelu sprawdzenie lub zidentyfikowanie obiektu w terenie kosztuje **2,57 EUR**. Stawka jest wspólna dla wszystkich kategorii i regionów, mimo różnic w wynagrodzeniach, dojazdach i sposobie weryfikacji obiektów.

Punktem odniesienia był amerykański program weryfikacji adresów, zrealizowany w 2019 r. Średni koszt wyniósł **2,12 USD za obsłużony adres** i obejmował m.in. prace terenowe, kontrolę jakości, podróże i szkolenia. Skalę programu i koszt jednostkowy można sprawdzić w opublikowanym sprawozdaniu. Przeniesienie stawki na cały świat i na obiekty inne niż adresy jest założeniem modelu. [2020 Census In-Field Address Canvassing, tabela 17, s. 68](https://www2.census.gov/programs-surveys/decennial/2020/program-management/evaluate-docs/EAE-2020-IFAC-Assessment.pdf).

Do przeliczenia tej stawki na ceny z października 2026 r. zastosowano amerykański indeks cen konsumpcyjnych CPI-U. [BLS, CPI-U](https://www.bls.gov/news.release/archives/cpi_11102026.htm).

```math
c_{t,2026}=2{,}12\times\frac{337{,}511}{255{,}657}=2{,}80\ \mathrm{USD}.
```

Po przeliczeniu na euro według kursu z rozdziału 4 stawka wynosi 2,57 EUR. Do przeliczenia zastosowano średnią CPI-U z 2019 r. oraz odczyt za październik 2026 r., najnowszy dostępny na 30 listopada 2026 r. CPI-U mierzy zmiany cen konsumpcyjnych. Zmian cen usług GIS nie badano osobno.

### 7.2. Zakres prac terenowych

Tabela przedstawia założony udział obiektów wymagających weryfikacji oraz obiektów dodatkowo identyfikowanych w terenie w scenariuszu wysokim.

| Kategoria | Obiekty do weryfikacji | Dodatkowe obiekty do pozyskania | Stawka [EUR/operację] |
|---|---:|---:|---:|
| Budynki | 2,0% | 0,0% | 2,57 |
| Drogi | 5,0% | 2,0% | 2,57 |
| POI | 15,0% | 25,0% | 2,57 |
| Mała infrastruktura | 25,0% | 50,0% | 2,57 |
| Pozostałe linie i obszary | 3,0% | 3,0% | 2,57 |
| Pozostałe punkty | 8,0% | 8,0% | 2,57 |


Udziały prac terenowych oszacowano dla każdej kategorii na podstawie widoczności obiektów na zobrazowaniach, trwałości ich geometrii i dostępności atrybutów. W przypadku budynków kontrola terenowa dotyczy przede wszystkim ich funkcji. Dla POI i małej infrastruktury przyjęto większy udział prac terenowych ze względu na ograniczoną widoczność obiektów i częstsze zmiany. Przywołane badania opisują różnice między kategoriami. Wartości procentowe w tabeli są założeniami eksperckimi. [Herfort i in.](https://doi.org/10.1038/s41467-023-39698-6), [Klinkhardt i in.](https://doi.org/10.1177/03611981231169280), [Ptak-Wojciechowska i in.](https://doi.org/10.3390/su17188251).

W scenariuszu referencyjnym udziały prac terenowych są mniejsze niż w wysokim, a w niskim wynoszą 0%. Podstawą do obliczenia liczby dodatkowych obiektów jest liczba obiektów rozpoznanych przed rozpoczęciem prac terenowych. [Parametry modelu](data/parameters.json).

![Koszt tworzenia danych według kategorii](figures/pl/06-data-categories.png)

### 7.3. Podstawy stawek jednostkowych

#### Budynki

- **Scenariusz niski - 0,30 EUR za budynek.** W pilotażu HOT w Tanzanii i Ugandzie kartografowie opracowywali 2 500–3 000 obrysów dziennie tam, gdzie sugestie AI były dobrej jakości. Przy 2 750 obrysach i ośmiogodzinnym dniu pracy daje to 10,5 sekundy na obrys. Na kontrolę i poprawki przyjęto dodatkowe 20 sekund. Łącznie 30,5 sekundy przy amerykańskiej medianie płacy kartografów i fotogrametrów, odpowiadającej 35,92 EUR za godzinę, daje stawkę scenariusza niskiego. [Pilotaż HOT w Tanzanii i Ugandzie](https://media.ccc.de/v/sotm2022-18643-satellite-imagery-for-social-good-our-reflections), [BLS, wynagrodzenia kartografów i fotogrametrów](https://www.bls.gov/ooh/architecture-and-engineering/cartographers-and-photogrammetrists.htm).
- **Scenariusz referencyjny - 1,55 EUR za budynek.** W pilotażu HOT w Indonezji zmapowano 163 912 budynków. Od budżetu 294 910 USD odjęto 107 000 USD wydanych na oprogramowanie, a pozostałą kwotę podzielono przez liczbę budynków. Średnią około 1,15 USD za budynek przeliczono na ceny z października 2026 r. i na euro. Pilotaż obejmował także szkolenia, pomiary GPS i ankiety terenowe. Budżet nie wydziela kosztu pracy zdalnej, więc stawka jest przybliżeniem opartym na koszcie szerszego zakresu prac. Model referencyjny przyjmuje dla budynków **0,0% weryfikacji terenowej** i **0,0% dodatkowego pozyskania w terenie**. [Raport HOT, budżet pilotażu](https://openstreetmap.id/docs/Community_Mapping_for_Exposure_in_Indonesia_EN.pdf#page=29), [przebieg prac w Dompu i Bimie](https://openstreetmap.id/docs/Community_Mapping_for_Exposure_in_Indonesia_EN.pdf#page=14), [parametry scenariusza](data/parameters.json).
- **Scenariusz wysoki - 2,81 EUR za budynek.** Raport z tego samego projektu podaje 2,08 USD za budynek zmapowany przez zwycięzców konkursu akademickiego. Zebrano wówczas atrybuty budynków. Tę kwotę przeliczono tak samo jak stawkę referencyjną. [Raport HOT, sekcja 6.1.3](https://openstreetmap.id/docs/Community_Mapping_for_Exposure_in_Indonesia_EN.pdf#page=17).

Tempo z pilotażu w Tanzanii i Ugandzie odnosi się do opracowania obrysów na obszarach z dobrymi sugestiami AI. Dodatkowe 20 sekund na kontrolę i poprawki to założenie modelu. Pełny koszt komercyjnego pozyskania danych wymagałby pomiaru wydajności i zakresu poprawek także tam, gdzie sugestie AI są słabsze lub niedostępne.

Kwoty z indonezyjskiego pilotażu przemnożono przez iloraz amerykańskiego CPI-U z października 2026 r. (337,511) i średniej z 2012 r. (229,594). Kwoty przyjęte w modelu zaokrąglono w USD do centa i przeliczono na euro po kursie z rozdziału 4. Średni koszt całego pilotażu wraz z oprogramowaniem wyniósł po tych przeliczeniach około 2,43 EUR na budynek. Pilotaż przeprowadzono w warunkach lokalnych, a jego koszty zależały od organizacji pracy i zakresu zbieranych danych. [BLS, historyczne dane CPI-U](https://www.bls.gov/regions/northeast/data/consumerpriceindex_us_table.htm), [CPI-U z października 2026 r.](https://www.bls.gov/news.release/archives/cpi_11102026.htm).

W polskiej ankiecie Geoforum uczestnicy deklarowali w 2025 r. średnio **7 200 zł netto miesięcznie**. Polska liczba jest średnią netto z deklaracji uczestników, a amerykańska to mediana brutto z badania pracodawców. [Ankieta płacowa Geoforum](https://geoforum.pl/news/36713/nadal-przewaga-niezadowolonych-place-w-branzy-geodezyjnej-2025).

Google Open Buildings v3 pokazuje skalę automatycznej detekcji. Zbiór zawiera około **1,8 mld detekcji** na obszarze **58 mln km²**. Microsoft podaje około **129,6 mln obrysów** dla USA. Obrys opisuje geometrię. Dane o funkcji budynku, adresie czy liczbie kondygnacji wymagają innych źródeł lub weryfikacji. Badania nad budynkami dodawanymi do OSM przy użyciu AI pokazują różnice w wykorzystaniu tej metody i w charakterystyce pozyskanych danych. [Google Open Buildings](https://sites.research.google/gr/open-buildings/), [Microsoft US Building Footprints](https://github.com/microsoft/USBuildingFootprints), [Fila i in. (2025)](https://doi.org/10.1080/17538947.2025.2473637).

#### Drogi, POI, mała infrastruktura i pozostałe elementy

Koszt jednostkowy obliczono jako liczbę sekund pracy podzieloną przez 3 600 i pomnożoną przez stawkę godzinową. Za podstawę przyjęto amerykańską medianę płacy kartografów i fotogrametrów z maja 2025 r. W przeliczeniu to **35,92 EUR za godzinę**. Stawki modelu zaokrąglono w USD do centa, a w tabeli podano ich równowartość w euro. Szacunki obejmują robociznę zdalną. Zakup zobrazowań, oprogramowanie, infrastrukturę i prace terenowe ujęto w odrębnych pozycjach modelu. [BLS, wynagrodzenia kartografów i fotogrametrów](https://www.bls.gov/ooh/architecture-and-engineering/cartographers-and-photogrammetrists.htm).

| Kategoria | Czas [s/jedn.], niski / referencyjny / wysoki | Niski [EUR/jedn.] | Referencyjny [EUR/jedn.] | Wysoki [EUR/jedn.] |
|---|---:|---:|---:|---:|
| Drogi | 30 / 90 / 180 | 0,30 | 0,90 | 1,80 |
| POI | 15 / 60 / 120 | 0,15 | 0,60 | 1,19 |
| Mała infrastruktura | 15 / 73 / 120 | 0,15 | 0,73 | 1,19 |
| Pozostałe linie i obszary | 30 / 120 / 240 | 0,30 | 1,19 | 2,40 |
| Pozostałe punkty | 10 / 30 / 60 | 0,10 | 0,30 | 0,60 |


W scenariuszu niskim czasy odzwierciedlają wykorzystanie gotowych danych i automatyzacji. W referencyjnym doliczono więcej pracy na dopasowanie geometrii, uzupełnianie atrybutów i sprawdzenie danych. W wysokim uwzględniono więcej ręcznego opracowania i poprawek. Dla referencyjnego POI przyjęto po 20 sekund na dopasowanie rekordu, uzupełnienie atrybutów i kontrolę. Dla odcinka drogi przyjęto 60 sekund na geometrię i klasyfikację oraz 30 sekund na sprawdzenie połączeń i poprawki. Dla pozostałych linii i obszarów przyjęto w wariancie referencyjnym dwie minuty na opracowanie geometrii, atrybutów i kontrolę. Dla pozostałego punktu na ustalenie lokalizacji, oznaczenie i sprawdzenie przyjęto 30 sekund. Są to założenia do weryfikacji w pilotażu. [RMSI, opis prac przy mapowaniu POI](https://www.rmsi.com/blog/2023/01/adding-pois-in-openstreetmap-an-experience-of-working-with-points-of-interest-pois-in-india/).

Dla małej infrastruktury czas referencyjny wyprowadzono z inwentaryzacji przydrożnej. Opracowanie 1 141 obiektów na podstawie nagrań zajęło 1 390 minut, czyli średnio około 73 sekund na obiekt. Wynik dotyczy obiektów przydrożnych widocznych na nagraniach. Dla dróg osobnym punktem odniesienia jest projekt w Pakistanie. Koszt wynosił po przeliczeniu waluty 0,50 EUR za kilometr drogi dodanej w pełnym mapowaniu oraz 1,78 EUR w mapowaniu priorytetowym, bez korekty historycznych kwot o inflację. Porównanie ze stawką za odcinek OSM wymaga ustalenia rozkładu długości odcinków oraz zgodności wykonywanych prac. [Badanie inwentaryzacji przydrożnej, tabela 6-3](https://rosap.ntl.bts.gov/view/dot/26708/dot_26708_DS1.pdf#page=47), [Bank Światowy, projekt mapowania dróg w Pakistanie](https://documents1.worldbank.org/curated/en/099237505262242604/pdf/IDU04a6410c00ffff0498b099880c778702292e9.pdf#page=10).

### 7.4. Sprawdzenie stawek w pilotażu

**Rozszerzenie opracowania w 2027 r. - pilotaż kosztów pozyskania danych**

W tej edycji nie przeprowadzono serii pilotaży. Do edycji 2027 zapraszam zespoły, które mogą przeprowadzić lokalny pomiar lub udostępnić wyniki zakończonych prac. Celem jest porównanie pełnego kosztu pozyskania budynków, dróg, POI, obiektów małej infrastruktury i atrybutów zbieranych w terenie, aż do odbioru danych po kontroli jakości. Wspólny arkusz pomiarowy powinien uwzględniać czas pracy, dojazdy, poprawki, odrzuty, braki danych źródłowych i nadzór. Szczególnie przydatne będą wyniki z regionów różniących się gęstością zaludnienia oraz dostępnością rejestrów i zobrazowań.

## 8. Oprogramowanie i infrastruktura

### 8.1. Oprogramowanie

Wycena obejmuje napisanie od podstaw odpowiedników wybranych narzędzi OSM do edycji, aktualizacji, publikacji i kontroli danych. Podstawą wyceny tej części jest kod z **20 repozytoriów** wymienionych poniżej. Koszt automatyzacji serwerów i dodatkowych narzędzi moderacji oszacowano według nakładu pracy. Koszt wdrożenia konkretnej architektury lub ponownego wykorzystania otwartego kodu zależałby od wybranego zestawu komponentów i zakresu integracji.

#### Zakres i rozmiar kodu

Pomiar objął stan domyślnej gałęzi każdego repozytorium z **1 grudnia 2026 r.**, bez historii zmian. Rozmiar kodu pochodzi z API GitHuba, które podaje liczbę bajtów w podziale na języki. Przyjęto 1 MB = 1 000 000 bajtów. Liczbę linii zmierzono niezależnie narzędziem `scc` 4.1.0. Uwzględniono wybrane języki źródłowe wraz z testami. Pominięto m.in. pliki JSON, XML, YAML, SVG, CSV, dokumentację oraz kod rozpoznany jako generowany lub zminifikowany. W Mapniku pominięto także katalogi `scons` i `deps`, a pliki `.mss` stylu CartoCSS policzono jako CSS. Liczba linii służy jako przybliżona miara rozmiaru implementacji. [Zapis pomiarów i identyfikatory wersji](results/software_audit_2026-12-01.json), [lista języków i reguły podsumowania](scripts/summarize_software_audit.py), [API GitHuba](https://docs.github.com/en/rest/repos/repos#list-repository-languages), [`scc` 4.1.0](https://github.com/boyter/scc).

| Repozytorium | Funkcja | Kod [MB] | Linie kodu źródłowego |
|---|---|---:|---:|
| [openstreetmap-website](https://github.com/openstreetmap/openstreetmap-website) | Centralna strona, konta i API edycji | 3,248 | 69 744 |
| [cgimap](https://github.com/zerebubuth/openstreetmap-cgimap) | Wydajniejsze punkty końcowe API przy dużym obciążeniu | 2,656 | 53 327 |
| [osmdbt](https://github.com/openstreetmap/osmdbt) | Strumień zmian z centralnej bazy do usług aktualizujących dane | 0,903 | 18 642 |
| [Overpass API](https://github.com/drolbr/Overpass-API) | Zaawansowane zapytania do obiektów OSM | 4,206 | 89 340 |
| [iD](https://github.com/openstreetmap/iD) | Edycja danych w przeglądarce | 4,435 | 97 019 |
| [JOSM](https://github.com/JOSM/josm) | Zaawansowany edytor na komputer. Pomiar obejmuje nieoficjalne lustro na GitHubie | 18,065 | 312 484 |
| [StreetComplete](https://github.com/streetcomplete/StreetComplete) | Zadaniowe uzupełnianie atrybutów w terenie | 5,782 | 116 480 |
| [Every Door](https://github.com/Zverik/every_door) | Terenowa inwentaryzacja sklepów, usług i innych POI | 3,067 | 56 247 |
| [osm2pgsql](https://github.com/osm2pgsql-dev/osm2pgsql) | Import do PostGIS dla mapy i usług pochodnych | 5,370 | 96 005 |
| [libosmium](https://github.com/osmcode/libosmium) | Przetwarzanie plików i struktur danych OSM | 2,969 | 55 076 |
| [Nominatim](https://github.com/osm-search/Nominatim) | Wyszukiwanie adresów i miejsc oraz geokodowanie odwrotne | 2,279 | 61 710 |
| [Mapnik](https://github.com/mapnik/mapnik) | Silnik renderowania mapy rastrowej | 5,955 | 127 742 |
| [mod_tile](https://github.com/openstreetmap/mod_tile) | Udostępnianie kafelków rastrowych i koordynacja ich renderowania | 2,141 | 40 459 |
| [openstreetmap-carto](https://github.com/openstreetmap-carto/openstreetmap-carto) | Styl mapy rastrowej dla Mapnika | 0,509 | 11 843 |
| [planetiler](https://github.com/onthegomap/planetiler) | Generowanie kafelków wektorowych w skali planety | 3,473 | 76 905 |
| [tilemaker](https://github.com/systemed/tilemaker) | Alternatywny generator kafelków wektorowych | 1,692 | 56 484 |
| [OSMCha frontend](https://github.com/OSMCha/osmcha-frontend) | Interfejs przeglądu zestawów zmian | 0,334 | 10 613 |
| [OSMCha backend](https://github.com/OSMCha/osmcha-django) | Baza i API niezbędne dla interfejsu OSMCha | 0,503 | 11 336 |
| [Osmose backend](https://github.com/osmose-qa/osmose-backend) | Automatyczne wykrywanie błędów danych | 9,389 | 98 531 |
| [Osmose frontend](https://github.com/osmose-qa/osmose-frontend) | Prezentacja i obsługa wykrytych problemów na mapie | 0,425 | 14 006 |
| **Łącznie, z wartości przed zaokrągleniem** | **20 repozytoriów** | **77,400** | **1 473 993** |

| Grupa funkcji | Liczba repozytoriów | Kod [MB] | Linie kodu źródłowego |
|---|---:|---:|---:|
| Platforma i API | 4 | 11,012 | 231 053 |
| Edycja | 4 | 31,349 | 582 230 |
| Przetwarzanie | 2 | 8,339 | 151 081 |
| Wyszukiwanie | 1 | 2,279 | 61 710 |
| Mapa rastrowa | 3 | 8,604 | 180 044 |
| Kafelki wektorowe | 2 | 5,166 | 133 389 |
| Kontrola jakości | 4 | 10,651 | 134 486 |
| **Łącznie** | **20** | **77,400** | **1 473 993** |

Pomiar uwzględnia Planetiler i tilemaker, choć we wdrożeniu można byłoby użyć jednego z tych generatorów. Poza zakresem są Vespucci, pyosmium, Tirex, TileServer GL i Martin. W szczególności nie wyceniono osobno wyspecjalizowanej usługi udostępniania kafelków wektorowych ani nie zaprojektowano ich dystrybucji w postaci plików statycznych. Dokumentacja Nominatim wskazuje pyosmium jako zależność używaną przy ciągłych aktualizacjach. Wycena może więc pomijać część prac integracyjnych. Pomiar JOSM dotyczy lustra na GitHubie. Oficjalny kod jest dostępny w SVN. [Dokumentacja Nominatim](https://github.com/osm-search/Nominatim/blob/master/docs/admin/Installation.md), [kod źródłowy JOSM](https://josm.openstreetmap.de/wiki/Source%20code).

#### Od rozmiaru kodu do kosztu wytworzenia

Nakład pracy obliczono ze wzoru `E = 2,4 × KLOC^1,05` dla podstawowego wariantu *organic* modelu COCOMO 81. KLOC to tysiące linii kodu, a E oznacza nakład pracy w osobomiesiącach. Wariant opracowano dla mniejszych i mniej złożonych projektów, więc jego zastosowanie do całego zestawu narzędzi daje przybliżony wynik. Na rzeczywisty nakład wpłynęłyby m.in. architektura, podział prac, możliwość ponownego użycia kodu i zakres funkcji. [Współczynniki COCOMO 81, ICL Technical Journal, tabela 2](https://www.ancientgeek.org.uk/ICL/ICL-Technical-Journal-v04i01.pdf).

Podstawą wyceny jest mediana wynagrodzenia programisty w USA w maju 2025 r., wynosząca **135 980 USD rocznie**. W wariancie referencyjnym całkowity koszt zatrudnienia obliczono, dzieląc miesięczną płacę przez 0,692. Taki udział wynagrodzeń w kosztach zatrudnienia odnotowano w czerwcu 2026 r. dla specjalistów i pokrewnych grup zawodowych w amerykańskim sektorze prywatnym. W wariancie wysokim przyjęto koszt równy 2,4-krotności płacy miesięcznej, aby uwzględnić szersze koszty organizacyjne. [BLS, wynagrodzenia programistów](https://www.bls.gov/ooh/computer-and-information-technology/software-developers.htm), [BLS, koszty zatrudnienia, tabela 4](https://www.bls.gov/news.release/ecec.t04.htm).

| Scenariusz | Przyjęte linie kodu | Podstawa kosztu miesięcznego | Nakład [osobomiesiące] | Koszt obliczony [mln EUR] | Kwota przyjęta w modelu po przeliczeniu [mln EUR] |
|---|---:|---|---:|---:|---:|
| Niski | 1 105 495 (75% pomiaru) | Wynagrodzenie (10 402 EUR) | 3 767 | 39,179 | **39,471** |
| Referencyjny | 1 473 993 | Wynagrodzenie i świadczenia (15 031 EUR) | 5 095 | 76,583 | **76,189** |
| Wysoki | 1 473 993 | Wynagrodzenie × 2,4 (24 964 EUR) | 5 095 | 127,189 | **127,593** |

W scenariuszu niskim przyjęto 75% zmierzonej liczby linii kodu, aby przybliżyć węższy zakres oprogramowania. W referencyjnym i wysokim uwzględniono wszystkie linie objęte pomiarem w 20 repozytoriach. Te warianty różnią się kosztem zatrudnienia i organizacji prac. Nakład i koszt obliczono z wartości przed zaokrągleniem. Kwoty przyjęte w modelu zaokrąglono do pełnych milionów USD w cenach z 2026 r. W tabeli podano ich równowartość w EUR. Zastosowanie COCOMO 81 do łącznej liczby linii wielu projektów daje orientacyjny koszt oprogramowania objętego pomiarem.

Linux Foundation zastosowała podobne podejście w 2008 r. Według jej szacunku napisanie jądra Linuksa dołączonego do Fedory 9, liczącego około 6,8 mln linii, kosztowałoby około **1,4 mld USD**. Wycena obejmowała inny zakres kodu i inne założenia płacowe. [Badanie Linux Foundation z 2008 r.](https://www.linuxfoundation.org/press/press-release/linux-foundation-publishes-study-estimating-the-value-of-linux).

#### Automatyzacja serwerów i narzędzia moderacji

**Automatyzacja serwerów.** Punktem odniesienia jest `openstreetmap/chef`, publiczne repozytorium automatyzacji konfiguracji serwerów OpenStreetMap Foundation (OSMF). Wycena obejmuje skrypty i konfigurację wdrożeń, monitoringu, kopii zapasowych i odtwarzania po awarii oraz ich testy. Kod generujący pliki zmian do replikacji bazy ujęto już w `osmdbt`. Bieżące utrzymywanie automatyzacji przypisano zespołowi obsługi technicznej z sekcji 8.2. [Konfiguracja serwerów OSMF](https://github.com/openstreetmap/chef), [narzędzia replikacji `osmdbt`](https://github.com/openstreetmap/osmdbt).

**Narzędzia moderacji danych.** Wycena obejmuje skrypty do masowego cofania edycji i ukrywania wersji obiektów w historii oraz włączenie ich w obieg zgłoszeń. Przyjęto konfigurację istniejącego systemu zgłoszeń. Podstawową obsługę zgłoszeń, blokady edycji i funkcje ukrywania wersji ujęto w kodzie `openstreetmap-website`, a kontrolę jakości danych w OSMCha i Osmose. [Skrypty `osm-revert-scripts`](https://github.com/woodpeck/osm-revert-scripts), [zadania Data Working Group](https://osmfoundation.org/wiki/Data_Working_Group), [raport DWG za IV kwartał 2025 r.](https://osmfoundation.org/wiki/Data_Working_Group/DWG_Activity_Report_Q4_2025#Statistics).

Nakład jest założeniem eksperckim. Wariant niski zakłada prostszą konfigurację i mniej przypadków testowych. Wysoki przewiduje szersze testy odtwarzania po awarii i więcej prac nad obsługą złożonych cofnięć edycji. Osobomiesiące pomnożono przez te same miesięczne stawki co w wycenie kodu z 20 repozytoriów. Łączny koszt oprogramowania uwzględnia obie pozycje. [Parametry modelu](data/parameters.json).

| Scenariusz | Automatyzacja serwerów [osobomiesiące] | Koszt [mln EUR] | Narzędzia moderacji [osobomiesiące] | Koszt [mln EUR] | Całe oprogramowanie [mln EUR] |
|---|---:|---:|---:|---:|---:|
| Niski | 12 | 0,125 | 4 | 0,042 | 39,638 |
| Referencyjny | 24 | 0,361 | 8 | 0,120 | 76,670 |
| Wysoki | 48 | 1,198 | 16 | 0,399 | 129,191 |


### 8.2. Infrastruktura techniczna

Na koszt infrastruktury składają się moc obliczeniowa, przechowywanie danych, transfer i obsługa techniczna. Dla instancji Hetzner CCX23 z 4 dedykowanymi vCPU przyjęto równowartość 93,16 EUR miesięcznie. W przypadku AWS przyjęto po przeliczeniu 0,0211 EUR/GB miesięcznie za pamięć obiektową S3, 0,0734 EUR/GB miesięcznie za pamięć blokową EBS i 0,0826 EUR/GB za transfer. [Parametry modelu](data/parameters.json), [Hetzner CCX23](https://docs.hetzner.com/general/infrastructure-and-availability/price-adjustment/), [Amazon S3](https://aws.amazon.com/s3/pricing/), [Amazon EBS](https://aws.amazon.com/ebs/pricing/), [transfer AWS](https://aws.amazon.com/vpc/pricing/).

Dla porównania w regionie WAW3-2 CloudFerro podaje następujące ceny bez VAT.

- Maszyna `eo2a.xlarge` z 4 vCore, 16 GB RAM i 64 GB sieciowego SSD kosztuje 114,14 EUR miesięcznie przy rozliczeniu miesięcznym. [Maszyny wirtualne](https://www.cloudferro.com/pricing/pricing-tables/waw3-2-cloud/virtual-machines-vm/).
- Pamięć obiektowa kosztuje miesięcznie 0,020 EUR/GB do 500 TB, 0,019 EUR/GB w progu 501–1000 TB i 0,017 EUR/GB powyżej 1000 TB. [Object Storage Standard](https://www.cloudferro.com/pl/cennik/object-storage-w-chmurze-waw3-2-tabele-oplat/).
- Pamięć blokowa kosztuje miesięcznie 0,04 EUR/GB przy 300 IOPS lub 0,10 EUR/GB przy 3000 IOPS. [Block Storage](https://www.cloudferro.com/pricing/pricing-tables/waw3-2-cloud/storage/).
- Transfer do internetu kosztuje 0,0064 EUR/GB. [Transfer danych](https://www.cloudferro.com/pricing/pricing-tables/waw3-2-cloud/internet-data-transmission/).

Stawki te pokazują, jak wybór dostawcy może wpłynąć na koszt infrastruktury, zwłaszcza transferu. Przeliczenie modelu dla CloudFerro wymagałoby porównania wydajności 4 vCore z 4 dedykowanymi vCPU Hetzner i uwzględnienia pojemności SSD wliczonej w cenę maszyny. [Cennik CloudFerro](https://www.cloudferro.com/pricing/).

Rozmiar zbioru zobrazowań oszacowano na podstawie wielkości piksela, czterech kanałów po 8 bitów i kompresji 2:1. Na potrzeby wyceny przyjęto pojemność równą 2,5-krotności rozmiaru tego zbioru. Zapotrzebowanie na vCPU i SSD, wielkość transferu i koszt pełnego etatu obsługi technicznej oszacowano ekspercko. Koszt jednego etatu wynosi po przeliczeniu około 184 tys. EUR rocznie. Zapotrzebowanie na zasoby obliczono osobno dla każdego scenariusza. [Parametry infrastruktury](data/parameters.json).

Wycena wykorzystuje stawki kilku dostawców usług chmurowych. Model nie wycenia budowy własnego centrum danych ani wszystkich opłat związanych z GPU, zarządzanymi usługami GIS, replikacją między regionami i obsługą ruchu przez CDN. Koszt wdrożenia zależałby od rzeczywistej konfiguracji i ewentualnych rabatów przy dużej skali zamówienia.

**Rozszerzenie opracowania w 2027 r. - koszt wdrożenia i eksploatacji usług**

Zespoły utrzymujące usługi oparte na OSM mogą wnieść pomiary obciążenia i kosztorysy konkretnych wdrożeń. Na ich podstawie można porównać koszty różnych architektur oraz sprawdzić, ile pracy wymaga wdrożenie i integracja istniejącego otwartego oprogramowania.

## 9. Koszty według etapów

### 9.1. Odtworzenie początkowe

| Pozycja [mln EUR] | Niski | Referencyjny | Wysoki |
|---|---:|---:|---:|
| Zdalne pozyskanie danych | 408,19 | 1 765,14 | 3 315,55 |
| Weryfikacja terenowa | 0,00 | 14,84 | 168,40 |
| Identyfikacja nowych obiektów w terenie | 0,00 | 14,00 | 133,31 |
| Początkowy zakup zobrazowań | 428,66 | 428,66 | 428,66 |
| Aktualizacje danych w trakcie budowy | 4,65 | 33,37 | 132,14 |
| Nowe zobrazowania w trakcie budowy | 15,38 | 37,53 | 77,12 |
| Oprogramowanie | 39,64 | 76,67 | 129,19 |
| Infrastruktura pierwszego etapu | 8,03 | 19,04 | 41,64 |
| **Łączny koszt odtworzenia** | **904,56** | **2 389,25** | **4 426,01** |


Koszt infrastruktury na pierwszym etapie obliczono dla 4, 6 i 8 lat. Koszty aktualizacji pojawiają się już w trakcie budowy bazy. Model zakłada, że dane są pozyskiwane równomiernie, więc w momencie zakończenia budowy od ich pozyskania minęły średnio odpowiednio 2, 3 i 4 lata.

### 9.2. Pięcioletnie utrzymanie

Okres utrzymania zaczyna się po zakończeniu budowy bazy. Koszt każdego roku obejmuje dodawanie nowych obiektów do bazy, aktualizację istniejących, zakup zobrazowań dla wybranych obszarów i eksploatację infrastruktury. Bieżące utrzymywanie automatyzacji serwerów przypisano obsłudze technicznej. Utrzymanie i rozwój całego zestawu aplikacji wymagałyby osobnego kosztorysu.

W trzech scenariuszach przyjęto roczny przyrost liczby jednostek odpowiednio o **4%, 6% i 8%**. W obrębie każdego scenariusza tę samą stopę zastosowano do wszystkich kategorii. Historyczny przyrost liczby elementów OSM stanowi punkt odniesienia dla tych założeń eksperckich. Nie określa, w jakim tempie będą przybywały jednostki kosztowe w każdej kategorii komercyjnej bazy. Przyrost może wynikać zarówno ze zmian w terenie, jak i z mapowania obiektów dotąd nieujętych w bazie.

Na 26 listopada 2021 r. OSM zawierało 7 338 510 331 węzłów i 818 534 800 linii. Porównanie ze stanem na 30 listopada 2026 r. daje średnioroczny wzrost liczby tych elementów o około 8,5%. [Sprawozdanie przewodniczącego OSMF za 2021 r.](https://osmfoundation.org/wiki/Annual_General_Meetings/2021/Chairperson%E2%80%99s_report).

Na każdy rok przyjęto aktualizację 1% budynków, 3% dróg, 12% POI, 6% małej infrastruktury, 2% pozostałych linii i obszarów oraz 5% pozostałych punktów. Udziały oszacowano na podstawie przewidywanej częstości zmian. Informacje o przedsiębiorstwach mogą wymagać częstszej aktualizacji niż geometria budynków. Liczba edycji OSM obejmuje również poprawianie błędów i uzupełnianie oznaczeń, dlatego nie pozwala wprost wyznaczyć tych udziałów. Zależnie od kategorii i scenariusza koszt aktualizacji wynosi od 20% do 60% kosztu pierwszego pozyskania. [Parametry aktualizacji](data/parameters.json).

Liczba jednostek w roku `t` rośnie w tempie `g`, a liczbę aktualizacji oblicza się względem stanu z poprzedniego roku.

```math
N_{s,i,t}=N_{s,i,0}(1+g_s)^t,\qquad
N_{\mathrm{akt},s,i,t}=N_{s,i,t-1}r_i.
```

| Rok | Niski [mln EUR] | Referencyjny [mln EUR] | Wysoki [mln EUR] |
|---:|---:|---:|---:|
| 1 | 29,03 | 135,74 | 337,11 |
| 2 | 29,79 | 142,84 | 361,88 |
| 3 | 30,57 | 150,36 | 388,63 |
| 4 | 31,39 | 158,34 | 417,52 |
| 5 | 32,24 | 166,79 | 448,73 |


![Koszty utrzymania rok po roku](figures/pl/03-annual-maintenance.png)

![Przyrost rozmiaru baz](figures/pl/05-database-growth.png)

**Rozszerzenie opracowania w 2027 r. - częstotliwość i koszt aktualizacji**

Do weryfikacji kosztów utrzymania przydadzą się dane z powtarzanych inwentaryzacji. Pomiar może dotyczyć jednej kategorii, np. punktów usługowych w jednym mieście, i pokazywać, jak często informacje się zmieniają oraz ile kosztuje ich ponowne sprawdzenie.

### 9.3. Porównywalność okresów

Scenariusze mają różną długość etapu budowy, po którym następuje w każdym przypadku pięć lat utrzymania. Na różnice kosztów wpływają jednocześnie czas realizacji i założona jakość danych. Porównanie ofert na ten sam zakres wymagałoby wspólnego terminu dostarczenia bazy, takiego samego okresu eksploatacji i jednakowych kryteriów odbioru.

## 10. Wyniki według scenariuszy

| Scenariusz | Odtworzenie [mln EUR] | Pięć lat utrzymania [mln EUR] | Łącznie [mld EUR] |
|---|---:|---:|---:|
| Niski | 904,56 | 153,01 | **1,058** |
| Referencyjny | 2 389,25 | 754,08 | **3,143** |
| Wysoki | 4 426,01 | 1 953,87 | **6,380** |


![Wyniki łączne trzech scenariuszy](figures/pl/01-total-costs.png)

![Etap odtwarzania a utrzymanie](figures/pl/02-project-stages.png)

Poniższa tabela sumuje koszty obu etapów według rodzaju wydatku. Koszty pozyskiwania i aktualizacji danych, zakupu zobrazowań, oprogramowania i infrastruktury wykazano osobno.

| Scenariusz | Pozyskanie i aktualizacja danych [mln EUR] | Zobrazowania [mln EUR] | Oprogramowanie [mln EUR] | Infrastruktura [mln EUR] |
|---|---:|---:|---:|---:|
| Niski | 513,88 | 482,50 | 39,64 | 21,55 |
| Referencyjny | 2 491,81 | 528,75 | 76,67 | 46,11 |
| Wysoki | 5 561,84 | 602,17 | 129,19 | 86,67 |


Tabela pokazuje, jak na łączny koszt wpływa przypisanie jednostek z odczytu z 3 grudnia (sekcja 3.3) do małej infrastruktury. Punktem odniesienia jest obliczenie, w którym te jednostki przypisano do POI lub do pozostałych punktów, przy tych samych pozostałych założeniach modelu.

| Scenariusz | Zmiana łącznego kosztu [mln EUR] |
|---|---:|
| Niski | 0,06 |
| Referencyjny | 1,28 |
| Wysoki | 5,36 |


Każda kwota odpowiada założeniom danego scenariusza. Sposób przeliczenia wyników opisano w rozdziale 16.

## 11. Analiza wrażliwości

Badania jakości OSM nie określają, ile obiektów trzeba sprawdzić lub zidentyfikować w terenie w skali świata. Dla scenariusza wysokiego obliczono więc koszt prac terenowych przy liczbie operacji o 25% mniejszej i o 25% większej od bazowej. W obu przypadkach przyjęto tę samą stawkę jednostkową **2,57 EUR**.

| Liczba operacji terenowych | Koszt prac terenowych [mln EUR] | Zmiana względem wartości bazowej [mln EUR] |
|---|---:|---:|
| 25% mniej | 330,51 | -110,17 |
| Liczba bazowa | 440,68 | 0,00 |
| 25% więcej | 550,85 | 110,17 |


![Wrażliwość kosztów prac terenowych](figures/pl/07-fieldwork-sensitivity.png)

Tabela i wykres pokazują wpływ zmiany liczby operacji na koszt prac terenowych. Łącznego wpływu zmian cen, kompletności danych, jakości źródeł i harmonogramu nie oszacowano.

### 11.1. Wpływ głównych parametrów na wynik referencyjny

Przeliczenia pokazują wpływ zmian pojedynczych założeń oraz jednoczesnej zmiany stawek zdalnego pozyskania danych i tempa przyrostu bazy. W każdym przeliczeniu pozostałe założenia scenariusza referencyjnego zachowano. Zmianom parametrów nie przypisano prawdopodobieństw, więc wyniki nie wyznaczają statystycznego przedziału ufności.

| Zmiana założenia | Łączny koszt [mld EUR] | Zmiana względem scenariusza referencyjnego [mln EUR] |
|---|---:|---:|
| Stawki zdalnego pozyskania danych +25% | 3,756 | 612,89 |
| Liczba jednostek budynków +25% | 3,521 | 377,31 |
| Liczba jednostek budynków −10% | 2,992 | -150,92 |
| Ceny zobrazowań +25% | 3,276 | 132,19 |
| Roczny przyrost 0% zamiast 6% | 2,534 | -609,11 |
| Roczny przyrost 12% zamiast 6% | 3,906 | 762,83 |
| Podwojenie liczby jednostek małej infrastruktury | 3,163 | 20,12 |
| Stawki zdalnego pozyskania danych +25% i roczny przyrost 8% zamiast 6% | 4,051 | 907,24 |


Zmniejszenie liczby jednostek budynków o 10% pokazuje wpływ zmiany założenia o skali prac. Wielkość tej zmiany przyjęto do ilustracji, bez szacowania skali ewentualnego podwójnego liczenia. W przeliczeniu łącznym zestawiono wyższe o 25% stawki zdalnego pozyskiwania danych z rocznym przyrostem bazy o 8% zamiast 6%. W tym wariancie wzrastają jednocześnie koszt jednostkowy oraz liczba jednostek pozyskiwanych w latach utrzymania. Wielkość wpływu wszystkich badanych parametrów zależy od przyjętej skali ich zmian.

## 12. Porównania rzędu wielkości

**Metoda powierzchniowa.** Uzupełnienie danych o sieci drogowej w prowincji Chajber Pasztunchwa w Pakistanie kosztowało około 0,45–0,89 USD/km². Zastosowanie tych stawek do 148,94 mln km² lądów daje **61,52–121,68 mln EUR**. Wynik dotyczy wyłącznie dróg i zakłada tę samą stawkę powierzchniową dla obszarów o różnej gęstości sieci. [Bank Światowy, 2022](https://documents1.worldbank.org/curated/en/099237505262242604/pdf/IDU04a6410c00ffff0498b099880c778702292e9.pdf).

**Porównanie z projektem terenowym.** Inwentaryzacja i wycena około 150 tys. nieruchomości we Freetown kosztowały mniej niż 5 USD za nieruchomość. Zastosowanie stawki 5 USD do historycznej liczby 715,44 mln budynków OSM daje **3 283,65 mln EUR**. Projekt we Freetown obejmował także wycenę, a jednostką rozliczenia była nieruchomość. W tym porównaniu zastosowano stawkę historyczną, bez przeliczenia na ceny z 2026 r. [World Bank Land Conference 2024](https://www.worldbank.org/en/news/video/2024/05/15/world-bank-land-conference-2024-revolutionizing-land-administration).

**Ocena metody.** Wytyczne GAO zalecają zdefiniowanie zakresu technicznego, sprawdzenie pominięć i podwójnego liczenia, analizę wrażliwości i ryzyka oraz sporządzenie niezależnego kosztorysu. Powyższe przykłady dają punkty odniesienia dla wybranych prac. Do niezależnej weryfikacji potrzeba kosztorysu o tym samym zakresie i wymaganiach jakościowych. W rozumieniu wytycznych brytyjskiej Geospatial Commission raport dotyczy nakładów na stworzenie i utrzymanie zasobu. Ocenę korzyści z wykorzystania danych należałoby przeprowadzić odrębnie. [Przewodnik GAO](https://www.gao.gov/assets/gao-20-195g.pdf), [wytyczne Geospatial Commission](https://www.gov.uk/government/publications/measuring-the-economic-social-and-environmental-value-of-public-sector-location-data/measuring-the-economic-social-and-environmental-value-of-public-sector-location-data).

### 12.1. Inne wyceny i podejścia

W dorocznym sprawozdaniu OSMF z 2020 r. przytoczono oszacowanie Accenture, według którego wartość danych OSM przekraczała **1,67 mld USD**. Scenariusz referencyjny w tej analizie obejmuje wytworzenie danych i oprogramowania oraz pięć lat utrzymania. Informacja OSMF daje historyczny punkt odniesienia. Bezpośrednie zestawienie wymagałoby wspólnego zakresu i dostępu do pełnej metodyki wyceny Accenture. [Doroczne sprawozdanie OSMF z 2020 r.](https://osmfoundation.org/wiki/Annual_General_Meetings/2020/Chairperson%E2%80%99s_report).

W 2021 r. OSM odnotowało stumilionowy zestaw zmian. Historyczny nakład pracy uczestników można byłoby oszacować na podstawie sesji edycyjnych, podobnie jak zrobili to Geiger i Halfaker dla Wikipedii. Oszacowanie korzyści dla firm, administracji i użytkowników wymagałoby z kolei analizy zastosowań danych. [Komunikat OSM o stumilionowym zestawie zmian](https://blog.openstreetmap.org/2021/02/25/100-million-edits-to-openstreetmap/), [Geiger i Halfaker (2013)](https://doi.org/10.1145/2441776.2441873), [wytyczne Geospatial Commission](https://www.gov.uk/government/publications/measuring-the-economic-social-and-environmental-value-of-public-sector-location-data).

## 13. OSMF i ekonomiczny wymiar pracy społeczności

Budżet OSMF pokrywa zadania prawne, organizacyjne, techniczne i projektowe fundacji. OpenStreetMap korzysta również z pracy wolontariuszy i niezależnych organizacji oraz ze wsparcia rzeczowego dostawców usług. Sprawozdanie skarbnika wskazuje m.in. na znaczenie tego wsparcia i finansowania przeznaczonego na konkretne prace programistyczne. [Sprawozdanie skarbnika OSMF za 2025 r., przedstawione w 2026 r.](https://osmfoundation.org/wiki/Annual_General_Meetings/2026/Treasurer%27s_report).

### 13.1. Finanse fundacji w latach 2020–2025

Kwoty podano w nominalnych GBP. Koszty operacyjne obejmują koszty sprzedaży i koszty administracyjne. Wynik operacyjny i wynik po podatku pochodzą z rachunku wyników, a stan środków w banku z bilansu. Dane za 2021 i 2024 r. pochodzą z zestawień porównawczych w nieaudytowanych sprawozdaniach za 2022 i 2025 r. [Sprawozdanie za 2020 r.](https://osmfoundation.org/w/images/d/df/OSMF_directors_report_and_unaudited_financial_statements_year_ended_20201231.PDF), [za 2022 r.](https://osmfoundation.org/w/images/9/98/FY2022_Full_accounts.pdf), [za 2023 r.](https://osmfoundation.org/w/images/5/5a/FY2023_Full_accounts.pdf), [za 2025 r.](https://osmfoundation.org/w/images/c/c6/FY2025_Full_accounts.pdf).

| Rok | Przychody | Koszty operacyjne | Wynik operacyjny | Wynik po podatku | Środki w banku na koniec roku |
|---|---:|---:|---:|---:|---:|
| 2020 | 226 273 | 167 179 | 59 094 | 48 477 | 551 184 |
| 2021 | 354 561 | 192 946 | 161 615 | 159 428 | 637 590 |
| 2022 | 374 424 | 419 043 | −44 619 | −50 758 | 567 272 |
| 2023 | 445 794 | 434 855 | 10 939 | 9023 | 640 940 |
| 2024 | 470 211 | 558 102 | −87 891 | −91 775 | 574 537 |
| 2025 | 575 045 | 539 067 | 35 978 | 33 349 | 716 712 |

W 2025 r. fundacja wykazała **539 067 GBP** kosztów operacyjnych. Przy przykładowym kursie 1,30 USD za GBP i kursie EUR/USD z rozdziału 4 odpowiada to około **643 tys. EUR**. W modelu pierwszy rok utrzymania globalnej bazy kosztuje około **29–337 mln EUR**, w tym około **136 mln EUR** w scenariuszu referencyjnym (sekcja 9.2). Obejmuje pozyskiwanie i aktualizowanie danych, zakup zobrazowań i obsługę techniczną. Zestawione kwoty dotyczą różnych zakresów działalności.

### 13.2. Edycje firmowe

Według Tockner i współautorów edycje przypisane firmom stanowiły około **10,8%** wszystkich edycji OSM w 2019 r., **15%** w 2020 r., **13%** w 2021 r. i **5,2%** w 2023 r. Wyniki zależą od przyjętej w badaniu metody identyfikacji edytorów firmowych. Do oszacowania udziału firm w obecnej zawartości bazy, liczby przepracowanych godzin lub części kosztu odtworzenia potrzebne byłyby inne dane. [Tockner i in., wykres 1(a) i rozdział 4](https://www.tandfonline.com/doi/pdf/10.1080/10095020.2025.2493076).

**Rozszerzenie opracowania w 2027 r. - wkład społeczności i firm oraz korzyści z OSM**

W szerszej edycji można zbadać nakład pracy wolontariuszy i firm oraz korzyści z wykorzystania danych OSM. Zapraszam do zgłaszania metod pomiaru, udostępniania danych o nakładzie pracy i opisywania konkretnych zastosowań w administracji, biznesie i projektach społecznych.

## 14. Ograniczenia analizy

1. **Liczebności kategorii.** Część wartości oszacowano, a pełnego pliku Planet PBF nie przetworzono według wspólnej reguły klasyfikacji. Nie ustalono skali nakładania się kategorii ani tego, ile odrębnych operacji odpowiada zapisom tego samego obiektu.
2. **Mała infrastruktura.** Liczbę jednostek ustalono na podstawie szacunku i odczytów wystąpień tagów. Oszacowanie liczby odrębnych obiektów wymagałoby sprawdzenia nakładania się kategorii i reprezentacji tego samego obiektu. Jednostkowe stawki i udziały prac terenowych stosuje się wspólnie do całej kategorii.
3. **Dostępność zobrazowań.** Na podstawie cen katalogowych i przyjętego podziału terenów nie można potwierdzić dostępności aktualnych zobrazowań o odpowiedniej rozdzielczości dla całego świata. Największe trudności dotyczą obszarów z częstym zachmurzeniem, ubogimi archiwami lub ograniczonym dostępem.
4. **Stawki pozyskania i prac terenowych.** Referencyjna stawka za pozyskanie budynków pochodzi z budżetu pilotażu, który obejmował także teren. Budżet uniemożliwia wyodrębnienie kosztu samego pozyskania zdalnego. Udziały osobno naliczanych operacji terenowych dla budynków podano w §7.3. Stawkę terenową oparto na weryfikacji adresów w USA i zastosowano ją do wszystkich kategorii i regionów.
5. **Oprogramowanie i infrastruktura.** Liczba linii kodu, zapotrzebowanie na zasoby obliczeniowe, liczba etatów i stawki usług są podstawą przybliżonej wyceny. Koszt zależałby od wybranej architektury, w tym od zapotrzebowania na GPU. Wycena automatyzacji serwerów i narzędzi moderacji opiera się na publicznie opisanych funkcjach. Pełna wycena tej części oprogramowania wymagałaby również inwentaryzacji niepublicznego kodu i konfiguracji.
6. **Ceny i dyskontowanie.** Kwoty podano w stałych cenach z 2026 r., bez uwzględnienia przyszłej inflacji ani dyskontowania wydatków.
7. **Przydatność bazy.** Luki w pokryciu geograficznym, sieci drogowej i atrybutach w tańszych wariantach mogą uniemożliwić część analiz lub innych zastosowań.
8. **Wiedza lokalna i historia.** Zawartość OSM wynika z potrzeb i zainteresowań lokalnych społeczności. Odtworzenie całej tej wiedzy oraz historii edycji wykracza poza zakres nawet scenariusza wysokiego.
9. **Interpretacja kwot.** Każda kwota jest szacunkiem kosztu przy określonych założeniach. Wyniki należy cytować wraz z zakresem scenariusza.
10. **Kryteria odbioru.** Nie zmierzono kompletności, dokładności i aktualności danych, jakie dostarczyłby każdy scenariusz. Porównywalność zastosowań z OSM pozostaje niezweryfikowana.
11. **Czas realizacji.** Scenariusze różnią się zarówno długością budowy, jak i zakładaną jakością. Sama różnica kwot nie pozwala obliczyć kosztu poprawy jakości.
12. **Prawa do źródeł.** W modelu założono dostępność i przydatność bezpłatnych rejestrów i zobrazowań oferowanych w cennikach. W skali świata nie potwierdzono praw do tworzenia i otwartego udostępniania danych pochodnych.

## 15. Odpowiedzi na pytania badawcze

**PB0. Koszt budowy i utrzymania bazy.** Poniższe zestawienie obejmuje budowę globalnej bazy geograficznej, opracowanie wybranego oprogramowania i pięć lat utrzymania po ukończeniu budowy. Wszystkie kwoty podano w **mln EUR**, w stałych cenach z 2026 r.

| Pozycja kosztowa | Niski | Referencyjny | Wysoki |
|---|---:|---:|---:|
| **Według rodzaju wydatku** | | | |
| Pozyskanie i aktualizacja danych geograficznych | 513,88 | 2 491,81 | 5 561,84 |
| Zakup zdjęć satelitarnych | 482,50 | 528,75 | 602,17 |
| Oprogramowanie | 39,64 | 76,67 | 129,19 |
| Infrastruktura techniczna | 21,55 | 46,11 | 86,67 |
| **Według etapu** | | | |
| Odtworzenie początkowe | 904,56 | 2 389,25 | 4 426,01 |
| Pięć lat utrzymania | 153,01 | 754,08 | 1 953,87 |
| **Łącznie** | **1 057,57** | **3 143,33** | **6 379,87** |

Podział według rodzaju wydatku obejmuje oba etapy. Kwoty łączne obliczono przed zaokrągleniem poszczególnych pozycji. Ustalenie, które zastosowania OSM mogłaby obsłużyć baza w danym scenariuszu, wymagałoby testów opisanych w sekcji 5.1.

**PB1. Dane najtrudniejsze i najdroższe do odtworzenia oraz skutki ich braku.** Najtrudniejsze do pozyskania zdalnie są POI (np. punkty usługowe), elementy małej infrastruktury i atrybuty wymagające lokalnej weryfikacji. Ze zdjęcia często można odczytać obrys budynku, ale do ustalenia jego funkcji lub dostępności potrzebne są inne źródła. W scenariuszu wysokim dla małej infrastruktury i POI przyjęto najwyższe udziały obiektów do weryfikacji i dodatkowych obiektów do pozyskania w terenie. Te udziały są założeniami modelu (sekcja 7.2).

Najwyższy łączny koszt pozyskania przypada na **budynki** we wszystkich trzech scenariuszach. Po zsumowaniu pozyskania zdalnego i początkowych prac terenowych wynosi on około **216,72, 1 109,87 i 2 046,37 mln EUR** odpowiednio w scenariuszu niskim, referencyjnym i wysokim. W scenariuszu referencyjnym budynki stanowią około **62%** tak liczonego kosztu pozyskania danych. Wynika to przede wszystkim z liczby budynków uwzględnionych w modelu.

Braki w POI utrudniają wyszukiwanie lokalnych usług. Bez danych o przejściach i krawężnikach trudniej wyznaczyć trasę dla osoby poruszającej się na wózku. Bez danych o wejściach na stację, windach i obsługiwanych przez nie poziomach trudno ustalić, czy całą przesiadkę da się pokonać bez schodów. Braki w wykazie defibrylatorów mogą sprawić, że aplikacja pominie bliższe urządzenie. W tych zastosowaniach o przydatności bazy decyduje kompletność konkretnych atrybutów w danym miejscu.

**PB2. Koszty, jakość, kompletność i zastosowania w poszczególnych scenariuszach.** Przejście ze scenariusza niskiego do referencyjnego zwiększa łączny koszt o **2,09 mld EUR**, a z referencyjnego do wysokiego o kolejne **3,24 mld EUR**. Największą część obu różnic stanowią koszty pozyskiwania i aktualizacji danych (rozdział 10).

- **Niski (4 lata budowy).** W obszarach z dobrym pokryciem obrysy budynków i przebieg dróg mogłyby wystarczyć do podstawowej kartografii i analiz zabudowy. Przerwy w sieci drogowej, brak atrybutów dróg i niepełny wykaz POI ograniczałyby wyznaczanie tras oraz wyszukiwanie usług.
- **Referencyjny (6 lat budowy).** Ręczna kontrola połączeń w sieci drogowej i częściowe uzupełnienie POI mogłyby poprawić wyznaczanie tras i wyszukiwanie usług. Analizy dostępności byłyby możliwe tam, gdzie zebrano potrzebne atrybuty.
- **Wysoki (8 lat budowy).** Szersze prace terenowe zwiększyłyby oczekiwaną kompletność POI i małej infrastruktury. Na objętych nimi obszarach można byłoby uwzględnić także wybrane elementy wnętrz, na przykład windy i poziomy stacji potrzebne do wyznaczania tras bez barier.

Scenariusze różnią się zakresem prac i czasem budowy. Żeby określić, jak duża byłaby poprawa dokładności, kompletności i aktualności danych, trzeba byłoby sprawdzić wszystkie trzy warianty według wspólnych kryteriów odbioru (sekcja 5.1).

**PB3. Nakłady komercyjne, finanse OSMF i wkład społeczności.** Koszty operacyjne OSMF w 2025 r. odpowiadały około **643 tys. EUR** według przeliczenia z sekcji 13.1. W modelu pierwszy rok utrzymania komercyjnej bazy kosztuje około **29 mln EUR** w scenariuszu niskim, **136 mln EUR** w referencyjnym i **337 mln EUR** w wysokim (sekcja 9.2). To odpowiednio około **45-, 211- i 524-krotność** rocznych kosztów operacyjnych fundacji.

Mnożniki pokazują relację między oszacowanym rocznym wydatkiem komercyjnym a wykazanymi kosztami operacyjnymi fundacji. Dane OSM powstają i są aktualizowane również dzięki pracy wolontariuszy, firm i innych organizacji. Projekt korzysta też ze wsparcia rzeczowego. Oszacowanie pełnego kosztu działania OSM oraz wartości poszczególnych wkładów wymagałoby osobnych danych o czasie pracy, wykonanych zadaniach i wartości udostępnionych usług.

## 16. Źródła i odtwarzalność

Pełny rejestr zawiera daty, zakres wykorzystania i ograniczenia źródeł. [Rejestr źródeł](data/sources.csv).

**Główne źródła**

- [Taginfo - bieżące statystyki globalne](https://taginfo.openstreetmap.org/sources/db) oraz [zapis wartości użytych w raporcie](data/parameters.json).
- [OSMF - raport za 2021 r.](https://osmfoundation.org/wiki/Annual_General_Meetings/2021/Chairperson%E2%80%99s_report).
- [Taginfo - dokumentacja API](https://taginfo.openstreetmap.org/taginfo/apidoc).
- [Cenniki zobrazowań: SkyWatch](https://skywatch.com/data-pricing/), [Planet](https://www.planet.com/pricing/satellite-tasking/), [Satellogic](https://satellogic.com/products/multispectral-imagery/), [Geopera](https://geopera.com/pricing), [XRTech](https://xrtechgroup.com/satellite-imagery-pricing-archive-new-tasking-costs/) i [LAND INFO](https://landinfo.com/wp-content/uploads/Imagery_LandInfo_202601-1.pdf).
- [Licencja Satellogic](https://satellogic.com/license-agreement/), [warunki Planet](https://www.planet.com/terms-of-use/), [warunki Google Maps Platform](https://cloud.google.com/maps-platform/terms) i [kurs EBC](https://www.ecb.europa.eu/stats/exchange/eurofxref/shared/pdf/2026/11/20261130.pdf).
- [U.S. Census Bureau - IFAC, tabela 17](https://www2.census.gov/programs-surveys/decennial/2020/program-management/evaluate-docs/EAE-2020-IFAC-Assessment.pdf).
- [BLS - CPI-U, październik 2026](https://www.bls.gov/news.release/archives/cpi_11102026.htm).
- [World Bank - koszt mapowania dróg](https://documents1.worldbank.org/curated/en/099237505262242604/pdf/IDU04a6410c00ffff0498b099880c778702292e9.pdf).
- [OSMF - sprawozdanie finansowe](https://osmfoundation.org/wiki/Annual_General_Meetings/2026/Treasurer%27s_report).
- [Herfort i in., 2023 - budynki](https://doi.org/10.1038/s41467-023-39698-6).
- [Klinkhardt i in., 2023 - POI](https://doi.org/10.1177/03611981231169280).
- [Ptak-Wojciechowska i in., 2025 - ławki miejskie](https://doi.org/10.3390/su17188251).
- [GAO - wytyczne sporządzania i oceny kosztorysów](https://www.gao.gov/assets/gao-20-195g.pdf).
- [Brytyjska Geospatial Commission - wytyczne wyceny danych lokalizacyjnych](https://www.gov.uk/government/publications/measuring-the-economic-social-and-environmental-value-of-public-sector-location-data/measuring-the-economic-social-and-environmental-value-of-public-sector-location-data).

**Odtworzenie obliczeń**

```bash
python -m pip install -r requirements.txt
python scripts/build.py --lang all
python -m unittest discover -s tests -v
```

Skrypt zapisuje wyniki liczbowe modelu w USD w `results/results.json`, `results/summary.csv`, `results/maintenance_by_year.csv` i `results/sensitivity.csv`. Polski raport powstaje z szablonu `report/raport.template.md`, a wykresy w formatach PNG i SVG trafiają do `figures/pl/`. Angielską wersję raportu i wykresów (`report.md` i `figures/en/`) tworzy się z tych samych danych. Do samych obliczeń nie potrzeba połączenia z internetem.

Skrypt `scripts/audit_planet.py` pozwala policzyć elementy OSM przypisane do kategorii w pobranym pliku Planet PBF. Porównanie z wynikami modelu wymaga uwzględnienia daty pliku, reguł klasyfikacji i różnicy między elementem OSM a jednostką kosztową.

## 17. Wykorzystanie sztucznej inteligencji i odpowiedzialność autora

Raport został przygotowany przez Włodzimierza Barczaka przy wsparciu **ChatGPT (OpenAI, GPT-6)** oraz **[GLM-5.3 (Z.ai)](https://www.cloudferro.com/products/managed-genai-services/)**, udostępnianego przez usługę CloudFerro Sherlock.

Narzędzia AI wspierały wyszukiwanie i analizę źródeł, opracowanie metody, analizę danych, redakcję tekstu, implementację modelu w Pythonie oraz przygotowanie tabel i wykresów. ChatGPT wykorzystano również do krytycznej recenzji założeń i interpretacji wyników oraz do wykonania dodatkowych przeliczeń w analizie wrażliwości.

Cele badawcze, metodę i główne założenia ustalono pod kierunkiem autora. Szacunki opracowane z pomocą AI opisano jako założenia eksperckie.

Odpowiedzi narzędzi AI nie stanowią samodzielnych źródeł danych. Autor odpowiada za weryfikację źródeł, interpretację wyników i treść opublikowanego raportu.

Wykorzystanie AI nie oznacza, że OpenAI, Z.ai ani CloudFerro niezależnie zweryfikowały, zatwierdziły lub poparły ustalenia tego raportu.

## 18. Słownik pojęć i skrótów

### 18.1. Pojęcia

| Pojęcie | Znaczenie w raporcie |
|---|---|
| Element OSM | Zapis w bazie jako węzeł, linia lub relacja. Węzeł ma współrzędne, linia (`way`) jest uporządkowaną listą węzłów i może wyznaczać obszar, a relacja grupuje elementy w określonym celu. Kilka elementów może opisywać jeden obiekt fizyczny. |
| Tag | Para klucz–wartość opisująca element OSM, np. `amenity=bench` w przypadku ławki. Jeden element może mieć wiele tagów. |
| Taginfo | Serwis udostępniający statystyki użycia kluczy i tagów w OSM. Liczba wystąpień tagu odnosi się do zapisów w bazie. [Dokumentacja Taginfo](https://taginfo.openstreetmap.org/about). |
| Planet PBF | Globalny zrzut danych OSM w formacie `.osm.pbf`. [Dokumentacja formatu PBF](https://wiki.openstreetmap.org/wiki/PBF_Format). |
| Jednostka kalkulacyjna | Pozycja, do której model przypisuje stawkę pozyskania lub sprawdzenia. Sposób liczenia zależy od kategorii danych i może różnić się od liczenia obiektów fizycznych. |
| Pozyskanie zdalne | Tworzenie lub uzupełnianie danych na podstawie zobrazowań, rejestrów i innych źródeł dostępnych bez wizyty w terenie. |
| Weryfikacja terenowa i identyfikacja nowych obiektów | Weryfikacja polega na sprawdzeniu obiektu już rozpoznanego. Identyfikacja polega na wykryciu i zapisaniu obiektu dotąd nieujętego. Model stosuje tę samą stawkę do obu rodzajów operacji. |
| Digitalizacja | Zapisanie geometrii widocznej na zobrazowaniu w postaci danych wektorowych, np. narysowanie obrysu budynku. |
| Topologia sieci drogowej | Sposób połączenia odcinków sieci. Decyduje m.in. o tym, czy program wyznaczający trasę może przejść z jednego odcinka na drugi. |
| Zobrazowania archiwalne | Zdjęcia wykonane wcześniej i dostępne do zamówienia z archiwum. |
| Zamówienie nowych zobrazowań (*tasking*) | Zlecenie dostawcy wykonania nowych zdjęć satelitarnych dla wskazanego obszaru. |
| Wielkość piksela na gruncie | Odległość na powierzchni Ziemi przypadająca na jeden piksel obrazu. W raporcie służy do oszacowania pojemności potrzebnej do przechowywania zobrazowań. |
| Kafelki rastrowe i wektorowe | Fragmenty mapy przygotowane dla określonego obszaru i poziomu powiększenia. Kafelek rastrowy zawiera gotowy obraz, a wektorowy zawiera geometrię i atrybuty, z których aplikacja rysuje mapę. |
| Metoda oddolna (*bottom-up*) | Oszacowanie kosztu przez obliczenie i zsumowanie kosztów poszczególnych kategorii danych i etapów prac. |
| Metoda powierzchniowa (*top-down*) | Przeliczenie stawki za jednostkę powierzchni na większy obszar. W raporcie służy do porównania rzędu wielkości kosztu. |
| Analiza wrażliwości | Ponowne przeliczenie modelu po zmianie wybranych założeń, aby sprawdzić ich wpływ na wynik. |
| Ceny stałe z 2026 r. | Kwoty wyrażone przy poziomie cen z 2026 r. Model pomija prognozę późniejszej inflacji i dyskontowanie przyszłych wydatków. |
| Osobomiesiąc | Jednostka nakładu pracy odpowiadająca miesiącowi pracy jednej osoby w pełnym wymiarze czasu. |

### 18.2. Skróty

| Skrót | Rozwinięcie lub znaczenie |
|---|---|
| AED | *Automated external defibrillator*, automatyczny defibrylator zewnętrzny. |
| AI, ML | *Artificial intelligence* i *machine learning*, odpowiednio sztuczna inteligencja i uczenie maszynowe. |
| API | *Application programming interface*, interfejs umożliwiający oprogramowaniu korzystanie z danych lub funkcji innego systemu. |
| AUD, EUR, GBP, USD | Kody walut: dolar australijski, euro, funt szterling i dolar amerykański. |
| AWS | *Amazon Web Services*, dostawca usług chmurowych. |
| BLS | *U.S. Bureau of Labor Statistics*, amerykański urząd statystyki pracy. |
| CDN | *Content delivery network*, sieć serwerów służąca do dostarczania treści użytkownikom. |
| COCOMO 81 | *Constructive Cost Model* z 1981 r., model szacowania nakładu pracy przy wytwarzaniu oprogramowania. |
| CPI-U | *Consumer Price Index for All Urban Consumers*, amerykański wskaźnik cen konsumpcyjnych dla ludności miejskiej. |
| CSV, JSON | *Comma-separated values* i *JavaScript Object Notation*, formaty plików używane do zapisu danych wejściowych i wyników. |
| DWG | *Data Working Group*, zespół OSMF zajmujący się m.in. sporami dotyczącymi danych i poważnymi naruszeniami zasad edycji. |
| EBC (ang. ECB) | Europejski Bank Centralny (*European Central Bank*), źródło zastosowanego w raporcie kursu EUR/USD. |
| EBS, S3 | *Amazon Elastic Block Store* i *Amazon Simple Storage Service*, odpowiednio usługa pamięci blokowej i obiektowej. |
| GAO | *U.S. Government Accountability Office*, amerykański urząd kontroli i rozliczalności instytucji publicznych. |
| GIS | *Geographic information system*, system informacji geograficznej. |
| GPS, GPU | *Global Positioning System*, system pozycjonowania satelitarnego, oraz *graphics processing unit*, procesor graficzny. |
| HOT | *Humanitarian OpenStreetMap Team*, organizacja wspierająca wykorzystanie OSM do celów humanitarnych. |
| IFAC | *In-Field Address Canvassing*, terenowa weryfikacja adresów w programie U.S. Census Bureau. [Sprawozdanie z programu](https://www2.census.gov/programs-surveys/decennial/2020/program-management/evaluate-docs/EAE-2020-IFAC-Assessment.pdf). |
| IOPS | *Input/output operations per second*, liczba operacji wejścia i wyjścia na sekundę. |
| KLOC | *Thousands of lines of code*, tysiące linii kodu. |
| MB, GB, TB | Megabajt, gigabajt i terabajt, jednostki rozmiaru danych lub pojemności pamięci. |
| OSM, OSMF | *OpenStreetMap*, projekt i baza danych geograficznych, oraz *OpenStreetMap Foundation*, fundacja wspierająca projekt. |
| PB0–PB3 (ang. RQ0–RQ3) | Oznaczenia pytań badawczych (*research questions*) z rozdziału 2. |
| PBF | *Protocolbuffer Binary Format*, binarny format zapisu danych OSM oparty na Protocol Buffers. |
| POI | *Point of interest*, punkt lub obiekt zainteresowania, np. sklep, szkoła lub parking. W OSM taki obiekt może być zapisany także jako obszar lub relacja. |
| RAM, SSD | *Random-access memory*, pamięć operacyjna, oraz *solid-state drive*, nośnik danych bez części ruchomych. |
| UTC | *Coordinated Universal Time*, uniwersalny czas koordynowany, w którym podano godziny odczytów. |
| vCPU, vCore | *Virtual central processing unit* i *virtual core*, jednostki mocy obliczeniowej oferowane przez dostawców infrastruktury. Ich wydajność zależy od konfiguracji. |
