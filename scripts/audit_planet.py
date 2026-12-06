#!/usr/bin/env python3
"""Optional ONE-PASS OSM PBF classification by exact OSM IDs.

The result is a partition of tagged OSM ELEMENTS, not physical objects.
Requires `pip install osmium` and a compatible (possibly very large) planet PBF.
Do not confuse this output with the model's archived proxy category totals.
"""
from __future__ import annotations
import argparse
import csv
import json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]

def load_infrastructure_tags():
    with open(ROOT/"data"/"taxonomy.csv",newline="",encoding="utf-8") as f:
        return {(r["key"],r["value"]) for r in csv.DictReader(f) if r["category"]=="infrastructure"}


def classify(obj_type,tags,infra):
    if not tags:
        return None
    if tags.get("building") not in (None,"no"):
        return "buildings"
    if any((k,v) in infra for k,v in tags.items()):
        return "infrastructure"
    if obj_type == "way" and tags.get("highway") not in (None, "no", "platform") and tags.get("area") != "yes":
        return "roads"
    if tags.get("amenity") is not None or tags.get("shop") is not None:
        return "poi"
    return "other_nodes" if obj_type=="node" else "other_ways"


def count(pbf):
    try:
        import osmium
    except ImportError as exc:
        raise SystemExit("Wymagany pakiet: python -m pip install osmium") from exc
    infra=load_infrastructure_tags()
    class Handler(osmium.SimpleHandler):
        def __init__(self):
            super().__init__();self.counters=Counter();self.seen=Counter()
        def visit(self,otype,obj):
            key=classify(otype,{x.k:x.v for x in obj.tags},infra)
            if key:
                self.counters[key]+=1
                self.seen[otype]+=1
        def node(self,obj): self.visit("node",obj)
        def way(self,obj): self.visit("way",obj)
        def relation(self,obj):self.visit("relation",obj)
    handler=Handler()
    handler.apply_file(str(pbf),locations=False)
    return {"counts":dict(handler.counters),"tagged_elements_by_type":dict(handler.seen),"total_tagged_elements":sum(handler.counters.values()),
            "source_file":str(pbf),"notes":"Classification by precedence: building, listed infrastructure tags, highway way excluding platforms and area=yes, amenity/shop, residual. One count per tagged OSM element; not physical objects."}


def main():
    parser=argparse.ArgumentParser(description="Audit tag categories in an OSM planet PBF")
    parser.add_argument("--pbf",required=True,type=Path)
    parser.add_argument("--out",required=True,type=Path)
    args=parser.parse_args()
    if not args.pbf.is_file():parser.error("PBF file not found")
    res=count(args.pbf)
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(res,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print("Total counted tagged elements:",res["total_tagged_elements"])

if __name__=="__main__":main()
