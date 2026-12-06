#!/usr/bin/env python3
"""Rebuild bilingual OSM report, charts and machine-readable cost outputs.

Usage:
    python scripts/build.py                 # both languages (default)
    python scripts/build.py --lang all
    python scripts/build.py --lang en
    python scripts/build.py --lang pl

The cost model is language-independent and its results are shared between the reports.
"""
from __future__ import annotations

import argparse
import copy
import csv
import hashlib
import inspect
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from model import CATEGORIES, SCENARIOS, audit, load, model

USD_PER_EUR = 1.0894  # ECB reference rate, 30 November 2026.
COLORS = {"low": "#4477aa", "reference": "#3c927e", "high": "#be744f"}
FIGURE_NAMES = (
    "01-total-costs", "02-project-stages", "03-annual-maintenance",
    "04-satellite-imagery", "05-database-growth", "06-data-categories",
    "07-fieldwork-sensitivity",
)
LEGACY_PL_FIGURES = {
    "01-koszty-laczne": "01-total-costs",
    "02-etapy": "02-project-stages",
    "03-utrzymanie-roczne": "03-annual-maintenance",
    "04-zobrazowania": "04-satellite-imagery",
    "05-przyrost-bazy": "05-database-growth",
    "06-dane-kategorie": "06-data-categories",
    "07-wrazliwosc-teren": "07-fieldwork-sensitivity",
}
I18N = {
    "pl": {
        "scenarios": {"low": "Niski", "reference": "Referencyjny", "high": "Wysoki"},
        "categories": {
            "buildings": "Budynki", "roads": "Drogi", "poi": "POI",
            "infrastructure": "Mała infrastruktura",
            "other_ways": "Pozostałe linie i obszary", "other_nodes": "Pozostałe punkty",
        },
        "total_cost_title": "Łączny koszt odtworzenia i pięciu lat utrzymania",
        "creation_and_updates": "Tworzenie i aktualizacja danych",
        "satellite": "Zobrazowania satelitarne", "software": "Oprogramowanie",
        "technical": "Infrastruktura i eksploatacja",
        "billion_2026": "mld EUR w stałych cenach 2026 r.",
        "billion_short": "mld",
        "two_stages": "Rozdzielenie dwóch etapów przedsięwzięcia",
        "initial": "Odtworzenie początkowe", "five_years": "Utrzymanie przez 5 lat",
        "billion_axis": "mld EUR",
        "annual_title": "Koszty utrzymania w kolejnych pięciu latach",
        "annual_axis": "mln EUR / rok", "year_post": "Rok po zakończeniu odtworzenia",
        "satellite_title": "Zakup początkowych zobrazowań satelitarnych",
        "areas": ["Miejskie", "Podmiejskie i wiejskie", "Słabo zaludnione"],
        "million_axis": "mln EUR",
        "growth_title": "Modelowy przyrost wielkości każdej z baz",
        "growth_year": "Lata od zakończenia odtwarzania",
        "growth_index": "Indeks: początek = 100",
        "category_title": "Koszt początkowego pozyskania danych według kategorii",
        "category_short": ["Budynki", "Drogi", "POI", "Mała\ninfrastr.", "Inne linie\ni obszary", "Inne punkty"],
        "sensitivity_title": "Wrażliwość kosztów prac terenowych - scenariusz wysoki",
        "sensitivity_axis": "mln EUR; stawka stała: {rate} EUR/operację",
        "sensitivity_labels": ["−25% operacji", "Baza", "+25% operacji"],
        "summary_header": "| Scenariusz | Odtworzenie [mln EUR] | Pięć lat utrzymania [mln EUR] | Łącznie [mld EUR] |\n|---|---:|---:|---:|\n",
        "breakdown_header": "| Pozycja [mln EUR] | Niski | Referencyjny | Wysoki |\n|---|---:|---:|---:|\n",
        "breakdown_positions": [
            ("Zdalne pozyskanie danych", "remote_data"),
            ("Weryfikacja terenowa", "field_verification"),
            ("Identyfikacja nowych obiektów w terenie", "field_discovery"),
            ("Początkowy zakup zobrazowań", "satellite_initial"),
            ("Aktualizacje danych w trakcie budowy", "prelaunch_data_refresh"),
            ("Nowe zobrazowania w trakcie budowy", "prelaunch_satellite_refresh"),
            ("Oprogramowanie", "software"),
            ("Infrastruktura pierwszego etapu", "creation_infrastructure"),
        ],
        "initial_total": "**Łączny koszt odtworzenia**",
        "annual_header": "| Rok | Niski [mln EUR] | Referencyjny [mln EUR] | Wysoki [mln EUR] |\n|---:|---:|---:|---:|\n",
        "categories_header": "| Kategoria | Liczba jednostek | Niski [EUR/jedn.] | Referencyjny [EUR/jedn.] | Wysoki [EUR/jedn.] |\n|---|---:|---:|---:|---:|\n",
        "work_estimate_header": "| Kategoria | Czas [s/jedn.], niski / referencyjny / wysoki | Niski [EUR/jedn.] | Referencyjny [EUR/jedn.] | Wysoki [EUR/jedn.] |\n|---|---:|---:|---:|---:|\n",
        "satellite_header": "| Typ obszaru | Powierzchnia [mln km²] | Wielkość piksela do wyceny pojemności [m] | Zobrazowania archiwalne [EUR/km²] | Koszt [mln EUR] |\n|---|---:|---:|---:|---:|\n",
        "area_labels": {"urban": "Miejski", "suburban_rural": "Podmiejski i wiejski", "sparse": "Słabo zaludniony"},
        "field_header": "| Kategoria | Obiekty do weryfikacji | Dodatkowe obiekty do pozyskania | Stawka [EUR/operację] |\n|---|---:|---:|---:|\n",
        "sensitivity_header": "| Liczba operacji terenowych | Koszt prac terenowych [mln EUR] | Zmiana względem wartości bazowej [mln EUR] |\n|---|---:|---:|\n",
        "sensitivity_rows": [("25% mniej", .75), ("Liczba bazowa", 1), ("25% więcej", 1.25)],
        "parts_header": "| Scenariusz | Pozyskanie i aktualizacja danych [mln EUR] | Zobrazowania [mln EUR] | Oprogramowanie [mln EUR] | Infrastruktura [mln EUR] |\n|---|---:|---:|---:|---:|\n",
        "software_additions_header": "| Scenariusz | Automatyzacja serwerów [osobomiesiące] | Koszt [mln EUR] | Narzędzia moderacji [osobomiesiące] | Koszt [mln EUR] | Całe oprogramowanie [mln EUR] |\n|---|---:|---:|---:|---:|---:|\n",
    },
    "en": {
        "scenarios": {"low": "Low", "reference": "Reference", "high": "High"},
        "categories": {
            "buildings": "Buildings", "roads": "Roads", "poi": "POIs",
            "infrastructure": "Small infrastructure",
            "other_ways": "Other lines and areas", "other_nodes": "Other point features",
        },
        "total_cost_title": "Total recreation and five-year maintenance costs",
        "creation_and_updates": "Data creation and updates",
        "satellite": "Satellite imagery", "software": "Software",
        "technical": "Technical infrastructure and operations",
        "billion_2026": "billion EUR (constant 2026 prices)",
        "billion_short": "bn",
        "two_stages": "Initial recreation and subsequent maintenance",
        "initial": "Initial recreation", "five_years": "Five-year maintenance",
        "billion_axis": "billion EUR",
        "annual_title": "Annual maintenance expenditure",
        "annual_axis": "million EUR / year", "year_post": "Year after initial recreation",
        "satellite_title": "Initial satellite imagery acquisition costs",
        "areas": ["Urban", "Suburban and rural", "Sparsely populated"],
        "million_axis": "million EUR",
        "growth_title": "Projected relative size of each database",
        "growth_year": "Years after initial recreation",
        "growth_index": "Index: initial size = 100",
        "category_title": "Initial data creation costs by category",
        "category_short": ["Buildings", "Roads", "POIs", "Small\ninfrastructure", "Other lines\nand areas", "Other points"],
        "sensitivity_title": "Fieldwork cost sensitivity - high-effort scenario",
        "sensitivity_axis": "million EUR; fixed rate: EUR {rate} per operation",
        "sensitivity_labels": ["−25% operations", "Baseline", "+25% operations"],
        "summary_header": "| Scenario | Initial recreation [million EUR] | Five-year maintenance [million EUR] | Total [billion EUR] |\n|---|---:|---:|---:|\n",
        "breakdown_header": "| Cost component [million EUR] | Low | Reference | High |\n|---|---:|---:|---:|\n",
        "breakdown_positions": [
            ("Remote data collection", "remote_data"),
            ("Field verification", "field_verification"),
            ("Identification of new features in the field", "field_discovery"),
            ("Initial imagery purchase", "satellite_initial"),
            ("Data refresh during construction", "prelaunch_data_refresh"),
            ("Imagery refresh during construction", "prelaunch_satellite_refresh"),
            ("Software development", "software"),
            ("Initial-stage infrastructure", "creation_infrastructure"),
        ],
        "initial_total": "**Initial recreation total**",
        "annual_header": "| Year | Low [million EUR] | Reference [million EUR] | High [million EUR] |\n|---:|---:|---:|---:|\n",
        "categories_header": "| Category | Number of units | Low [EUR/unit] | Reference [EUR/unit] | High [EUR/unit] |\n|---|---:|---:|---:|---:|\n",
        "work_estimate_header": "| Category | Time [s/unit], low / reference / high | Low [EUR/unit] | Reference [EUR/unit] | High [EUR/unit] |\n|---|---:|---:|---:|---:|\n",
        "satellite_header": "| Area type | Area [million km²] | Pixel size for storage estimate [m] | Archive imagery [EUR/km²] | Cost [million EUR] |\n|---|---:|---:|---:|---:|\n",
        "area_labels": {"urban": "Urban", "suburban_rural": "Suburban and rural", "sparse": "Sparsely populated"},
        "field_header": "| Category | Features to verify | Additional features to collect | Rate [EUR/operation] |\n|---|---:|---:|---:|\n",
        "sensitivity_header": "| Number of field operations | Fieldwork cost [million EUR] | Change from baseline [million EUR] |\n|---|---:|---:|\n",
        "sensitivity_rows": [("25% fewer", .75), ("Baseline count", 1), ("25% more", 1.25)],
        "parts_header": "| Scenario | Data collection and updates [million EUR] | Imagery [million EUR] | Software [million EUR] | Infrastructure [million EUR] |\n|---|---:|---:|---:|---:|\n",
        "software_additions_header": "| Scenario | Server automation [person-months] | Cost [million EUR] | Moderation tools [person-months] | Cost [million EUR] | All software [million EUR] |\n|---|---:|---:|---:|---:|---:|\n",
    },
}


