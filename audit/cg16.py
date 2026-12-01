import sys; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
from cgprobe import *
def ent(name, body="", cls=None, cg="class", extra=""):
    rc = f' representedClassName="{cls}"' if cls is not None else ""
    return f'<entity name="{name}"{rc} syncable="YES" codeGenerationType="{cg}"{extra}>{body}</entity>'
A = lambda n, t="String", x="optional=\"YES\"": f'<attribute name="{n}" attributeType="{t}" {x}/>'
R = lambda n, d, x='optional="YES" maxCount="1"': f'<relationship name="{n}" deletionRule="Nullify" destinationEntity="{d}" {x}/>'
M = {}
M["chain"] = ent("G", A("a"), "G") + ent("P", A("a"), "P", "class", ' parentEntity="G"') + ent("C", R("g", "G") + R("p", "P") + R("c", "C") + R("o", "O"), "C", "class", ' parentEntity="P"') + ent("O", A("a"), "O")
M["chainmod"] = ent("G", A("a"), "Mm.G") + ent("P", A("a"), "Mm.P", "class", ' parentEntity="G"') + ent("C", R("g", "G") + R("p", "P") + R("c", "C") + R("o", "O"), "C", "class", ' parentEntity="P"') + ent("O", A("a"), "O")
M["chaincat"] = ent("G", A("a"), "G", "category") + ent("P", A("a"), "P", "none", ' parentEntity="G"') + ent("C", R("g", "G") + R("p", "P") + R("c", "C") + R("o", "O"), "C", "class", ' parentEntity="P"') + ent("O", A("a"), "O")
M["chainnocls"] = ent("G", A("a"), None) + ent("P", A("a"), "P", "class", ' parentEntity="G"') + ent("C", R("g", "G") + R("p", "P") + R("c", "C") + R("o", "O"), "C", "class", ' parentEntity="P"') + ent("O", A("a"), "O")
M["chainnmo"] = ent("G", A("a"), "NSManagedObject") + ent("P", A("a"), "P", "class", ' parentEntity="G"') + ent("C", R("g", "G") + R("p", "P") + R("c", "C") + R("o", "O"), "C", "class", ' parentEntity="P"') + ent("O", A("a"), "O")
M["sib"] = ent("P", A("a"), "P") + ent("C", R("p", "P") + R("s", "S") + R("c", "C"), "C", "class", ' parentEntity="P"') + ent("S", A("a"), "S", "class", ' parentEntity="P"') + ent("K", R("c", "C"), "K", "class", ' parentEntity="C"')
M["tcust"] = ent("P", A("t", "Transformable", 'customClassName="P"') + A("u", "Transformable", 'customClassName="NSManagedObject"') + A("v", "Transformable", 'customClassName="Mm.P"'), "P") + ent("C", A("t", "Transformable", 'customClassName="P"') + A("t2", "Transformable", 'customClassName="C"') + A("t3", "Transformable", 'customClassName="NSManagedObject"') + A("t4", "Transformable", 'customClassName="G"'), "C", "class", ' parentEntity="P"')
res = {}
for n, b in M.items():
    res[n + "_o"] = (b, {"lang": "Objective-C"})
run(res, "cg16", verbose=False)
import harness
for n in res:
    d = harness.SCRATCH / "cg16/apple" / n
    print(n, [l for p in d.glob("C+CoreDataClass.h") for l in p.read_text().splitlines() if l.startswith("@class") or l.startswith("@interface") or "import \"" in l])
