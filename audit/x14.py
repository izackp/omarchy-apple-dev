from xp import *
def A(n, ex="", opt="YES", t="String"): return f'<attribute name="{n}" optional="{opt}" attributeType="{t}" {ex}/>'
def FI(name, *els): return f'<fetchIndex name="{name}">' + "".join(f'<fetchIndexElement property="{p}" type="Binary" order="{o}"/>' for p, o in els) + '</fetchIndex>'
O = dict(lst="5000")
P = {
 "o1_compound": model(ent(A("a")+A("b")+FI("ab", ("a","ascending"),("b","ascending"))), **O),
 "o2_desc": model(ent(A("a")+FI("ad", ("a","descending"))), **O),
 "o3_two_single": model(ent(A("a")+A("b")+FI("x1", ("a","ascending"))+FI("x2", ("b","ascending"))), **O),
 "o4_ind_and_explicit_same": model(ent(A("a","indexed=\"YES\"")+FI("zz", ("a","ascending"))), **O),
 "o5_two_ind": model(ent(A("b","indexed=\"YES\"")+A("a","indexed=\"YES\"")), **O),
 "o6_transient_idx": model(ent(A("a","indexed=\"YES\" transient=\"YES\"")), **O),
 "o7_three_el": model(ent(A("a")+A("b")+A("c")+FI("abc", ("c","ascending"),("a","descending"),("b","ascending"))), **O),
 "o8_ind_nonopt": model(ent(A("a","indexed=\"YES\"",opt="NO")), **O),
 "o9_idx_sub": model(ent(A("a","indexed=\"YES\""),name="P")+ent(A("b","indexed=\"YES\""),name="C",extra='parentEntity="P"'), **O),
}
run_probes("xe16", P, verbose=False)
