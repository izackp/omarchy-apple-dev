import sys; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
from cgprobe import *
def ent(name, body="", cls=None, cg="class", extra=""):
    rc = f' representedClassName="{cls}"' if cls is not None else ""
    return f'<entity name="{name}"{rc} syncable="YES" codeGenerationType="{cg}"{extra}>{body}</entity>'
A = lambda n, t="String", x="optional=\"YES\"": f'<attribute name="{n}" attributeType="{t}" {x}/>'
R = lambda n, d, x='optional="YES" maxCount="1"': f'<relationship name="{n}" deletionRule="Nullify" destinationEntity="{d}" {x}/>'
E = ent("E", A("a"), "E")
M = {}
M["fr_noent"] = E + '<fetchRequest name="f" entity="Nope" predicateString="a == 1"/>'
M["fr_badpred"] = E + '<fetchRequest name="f" entity="E" predicateString="a ==== 1"/>'
M["fr_ok"] = E + '<fetchRequest name="f" entity="E" predicateString="a == 1"/>'
M["fp_two"] = ent("E", A("a") + '<fetchedProperty name="fp" optional="YES"><fetchRequest name="fp" entity="E" predicateString="a == 1"/><fetchRequest name="fp2" entity="E" predicateString="a == 2"/></fetchedProperty>', "E")
M["inv_half"] = ent("E", R("r", "E", 'optional="YES" maxCount="1" inverseName="r"'), "E")
M["cfg_bad"] = E + '<configuration name="C"><memberEntity name="Nope"/></configuration>'
M["idx_bad"] = ent("E", A("a") + '<fetchIndex name="i"><fetchIndexElement property="zz" type="Binary" order="ascending"/></fetchIndex>', "E")
M["idx_empty"] = ent("E", A("a") + '<fetchIndex name="i"></fetchIndex>', "E")
M["objid"] = ent("E", A("a", "ObjectID"), "E")
M["badpred_vh"] = ent("E", A("a", "String", 'optional="YES" minValueString="x" maxValueString="y"'), "E")
M["noattrname"] = ent("E", '<attribute attributeType="String" optional="YES"/>', "E")
M["norelname"] = ent("E", '<relationship destinationEntity="E" optional="YES" maxCount="1"/>', "E")
M["dupent"] = ent("E", A("a"), "E") + ent("E", A("b"), "E")
M["default_bad"] = ent("E", A("a", "Integer 32", 'optional="YES" defaultValueString="abc"'), "E")
M["unknown_el"] = E + '<weird/>'
M["entity_in_entity"] = ent("E", A("a") + '<entity name="F"/>', "E")
M["nomodelattr"] = None
res = {}
for n, b in M.items():
    if b is None: continue
    res[n + "_s"] = b; res[n + "_o"] = (b, {"lang": "Objective-C"})
run(res, "cg18", verbose=False)
