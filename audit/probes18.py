"""Diagnostics probes (momc-diag): minimal cases of r2152 (model cannot be optimized)."""
import sys; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
from probelib import *
import harness
def ent(body="", name="E", extra=""): return f'<entity name="{name}" representedClassName="{name}" syncable="YES" {extra}>{body}</entity>'
at = lambda n, t="String", ex="": f'<attribute name="{n}" optional="YES" attributeType="{t}" {ex}/>'
def r(n, d, inv=None, many=False, ex="", rule="Nullify"):
    i = f' inverseName="{inv[0]}" inverseEntity="{inv[1]}"' if inv else ""
    return f'<relationship name="{n}" optional="YES" {"toMany=\"YES\"" if many else "maxCount=\"1\""} deletionRule="{rule}" destinationEntity="{d}"{i} {ex}/>'
pair = lambda e: r("x", e, ("y", e)) + r("y", e, ("x", e))
P = {
 "min": model(ent(r("r", "P", many=True), name="P") + ent(pair("C"), name="C", extra='parentEntity="P"')),
 "r_to_one": model(ent(r("r", "P"), name="P") + ent(pair("C"), name="C", extra='parentEntity="P"')),
 "r_to_many_dest_C": model(ent(r("r", "C", many=True), name="P") + ent(pair("C"), name="C", extra='parentEntity="P"')),
 "r_on_other": model(ent(r("r", "P", many=True), name="Q") + ent(at("p"), name="P") + ent(pair("C"), name="C", extra='parentEntity="P"')),
 "r_on_other_dest_C": model(ent(r("r", "C", many=True), name="Q") + ent(at("p"), name="P") + ent(pair("C"), name="C", extra='parentEntity="P"')),
 "pair_many": model(ent(r("r", "P", many=True), name="P") + ent(r("x", "C", ("y", "C"), many=True) + r("y", "C", ("x", "C"), many=True), name="C", extra='parentEntity="P"')),
 "pair_1m": model(ent(r("r", "P", many=True), name="P") + ent(r("x", "C", ("y", "C")) + r("y", "C", ("x", "C"), many=True), name="C", extra='parentEntity="P"')),
 "self_single": model(ent(r("r", "P", many=True), name="P") + ent(r("x", "C", ("x", "C")), name="C", extra='parentEntity="P"')),
 "pair_other_entity": model(ent(r("r", "P", many=True), name="P") + ent(r("x", "D", ("y", "C")), name="C", extra='parentEntity="P"') + ent(r("y", "C", ("x", "D")), name="D")),
 "pair_on_root": model(ent(r("r", "P", many=True) + pair("P"), name="P") + ent(at("c"), name="C", extra='parentEntity="P"')),
 "r_inverse": model(ent(r("r", "P", ("s", "P"), many=True) + r("s", "P", ("r", "P"), many=True), name="P") + ent(pair("C"), name="C", extra='parentEntity="P"')),
 "r_dest_P_noparent_pair": model(ent(r("r", "P", many=True), name="P") + ent(pair("D"), name="D")),
 "one_child_one_to_one_no_x": model(ent(r("r", "P", many=True), name="P") + ent(r("x", "C"), name="C", extra='parentEntity="P"')),
 "two_children": model(ent(r("r", "P", many=True), name="P") + ent(pair("C"), name="C", extra='parentEntity="P"') + ent(at("d"), name="D", extra='parentEntity="P"')),
 "grandchild": model(ent(r("r", "P", many=True), name="P") + ent(at("c"), name="C", extra='parentEntity="P"') + ent(pair("G"), name="G", extra='parentEntity="C"')),
 "pair_hm": model(ent(r("r", "P", many=True), name="P") + ent(r("x", "C", ("y", "C"), ex='versionHashModifier="rv"') + r("y", "C", ("x", "C")), name="C", extra='parentEntity="P"')),
}
cases = [case(k, make(k, {"A": v})) for k, v in P.items()]
if __name__ == "__main__":
    res = harness.run(cases, sys.argv[1] if len(sys.argv) > 1 else "dg8"); report(res, verbose=False)