def number(value: float, digits: int, lang: str) -> str:
    string = f"{value:,.{digits}f}"
    if lang == "pl":
        return string.replace(",", "\u00a0").replace(".", ",")
    return string


def euros(value_usd: float) -> float:
    return value_usd / USD_PER_EUR


def currency_unit(value: float, lang: str) -> str:
    return number(euros(value), 2, lang)


def currency_m(value: float, lang: str, digits: int = 2) -> str:
    return number(euros(value) / 1e6, digits, lang)


def currency_b(value: float, lang: str) -> str:
    return number(euros(value) / 1e9, 3, lang)


def integer(value: float, lang: str) -> str:
    return number(value, 0, lang)


def initial_category_cost(scenario: dict, category: str) -> float:
    return (
        scenario["creation_cost_by_category"][category]
        + scenario["field_verification_initial_by_category"][category]
        + scenario["field_discovery_initial_by_category"][category]
    )


def csv_out(path: Path, header: list, rows: list) -> None:
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(header)
        writer.writerows(rows)


def figure_revision(params: dict, lang: str) -> str:
    """Track figure inputs without comparing renderer-dependent file bytes."""
    plot_inputs = {
        "params": params,
        "labels": I18N[lang],
        "files": FIGURE_NAMES,
        "colors": COLORS,
        "usd_per_eur": USD_PER_EUR,
    }
    recipe = (
        Path(inspect.getfile(model)).read_text(encoding="utf-8"),
        *(inspect.getsource(function) for function in (plots, number, euros, currency_unit, initial_category_cost)),
    )
    payload = json.dumps([plot_inputs, recipe], sort_keys=True, ensure_ascii=False)
    return "Report figure inputs SHA-256: " + hashlib.sha256(payload.encode("utf-8")).hexdigest()


