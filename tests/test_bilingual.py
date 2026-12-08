"""Checks that both language variants stay synchronized and publishable."""
import csv
import hashlib
import json
import re
import sys
import unittest
from pathlib import Path
from xml.etree import ElementTree

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT / "src"))
sys.path.insert(0,str(ROOT / "scripts"))
from model import SCENARIOS, load, model
from build import FIGURE_NAMES, driver_sensitivity, figure_revision, integer, number


class BilingualRepositoryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.params = load()
        cls.results = model(cls.params)

    def test_same_baseline_results_in_both_languages(self):
        pl = (ROOT / 'raport.md').read_text(encoding='utf-8')
        en = (ROOT / 'report.md').read_text(encoding='utf-8')
        for key in SCENARIOS:
            total = self.results['scenarios'][key]['grand_total']
            expected_eur = total / 1.0894 / 1e9
            self.assertIn(f'{number(expected_eur, 3, "pl")} mld EUR', pl)
            self.assertIn(f'EUR {number(expected_eur, 3, "en")} billion', en)

    def test_infrastructure_table_covers_taxonomy_and_counts_in_both_languages(self):
        population = load()["population"]
        counts = dict(population["infra_tag_subset"])
        for extension_counts in population.get("infra_tag_extension", {}).values():
            counts.update(extension_counts)

        with (ROOT / "data" / "taxonomy.csv").open(newline="", encoding="utf-8") as stream:
            inventory = {
                f"{row['key']}={row['value']}": row
                for row in csv.DictReader(stream)
                if row["category"] == "infrastructure"
            }
        self.assertLessEqual(counts.keys(), inventory.keys())

        for lang, filename in (("pl", "raport.md"), ("en", "report.md")):
            text = (ROOT / filename).read_text(encoding="utf-8")
            section = text.split("### 3.1.1.", 1)[1].split("### 3.2.", 1)[0]
            for tag, row in inventory.items():
                count = integer(counts[tag], lang) if tag in counts else "-"
                description = row[f"description_{lang}"]
                self.assertTrue(description)
                self.assertIn(f"| `{tag}` | {description} | {count} |", section)

    def test_ai_statement_and_responsibility_in_both_reports(self):
        en = (ROOT / 'report.md').read_text(encoding='utf-8')
        pl = (ROOT / 'raport.md').read_text(encoding='utf-8')
        self.assertIn('## 17. AI Assistance and Author Responsibility',en)
        self.assertIn('## 17. Wykorzystanie sztucznej inteligencji i odpowiedzialność autora',pl)
        for content in [en,pl]:
            self.assertIn('GPT-6',content)
            self.assertIn('OpenAI',content)
            self.assertIn('GLM-5.3',content)
            self.assertIn('CloudFerro Sherlock',content)
            self.assertIn('Z.ai',content)
            self.assertIn('Włodzimierz Bartczak',content)
        self.assertIn('responsible',en)
        self.assertIn('odpowiada',pl)

    def test_templates_have_identical_variable_sets(self):
        def keys(path):
            return set(re.findall(r'\{\{([A-Z_]+)\}\}',path.read_text(encoding='utf-8')))
        self.assertEqual(keys(ROOT/'report/report.template.md'),keys(ROOT/'report/raport.template.md'))

    def test_translation_tracks_polish_source(self):
        source = (ROOT / 'report/raport.template.md').read_text(encoding='utf-8')
        translation = (ROOT / 'report/report.template.md').read_text(encoding='utf-8')
        digest = hashlib.sha256(source.encode('utf-8')).hexdigest()
        marker = re.search(r'<!-- Polish source SHA-256: ([0-9a-f]{64}) -->', translation)
        self.assertIsNotNone(marker, 'Missing Polish source revision in the English template')
        self.assertEqual(
            marker.group(1), digest,
            'Translate the changes in the Polish template before updating the recorded revision.',
        )

    def test_all_figures_are_localized_and_embedded(self):
        for lang,filename in (('en','report.md'),('pl','raport.md')):
            text = (ROOT/filename).read_text(encoding='utf-8')
            images = re.findall(r'!\[[^]]*\]\((figures/[^)]+\.png)\)',text)
            self.assertEqual(len(images),7)
            self.assertEqual(len(set(images)),7)
            for stem in FIGURE_NAMES:
                for extension in ['png','svg']:
                    obj = ROOT/'figures'/lang/f'{stem}.{extension}'
                    self.assertTrue(obj.is_file(),f'Missing {obj}')
                    self.assertGreater(obj.stat().st_size,1000)
                self.assertIn(f'(figures/{lang}/{stem}.png)',text)
            self.assertFalse(any(f'figures/{other}/' in ref for ref in images for other in ['en','pl'] if other!=lang))

    def test_svg_labels_are_translated(self):
        en=(ROOT/'figures/en/05-database-growth.svg').read_text(encoding='utf-8')
        pl=(ROOT/'figures/pl/05-database-growth.svg').read_text(encoding='utf-8')
        self.assertIn('Low',en)
        self.assertIn('Reference',en)
        self.assertNotIn('Niski',en)
        self.assertIn('Niski',pl)
        self.assertIn('Referencyjny',pl)

        for stem in FIGURE_NAMES:
            if stem == '05-database-growth':
                continue
            polish_chart = (ROOT / 'figures/pl' / f'{stem}.svg').read_text(encoding='utf-8')
            english_chart = (ROOT / 'figures/en' / f'{stem}.svg').read_text(encoding='utf-8')
            self.assertIn('EUR', polish_chart, stem)
            self.assertIn('EUR', english_chart, stem)

    def test_published_figures_match_current_inputs(self):
        description = ".//{http://purl.org/dc/elements/1.1/}description"
        for lang in ("pl", "en"):
            expected = figure_revision(self.params, lang)
            for stem in FIGURE_NAMES:
                root = ROOT / "figures" / lang / stem
                with Image.open(root.with_suffix(".png")) as png:
                    self.assertEqual(png.info.get("Description"), expected, f"Regenerate {root}.png")
                svg = ElementTree.parse(root.with_suffix(".svg"))
                self.assertEqual(svg.findtext(description), expected, f"Regenerate {root}.svg")

    def test_generated_markdown_links_resolve_locally(self):
        for file in ['README.md','README.en.md','README.pl.md','raport.md','report.md']:
            text=(ROOT/file).read_text(encoding='utf-8')
            for target in re.findall(r'\[[^]]*\]\(([^)]+)\)',text):
                if '://' in target or target.startswith('#') or target.startswith('mailto:'):
                    continue
                path=target.split('#',1)[0].split('?',1)[0]
                if path:
                    self.assertTrue((ROOT/path).exists(),f'Broken local link in {file}: {target}')

    def test_rendered_files_have_no_unresolved_placeholders(self):
        for file in ['README.md','README.en.md','README.pl.md','raport.md','report.md']:
            text=(ROOT/file).read_text(encoding='utf-8')
            self.assertNotRegex(text,r'\{\{[A-Z_]+\}\}')

    def test_machine_readable_summary_agrees_with_model(self):
        with (ROOT/'results/summary.csv').open(encoding='utf-8',newline='') as stream:
            found={row['scenario']:row for row in csv.DictReader(stream)}
        self.assertEqual(set(found),set(SCENARIOS))
        for key in SCENARIOS:
            scenario = self.results["scenarios"][key]
            row = found[key]
            self.assertEqual(int(row["creation_years"]), scenario["years_creation"])
            for column, result in (
                ("initial_usd", "initial_total"),
                ("maintenance_5y_usd", "maintenance_total"),
                ("grand_usd", "grand_total"),
                ("field_total_usd", "field_total"),
                ("satellite_total_usd", "satellite_total"),
            ):
                self.assertAlmostEqual(float(row[column]), scenario[result], delta=.01)

    def test_published_annual_csv_agrees_with_model(self):
        with (ROOT / "results/maintenance_by_year.csv").open(encoding="utf-8", newline="") as stream:
            found = list(csv.DictReader(stream))
        expected = [(key, row) for key in SCENARIOS for row in self.results["scenarios"][key]["annual"]]
        self.assertEqual(len(found), len(expected))
        for published, (scenario, computed) in zip(found, expected):
            self.assertEqual(published["scenario"], scenario)
            self.assertEqual(int(published["year"]), computed["year"])
            for key, value in computed.items():
                if key != "year":
                    self.assertAlmostEqual(float(published[f"{key}_usd"]), value, delta=.01)

    def test_published_results_json_agrees_with_model(self):
        stored = json.loads((ROOT / "results/results.json").read_text(encoding="utf-8"))

        def verify(actual, expected, path):
            if isinstance(expected, dict):
                self.assertEqual(actual.keys(), expected.keys(), path)
                for key, value in expected.items():
                    verify(actual[key], value, f"{path}.{key}")
            elif isinstance(expected, list):
                self.assertEqual(len(actual), len(expected), path)
                for index, value in enumerate(expected):
                    verify(actual[index], value, f"{path}[{index}]")
            elif isinstance(expected, float):
                self.assertAlmostEqual(actual, expected, delta=.0001, msg=path)
            else:
                self.assertEqual(actual, expected, path)

        verify(stored, self.results, "results")

    def test_sensitivity_csv_agrees_with_model(self):
        with (ROOT/'results/sensitivity.csv').open(encoding='utf-8',newline='') as stream:
            found={row['variant']:row for row in csv.DictReader(stream)}
        expected=driver_sensitivity(load())
        self.assertEqual(set(found),{name for name,_,_ in expected})
        for name,total,delta in expected:
            self.assertAlmostEqual(float(found[name]['reference_total_usd']),total,delta=.01)
            self.assertAlmostEqual(float(found[name]['change_usd']),delta,delta=.01)


if __name__ == '__main__':
    unittest.main()
