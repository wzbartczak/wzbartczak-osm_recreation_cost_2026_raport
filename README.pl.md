# Hipotetyczny koszt odtworzenia OpenStreetMap - model 2026

Analiza szacuje koszty budowy globalnej bazy geograficznej, zakupu zobrazowań satelitarnych, opracowania wybranego oprogramowania i pięciu lat utrzymania. OpenStreetMap stanowi punkt odniesienia. Obliczenia można odtworzyć z opublikowanych parametrów modelu.

**Autor:** Włodzimierz Bartczak · **Data raportu:** 03.12.2026 · **Waluta wyników:** EUR w stałych cenach z 2026 r.

**[Polski raport źródłowy](raport.md)** · **[English translation](report.md)** · **[Model i założenia](data/parameters.json)** · **[Źródła](data/sources.csv)** · **[Dane wynikowe w USD](results/summary.csv)**

## Wyniki bazowe

| Scenariusz | Odtworzenie [mln EUR] | Pięć lat utrzymania [mln EUR] | Łącznie [mld EUR] |
|---|---:|---:|---:|
| Niski | 904,56 | 153,01 | **1,058** |
| Referencyjny | 2 389,25 | 754,08 | **3,143** |
| Wysoki | 4 426,01 | 1 953,87 | **6,380** |


![Łączne koszty scenariuszy](figures/pl/01-total-costs.png)

