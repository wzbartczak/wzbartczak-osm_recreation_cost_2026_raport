#!/usr/bin/env python3
"""Summarize the pinned current-code audit; no Git history is read."""

from __future__ import annotations

import csv
import json
import sys
from collections import defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from model import load, software_monthly_costs

RAW = ROOT / "results" / "software_audit_2026-12-01.json"
REPOS = ROOT / "data" / "software_repositories.csv"
SUMMARY = ROOT / "results" / "software_audit_summary.csv"
GROUPS = ROOT / "results" / "software_audit_groups.csv"

# scc also labels data and documentation lines as Code. These source/build
# languages are used for the COCOMO input; tests in those languages remain.
SOURCE_LANGUAGES = {
    "AWK", "Autoconf", "BASH", "Batch", "C", "C Header", "C++",
    "C++ Header", "CSS", "CMake", "CartoCSS", "CodeQL", "Dart",
    "Dockerfile", "Emacs Lisp", "Gemfile", "Go", "Go Template", "Gradle",
    "JSX", "Java", "JavaScript", "Kotlin", "Lua", "MSBuild", "Makefile",
    "Meson", "Objective C", "Perl", "Powershell", "Prolog",
    "Protocol Buffers", "Python", "Rakefile", "Ruby", "Ruby HTML", "SQL",
    "Sass", "Shell", "Swift", "TypeScript", "TypeScript Typings", "Vue",
    "m4",
}


def main() -> None:
    audit = json.loads(RAW.read_text(encoding="utf-8-sig"))
    with REPOS.open(newline="", encoding="utf-8") as source:
        expected = list(csv.DictReader(source))
    measured = {item["repository"]: item for item in audit["repositories"]}
    assert len(measured) == len(expected) == 20
    assert set(measured) == {item["repository"] for item in expected}

    rows = []
    groups = defaultdict(lambda: {"repositories": 0, "github_language_bytes": 0, "source_lines": 0})
    for spec in expected:
        item = measured[spec["repository"]]
        assert item["group"] == spec["group"]
        source_lines = sum(
            language["Code"] for language in item["scc_languages"]
            if language["Name"] in SOURCE_LANGUAGES
        )
        row = {
            "repository": item["repository"],
            "group": item["group"],
            "commit": item["commit"],
            "github_language_bytes": item["github_language_bytes"],
            "source_lines": source_lines,
        }
        rows.append(row)
        group = groups[item["group"]]
        group["repositories"] += 1
        group["github_language_bytes"] += item["github_language_bytes"]
        group["source_lines"] += source_lines

    with SUMMARY.open("w", newline="", encoding="utf-8") as target:
        writer = csv.DictWriter(target, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

    with GROUPS.open("w", newline="", encoding="utf-8") as target:
        writer = csv.DictWriter(
            target, fieldnames=("group", "repositories", "github_language_bytes", "source_lines")
        )
        writer.writeheader()
        writer.writerows({"group": name, **values} for name, values in groups.items())

    total_bytes = sum(row["github_language_bytes"] for row in rows)
    total_lines = sum(row["source_lines"] for row in rows)
    print(f"Repository count: {len(rows)}")
    print(f"GitHub language bytes: {total_bytes:,} ({total_bytes / 1e6:.3f} MB)")
    print(f"Source lines: {total_lines:,}")
    for name, monthly in software_monthly_costs(load()).items():
        count = round(total_lines * 0.75) if name == "low" else total_lines
        effort = 2.4 * (count / 1000) ** 1.05
        cost_m = effort * monthly / 1e6
        print(f"{name}: {count:,} lines, {effort:,.0f} person-months, USD {cost_m:.3f}m, model USD {cost_m:.0f}m")


if __name__ == "__main__":
    main()
