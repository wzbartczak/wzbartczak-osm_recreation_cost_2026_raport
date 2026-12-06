"""Check that the measured software scope still supports model inputs."""

import csv
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from model import load, software_monthly_costs


class SoftwareAuditTests(unittest.TestCase):
    def test_scope_and_cocomo_inputs(self):
        with (ROOT / "data/software_repositories.csv").open(newline="", encoding="utf-8") as source:
            selected = list(csv.DictReader(source))
        with (ROOT / "results/software_audit_summary.csv").open(newline="", encoding="utf-8") as source:
            measured = list(csv.DictReader(source))
        params = load()

        self.assertEqual(len(selected), 20)
        self.assertEqual([row["repository"] for row in selected], [row["repository"] for row in measured])
        self.assertEqual(sum(int(row["github_language_bytes"]) for row in measured), 77_400_259)
        full_lines = sum(int(row["source_lines"]) for row in measured)
        self.assertEqual(full_lines, 1_473_993)

        for scenario, monthly in software_monthly_costs(params).items():
            lines = round(full_lines * 0.75) if scenario == "low" else full_lines
            person_months = 2.4 * (lines / 1_000) ** 1.05
            modeled = round(person_months * monthly / 1_000_000) * 1_000_000
            self.assertEqual(params["scenarios"][scenario]["software_usd"], modeled)


if __name__ == "__main__":
    unittest.main()
