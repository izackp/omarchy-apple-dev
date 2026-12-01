from xp import *
def A(n, ex="", opt="YES", t="String"): return f'<attribute name="{n}" optional="{opt}" attributeType="{t}" {ex}/>'
def FI(name, *els): return f'<fetchIndex name="{name}">' + "".join(f'<fetchIndexElement property="{p}" type="Binary" order="{o}"/>' for p, o in els) + '</fetchIndex>'
def CI(*groups): return '<compoundIndexes>' + "".join('<compoundIndex>' + "".join(f'<index value="{v}"/>' for v in g) + '</compoundIndex>' for g in groups) + '</compoundIndexes>'
base = A("a")+A("b")+A("c")
P = {
 "c1_two": model(ent(base+CI(("a","b"),("b","a")))),
 "c2_three": model(ent(base+CI(("a","b","c")))),
 "c3_one": model(ent(base+CI(("a",)))),
 "c4_mixed": model(ent(A("a","indexed=\"YES\"")+A("b")+A("c")+FI("fx",("b","ascending"),("c","ascending"))+CI(("a","c")))),
 "c5_old": model(ent(base+CI(("a","b"))), lst="5000"),
 "c6_missing": model(ent(base+CI(("a","zz")))),
 "c7_empty": model(ent(base+'<compoundIndexes><compoundIndex/></compoundIndexes>')),
 "c8_dup_name_explicit": model(ent(base+FI("compoundIndex",("b","ascending"),("c","ascending"))+CI(("a","c")))),
 "c9_sub": model(ent(base,name="P")+ent(A("d")+CI(("a","d")),name="C",extra='parentEntity="P"')),
}
run_probes("xe19", P, verbose=False)
