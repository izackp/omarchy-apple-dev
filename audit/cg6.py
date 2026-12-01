import sys; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
from cgprobe import *
def ent(name, body="", cls=None, cg="class", extra=""):
    rc = f' representedClassName="{cls}"' if cls is not None else ""
    return f'<entity name="{name}"{rc} syncable="YES" codeGenerationType="{cg}"{extra}>{body}</entity>'
A = lambda n, t="String", x="optional=\"YES\"": f'<attribute name="{n}" attributeType="{t}" {x}/>'
M = {}
for order in ["XYZ", "ZYX", "YXZ", "YZX", "ZXY"]:
    M["dup" + order] = "".join(ent(c, A(c.lower()), "NSManagedObject") for c in order)
M["dupcls"] = ent("X", A("x"), "Same") + ent("Y", A("y"), "Same")
M["dupcls2"] = ent("Y", A("y"), "Same") + ent("X", A("x"), "Same")
res = {}
for n, b in M.items():
    res[n + "_s"] = b; res[n + "_o"] = (b, {"lang": "Objective-C"})
run(res, "cg6", verbose=False)
import harness
for n in res:
    d = harness.SCRATCH / "cg6/apple" / n
    f = list(d.glob("*Properties.m")) + list(d.glob("*Properties.swift"))
    print(n, [l.split('"')[1] for p in f for l in p.read_text().splitlines() if "entityName" in l or "EntityName" in l][:3])