def plots(data: dict, lang: str, revision: str) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np

    t = I18N[lang]
    plt.rcParams.update({
        "font.family": "DejaVu Sans", "font.size": 10.5,
        "axes.titlesize": 13, "axes.labelsize": 10,
        "axes.spines.top": False, "axes.spines.right": False,
        "axes.grid": False, "svg.fonttype": "none",
        "svg.hashsalt": "osm-report-bilingual-2026", "savefig.dpi": 170,
    })
    folder = ROOT / "figures" / lang
    folder.mkdir(parents=True, exist_ok=True)

    def save(name: str, fig) -> None:
        fig.tight_layout(pad=2)
        metadata = {"Description": revision}
        fig.savefig(folder / f"{name}.png", dpi=170, bbox_inches="tight", facecolor="white", metadata=metadata)
        fig.savefig(folder / f"{name}.svg", format="svg", bbox_inches="tight", facecolor="white", metadata={"Date": data["meta"]["date"], **metadata})
        plt.close(fig)

    scenario_results = [data["scenarios"][key] for key in SCENARIOS]
    ticks = [t["scenarios"][key] for key in SCENARIOS]
    y = np.arange(3)

    fig, ax = plt.subplots(figsize=(11, 4.7))
    base = np.zeros(3)
    pieces = [
        (t["creation_and_updates"], lambda z: z["initial"]["remote_data"] + z["initial"]["field_verification"] + z["initial"]["field_discovery"] + z["initial"]["prelaunch_data_refresh"] + sum(v["new_remote"] + v["new_field"] + v["update_remote"] + v["update_field"] for v in z["annual"]), "#4e79a7"),
        (t["satellite"], lambda z: z["satellite_total"], "#f1ac51"),
        (t["software"], lambda z: z["initial"]["software"], "#81aa7b"),
        (t["technical"], lambda z: z["initial"]["creation_infrastructure"] + sum(v["infrastructure"] for v in z["annual"]), "#a386b4"),
    ]
    for label, fn, color in pieces:
        values = np.array([euros(fn(result)) / 1e9 for result in scenario_results])
        ax.barh(y, values, left=base, label=label, color=color, height=.57)
        base += values
    ax.set_yticks(y, ticks)
    ax.invert_yaxis()
    ax.set_xlabel(t["billion_2026"])
    ax.set_title(t["total_cost_title"])
    for i, total in enumerate(base):
        ax.text(total + .06, i, f"{number(total, 2, lang)} {t['billion_short']}", va="center", fontsize=11, fontweight="bold")
    ax.set_xlim(0, max(base) * 1.20)
    ax.legend(loc="lower center", bbox_to_anchor=(.5, -.35), ncol=2, frameon=False)
    save(FIGURE_NAMES[0], fig)

    fig, ax = plt.subplots(figsize=(9.5, 4.5))
    x = np.arange(3)
    w = .33
    creation = [euros(z["initial_total"]) / 1e9 for z in scenario_results]
    maintenance = [euros(z["maintenance_total"]) / 1e9 for z in scenario_results]
    bars1 = ax.bar(x - w/2, creation, w, color="#4e79a7", label=t["initial"])
    bars2 = ax.bar(x + w/2, maintenance, w, color="#f1ac51", label=t["five_years"])
    ax.set_xticks(x, ticks)
    ax.set_ylabel(t["billion_axis"])
    ax.set_title(t["two_stages"])
    for bars in (bars1, bars2):
        for b in bars:
            ax.text(b.get_x() + b.get_width()/2, b.get_height() + max(creation)*.014, number(b.get_height(), 2, lang), ha="center", fontsize=10)
    ax.set_ylim(0, max(creation)*1.22)
    ax.legend(frameon=False)
    save(FIGURE_NAMES[1], fig)

    fig, ax = plt.subplots(figsize=(9.5, 4.6))
    for key in SCENARIOS:
        vals = data["scenarios"][key]["annual"]
        ax.plot([v["year"] for v in vals], [euros(v["total"]) / 1e6 for v in vals], marker="o", linewidth=2.2, label=t["scenarios"][key], color=COLORS[key])
    ax.set_title(t["annual_title"])
    ax.set_ylabel(t["annual_axis"])
    ax.set_xlabel(t["year_post"])
    ax.set_xticks([1, 2, 3, 4, 5])
    ax.grid(axis="y", alpha=.17)
    ax.legend(frameon=False)
    save(FIGURE_NAMES[2], fig)

    areas = data["satellite_initial_by_area_usd"]
    fig, ax = plt.subplots(figsize=(9.0, 4.4))
    vals = [euros(areas[key]) / 1e6 for key in ("urban", "suburban_rural", "sparse")]
    bars = ax.bar(t["areas"], vals, color=["#4e79a7", "#7ea7bd", "#a6bbc9"], width=.55)
    for b in bars:
        ax.text(b.get_x()+b.get_width()/2, b.get_height()+7, number(b.get_height(), 1, lang), ha="center", fontsize=11)
    ax.set_title(t["satellite_title"])
    ax.set_ylabel(t["million_axis"])
    ax.set_ylim(0, max(vals)*1.22)
    save(FIGURE_NAMES[3], fig)

    fig, ax = plt.subplots(figsize=(9.5, 4.6))
    for key in SCENARIOS:
        growth = data["scenarios"][key]["growth"]
        ax.plot(list(range(6)), [100*(1+growth)**year for year in range(6)], marker="o", lw=2.2, label=t["scenarios"][key], color=COLORS[key])
    ax.set_title(t["growth_title"])
    ax.set_xlabel(t["growth_year"])
    ax.set_ylabel(t["growth_index"])
    ax.legend(frameon=False)
    ax.grid(axis="y", alpha=.17)
    save(FIGURE_NAMES[4], fig)

    fig, ax = plt.subplots(figsize=(10.5, 5.2))
    cats = list(CATEGORIES)
    x = np.arange(len(cats))
    w = .24
    for pos, key in enumerate(SCENARIOS):
        result = data["scenarios"][key]
        vals = [euros(initial_category_cost(result, category)) / 1e6 for category in cats]
        ax.bar(x + (pos-1)*w, vals, width=w, color=COLORS[key], label=t["scenarios"][key])
    ax.set_xticks(x, t["category_short"])
    ax.set_ylabel(t["million_axis"])
    ax.set_title(t["category_title"])
    ax.legend(frameon=False, ncol=3)
    save(FIGURE_NAMES[5], fig)

    field_total = data["scenarios"]["high"]["field_total"]
    fig, ax = plt.subplots(figsize=(8, 4.3))
    vars_ = [.75, 1, 1.25]
    vals = [euros(field_total * factor) / 1e6 for factor in vars_]
    bars = ax.bar(t["sensitivity_labels"], vals, color=["#acc4d5", "#4e79a7", "#acc4d5"], width=.55)
    for b in bars:
        ax.text(b.get_x()+b.get_width()/2, b.get_height()+3, number(b.get_height(), 1, lang), ha="center", fontsize=11)
    ax.set_title(t["sensitivity_title"])
    ax.set_ylabel(t["sensitivity_axis"].format(rate=currency_unit(data["field_cost_usd"], lang)))
    ax.set_ylim(0, max(vals)*1.22)
    save(FIGURE_NAMES[6], fig)


