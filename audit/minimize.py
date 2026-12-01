"""Greedy structured reducer: keep removing elements/attributes while the diff signature still contains TARGET."""
import sys, copy, io, json
sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
import xml.etree.ElementTree as ET
from probelib import *
import harness, classify

def cands(root):
    out = []
    els = list(root.iter())
    parent = {c: p for p in root.iter() for c in p}
    for i, e in enumerate(els):
        if e is root or e.tag in ("elements",) : 
            if e is root: continue
        out.append(("rm", i))
        if e.tag != "model":
            for k in list(e.attrib):
                if k not in ("name", "attributeType", "destinationEntity", "property", "key", "value", "entity"):
                    out.append(("rmattr", i, k))
    return out

def apply(root, c):
    r = copy.deepcopy(root); els = list(r.iter()); parent = {x: p for p in r.iter() for x in p}
    e = els[c[1]]
    if c[0] == "rm": parent[e].remove(e)
    else: del e.attrib[c[2]]
    return r

def ser(root):
    return ET.tostring(root, encoding="unicode", xml_declaration=False).join(['<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n', "\n"])

def minimize(xml, target, tag="min", args=None, mode="compile", rounds=30, header_keep=True):
    root = ET.fromstring(xml)
    for rd in range(rounds):
        cs = cands(root)
        trees = [apply(root, c) for c in cs]
        cases = []
        for i, t in enumerate(trees):
            nm = f"c{i}"
            cases.append(case(nm, make(nm, {"A": ser(t)}, d=harness.SCRATCH / (tag + "_src")), mode=mode, **({"args": args} if args else {})))
        res = harness.run(cases, tag)
        hit = None
        for i, c in enumerate(cases):
            if res[c["name"]] and target in classify.signature(tag, c["name"], res[c["name"]]) or any(target in s for s in (classify.signature(tag, c["name"], res[c["name"]]) if res[c["name"]] else [])):
                hit = i; break
        if hit is None: break
        root = trees[hit]
    return ser(root)

if __name__ == "__main__":
    xml = open(sys.argv[1]).read(); target = sys.argv[2]
    print(minimize(xml, target, tag=sys.argv[3] if len(sys.argv) > 3 else "min"))
