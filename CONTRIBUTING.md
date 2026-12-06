# Contributions and Corrections / Wkład i poprawki

Proposed corrections can be submitted as GitHub Issues or Pull Requests after publication. Contributions may be submitted in Polish or English.

Poprawki można zgłaszać w GitHub Issues lub Pull Requests. Zgłoszenia są przyjmowane po polsku i angielsku.

## Updating the model / Aktualizacja modelu

1. Update `data/parameters.json` with the changed assumption and source.
2. Update `data/sources.csv` if the reference base changes.
3. For small infrastructure classification changes, document relevant changes to `data/taxonomy.csv`.
4. Rebuild both languages and check the tests:

```bash
python scripts/build.py --lang all
python -m unittest discover -s tests -v
```

5. Explain impacts on each scenario and its total. Distinguish documented measurements from expert assumptions.

Zmienione wartości w plikach danych wymagają jawnego wskazania źródła, rodzaju założenia i wpływu na wyniki. Obie wersje językowe powstają z tego samego modelu.

## Updating the text / Aktualizacja tekstu

The Polish template, `report/raport.template.md`, is the source for the report. Apply changes there and mirror them in `report/report.template.md`, keeping the English translation close to the Polish text. After translating, update the `Polish source SHA-256` comment in the English template to the value shown by the command below. Rebuild both reports and run the tests using the commands above.

Tekstem źródłowym jest polski szablon `report/raport.template.md`. Zmiany wprowadzaj w nim i przenoś do angielskiego szablonu `report/report.template.md` w możliwie wiernym tłumaczeniu. Po aktualizacji tłumaczenia wpisz do komentarza `Polish source SHA-256` w angielskim szablonie wartość z poniższego polecenia. Wygeneruj oba raporty i uruchom testy zgodnie z poleceniami powyżej.

```bash
python -c "from hashlib import sha256; from pathlib import Path; print(sha256(Path('report/raport.template.md').read_text(encoding='utf-8').encode('utf-8')).hexdigest())"
```

## Classification limits / Ograniczenia klasyfikacji

The model currently combines historical counters with expert estimates. It is not a verified partition of all OSM identifiers. `scripts/audit_planet.py` provides an optional category audit on an OSM Planet PBF file, but cannot independently establish whether distinct OSM elements represent distinct physical features.

Model łączy historyczne statystyki dotyczące wybranych tagów i oszacowania eksperckie; nie jest zweryfikowanym podziałem wszystkich identyfikatorów OSM. Audyt pliku Planet PBF stanowi dodatkowy etap weryfikacji.

## AI-assisted contributions / Wkład z udziałem AI

Substantive use of AI in revisions should be disclosed transparently. Human contributors remain responsible for source verification, the interpretation of results, and their published changes.

Znaczący udział AI przy przygotowaniu poprawek powinien być jawnie opisany. Odpowiedzialność za źródła i treść pozostaje po stronie autorów zmian.

See the [English disclosure](report.md#17-ai-assistance-and-author-responsibility) and [Polish disclosure](raport.md).