DRIVER_VARIANTS = (
    "unit_cost",
    "buildings",
    "buildings_minus_ten",
    "imagery",
    "growth_zero",
    "growth_twelve",
    "small_infra",
    "unit_cost_growth_eight",
)


def driver_sensitivity(params: dict) -> list[tuple[str, float, float]]:
    """Rerun the complete model for each reference-scenario sensitivity case."""
    baseline_model = model(params)
    baseline = baseline_model["scenarios"]["reference"]["grand_total"]
    rows = []
    for variant in DRIVER_VARIANTS:
        changed = copy.deepcopy(params)
        if variant in ("unit_cost", "unit_cost_growth_eight"):
            for category in CATEGORIES:
                changed["unit_cost_usd"]["reference"][category] *= 1.25
            if variant == "unit_cost_growth_eight":
                changed["scenarios"]["reference"]["growth"] = 0.08
        elif variant == "buildings":
            changed["population"]["buildings"] *= 1.25
        elif variant == "buildings_minus_ten":
            changed["population"]["buildings"] = round(changed["population"]["buildings"] * 0.9)
        elif variant == "imagery":
            for area in changed["areas"].values():
                area["archive_usd_km2"] *= 1.25
                area["tasking_usd_km2"] *= 1.25
        elif variant == "growth_zero":
            changed["scenarios"]["reference"]["growth"] = 0
        elif variant == "growth_twelve":
            changed["scenarios"]["reference"]["growth"] = 0.12
        elif variant == "small_infra":
            changed["population"]["infra_total_expert"] += baseline_model["counts"]["infrastructure"]
        total = model(changed)["scenarios"]["reference"]["grand_total"]
        rows.append((variant, total, total - baseline))
    return rows


