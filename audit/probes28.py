"""Diagnostics probes (momc-diag): which entities and which constraint sets the Core Data uniqueness error names."""
import sys; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
from probelib import *
exec(open("/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit/probes27.py").read().split("P = {}")[0].split("import harness")[1])
import harness
P = {}
a, b = pair("P", "B"); xs = at("x") + at("y") + at("w")
P["p1_chain"] = model(ent(a, name="P") + ent(xs + uc(("x",), ("w",)), name="C", extra='parentEntity="P"') + ent(at("v") + uc(("y",)), name="G", extra='parentEntity="C"') + ent(b, name="B"))
P["p2_root_uc_chain"] = model(ent(a + xs + uc(("x",)), name="P") + ent(uc(("y",)), name="C", extra='parentEntity="P"') + ent(at("v"), name="G", extra='parentEntity="C"') + ent(b, name="B"))
a2, b2 = pair("Z", "B")
P["p3_name_order"] = model(ent(a2, name="Z") + ent(xs + uc(("x",)), name="M", extra='parentEntity="Z"') + ent(xs, name="A2", extra='parentEntity="Z"') + ent(b2, name="B"))
a, b = pair("P", "B"); a3, b3 = pair("P", "B", name="b", inv="sb"); a4, b4 = pair("P", "B", name="a", inv="sa")
P["p4_rel_name_order"] = model(ent(a3 + a4 + at("x") + uc(("x",)), name="P") + ent(b3 + b4, name="B"))
P["p5_own_uc_and_inherited_rel_mand"] = model(ent(a, name="P") + ent(xs + uc(("x",)), name="C", extra='parentEntity="P"') + ent(b, name="B"))
P["p6_noinverse_declared"] = model(ent(xs + uc(("x",)), name="P") + ent('<relationship name="r" optional="YES" toMany="YES" deletionRule="Nullify" destinationEntity="B"/>', name="C", extra='parentEntity="P"') + ent(at("q"), name="B"))
P["p7_inverse_to_many"] = model(ent(xs + uc(("x",)), name="P") + ent(r("r", "B", ("s", "B"), many=True), name="C", extra='parentEntity="P"') + ent(r("s", "C", ("r", "C"), many=True), name="B"))
P["p8_dest_child"] = model(ent(xs + uc(("x",)), name="P") + ent(r("r", "D", ("s", "D"), many=True), name="C", extra='parentEntity="P"') + ent(r("s", "C", ("r", "C"), many=False, opt=False), name="D", extra='parentEntity="B"') + ent(at("q"), name="B"))
a, b = pair("P", "B")
P["q1_chain"] = model(ent(a + at("x") + uc(("x",)), name="P") + ent(at("y") + uc(("y",), ("x", "y")), name="C", extra='parentEntity="P"') + ent(at("v"), name="G", extra='parentEntity="C"') + ent(b, name="B"))
P["q2_chain_rel_on_P_ucC_only"] = model(ent(a + at("x"), name="P") + ent(at("y") + uc(("y",), ("x",)), name="C", extra='parentEntity="P"') + ent(at("v"), name="G", extra='parentEntity="C"') + ent(b, name="B"))
P["q3_chain_ok"] = model(ent(a + at("x") + uc(("x",)), name="P") + ent(at("y") + uc(("y",)), name="C", extra='parentEntity="P"') + ent(at("v"), name="G", extra='parentEntity="C"') + ent(b, name="B"))
P["q4_chain_two"] = model(ent(a + at("x") + at("x2") + uc(("x",), ("x2",)), name="P") + ent(at("y") + uc(("y",)), name="C", extra='parentEntity="P"') + ent(at("v"), name="G", extra='parentEntity="C"') + ent(b, name="B"))
aG, bG = pair("G", "B")
P["q5_P_rel_C_uc"] = model(ent(a + at("x"), name="P") + ent(at("y") + uc(("y",)), name="C", extra='parentEntity="P"') + ent(at("v"), name="G", extra='parentEntity="C"') + ent(b, name="B"))
P["q6_G_rel_both_uc"] = model(ent(at("x") + uc(("x",)), name="P") + ent(at("y") + uc(("y",)), name="C", extra='parentEntity="P"') + ent(aG, name="G", extra='parentEntity="C"') + ent(bG, name="B"))
P["q7_G_rel_both_uc2"] = model(ent(at("x") + at("x2") + uc(("x2",), ("x",)), name="P") + ent(at("y") + uc(("y",)), name="C", extra='parentEntity="P"') + ent(aG, name="G", extra='parentEntity="C"') + ent(bG, name="B"))
def multi(names, owner="P"):
    A = ""; Bb = ""
    for n in names:
        x, y = pair(owner, "B", name=n, inv="s" + n)
        A += x; Bb += y
    return A, Bb
for tag, names in (("r1", ["c", "a", "b"]), ("r2", ["b", "c", "a"]), ("r3", ["a", "c", "b"])):
    A, Bb = multi(names)
    P["m_level_" + tag] = model(ent(A + at("x") + uc(("x",)), name="P") + ent(Bb, name="B"))
    A, Bb = multi(names, "C")
    P["m_run_" + tag] = model(ent(at("x") + uc(("x",)), name="P") + ent(A, name="C", extra='parentEntity="P"') + ent(Bb, name="B"))
cases = [case(k, make(k, {"A": v})) for k, v in P.items()]
if __name__ == "__main__":
    res = harness.run(cases, sys.argv[1] if len(sys.argv) > 1 else "dg18"); report(res, verbose=False)
