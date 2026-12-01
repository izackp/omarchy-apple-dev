import sys; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
from cgprobe import *
def ent(name, body="", cls=None, cg="class", extra=""):
    rc = f' representedClassName="{cls}"' if cls is not None else ""
    return f'<entity name="{name}"{rc} syncable="YES" codeGenerationType="{cg}"{extra}>{body}</entity>'
A = lambda n, t="String", x="optional=\"YES\"": f'<attribute name="{n}" attributeType="{t}" {x}/>'
R = lambda n, d, x='optional="YES" maxCount="1"': f'<relationship name="{n}" deletionRule="Nullify" destinationEntity="{d}" {x}/>'
M = {}
# class name differs from entity
M["clsdiff"] = ent("Bar", A("a"), "Foo") + ent("Baz", R("b", "Bar"), "Baz")
M["nocls"] = ent("Bar", A("a")) + ent("Baz", R("b", "Bar") + R("c", "Baz", 'optional="YES" toMany="YES"'), "Baz")
M["nsmo2"] = ent("Bar", A("a"), "NSManagedObject") + ent("Baz", A("z"), "NSManagedObject") + ent("Q", R("b", "Bar"), "Q")
M["nsmo_cat"] = ent("Bar", A("a"), "NSManagedObject", "category")
M["mods"] = (ent("A", A("a"), "M.A") + ent("B", A("a"), "Other.B") + ent("C", R("a", "A") + R("b", "B", 'optional="YES" toMany="YES"'), "C") + ent("D", A("a"), "M.D", "category"))
M["keywords"] = ent("K", "".join(A(n) for n in ["class", "default", "in", "init", "self", "Self", "for", "let", "var", "func", "type", "protocol", "extension", "operator", "associatedtype", "Type", "super", "nil", "true", "internal", "public", "id", "new", "copy", "int", "double", "BOOL", "operator"]), "K")
M["relcap"] = ent("K", "".join(R(n, "K", 'optional="YES" toMany="YES"') for n in ["items", "_under", "ID", "x", "aB", "my_rel", "URL", "i18n", "Upper", "ñame"]), "K")
M["emptyent"] = ent("K", "", "K") + ent("L", "", "L", "category")
M["nogen"] = ent("K", A("a"), "K", "none") + ent("L", A("a"), "L", "manual")
M["onlynone"] = ent("K", A("a"), "K", "none")
M["parent_nocls"] = ent("P", A("p"), None, "class") + ent("C", A("c"), "C", "class", ' parentEntity="P"')
M["parent_none"] = ent("P", A("p"), "P", "none") + ent("C", A("c"), "C", "class", ' parentEntity="P"')
M["parent_cat"] = ent("P", A("p"), "P", "category") + ent("C", A("c"), "C", "class", ' parentEntity="P"')
M["parent_mod"] = ent("P", A("p"), "Mm.P", "class") + ent("C", A("c"), "Mm.C", "class", ' parentEntity="P"')
M["parent_nsmo"] = ent("P", A("p"), "NSManagedObject", "class") + ent("C", A("c"), "C", "class", ' parentEntity="P"')
M["child_cat"] = ent("P", A("p"), "P", "class") + ent("C", A("c"), "C", "category", ' parentEntity="P"')
M["entnames"] = ent("lower", A("a"), "lower") + ent("Under_score", A("a"), "Under_score") + ent("With2", A("a"), "With2") + ent("My Space", A("a"), "My Space")
M["selfrel"] = ent("N", R("next", "N") + R("kids", "N", 'optional="YES" toMany="YES" ordered="YES"'), "N")
res = {}
for n, b in M.items():
    res[n + "_s"] = b; res[n + "_o"] = (b, {"lang": "Objective-C"})
run(res, "cg3", verbose=False)