def infrastructure_tag_table(params: dict, lang: str) -> str:
    population = params["population"]
    historical_date = params["meta"]["snapshot_infra_subsample"]
    extension_date = params["meta"].get("snapshot_infra_extension", "")[:10]
    source_categories = I18N[lang]["categories"]
    counts = {
        tag: (value, f"{historical_date} · {source_categories['poi']}")
        for tag, value in population["infra_tag_subset"].items()
    }
    for category, tags in population.get("infra_tag_extension", {}).items():
        source = f"{extension_date} · {source_categories[category]}"
        counts.update({tag: (value, source) for tag, value in tags.items()})

    with (ROOT / "data" / "taxonomy.csv").open(newline="", encoding="utf-8") as stream:
        descriptions = {
            f"{row['key']}={row['value']}": row[f"description_{lang}"]
            for row in csv.DictReader(stream)
            if row["category"] == "infrastructure"
        }

    header = (
        "| Tag OSM | Co oznacza | Wystąpienia | Ujęcie w modelu |"
        if lang == "pl" else
        "| OSM tag | Meaning | Occurrences | Treatment in the model |"
    )
    taxonomy_source = "Wykaz typów" if lang == "pl" else "Feature inventory"
    rows = [header, "|---|---|---:|---|"]
    for tag in dict.fromkeys((*counts, *descriptions)):
        count, source = counts.get(tag, (None, taxonomy_source))
        value = "-" if count is None else integer(count, lang)
        rows.append(f"| `{tag}` | {descriptions[tag]} | {value} | {source} |")
    return "\n".join(rows)


