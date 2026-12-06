# Wstępny przegląd repozytoriów do wyceny oprogramowania OSM

Ten dokument zawiera notatki z doboru narzędzi do wyceny. Pełny wykaz 20 repozytoriów przyjętych do obliczeń, wyniki pomiaru z 1 grudnia 2026 r. i oszacowane koszty podano w [rozdziale 8.1 raportu](raport.md#81-oprogramowanie).

„Zachować” oznacza, że funkcja ma uzasadnienie w tak rozumianej platformie. Nie oznacza automatycznie, że cały kod repozytorium trzeba napisać od nowa. „Warunkowo” wymaga decyzji o zakresie usługi. „Alternatywa” oznacza, że nie należy bez dodatkowego uzasadnienia sumować jej z innym narzędziem pełniącym tę samą rolę.

| Repozytorium | Uzasadnienie i ocena |
|---|---|
| [openstreetmap-website](https://github.com/openstreetmap/openstreetmap-website) | **Zachować.** Zapewnia konto użytkownika, stronę, przeglądanie danych i API edycji. To punkt odniesienia dla centralnej usługi, nie tylko witryna informacyjna. |
| [cgimap](https://github.com/zerebubuth/openstreetmap-cgimap) | **Zachować dla skali globalnej.** Realizuje wydajniejsze punkty końcowe API bez pośrednictwa Rails. Nakłada się na część API strony, lecz pełni odrębną rolę wydajnościową. W wycenie trzeba określić, które punkty końcowe implementuje która warstwa. |
| [iD](https://github.com/openstreetmap/iD) | **Zachować.** Edytor przeglądarkowy obniża próg wejścia dla szerokiej grupy współtwórców. To osobny interfejs korzystający z API. |
| [JOSM](https://github.com/JOSM/josm) | **Zachować warunkowo.** Zaawansowany edytor desktopowy pozwala na bardziej złożoną edycję i kontrolę niż prosty edytor przeglądarkowy. Jego [oficjalnym źródłem jest SVN](https://josm.openstreetmap.de/wiki/Source%20code); GitHub jest nieoficjalnym lustrem. Do pomiaru trzeba przypiąć konkretny stan i sprawdzić zgodność lustra. |
| [StreetComplete](https://github.com/streetcomplete/StreetComplete) | **Zachować, jeśli model obejmuje zadaniowe zbieranie atrybutów w terenie.** Pomaga uzupełniać brakujące szczegóły przez proste pytania. Nie jest zamiennikiem pełnego edytora geometrii. |
| [Every Door](https://github.com/Zverik/every_door) | **Zachować, jeśli model obejmuje terenową inwentaryzację POI.** Specjalizacja w sklepach, usługach i innych punktach jest powiązana z kosztownymi w raporcie danymi trudnymi do pozyskania zdalnie. |
| [Vespucci](https://github.com/MarcusWolschon/osmeditor4android) | **Warunkowo.** Pełny edytor mobilny umożliwia edycję geometrii, tagów i relacji, także offline. Funkcjonalnie wykracza poza StreetComplete i Every Door, ale osobna aplikacja wymaga uzasadnienia w planowanym zestawie narzędzi. |
| [osm2pgsql](https://github.com/osm2pgsql-dev/osm2pgsql) | **Zachować.** Ładuje dane OSM do PostgreSQL/PostGIS na potrzeby renderowania, wyszukiwania lub analiz. Nie zastępuje centralnej bazy edycyjnej z `openstreetmap-website`. |
| [libosmium](https://github.com/osmcode/libosmium) | **Zachować jako bibliotekę przetwarzania danych.** Obsługuje formaty i struktury OSM potrzebne w dużych potokach danych. Jest biblioteką nagłówkową; przy liczeniu trzeba oddzielić jej własny kod od testów, przykładów i dołączonych bibliotek. |
| [pyosmium](https://github.com/osmcode/pyosmium) | **Warunkowo.** Dostarcza wiązania Pythona do libosmium; ma uzasadnienie, jeśli potok aktualizacji lub inne usługi są w Pythonie. [Nominatim wymienia je przy ciągłych aktualizacjach](https://github.com/osm-search/Nominatim/blob/master/docs/admin/Installation.md). Nie należy traktować całej biblioteki bazowej ponownie jako kodu `pyosmium`. |
| [Nominatim](https://github.com/osm-search/Nominatim) | **Zachować, jeśli platforma ma wyszukiwanie adresów i miejsc.** Obsługuje geokodowanie oraz wyszukiwanie odwrotne; jest także źródłem wyszukiwania na stronie OSM. |
| [Mapnik](https://github.com/mapnik/mapnik) | **Zachować w wariancie mapy rastrowej.** Silnik renderujący mapę; jest oddzielny od stylu i serwowania gotowych kafelków. |
| [mod_tile](https://github.com/openstreetmap/mod_tile) | **Zachować w wariancie mapy rastrowej.** Serwuje kafelki i współpracuje z Mapnikiem; repozytorium obejmuje też `renderd`, co jest ważne przy ocenie następnego wiersza. |
| [tirex](https://github.com/openstreetmap/tirex) | **Alternatywa do `renderd`.** Repozytorium opisuje Tirex jako zamiennik kolejki renderowania. Nie wliczać automatycznie pełnego `mod_tile`/`renderd` i Tirex do jednego wdrożenia. Zachować w katalogu alternatyw. |
| [planetiler](https://github.com/onthegomap/planetiler) | **Warunkowo: wariant kafelków wektorowych.** Buduje wektorowe zestawy kafelków z danych OSM w skali planety. Jeśli wektorowa dystrybucja jest w zakresie, stanowi uzasadniony punkt odniesienia dla generatora. |
| [tilemaker](https://github.com/systemed/tilemaker) | **Alternatywa do Planetiler.** Również generuje kafelki wektorowe z danych OSM. Nie sumować obu generatorów bez wymogu dwóch niezależnych potoków. Zachować jako porównanie techniczne. |
| [TileServer GL](https://github.com/maptiler/tileserver-gl) | **Warunkowo.** Udostępnia kafelki wektorowe i renderuje mapę rastrową ze stylów GL. Nie jest dokładną kopią Martina, ale częściowo dubluje jego rolę serwera kafelków; uwzględnić tylko przy wymogu renderowania po stronie serwera według stylów GL. |
| [Martin](https://github.com/maplibre/martin) | **Warunkowo: wariant kafelków wektorowych.** Serwuje m.in. dane z PostGIS, MBTiles i PMTiles. Jest sensowną parą z generatorem kafelków, jeśli platforma publikuje mapę wektorową. Trzeba określić, czy potrzebne jest także renderowanie rastrowe po stronie serwera. |
| [openstreetmap-carto](https://github.com/openstreetmap-carto/openstreetmap-carto) | **Zachować w wariancie mapy rastrowej.** Definiuje wygląd mapy dla Mapnika; nie zastępuje silnika renderowania. Link w pierwotnej tabeli przekierowuje do tej organizacji. |
| [OSMCha frontend](https://github.com/OSMCha/osmcha-frontend) | **Zachować, jeśli wycena obejmuje przegląd zmian.** Interfejs wspiera kontrolę zestawów zmian; sam nie tworzy pełnej usługi. Brakuje odpowiadającego mu backendu. |
| [Osmose backend](https://github.com/osmose-qa/osmose-backend) | **Zachować, jeśli wycena obejmuje automatyczną kontrolę jakości danych.** Wykrywa problemy i wysyła wyniki do osobnego frontendu. Jest inną funkcją niż przegląd zmian OSMCha. Link w pierwotnej tabeli przekierowuje do nowej organizacji. |

## Braki w obecnej liście

| Repozytorium | Powód proponowanego dodania |
|---|---|
| [osmdbt](https://github.com/openstreetmap/osmdbt) | **Proponuję dodać do platformy z ciągłą aktualizacją.** Tworzy strumienie zmian z centralnej bazy OSM. Wymaga rozróżnienia między publikowaniem zmian z własnej bazy a pobieraniem zmian z cudzej. |
| [OSMCha backend / osmcha-django](https://github.com/OSMCha/osmcha-django) | **Proponuję dodać razem z frontendem OSMCha.** Zarządza bazą i API narzędzia; frontend jest tylko klientem tej usługi. Możliwa dalsza zależność: [biblioteka analizy zmian `osmcha`](https://github.com/OSMCha/osmcha). |
| [Osmose frontend](https://github.com/osmose-qa/osmose-frontend) | **Proponuję dodać razem z backendem Osmose**, jeśli wyceniana jest usługa umożliwiająca kartografom oglądanie i rozwiązywanie wykrytych problemów na mapie. |
| [Overpass API](https://github.com/drolbr/Overpass-API) | **Proponuję rozważyć, jeśli platforma ma udostępniać zaawansowane zapytania do danych.** API edycji OSM i wyszukiwarka Nominatim nie pokrywają tej funkcji. Dla bazy tylko do pobierania plików nie jest konieczne. |

Do osobnej decyzji: [osmium-tool](https://github.com/osmcode/osmium-tool) jest użytecznym narzędziem do ekstraktów i operacji na plikach PBF, lecz jego funkcje można oprzeć na libosmium; [Valhalla](https://github.com/valhalla/valhalla) lub inny silnik tras ma sens tylko wtedy, gdy zakres obejmuje usługę wyznaczania tras, a nie samą bazę danych. Nie proponuję automatycznego dodawania tych repozytoriów do sumy kosztowej.

## Wniosek dla modelu kosztowego

Pierwotne **92,2 MB** było sumą szacunków dla 21 wskazanych repozytoriów, a nie rozmiarem jednego uzgodnionego zestawu komponentów. Zawierało alternatywne rozwiązania (Tirex/renderd i dwa generatory kafelków), a pomijało części wybranych usług (backend OSMCha, frontend Osmose).

[API języków GitHuba](https://docs.github.com/en/rest/repos/repos#list-repository-languages) zwraca **bajty kodu według języka**. Liczbę linii zmierzono bezpośrednio. Odczyty dla 20 repozytoriów przyjętych do wyceny dały **77,400 MB** i **1 473 993 linie** w wybranych językach źródłowych. Reguły, identyfikatory commitów i wyniki są w [rozdziale 8.1 raportu](raport.md#81-oprogramowanie) i w [archiwum pomiaru](results/software_audit_2026-12-01.json).

## Zakres pomiaru

Podstawą wyceny oprogramowania w trzech scenariuszach są [lista 20 repozytoriów](data/software_repositories.csv), [pomiary dla każdej pozycji](results/software_audit_summary.csv) i [sumy grup](results/software_audit_groups.csv). Pomiar nie rozstrzyga, czy wszystkie podobne funkcje trzeba implementować osobno. Na przykład Planetiler i tilemaker to alternatywne rozwiązania.
