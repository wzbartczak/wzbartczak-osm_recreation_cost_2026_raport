# Publikacja na GitHubie / Publishing on GitHub

## Aktualizacja raportu / Updating the report

Polski szablon `report/raport.template.md` jest źródłem treści. Zmiany należy przenieść do angielskiego szablonu `report/report.template.md`, zapisać sumę SHA-256 źródła zgodnie z [instrukcją](CONTRIBUTING.md#updating-the-text--aktualizacja-tekstu), a następnie wygenerować i sprawdzić obie wersje.

The Polish template `report/raport.template.md` is the source. Mirror changes in the English template `report/report.template.md`, record the source SHA-256 as described in the [contribution guide](CONTRIBUTING.md#updating-the-text--aktualizacja-tekstu), then regenerate and verify both versions.

```bash
python -m pip install -r requirements.txt
python scripts/build.py --lang all
python -m unittest discover -s tests -v
```

[Główna strona projektu](README.md) prowadzi najpierw do [polskiego raportu](raport.md), a następnie do [angielskiego tłumaczenia](report.md). Każda wersja zawiera siedem wykresów. GitHub Actions uruchamia weryfikację przy wysłaniu zmian i zgłoszeniu pull requesta.

The [project homepage](README.md) links first to the [Polish report](raport.md), followed by the [English translation](report.md). Each version includes seven charts. GitHub Actions runs checks on pushes and pull requests.

## Pierwsza publikacja nowej kopii / Publishing a new copy

Poniższe polecenia służą do pierwszej publikacji kopii projektu bez skonfigurowanego repozytorium Git. Po wykonaniu poleceń utwórz na GitHubie puste repozytorium publiczne `osm-recreation-cost-2026`.

The commands below are for first-time publication of a copy without a configured Git repository. After running them, create an empty public GitHub repository named `osm-recreation-cost-2026`.

```bash
git init -b main
git add .
git commit -m "Publish bilingual OpenStreetMap recreation cost report"
```

Podłącz repozytorium zdalne i prześlij pliki. / Connect the remote repository and push the files.

```bash
git remote add origin https://github.com/YOUR_USERNAME/osm-recreation-cost-2026.git
git push -u origin main
```

GitHub CLI pozwala wykonać oba kroki jednym poleceniem po zalogowaniu. / Once authenticated, GitHub CLI can create the repository and push the files in one command.

```bash
gh repo create osm-recreation-cost-2026 --public --source=. --remote=origin --push
```