def generate_tables(data: dict, params: dict, lang: str) -> dict[str, str]:
    t = I18N[lang]
    sc = data["scenarios"]
    population = params["population"]

    without_extension = model({
        **params,
        "population": {**population, "infra_tag_extension": {}},
    })["scenarios"]
    extension_impact = (
        "| Scenariusz | Zmiana łącznego kosztu [mln EUR] |\n|---|---:|\n"
        if lang == "pl" else
        "| Scenario | Change in total cost [million EUR] |\n|---|---:|\n"
    )
    for key in SCENARIOS:
        delta = sc[key]["grand_total"] - without_extension[key]["grand_total"]
        extension_impact += f"| {t['scenarios'][key]} | {currency_m(delta, lang)} |\n"

    summary = t["summary_header"]
    for key in SCENARIOS:
        s = sc[key]
        summary += f"| {t['scenarios'][key]} | {currency_m(s['initial_total'],lang)} | {currency_m(s['maintenance_total'],lang)} | **{currency_b(s['grand_total'],lang)}** |\n"

    breakdown = t["breakdown_header"]
    for label, item in t["breakdown_positions"]:
        breakdown += "| " + label + " | " + " | ".join(currency_m(sc[key]["initial"][item],lang) for key in SCENARIOS) + " |\n"
    breakdown += "| " + t["initial_total"] + " | " + " | ".join("**" + currency_m(sc[key]["initial_total"],lang) + "**" for key in SCENARIOS) + " |\n"

    annual = t["annual_header"]
    for year in range(5):
        annual += f"| {year+1} | " + " | ".join(currency_m(sc[key]["annual"][year]["total"],lang) for key in SCENARIOS) + " |\n"

    cats = t["categories_header"]
    for key in CATEGORIES:
        cats += "| " + t["categories"][key] + " | " + integer(data["counts"][key],lang) + " | " + " | ".join(currency_unit(params["unit_cost_usd"][sk][key], lang) for sk in SCENARIOS) + " |\n"

    work_estimate = params["unit_cost_work_estimate"]
    work_table = t["work_estimate_header"]
    for key, times in work_estimate["seconds_per_unit"].items():
        seconds = " / ".join(integer(times[scenario], lang) for scenario in SCENARIOS)
        rates = [currency_unit(params["unit_cost_usd"][scenario][key], lang) for scenario in SCENARIOS]
        work_table += "| " + " | ".join([t["categories"][key], seconds, *rates]) + " |\n"

    sat = t["satellite_header"]
    for key in ("urban", "suburban_rural", "sparse"):
        x = params["areas"][key]
        sat += f"| {t['area_labels'][key]} | {number(data['areas_km2'][key]/1e6,2,lang)} | {number(x['gsd_m'],2,lang)} | {currency_unit(x['archive_usd_km2'], lang)} | {currency_m(data['satellite_initial_by_area_usd'][key],lang)} |\n"

    field = t["field_header"]
    high = params["scenarios"]["high"]
    for key in CATEGORIES:
        field += f"| {t['categories'][key]} | {number(100*high['field_verify'][key],1,lang)}% | {number(100*high['field_new'][key],1,lang)}% | {currency_unit(data['field_cost_usd'], lang)} |\n"

    sensitivity = t["sensitivity_header"]
    baseline = sc["high"]["field_total"]
    for label, factor in t["sensitivity_rows"]:
        sensitivity += f"| {label} | {currency_m(baseline*factor,lang)} | {currency_m(baseline*(factor-1),lang)} |\n"

    # One-at-a-time stress tests; no probabilities or confidence bounds.
    driver_labels = {
        "pl": [
            "Stawki zdalnego pozyskania danych +25%",
            "Liczba jednostek budynków +25%",
            "Liczba jednostek budynków −10%",
            "Ceny zobrazowań +25%",
            "Roczny przyrost 0% zamiast 6%",
            "Roczny przyrost 12% zamiast 6%",
            "Podwojenie liczby jednostek małej infrastruktury",
            "Stawki zdalnego pozyskania danych +25% i roczny przyrost 8% zamiast 6%",
        ],
        "en": [
            "Remote data collection rates +25%",
            "Number of building units +25%",
            "Number of building units −10%",
            "Imagery prices +25%",
            "Annual growth 0% instead of 6%",
            "Annual growth 12% instead of 6%",
            "Double the number of small infrastructure units",
            "Remote data collection rates +25% and annual growth 8% instead of 6%",
        ],
    }
    drivers = (
        "| Zmiana założenia | Łączny koszt [mld EUR] | Zmiana względem scenariusza referencyjnego [mln EUR] |\n|---|---:|---:|\n"
        if lang == "pl" else
        "| Changed assumption | Total cost [billion EUR] | Change from the reference scenario [million EUR] |\n|---|---:|---:|\n"
    )
    for (variant, changed_total, delta), label in zip(driver_sensitivity(params), driver_labels[lang]):
        drivers += f"| {label} | {currency_b(changed_total,lang)} | {currency_m(delta,lang)} |\n"

    parts = t["parts_header"]
    software_additions = t["software_additions_header"]
    research_costs = {}
    for key in SCENARIOS:
        s = sc[key]
        ir = s["initial"]
        label = t["scenarios"][key]
        img = s["satellite_total"]
        software = ir["software"]
        infra = ir["creation_infrastructure"] + sum(row["infrastructure"] for row in s["annual"])
        data_total = s["grand_total"] - img - software - infra
        parts += f"| {label} | {currency_m(data_total,lang)} | {currency_m(img,lang)} | {currency_m(software,lang)} | {currency_m(infra,lang)} |\n"
        research_costs[key] = {
            "DATA": currency_m(data_total, lang),
            "IMAGERY": currency_m(img, lang),
            "SOFTWARE": currency_m(software, lang),
            "INFRASTRUCTURE": currency_m(infra, lang),
            "INITIAL": currency_m(s["initial_total"], lang),
            "MAINTENANCE": currency_m(s["maintenance_total"], lang),
            "TOTAL": f"**{currency_m(s['grand_total'], lang)}**",
        }

        effort = params["scenarios"][key]["software_additions_person_months_expert"]
        costs = s["software_additions"]
        software_cells = [label]
        for component in ("server_automation", "moderation_tools"):
            software_cells += [integer(effort[component], lang), currency_m(costs[component], lang, digits=3)]
        software_cells.append(currency_m(software, lang, digits=3))
        software_additions += "| " + " | ".join(software_cells) + " |\n"

    research_values = {
        f"PB_COST_{row}": " | ".join(research_costs[key][row] for key in SCENARIOS)
        for row in research_costs["reference"]
    }
    # Section 13.1 reports GBP 539,067 and uses an illustrative USD 1.30 per pound.
    osmf_operating_cost_usd = 539_067 * 1.30
    for key in SCENARIOS:
        s = sc[key]
        buildings = initial_category_cost(s, "buildings")
        scenario_key = key.upper()
        research_values[f"BUILDING_INITIAL_{scenario_key}_M"] = currency_m(buildings, lang)
        research_values[f"CREATION_YEARS_{scenario_key}"] = integer(s["years_creation"], lang)
        research_values[f"MAINT_OSMF_RATIO_{scenario_key}"] = integer(s["annual"][0]["total"] / osmf_operating_cost_usd, lang)

    reference = sc["reference"]
    initial = reference["initial"]
    initial_acquisition = initial["remote_data"] + initial["field_verification"] + initial["field_discovery"]
    taginfo = population["taginfo_global_recorded"]
    untagged_nodes = taginfo["nodes"] - taginfo["tagged_nodes"]
    field_inputs = params["field"]

    def math_number(value: float, digits: int) -> str:
        return number(value, digits, lang).replace(",", "{,}") if lang == "pl" else number(value, digits, lang)

    field_formula = (
        rf"c_{{t,2026}}={math_number(field_inputs['cost_2019_usd'], 2)}"
        rf"\times\frac{{{math_number(field_inputs['cpi_2026_oct'], 3)}}}"
        rf"{{{math_number(field_inputs['cpi_2019_annual'], 3)}}}"
        rf"={math_number(data['field_cost_usd'], 2)}\ \mathrm{{USD}}."
    )
    return {
        **research_values,
        "TAGINFO_NODES": integer(taginfo["nodes"], lang),
        "TAGINFO_WAYS": integer(taginfo["ways"], lang),
        "TAGINFO_RELATIONS": integer(taginfo["relations"], lang),
        "TAGINFO_TAGGED_NODES": integer(taginfo["tagged_nodes"], lang),
        "TAGINFO_UNTAGGED_NODES": integer(untagged_nodes, lang),
        "TAGINFO_TAGGED_PCT": number(100 * taginfo["tagged_nodes"] / taginfo["nodes"], 2, lang),
        "TAGINFO_UNTAGGED_PCT": number(100 * untagged_nodes / taginfo["nodes"], 2, lang),
        "BUILDING_INITIAL_REFERENCE_SHARE": integer(100 * initial_category_cost(reference, "buildings") / initial_acquisition, lang),
        "COST_DELTA_REFERENCE_B": number(euros(sc["reference"]["grand_total"] - sc["low"]["grand_total"]) / 1e9, 2, lang),
        "COST_DELTA_HIGH_B": number(euros(sc["high"]["grand_total"] - sc["reference"]["grand_total"]) / 1e9, 2, lang),
        "SUMMARY": summary, "BREAKDOWN": breakdown, "ANNUAL": annual,
        "CATEGORIES": cats, "SATELLITE": sat, "FIELD": field,
        "UNIT_COST_WORK_TABLE": work_table,
        "MAPPING_HOURLY_WAGE": currency_unit(work_estimate["wage_usd_hour"], lang),
        "BUILDING_RATE_LOW": currency_unit(params["unit_cost_usd"]["low"]["buildings"], lang),
        "BUILDING_RATE_REF": currency_unit(params["unit_cost_usd"]["reference"]["buildings"], lang),
        "BUILDING_RATE_HIGH": currency_unit(params["unit_cost_usd"]["high"]["buildings"], lang),
        "REF_BUILDING_FIELD_VERIFY": number(100 * params["scenarios"]["reference"]["field_verify"]["buildings"], 1, lang),
        "REF_BUILDING_FIELD_NEW": number(100 * params["scenarios"]["reference"]["field_new"]["buildings"], 1, lang),
        "SENSITIVITY": sensitivity, "DRIVER_SENSITIVITY": drivers, "PARTS": parts,
        "SOFTWARE_ADDITIONS": software_additions,
        "LOW_B": currency_b(sc["low"]["grand_total"],lang),
        "REF_B": currency_b(sc["reference"]["grand_total"],lang),
        "HIGH_B": currency_b(sc["high"]["grand_total"],lang),
        "INFRA_OBS": integer(data["amenity_infrastructure_observed"],lang),
        "INFRA_BASE": integer(population["infra_total_expert"],lang),
        "INFRA_TOTAL": integer(data["counts"]["infrastructure"],lang),
        "INFRA_OTHER_EXPERT": integer(data["other_infrastructure_expert"], lang),
        "INFRA_EXTENSION_COUNT": integer(sum(data["infrastructure_tag_extension"].values()),lang),
        "INFRA_EXTENSION_POI": integer(data["infrastructure_tag_extension"]["poi"], lang),
        "INFRA_EXTENSION_OTHER_NODES": integer(data["infrastructure_tag_extension"]["other_nodes"], lang),
        "INFRA_TAGS": infrastructure_tag_table(params, lang),
        "INFRA_EXTENSION_IMPACT": extension_impact,
        "MAINT_FIRST_LOW_M": currency_m(sc["low"]["annual"][0]["total"], lang, digits=0),
        "MAINT_FIRST_REF_M": currency_m(sc["reference"]["annual"][0]["total"], lang, digits=0),
        "MAINT_FIRST_HIGH_M": currency_m(sc["high"]["annual"][0]["total"], lang, digits=0),
        "FIELD_RATE": currency_unit(data["field_cost_usd"], lang),
        "FIELD_FORMULA": field_formula,
        "SAT_INITIAL_M": currency_m(data["satellite_initial_usd"],lang),
        "WORLD_ROAD_MIN": currency_m(params["land_km2"]*params["control"]["pakistan_road_usd_per_km2_min"],lang),
        "WORLD_ROAD_MAX": currency_m(params["land_km2"]*params["control"]["pakistan_road_usd_per_km2_max"],lang),
        "WORLD_FREETOWN_M": currency_m(params["population"]["buildings"]*params["control"]["freetown_usd_per_property_reference"],lang),
    }


