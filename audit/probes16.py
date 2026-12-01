"""Diagnostics probes (momc-diag): when Core Data cannot build the optimized model (no .omo)."""
import sys; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
from probelib import *
import harness
def ent(body="", name="E", extra=""): return f'<entity name="{name}" representedClassName="{name}" syncable="YES" {extra}>{body}</entity>'
at = lambda n, t="String", ex="": f'<attribute name="{n}" optional="YES" attributeType="{t}" {ex}/>'
def r(n, d, inv=None, many=False, ex="", rule="Nullify"):
    i = f' inverseName="{inv[0]}" inverseEntity="{inv[1]}"' if inv else ""
    return f'<relationship name="{n}" optional="YES" {"toMany=\"YES\"" if many else "maxCount=\"1\""} deletionRule="{rule}" destinationEntity="{d}"{i} {ex}/>'
Pr = ent(at("p"), name="P")
P = {
 "root_pair11": model(ent(r("x", "E", ("y", "E")) + r("y", "E", ("x", "E")))),
 "child_pair11": model(Pr + ent(r("x", "C", ("y", "C")) + r("y", "C", ("x", "C")), name="C", extra='parentEntity="P"')),
 "child_self11": model(Pr + ent(r("x", "C", ("x", "C")), name="C", extra='parentEntity="P"')),
 "child_pair_nm": model(Pr + ent(r("x", "C", ("y", "C"), many=True) + r("y", "C", ("x", "C"), many=True), name="C", extra='parentEntity="P"')),
 "child_pair_1m": model(Pr + ent(r("x", "C", ("y", "C")) + r("y", "C", ("x", "C"), many=True), name="C", extra='parentEntity="P"')),
 "child_other11": model(Pr + ent(r("x", "D", ("y", "C")), name="C", extra='parentEntity="P"') + ent(r("y", "C", ("x", "D")), name="D")),
 "child_other_child11": model(Pr + ent(r("x", "D", ("y", "C")), name="C", extra='parentEntity="P"') + ent(r("y", "C", ("x", "D")), name="D", extra='parentEntity="P"')),
 "grand_pair11": model(Pr + ent(at("q"), name="C", extra='parentEntity="P"') + ent(r("x", "G", ("y", "G")) + r("y", "G", ("x", "G")), name="G", extra='parentEntity="C"')),
 "parent_pair11": model(ent(r("x", "P", ("y", "P")) + r("y", "P", ("x", "P")), name="P") + ent(at("c"), name="C", extra='parentEntity="P"')),
 "child_pair11_hm": model(Pr + ent(r("x", "C", ("y", "C"), ex='versionHashModifier="rv"') + r("y", "C", ("x", "C")), name="C", extra='parentEntity="P"')),
 "child_pair_to_parent": model(Pr + ent(r("x", "P", ("y", "C")), name="C", extra='parentEntity="P"') + "") ,
 "child_pair11_trans": model(Pr + ent(r("x", "C", ("y", "C"), ex='transient="YES"') + r("y", "C", ("x", "C"), ex='transient="YES"'), name="C", extra='parentEntity="P"')),
 "child_pair11_order": model(Pr + ent(r("y", "C", ("x", "C")) + r("x", "C", ("y", "C")), name="C", extra='parentEntity="P"')),
 "child_pair11_abstract": model(ent(at("p"), name="P", extra='isAbstract="YES"') + ent(r("x", "C", ("y", "C")) + r("y", "C", ("x", "C")), name="C", extra='parentEntity="P"')),
 "two_children_pairs": model(Pr + ent(r("x", "C", ("y", "C")) + r("y", "C", ("x", "C")), name="C", extra='parentEntity="P"') + ent(r("x2", "D", ("y2", "D")) + r("y2", "D", ("x2", "D")), name="D", extra='parentEntity="P"')),
}
cases = [case(k, make(k, {"A": v})) for k, v in P.items()]
if __name__ == "__main__":
    res = harness.run(cases, sys.argv[1] if len(sys.argv) > 1 else "dg6"); report(res, verbose=False)
