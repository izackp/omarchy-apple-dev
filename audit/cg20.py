import sys; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
from cgprobe import *
def ent(name, body="", cls=None, cg="class", extra=""):
    rc = f' representedClassName="{cls}"' if cls is not None else ""
    return f'<entity name="{name}"{rc} syncable="YES" codeGenerationType="{cg}"{extra}>{body}</entity>'
A = lambda n, t="String", x="optional=\"YES\"": f'<attribute name="{n}" attributeType="{t}" {x}/>'
R = lambda n, d, x='optional="YES" maxCount="1"': f'<relationship name="{n}" deletionRule="Nullify" destinationEntity="{d}" {x}/>'
import unicodedata
M = {}
M["uni_nfc"] = ent("Café", A("x"), "Café") + ent("Z", R("c", "Café"), "Z")
M["uni_nfd"] = ent(unicodedata.normalize("NFD", "Café"), A("x"), unicodedata.normalize("NFD", "Café"))
M["uni_cjk"] = ent("日本", A("x"), "日本")
M["uni_ent_cls_diff"] = ent("Café", A("x"), "Cafe")
M["uni_mod"] = ent("A", A("x"), "Mé.A")
res = {}
for n, b in M.items():
    res[n + "_s"] = b; res[n + "_o"] = (b, {"lang": "Objective-C"})
run(res, "cg20", verbose=False)
