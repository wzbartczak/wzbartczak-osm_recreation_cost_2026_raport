"""Unit and invariance tests. Run: python -m unittest discover -s tests -v"""
import copy
import csv
from collections import defaultdict
from decimal import Decimal, ROUND_HALF_UP
import sys
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"src"))
sys.path.insert(0,str(ROOT/"scripts"))
from model import CATEGORIES,SCENARIOS,load,model,audit,software_monthly_costs
from audit_planet import classify,load_infrastructure_tags
from build import DRIVER_VARIANTS, driver_sensitivity

class ModelTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.params=load();cls.results=model(cls.params)
    def test_invariants(self):
        self.assertTrue(audit(self.results,self.params))
    def test_field_unit_source(self):
        self.assertEqual(self.results["field_cost_usd"],2.80)
    def test_field_unit_rate_can_change_with_cpi(self):
        changed = copy.deepcopy(self.params)
        changed["field"]["cpi_2026_oct"] = 340
        recalculated = model(changed)
        self.assertEqual(recalculated["field_cost_usd"], 2.82)
        self.assertGreater(
            recalculated["scenarios"]["reference"]["field_total"],
            self.results["scenarios"]["reference"]["field_total"],
        )
    def test_remote_unit_rates_match_documented_work_estimates(self):
        work = self.params["unit_cost_work_estimate"]
        hourly_wage = Decimal(str(work["wage_usd_hour"]))
        self.assertEqual(set(work["seconds_per_unit"]), set(CATEGORIES) - {"buildings"})
        for category, times in work["seconds_per_unit"].items():
            for scenario in SCENARIOS:
                with self.subTest(category=category, scenario=scenario):
                    cost = hourly_wage * Decimal(times[scenario]) / Decimal(3600)
                    expected = cost.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
                    actual = self.params["unit_cost_usd"][scenario][category]
                    self.assertEqual(Decimal(str(actual)), expected)
    def test_no_fieldwork_low(self):
        self.assertEqual(self.results["scenarios"]["low"]["field_total"],0)
    def test_maintenance_starts_after_creation(self):
        for name in SCENARIOS:
            self.assertEqual(len(self.results["scenarios"][name]["annual"]),5)
            self.assertGreater(self.results["scenarios"][name]["maintenance_total"],0)
    def test_reallocation_conserves_cost_units(self):
        p=self.params["population"]
        expected=p["buildings"]+p["roads"]+p["amenity_shop_sum"]+p["other_ways_proxy"]+p["other_nodes_proxy"]
        self.assertEqual(sum(self.results["counts"].values()),expected)
    def test_infrastructure_extension_reallocates_from_each_source_category(self):
        baseline_params = copy.deepcopy(self.params)
        extension = baseline_params["population"].pop("infra_tag_extension")
        baseline = model(baseline_params)["counts"]
        counts = self.results["counts"]
        taxonomy = load_infrastructure_tags()

        for category, tag_counts in extension.items():
            self.assertEqual(baseline[category] - counts[category], sum(tag_counts.values()))
            for tag in tag_counts:
                self.assertIn(tuple(tag.split("=", 1)), taxonomy)

        transferred = sum(sum(tag_counts.values()) for tag_counts in extension.values())
        self.assertEqual(counts["infrastructure"] - baseline["infrastructure"], transferred)
        for category in ("buildings", "roads", "other_ways"):
            self.assertEqual(counts[category], baseline[category])
    def test_cost_sums(self):
        for k in SCENARIOS:
            x=self.results["scenarios"][k]
            self.assertAlmostEqual(x["grand_total"],x["initial_total"]+x["maintenance_total"],delta=.001)
    def test_satellite_same_initial_all_scenarios(self):
        ss=[self.results["scenarios"][key]["initial"]["satellite_initial"] for key in SCENARIOS]
        self.assertEqual(len(set(ss)),1)
    def test_imagery_rates_match_published_offer_means(self):
        offers=defaultdict(list)
        with (ROOT/"data"/"imagery_quotes.csv").open(encoding="utf-8",newline="") as stream:
            for row in csv.DictReader(stream):
                offers[row["area"]].append(row)
                for kind in ("archive","tasking"):
                    native=Decimal(row[f"{kind}_native"])
                    rate=Decimal(row["usd_per_native"])
                    self.assertEqual(native*rate,Decimal(row[f"{kind}_usd_km2"]))
        self.assertEqual(set(offers),set(self.params["areas"]))
        cent=Decimal("0.01")
        for area,rows in offers.items():
            self.assertEqual(len(rows),len({row["vendor"] for row in rows}))
            self.assertGreaterEqual(len(rows),3)
            for kind in ("archive","tasking"):
                mean=sum(Decimal(row[f"{kind}_usd_km2"]) for row in rows)/len(rows)
                rounded=mean.quantize(cent,rounding=ROUND_HALF_UP)
                self.assertEqual(rounded,Decimal(str(self.params["areas"][area][f"{kind}_usd_km2"])))
    def test_software_additions_are_charged_once_during_initial_recreation(self):
        baseline_params = copy.deepcopy(self.params)
        del baseline_params["software_labor"]
        for scenario in baseline_params["scenarios"].values():
            del scenario["software_additions_person_months_expert"]
        baseline = model(baseline_params)
        rates = software_monthly_costs(self.params)
        for key in SCENARIOS:
            inputs = self.params["scenarios"][key]
            result = self.results["scenarios"][key]
            original = baseline["scenarios"][key]
            expected_software = {
                name: round(months * rates[key], 2)
                for name, months in inputs["software_additions_person_months_expert"].items()
            }
            self.assertEqual(result["software_additions"], expected_software)
            expected_increase = sum(expected_software.values())
            self.assertEqual(result["initial"]["software"], inputs["software_usd"] + expected_increase)
            self.assertEqual(result["annual"], original["annual"])
            self.assertAlmostEqual(result["grand_total"] - original["grand_total"], expected_increase, delta=.01)
    def test_model_reacts_to_satellite_price(self):
        modified=copy.deepcopy(self.params)
        modified["areas"]["urban"]["archive_usd_km2"]+=1
        nxt=model(modified)
        expected=self.params["land_km2"]*self.params["areas"]["urban"]["fraction"]
        for s in SCENARIOS:
            self.assertAlmostEqual(nxt["scenarios"][s]["grand_total"]-self.results["scenarios"][s]["grand_total"],expected,delta=0.01)
    def test_indoor_only_high(self):
        a=self.results["scenarios"]["low"]["model_work_units"]["infrastructure"]
        b=self.results["scenarios"]["reference"]["model_work_units"]["infrastructure"]
        c=self.results["scenarios"]["high"]["model_work_units"]["infrastructure"]
        self.assertEqual(a,b);self.assertLess(a,c)
    def test_priority_classifier_prevents_tag_count_double_count(self):
        tags=load_infrastructure_tags()
        self.assertEqual(classify("node",{"amenity":"bench","emergency":"defibrillator"},tags),"infrastructure")
        self.assertEqual(classify("node",{"highway":"street_lamp"},tags),"infrastructure")
        self.assertEqual(classify("way",{"highway":"residential"},tags),"roads")
        self.assertEqual(classify("way",{"building":"yes","amenity":"school"},tags),"buildings")
        self.assertEqual(classify("node",{},tags),None)
    def test_road_audit_excludes_platforms_and_area_geometries(self):
        tags = load_infrastructure_tags()
        self.assertEqual(classify("way", {"highway": "platform"}, tags), "other_ways")
        self.assertEqual(classify("way", {"highway": "pedestrian", "area": "yes"}, tags), "other_ways")
        self.assertEqual(classify("way", {"highway": "pedestrian", "area": "no"}, tags), "roads")
    def test_driver_sensitivity_recomputes_complete_reference_model(self):
        rows=driver_sensitivity(self.params)
        self.assertEqual([row[0] for row in rows],list(DRIVER_VARIANTS))
        base=self.results["scenarios"]["reference"]["grand_total"]
        for _,total,delta in rows:
            self.assertAlmostEqual(total-base,delta,delta=.01)
        by_name={name:delta for name,_,delta in rows}
        self.assertGreater(by_name["unit_cost"],by_name["small_infra"])
        self.assertLess(by_name["growth_zero"],0)
        self.assertGreater(by_name["growth_twelve"],0)

    def test_driver_sensitivity_applies_building_reduction_and_combined_changes(self):
        totals = {name: total for name, total, _ in driver_sensitivity(self.params)}

        fewer_buildings = copy.deepcopy(self.params)
        fewer_buildings["population"]["buildings"] = round(self.params["population"]["buildings"] * 0.9)
        self.assertEqual(
            totals["buildings_minus_ten"],
            model(fewer_buildings)["scenarios"]["reference"]["grand_total"],
        )

        higher_rates_and_growth = copy.deepcopy(self.params)
        higher_rates_and_growth["unit_cost_usd"]["reference"] = {
            category: rate * 1.25
            for category, rate in self.params["unit_cost_usd"]["reference"].items()
        }
        higher_rates_and_growth["scenarios"]["reference"]["growth"] = 0.08
        self.assertEqual(
            totals["unit_cost_growth_eight"],
            model(higher_rates_and_growth)["scenarios"]["reference"]["grand_total"],
        )

if __name__=="__main__":unittest.main()