def replace_figures(raw: str, lang: str) -> str:
    """Change only Markdown paths, leaving other narrative references intact."""
    def repl(match: re.Match[str]) -> str:
        basename = match.group(1)
        stem, sep, ext = basename.rpartition(".")
        stem = LEGACY_PL_FIGURES.get(stem, stem)
        if stem not in FIGURE_NAMES or ext not in ("png", "svg"):
            raise ValueError(f"Unknown figure reference in {lang} template: {basename}")
        return f"(figures/{lang}/{stem}.{ext})"
    return re.sub(r"\(figures/([^)/]+\.(?:png|svg))\)", repl, raw)


def render(template: Path, output: Path, values: dict[str, str], lang: str) -> None:
    raw = template.read_text(encoding="utf-8")
    for key, value in values.items():
        raw = raw.replace("{{"+key+"}}", value)
    if "{{" in raw or "}}" in raw:
        raise ValueError(f"Unrendered placeholders in {template}")
    raw = replace_figures(raw, lang)
    if lang == "en":
        raw = raw.replace("saved in `figures/`", "saved in `figures/en/`")
    else:
        raw = raw.replace("zapisywane w `figures/`", "zapisywane w `figures/pl/`")
    output.write_text(raw, encoding="utf-8")


def build(languages: tuple[str, ...]) -> None:
    params = load()
    out = model(params)
    audit(out,params)
    (ROOT / "results").mkdir(exist_ok=True)
    (ROOT / "results" / "results.json").write_text(json.dumps(out,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    csv_out(ROOT / "results" / "summary.csv",
            ["scenario","creation_years","initial_usd","maintenance_5y_usd","grand_usd","field_total_usd","satellite_total_usd"],
            [[key,out["scenarios"][key]["years_creation"],out["scenarios"][key]["initial_total"],out["scenarios"][key]["maintenance_total"],out["scenarios"][key]["grand_total"],out["scenarios"][key]["field_total"],out["scenarios"][key]["satellite_total"]] for key in SCENARIOS])
    csv_out(ROOT / "results" / "maintenance_by_year.csv",
            ["scenario","year","new_remote_usd","new_field_usd","update_remote_usd","update_field_usd","satellite_refresh_usd","infrastructure_usd","total_usd"],
            [[key,row["year"],row["new_remote"],row["new_field"],row["update_remote"],row["update_field"],row["satellite_refresh"],row["infrastructure"],row["total"]] for key in SCENARIOS for row in out["scenarios"][key]["annual"]])

    csv_out(ROOT / "results" / "sensitivity.csv",
            ["variant", "reference_total_usd", "change_usd"],
            driver_sensitivity(params))

    for lang in languages:
        plots(out, lang, figure_revision(params, lang))
        values = generate_tables(out, params, lang)
        if lang == "en":
            render(ROOT/"report"/"report.template.md",ROOT/"report.md",values,lang)
            render(ROOT/"report"/"README.template.md",ROOT/"README.en.md",values,lang)
        else:
            render(ROOT/"report"/"raport.template.md",ROOT/"raport.md",values,lang)
            render(ROOT/"report"/"README.pl.template.md",ROOT/"README.pl.md",values,lang)
    root_values = generate_tables(out, params, "pl")
    render(ROOT / "report" / "README.index.template.md", ROOT / "README.md", root_values, "pl")
    print("\n".join(f"{key}: {currency_b(out['scenarios'][key]['grand_total'], 'en')} billion EUR" for key in SCENARIOS))
    print(f"Languages built: {', '.join(languages)}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lang", choices=("all","pl","en"), default="all",help="Language to generate; default: both")
    args = parser.parse_args()
    build(("pl","en") if args.lang == "all" else (args.lang,))
