"""Reproducible, assumption-led model for hypothetical OSM recreation costs.

No dependency on live APIs. All prices are constant 2026 USD; no discounting.
Key quantities are modelling proxies, NOT audited distinct OSM object counts.
"""
from __future__ import annotations

import json
from pathlib import Path

CATEGORIES = ("buildings", "roads", "poi", "infrastructure", "other_ways", "other_nodes")
SCENARIOS = ("low", "reference", "high")


def load(path=None):
    if path is None:
        path = Path(__file__).resolve().parents[1] / "data" / "parameters.json"
    with open(path, encoding="utf-8") as stream:
        return json.load(stream)


def round_cost(x):
    return round(x, 2)


def software_monthly_costs(params):
    labor = params["software_labor"]
    monthly_salary = labor["developer_salary_usd_year"] / 12
    return {
        "low": monthly_salary,
        "reference": monthly_salary / labor["reference_wage_share"],
        "high": monthly_salary * labor["high_pay_multiplier"],
    }


def model(params):
    p = params["population"]
    amenity_infra = sum(p["infra_tag_subset"].values())
    extension = p.get("infra_tag_extension", {})
    poi_extension = sum(extension.get("poi", {}).values())
    node_extension = sum(extension.get("other_nodes", {}).values())
    assert p["infra_total_expert"] >= amenity_infra
    other_infra = p["infra_total_expert"] - amenity_infra
    poi_reclassified = amenity_infra + poi_extension
    nodes_reclassified = other_infra + node_extension
    assert p["amenity_shop_sum"] > poi_reclassified
    assert p["other_nodes_proxy"] >= nodes_reclassified

    # Move the tag-based extension from the same pools as the original estimate.
    # Both transfers use aggregate proxies rather than disjoint OSM element IDs.
    raw_counts = {
        "buildings": p["buildings"],
        "roads": p["roads"],
        "poi": p["amenity_shop_sum"] - poi_reclassified,
        "infrastructure": poi_reclassified + nodes_reclassified,
        "other_ways": p["other_ways_proxy"],
        "other_nodes": p["other_nodes_proxy"] - nodes_reclassified,
    }
    assert sum(raw_counts.values()) == (p["buildings"] + p["roads"] + p["amenity_shop_sum"] + p["other_ways_proxy"] + p["other_nodes_proxy"])
    field = params["field"]
    field_cost = round_cost(field["cost_2019_usd"] * field["cpi_2026_oct"] / field["cpi_2019_annual"])
    areas = params["areas"]
    assert abs(sum(z["fraction"] for z in areas.values()) - 1.0) < 1e-10
    world_area = params["land_km2"]
    areas_km2 = {k: world_area * v["fraction"] for k,v in areas.items()}
    sat_initial_by_area = {k: areas_km2[k] * z["archive_usd_km2"] for k,z in areas.items()}
    sat_initial = sum(sat_initial_by_area.values())
    cloud = params["cloud"]
    monthly_software_cost = software_monthly_costs(params) if "software_labor" in params else {}
    raster_bytes = sum(areas_km2[k] * 1_000_000 / z["gsd_m"]**2 * cloud["image_bands"] * cloud["image_bytes_per_sample"] / cloud["image_compression_ratio"] for k,z in areas.items())
    raster_tb = raster_bytes / 10**12
    result = {
        "meta": params["meta"],
        "field_cost_usd": field_cost,
        "amenity_infrastructure_observed": amenity_infra,
        "other_infrastructure_expert": other_infra,
        "infrastructure_tag_extension": {"poi": poi_extension, "other_nodes": node_extension},
        "counts": raw_counts,
        "image_tb": raster_tb,
        "areas_km2": areas_km2,
        "satellite_initial_by_area_usd": sat_initial_by_area,
        "satellite_initial_usd": sat_initial,
        "scenarios": {},
    }

    def tech_cost(scen, n_years, phase, scale=1.0):
        t = scen["tech"]
        vcpu = t["creation_vcpu"] if phase == "creation" else t["maint_vcpu"]
        team = t["creation_fte"] if phase == "creation" else t["maint_fte"]
        comp = vcpu * (cloud["usd_per_four_vcpu_month"] / 4) * n_years * 12 * (1 if phase=="creation" else scale)
        blobs = raster_tb * cloud["image_copies"] * 1000 * cloud["s3_usd_gb_month"] * n_years * 12
        disks = t["ssd_tb"] * 1000 * cloud["ssd_usd_gb_month"] * n_years * 12 * scale
        egress = t["annual_egress_tb"] * 1000 * cloud["egress_usd_gb"] * n_years * (0.5 if phase=="creation" else 1.0)
        staff = team * cloud["staff_usd_fte_year_expert"] * n_years
        return {"compute":comp,"object_storage":blobs,"ssd":disks,"egress":egress,"operations_staff":staff,"total":comp+blobs+disks+egress+staff}

    for skey in SCENARIOS:
        s = params["scenarios"][skey]
        # Indoor installations cannot be recreated in low/reference scenarios.
        counts = dict(raw_counts)
        if skey != "high":
            counts["infrastructure"] *= 1-p["indoor_share_expert"]
        costs = params["unit_cost_usd"][skey]
        new_p = s["field_new"]
        verify_p = s["field_verify"]
        update = params["update_rate"]
        upd_cost = s["update_cost_share"]
        initial_remote = {k: counts[k]*costs[k] for k in CATEGORIES}
        field_verify = {k: counts[k]*verify_p[k]*field_cost for k in CATEGORIES}
        field_new = {k: counts[k]*new_p[k]*field_cost for k in CATEGORIES}
        after_initial = {k:counts[k]*(1+new_p[k]) for k in CATEGORIES}
        image_renew = sum(areas_km2[k]*s["retask_area_share"][k]*areas[k]["tasking_usd_km2"] for k in areas)
        tech_initial = tech_cost(s,s["years_creation"],"creation")
        software_additions = {
            component: round_cost(months * monthly_software_cost[skey])
            for component, months in s.get("software_additions_person_months_expert", {}).items()
        }
        software_total = s["software_usd"] + sum(software_additions.values())
        # The dataset is created uniformly over T years; its mean exposure to
        # change before project completion is T/2. These are expert assumptions.
        mean_age = s["years_creation"]/2
        prelaunch_remote_upd = mean_age * sum(after_initial[k]*update[k]*costs[k]*upd_cost[k] for k in CATEGORIES)
        prelaunch_field_upd = mean_age * sum(after_initial[k]*update[k]*verify_p[k]*field_cost for k in CATEGORIES)
        prelaunch_sat_upd = mean_age*image_renew
        initial = {
            "remote_data":sum(initial_remote.values()),
            "field_verification":sum(field_verify.values()),
            "field_discovery":sum(field_new.values()),
            "satellite_initial":sat_initial,
            "prelaunch_data_refresh":prelaunch_remote_upd+prelaunch_field_upd,
            "prelaunch_satellite_refresh":prelaunch_sat_upd,
            "software":software_total,
            "creation_infrastructure":tech_initial["total"],
        }
        initial_total=sum(initial.values())
        annual=[]
        active_count=dict(after_initial)
        for year in range(1,6):
            new_objects={k:active_count[k]*s["growth"] for k in CATEGORIES}
            field_discovery_annual=sum(new_objects[k]*new_p[k]/(1+new_p[k])*field_cost for k in CATEGORIES)
            remote_discovery_annual=sum(new_objects[k]/(1+new_p[k])*costs[k] for k in CATEGORIES)
            updated={k:active_count[k]*update[k] for k in CATEGORIES}
            remote_edit=sum(updated[k]*costs[k]*upd_cost[k] for k in CATEGORIES)
            field_edits=sum(updated[k]*verify_p[k]*field_cost for k in CATEGORIES)
            growth_scale=(1+s["growth"])**(year-1)
            tech=tech_cost(s,1,"maintenance",growth_scale)
            row={"year":year,
                 "new_remote":remote_discovery_annual,
                 "new_field":field_discovery_annual,
                 "update_remote":remote_edit,
                 "update_field":field_edits,
                 "satellite_refresh":image_renew,
                 "infrastructure":tech["total"]}
            row["total"]=sum(v for k,v in row.items() if k != "year")
            annual.append(row)
            active_count={k:active_count[k]+new_objects[k] for k in CATEGORIES}
        maintenance_total=sum(row["total"] for row in annual)
        field_total=(initial["field_verification"]+initial["field_discovery"] +
                    prelaunch_field_upd+sum(row["new_field"]+row["update_field"] for row in annual))
        result["scenarios"][skey]={
            "name":s["label"],"years_creation":s["years_creation"],"growth":s["growth"],
            "model_work_units":counts,
            "initial":initial,"creation_cost_by_category":initial_remote,
            "software_additions":software_additions,
            "field_verification_initial_by_category":field_verify,
            "field_discovery_initial_by_category":field_new,
            "initial_total":initial_total,
            "annual":annual,
            "maintenance_total":maintenance_total,
            "grand_total":initial_total+maintenance_total,
            "field_total":field_total,
            "satellite_total":initial["satellite_initial"]+initial["prelaunch_satellite_refresh"] + 5*image_renew,
            "tech_initial_breakdown":tech_initial,
            "retask_year_usd":image_renew,
        }
    return result


def audit(result,params):
    # Model-level invariants; do not imply empirical count verification.
    assert len(result["scenarios"])==3
    for key in SCENARIOS:
        s=result["scenarios"][key]
        assert len(s["annual"])==5
        assert abs(sum(s["initial"].values()) - s["initial_total"])<.0001
        assert abs(sum(row["total"] for row in s["annual"]) - s["maintenance_total"])<.0001
        assert abs(s["initial_total"]+s["maintenance_total"]-s["grand_total"])<.0001
        assert s["grand_total"]>0
        for row in s["annual"]:
            assert all(v>=0 for k,v in row.items() if k!="year")
        if key == "low":
            assert s["field_total"]==0
    assert all(v>0 for v in result["counts"].values())
    return True


if __name__ == "__main__":
    out=model(load())
    audit(out,load())
    print(json.dumps({s:round(v["grand_total"]/1e9,3) for s,v in out["scenarios"].items()},ensure_ascii=False))
