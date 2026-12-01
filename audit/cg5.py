import sys; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
from cgprobe import *
def ent(name, body="", cls=None, cg="class", extra=""):
    rc = f' representedClassName="{cls}"' if cls is not None else ""
    return f'<entity name="{name}"{rc} syncable="YES" codeGenerationType="{cg}"{extra}>{body}</entity>'
A = lambda n, t="String", x="optional=\"YES\"": f'<attribute name="{n}" attributeType="{t}" {x}/>'
R = lambda n, d, x='optional="YES" maxCount="1"': f'<relationship name="{n}" deletionRule="Nullify" destinationEntity="{d}" {x}/>'
M = {}
M["catrel"] = ent("C", R("r", "D") + R("m", "D", 'optional="YES" toMany="YES"') + A("t", "Transformable", 'customClassName="Foo.Bar"') + R("s", "C"), "C", "category") + ent("D", A("a"), "D")
M["nsmo_swap"] = ent("Baz", A("z"), "NSManagedObject") + ent("Bar", A("a"), "NSManagedObject")
M["id_attr"] = ent("P", A("id"), "P") + ent("C", A("x"), "C", "class", ' parentEntity="P"') + ent("Q", A("x"), "Q") + ent("R", A("ID"), "R") + ent("S", R("id", "S"), "S") + ent("T", A("x"), "T", "class", ' parentEntity="Q"')
M["idcat"] = ent("P", A("id"), "P", "category") + ent("C", A("x"), "C", "category", ' parentEntity="P"')
M["order"] = ent("O", A("z") + R("b", "O") + A("a") + R("a2", "O", 'optional="YES" toMany="YES"') + A("m") + R("c", "O"), "O")
M["abstract"] = ent("O", A("z"), "O", "class", ' isAbstract="YES"') + ent("O2", A("z"), "O2", "category", ' isAbstract="YES"')
M["fetched"] = ent("O", A("z") + '<fetchedProperty name="fp" optional="YES"><fetchRequest name="fp" entity="O" predicateString="z == 1"/></fetchedProperty>', "O")
M["composite"] = ent("O", A("z") + '<attribute name="comp" optional="YES" attributeType="Composite" composite="CC"/>', "O") + '<composite name="CC"><attribute name="x" attributeType="String"/><attribute name="y" attributeType="Integer 32" usesScalarValueType="YES"/></composite>'
M["noparentcls"] = ent("P", A("p"), "P", "none") + ent("C", A("c"), "C", "category", ' parentEntity="P"')
res = {}
for n, b in M.items():
    res[n + "_s"] = (b, {"lst": "22522"}); res[n + "_o"] = (b, {"lang": "Objective-C"})
run(res, "cg5", verbose=False)
