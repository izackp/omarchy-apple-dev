"""Diagnostics probes (momc-diag): to-one with a to-many inverse on a subentity when the SQL layout fails."""
import sys; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
from probelib import *
import harness
def ent(body="", name="E", extra=""): return f'<entity name="{name}" representedClassName="{name}" syncable="YES" {extra}>{body}</entity>'
at = lambda n, t="String", ex="": f'<attribute name="{n}" optional="YES" attributeType="{t}" {ex}/>'
def r(n, d, inv=None, many=False, ex="", rule="Nullify"):
    i = f' inverseName="{inv[0]}" inverseEntity="{inv[1]}"' if inv else ""
    return f'<relationship name="{n}" optional="YES" {"toMany=\"YES\"" if many else "maxCount=\"1\""} deletionRule="{rule}" destinationEntity="{d}"{i} {ex}/>'
R0 = r("r", "P", many=True)
P = {
 "a_inv_on_dest_root": model(ent(R0 + r("s", "C", ("x", "P"), many=True), name="P") + ent(r("x", "P", ("s", "P")), name="C", extra='parentEntity="P"')),
 "b_inv_on_other": model(ent(R0, name="P") + ent(r("s", "C", ("x", "Q"), many=True), name="Q") + ent(r("x", "Q", ("s", "Q")), name="C", extra='parentEntity="P"')),
 "c_other_root": model(ent(R0, name="P") + ent(r("y", "C", ("x", "D"), many=True), name="D") + ent(r("x", "D", ("y", "D")), name="C", extra='parentEntity="P"')),
 "d_both_children": model(ent(R0, name="P") + ent(r("y", "C", ("x", "D"), many=True), name="D", extra='parentEntity="P"') + ent(r("x", "D", ("y", "D")), name="C", extra='parentEntity="P"')),
 "e_dest_mid": model(ent(R0, name="P") + ent(r("y", "G", ("x", "M"), many=True), name="M", extra='parentEntity="P"') + ent(r("x", "M", ("y", "M")), name="G", extra='parentEntity="M"')),
 "f_dest_mid_noinv_back": model(ent(R0, name="P") + ent(at("m"), name="M", extra='parentEntity="P"') + ent(r("x", "M"), name="G", extra='parentEntity="M"')),
 "g_one_to_many_pair_same_child": model(ent(R0, name="P") + ent(r("x", "C", ("y", "C")) + r("y", "C", ("x", "C"), many=True), name="C", extra='parentEntity="P"')),
 "h_x_dest_parent_inv_many_on_parent": model(ent(R0 + r("s", "C", ("x", "P"), many=True), name="P") + ent(at("c") + r("x", "P", ("s", "P")), name="C", extra='parentEntity="P"')),
 "i_abstract_chain": model(ent(r("date", "A", many=True), name="A", extra='isAbstract="YES"') + ent(r("psi", "Z", many=True) + r("omega", "Z", ("tau", "Z"), many=True), name="L", extra='parentEntity="A"') + ent(at("z"), name="Ac", extra='parentEntity="L" isAbstract="YES"') + ent(r("tau", "L", ("omega", "L")), name="Z", extra='parentEntity="Ac"')),
}
cases = [case(k, make(k, {"A": v})) for k, v in P.items()]
if __name__ == "__main__":
    res = harness.run(cases, sys.argv[1] if len(sys.argv) > 1 else "dg12"); report(res, verbose=False)
