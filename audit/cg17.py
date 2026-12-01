import sys; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
from cgprobe import *
def ent(name, body="", cls=None, cg="class", extra=""):
    rc = f' representedClassName="{cls}"' if cls is not None else ""
    return f'<entity name="{name}"{rc} syncable="YES" codeGenerationType="{cg}"{extra}>{body}</entity>'
A = lambda n, t="String", x="optional=\"YES\"": f'<attribute name="{n}" attributeType="{t}" {x}/>'
R = lambda n, d, x='optional="YES" maxCount="1"': f'<relationship name="{n}" deletionRule="Nullify" destinationEntity="{d}" {x}/>'
M = {}
M["dupattr"] = ent("E", A("a") + A("a"), "E")
M["undef"] = ent("E", A("a", "Undefined") + A("b"), "E")
M["notype"] = ent("E", '<attribute name="a" optional="YES"/>', "E")
M["destmissing"] = ent("E", R("r", "Nope"), "E")
M["nodest"] = ent("E", '<relationship name="r" optional="YES" maxCount="1" deletionRule="Nullify"/>', "E")
M["badparent"] = ent("E", A("a"), "E", "class", ' parentEntity="Nope"')
M["dupent"] = ent("E", A("a"), "E") + ent("E", A("b"), "E")
M["reserved"] = ent("E", A("description") + A("hasChanges") + A("objectID"), "E")
M["inherit_override"] = ent("P", A("a"), "P") + ent("E", A("a"), "E", "class", ' parentEntity="P"')
M["noinverse"] = ent("E", R("r", "E"), "E")
M["badinverse"] = ent("E", R("r", "E", 'optional="YES" maxCount="1" inverseName="zz" inverseEntity="E"'), "E")
M["badxml"] = "<entity name='E'"
M["noname"] = '<entity representedClassName="E" codeGenerationType="class"/>'
M["emptymodel"] = ""
M["uniq"] = ent("E", A("a") + '<uniquenessConstraints><uniquenessConstraint><constraint value="zz"/></uniquenessConstraint></uniquenessConstraints>', "E")
M["derivbad"] = ent("E", A("a", "String", 'optional="YES" derived="YES" derivationExpression="nonsense("'), "E")
M["mincount"] = ent("E", R("r", "E", 'optional="YES" toMany="YES" minCount="5" maxCount="2"'), "E")
M["composite17"] = ent("E", '<attribute name="c" optional="YES" attributeType="Composite" composite="CC"/>', "E") + '<composite name="CC"><attribute name="x" attributeType="String"/></composite>'
M["manyprops"] = ent("E", "".join(A(f"p{i}") for i in range(130)), "E")
M["badcg"] = ent("E", A("a"), "E", "weird")
M["emptycg"] = ent("E", A("a"), "E", "")
M["nocg_attr"] = '<entity name="E" representedClassName="E" syncable="YES"><attribute name="a" optional="YES" attributeType="String"/></entity>'
res = {}
for n, b in M.items():
    res[n + "_s"] = b; res[n + "_o"] = (b, {"lang": "Objective-C"})
run(res, "cg17", verbose=False)
