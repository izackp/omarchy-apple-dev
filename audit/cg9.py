import sys; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
from cgprobe import *
def ent(name, body="", cls=None, cg="class", extra=""):
    rc = f' representedClassName="{cls}"' if cls is not None else ""
    return f'<entity name="{name}"{rc} syncable="YES" codeGenerationType="{cg}"{extra}>{body}</entity>'
A = lambda n, t="String", x="optional=\"YES\"": f'<attribute name="{n}" attributeType="{t}" {x}/>'
R = lambda n, d, x='optional="YES" maxCount="1"': f'<relationship name="{n}" deletionRule="Nullify" destinationEntity="{d}" {x}/>'
E = ent("E", A("a"), "E")
M = {}
langs = ["Swift", "swift", "Objective-C", "objective-c", "ObjC", "Objective-C++", "C", "", "Swift ", "SWIFT", "___X___", "Objective-C "]
for i, l in enumerate(langs):
    M[f"lang{i}"] = (E, {"raw_header": f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<model type="com.apple.IDECoreDataModeler.DataModel" documentVersion="1.0" lastSavedToolsVersion="22522" systemVersion="23A344" minimumToolsVersion="Automatic" sourceLanguage="{l}">\n'})
M["lang_none"] = (E, {"raw_header": '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<model type="com.apple.IDECoreDataModeler.DataModel" documentVersion="1.0" lastSavedToolsVersion="22522" systemVersion="23A344" minimumToolsVersion="Automatic">\n'})
# class exclusion in @class
M["excl"] = ent("P", A("a"), "Mm.P") + ent("C", R("p", "P") + R("c", "C") + R("d", "D") + R("q", "Q"), "Mm.C", "class", ' parentEntity="P"') + ent("D", A("a"), ".D") + ent("Q", R("q", "Q") + R("p", "P") + R("d", "D"), ".Q")
M["excl2"] = ent("P", A("a"), "P") + ent("C", R("p", "P") + R("c", "C") + R("d", "D") + R("n", "N"), "C", "class", ' parentEntity="P"') + ent("D", A("a"), "D", "none") + ent("N", A("a"))
res = {}
for n, b in M.items():
    if n.startswith("lang"): res[n] = b
    else:
        res[n + "_o"] = (b, {"lang": "Objective-C"})
run(res, "cg9", verbose=False)
import harness
for n in res:
    if not n.startswith("lang"): continue
    d = harness.SCRATCH / "cg9/apple" / n
    print(n, (langs[int(n[4:])] if n[4:].isdigit() else None), sorted(p.suffix for p in d.glob("*Properties*")), (harness.SCRATCH / "cg9/apple" / (n + ".stderr")).read_text()[:100])