Wyniki są **szacunkami kosztów zależnymi od przyjętych założeń**. Scenariusze różnią się zakresem i czasem realizacji. Porównywalność funkcjonalna z OSM wymagałaby osobnej weryfikacji. Szczegółowe liczebności kategorii nie zostały potwierdzone w pełnym audycie pliku Planet PBF. Stawki jednostkowe i część liczebności pozostają oszacowaniami. [Raport pokazuje wpływ głównych założeń na wynik](raport.md#11-analiza-wrażliwości).

## Wykresy

![Odtworzenie początkowe i utrzymanie](figures/pl/02-project-stages.png)

![Koszt utrzymania w kolejnych latach](figures/pl/03-annual-maintenance.png)

![Koszt zobrazowań](figures/pl/04-satellite-imagery.png)

![Wrażliwość kosztów prac terenowych](figures/pl/07-fieldwork-sensitivity.png)

Pozostałe wykresy: [przyrost danych](figures/pl/05-database-growth.png), [koszty kategorii](figures/pl/06-data-categories.png). Każdy wykres jest dostępny również w wektorowym formacie SVG.

## Struktura repozytorium

```text
.
├── README.md                      # Informacje o projekcie i wyniki
├── raport.md                     # Raport polski
├── report.md                     # English report
├── README.pl.md / README.en.md   # Opisy w obu językach
├── data/
│   ├── parameters.json           # Wszystkie parametry liczbowe i założenia
│   ├── sources.csv               # Rejestr źródeł i ich ograniczeń
│   └── taxonomy.csv              # Klasyfikacja głównych tagów infrastruktury
├── src/model.py                  # Model kosztowy
├── scripts/
│   ├── build.py                  # Tabele, dane wynikowe, wykresy, raport
│   └── audit_planet.py           # Opcjonalne zliczenie na Planet PBF
├── results/                      # CSV i JSON wygenerowane z modelu
├── figures/pl/, figures/en/      # Wykresy PNG i SVG według języka
├── report/                       # Szablony Markdown w obu językach
└── tests/                        # Testy spójności obliczeń
```

## Jak odtworzyć wyniki

Wymagany jest **Python 3.11+**. Repozytorium zawiera gotowe wyniki; instalacja służy wyłącznie ich ponownemu wyliczeniu.

```bash
python -m pip install -r requirements.txt
python scripts/build.py --lang all
python -m unittest discover -s tests -v
```

Pełne uruchomienie generatora odtwarza `results/results.json`, trzy tabele CSV, siedem wykresów w obu językach w formatach PNG i SVG oraz oba raporty i wszystkie trzy pliki README. Opcje `--lang pl` i `--lang en` ograniczają generację raportu, wykresów i opisu językowego do wskazanej wersji. Wyniki wspólne i główny `README.md` są odświeżane przy każdym uruchomieniu. Generator działa bez dostępu do sieci.

### Audyt klasyfikacji elementów OSM

W celu niezależnej kontroli liczebności kategorii można pobrać zgodny czasowo plik Planet PBF i uruchomić opcjonalny skrypt korzystający z `pyosmium`:

```bash
python -m pip install osmium
python scripts/audit_planet.py --pbf /sciezka/planet.osm.pbf --out results/planet_audit.json
```

Skrypt przypisuje każdy oznaczony element OSM do jednej kategorii według jawnej reguły pierwszeństwa. **Dane z audytu nie zostały automatycznie wprowadzone do modelu bazowego**; po ich uzyskaniu należy sprawdzić zgodność definicji kategorii i zaktualizować [`data/parameters.json`](data/parameters.json). W pełnej klasyfikacji nadal trzeba rozróżnić pojedyncze elementy OSM od obiektów fizycznych reprezentowanych przez relacje i części geometrii.

## Metodologia w skrócie

- Podstawowa metoda: **bottom-up** według kategorii danych, scenariuszy i faz.
- Okres początkowego odtwarzania: **4 / 6 / 8 lat**, a następnie **5 lat utrzymania**.
- Zdjęcia satelitarne: dla całej powierzchni lądów, z różnymi rozdzielczościami; aktualizacja selektywna.
- Weryfikacja terenowa: **2,57 EUR za operację** po przeliczeniu stawki projektu U.S. Census Bureau na ceny z 2026 r. i na euro.
- Wskaźniki kompletności i kosztów jednostkowych: **jawne założenia eksperckie**, jeśli nie są mierzone w źródłach.
- Raport i wykresy podają wyniki w **EUR w stałych cenach z 2026 r.** bez prognozy inflacji i dyskontowania. Wyniki przeliczono po kursie EBC z 30 listopada 2026 r. wynoszącym 1,0894 USD za euro. Pliki CSV i JSON zapisują bazowe obliczenia modelu w USD. [Kursy referencyjne EBC](https://www.ecb.europa.eu/stats/exchange/eurofxref/shared/pdf/2026/11/20261130.pdf).
- Kontrola wyników: dodatkowe porównania z kosztami mapowania dróg i inwentaryzacji nieruchomości; **nie są zamiennikiem ani potwierdzeniem głównej wyceny**.

## Licencje i kontakt

Raport, dokumentacja, dane modelowe i wykresy: **[CC BY 4.0](LICENSE.md)**. Kod źródłowy: **[MIT](LICENSE-CODE.md)**. O ile wyraźnie nie wskazano inaczej, wykorzystane statystyki i zewnętrzne źródła zachowują własne warunki publikacji.

**Autor:** Włodzimierz Bartczak · **Kontakt:** wlodzimierz.bartczak@openstreetmap.pl


## Wykorzystanie AI

Opracowanie przygotował **Włodzimierz Bartczak przy wsparciu ChatGPT (OpenAI, GPT-6) oraz [GLM-5.3](https://www.cloudferro.com/products/managed-genai-services/) za pośrednictwem usługi CloudFerro Sherlock**. Pomoc AI obejmowała analizę źródeł, metodologię, redakcję, przygotowanie kodu, tabel i wykresów. Autor odpowiada za interpretację, weryfikację źródeł i publikowaną treść. Materiał wygenerowany przez AI nie jest niezależnym źródłem dowodowym, a użycie tych narzędzi nie oznacza zatwierdzenia wyników przez OpenAI, Z.ai ani CloudFerro. Szczegóły: [rozdział 17 raportu](raport.md).
