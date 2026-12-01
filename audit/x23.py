from xp import *
def FIE(expr, t="String", extra=""): return f'<fetchIndexElement type="Binary" order="ascending" expression="{expr}" expressionType="{t}"{extra}/>'
def FIP(p): return f'<fetchIndexElement property="{p}" type="Binary" order="ascending"/>'
def FI(name, *els): return f'<fetchIndex name="{name}">' + "".join(els) + '</fetchIndex>'
A = at("a") + at("b", "Integer 32")
P = {
 "e1_two_in_one": model(ent(A + FI("i", FIE("a"), FIE("b", "Integer 32")))),
 "e2_two_indexes": model(ent(A + FI("i", FIE("a")) + FI("j", FIE("b", "Integer 32")))),
 "e3_two_entities": model(ent(A + FI("i", FIE("a")), name="E") + ent(A + FI("j", FIE("b", "Integer 32")), name="F")),
 "e4_mix": model(ent(A + FI("i", FIP("a"), FIE("b", "Integer 32"), FIP("b")))),
 "e5_three": model(ent(A + FI("i", FIE("a"), FIE("b","Integer 32"), FIE("a")) + FI("j", FIE("a")))),
 "e6_with_sub": model(ent(A, name="P") + ent(A.replace('name="a"','name="c"').replace('name="b"','name="d"') + FI("i", FIE("c")), name="C", extra='parentEntity="P"')),

 "e7_rev_entities": model(ent(A + FI("j", FIE("b", "Integer 32")), name="F") + ent(A + FI("i", FIE("a")), name="E")),
 "e8_func": model(ent(A + FI("i", FIE("uppercase:(a)"), FIE("a")), name="E")),
}
run_probes("xe27", P, verbose=False)
