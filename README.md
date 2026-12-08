# Ile kosztowałoby odtworzenie OpenStreetMap? / How Much Would It Cost to Recreate OpenStreetMap?

**Autor / Author:** Włodzimierz Bartczak\
**Data raportu / Report date:** 3 grudnia 2026 / 3 December 2026\
**Poziom cen / Price basis:** EUR w stałych cenach z 2026 r. / EUR at constant 2026 prices

## Przeczytaj raport / Read the report

| Polski tekst źródłowy | English translation |
|---|---|
| **[Pełny raport z wykresami](raport.md)** | **[Full report with charts](report.md)** |
| [Polski opis repozytorium](README.pl.md) | [English overview](README.en.md) |
| [Polskie wykresy](figures/pl/) | [English figures](figures/en/) |

Raport korzysta z **jednego zestawu parametrów, obliczeń i wyników**. Tekst Markdown i wszystkie siedem wykresów są dostępne po polsku i angielsku.

The report uses **one set of numerical inputs, calculations and results**. The Markdown text and all seven charts are available in Polish and English.

## Wyniki bazowe / Baseline estimates

| Scenariusz | Odtworzenie [mln EUR] | Pięć lat utrzymania [mln EUR] | Łącznie [mld EUR] |
|---|---:|---:|---:|
| Niski | 904,56 | 153,01 | **1,058** |
| Referencyjny | 2 389,25 | 754,08 | **3,143** |
| Wysoki | 4 426,01 | 1 953,87 | **6,380** |


Wyniki są warunkowymi kosztami modelowymi, a nie zweryfikowaną wyceną OSM ani cenami baz o jednakowej jakości. Scenariusze mają różny zakres i czas realizacji. Szczegółowych liczebności kategorii nie zweryfikowano na pełnym pliku Planet. Raport pokazuje wpływ głównych założeń na wynik.

These are conditional model costs, not an audited valuation of OpenStreetMap or prices for datasets of equal quality. The scenarios differ in scope and schedule. The detailed category counts have not been verified against the full Planet file. The report tests how the main assumptions affect the estimate.

## Generowanie obu wersji / Build and update

Zmiany treści wprowadza się w polskim szablonie i przenosi do tłumaczenia angielskiego. Po aktualizacji obu szablonów należy wygenerować oba raporty zgodnie z [instrukcją aktualizacji](CONTRIBUTING.md#updating-the-text--aktualizacja-tekstu).

Apply changes to the Polish source template and mirror them in the English translation. After updating both templates, regenerate both reports using the [contribution guide](CONTRIBUTING.md#updating-the-text--aktualizacja-tekstu).

```bash
python -m pip install -r requirements.txt

# Obie wersje / Both versions
python scripts/build.py --lang all

# Tylko polska wersja / Polish only
python scripts/build.py --lang pl

# Tylko angielska wersja / English only
python scripts/build.py --lang en

# Weryfikacja modelu / Verify model
python -m unittest discover -s tests -v
```

Generator działa bez dostępu do internetu. Wyniki bazowe w USD zapisuje w katalogu `results/`. Kwoty w raportach `raport.md` i `report.md` oraz na wykresach w `figures/pl/` i `figures/en/` podaje w EUR w stałych cenach z 2026 r. Szablony znajdują się w katalogu `report/`.

The builder runs offline and writes underlying results in USD to `results/`. The reports `raport.md` and `report.md` and the charts in `figures/pl/` and `figures/en/` give amounts in EUR at constant 2026 prices. The templates are in `report/`.

## Struktura repozytorium / Project contents

| Ścieżka / Path | Zawartość / Content |
|---|---|
| `raport.md`, `report.md` | Polski raport i angielskie tłumaczenie / Polish report and English translation |
| `figures/pl/`, `figures/en/` | Siedem wykresów w obu językach, PNG i SVG / Seven charts in both languages, PNG and SVG |
| `report/` | Szablony obu wersji / Templates for both versions |
| `data/parameters.json` | Wspólne parametry / Shared numerical assumptions |
| `data/sources.csv`, `data/taxonomy.csv` | Źródła i klasyfikacja / Sources and classification |
| `src/model.py`, `scripts/build.py` | Obliczenia i generowanie obu wersji / Calculations and bilingual build scripts |
| `results/` | Wspólne wyniki w CSV i JSON / Shared CSV and JSON outputs |
| `tests/`, `.github/workflows/` | Testy i automatyczna kontrola / Tests and automated checks |

## Wykorzystanie AI / AI assistance

Opracowanie przygotował Włodzimierz Bartczak przy wsparciu **ChatGPT (OpenAI, GPT-6)** oraz **[GLM-5.3](https://www.cloudferro.com/products/managed-genai-services/)**, udostępnianego przez usługę CloudFerro Sherlock. AI wspierała analizę źródeł, opracowanie metodologii, redakcję, kod, tabele i wykresy. Autor odpowiada za weryfikację źródeł i opublikowaną treść. Użycie tych narzędzi nie oznacza zatwierdzenia wyników przez OpenAI, Z.ai ani CloudFerro.

W raporcie opisano [zakres wykorzystania AI](raport.md#17-wykorzystanie-sztucznej-inteligencji-i-odpowiedzialność-autora).

Prepared by Włodzimierz Bartczak with assistance from **ChatGPT (OpenAI, GPT-6)** and **[GLM-5.3](https://www.cloudferro.com/products/managed-genai-services/)**, accessed through CloudFerro Sherlock. AI supported research, methodology, drafting, code, tables, and charts. The author is responsible for validating the sources and the published content. Use of these tools does not mean that OpenAI, Z.ai, or CloudFerro endorses the findings. See [the full statement on AI assistance](report.md#17-ai-assistance-and-author-responsibility).

## Licencja / License

Raport, wykresy, dokumentacja i dane modelowe są dostępne na licencji [CC BY 4.0](LICENSE.md), a kod źródłowy na licencji [MIT](LICENSE-CODE.md).

The report, figures, documentation and model data are available under [CC BY 4.0](LICENSE.md), and the source code under the [MIT license](LICENSE-CODE.md).

**Kontakt / Contact:** wlodzimierz.bartczak@openstreetmap.pl
