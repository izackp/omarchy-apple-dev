"""Diagnostics probes (momc-diag): which relationship Core Data names when it cannot build the optimized model."""
import sys; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
from probelib import *
import harness
def ent(body="", name="E", extra=""): return f'<entity name="{name}" representedClassName="{name}" syncable="YES" {extra}>{body}</entity>'
at = lambda n, t="String", ex="": f'<attribute name="{n}" optional="YES" attributeType="{t}" {ex}/>'
def r(n, d, inv=None, many=False, ex="", rule="Nullify", opt="YES"):
    i = f' inverseName="{inv[0]}" inverseEntity="{inv[1]}"' if inv else ""
    return f'<relationship name="{n}" optional="{opt}" {"toMany=\"YES\"" if many else "maxCount=\"1\""} deletionRule="{rule}" destinationEntity="{d}"{i} {ex}/>'
R0 = ent(r("r", "P", many=True), name="P")
P = {
 "unrelated": model(R0 + ent(at("q"), name="Q") + ent(r("x", "Q"), name="D", extra='parentEntity="Q"')),
 "r0_transient": model(ent(r("r", "P", many=True, ex='transient="YES"'), name="P") + ent(r("x", "C"), name="C", extra='parentEntity="P"')),
 "x_transient": model(R0 + ent(r("x", "C", ex='transient="YES"'), name="C", extra='parentEntity="P"')),
 "r0_ordered": model(ent(r("r", "P", many=True, ex='ordered="YES"'), name="P") + ent(r("x", "C"), name="C", extra='parentEntity="P"')),
 "r0_one_to_many": model(ent(r("r", "P", ("s", "P"), many=True) + r("s", "P", ("r", "P")), name="P") + ent(r("x", "C"), name="C", extra='parentEntity="P"')),
 "r0_other_inv": model(ent(r("r", "P", ("s", "Q"), many=True), name="P") + ent(r("s", "P", ("r", "P")), name="Q") + ent(r("x", "C"), name="C", extra='parentEntity="P"')),
 "order_yx": model(R0 + ent(r("y", "C") + r("x", "C"), name="C", extra='parentEntity="P"')),
 "order_name_vs_doc": model(R0 + ent(r("b", "C") + r("a", "C"), name="C", extra='parentEntity="P"')),
 "two_ents": model(R0 + ent(r("z", "C"), name="C", extra='parentEntity="P"') + ent(r("a", "D"), name="D", extra='parentEntity="P"')),
 "two_ents_rev": model(R0 + ent(r("a", "D"), name="D", extra='parentEntity="P"') + ent(r("z", "C"), name="C", extra='parentEntity="P"')),
 "two_ents_names": model(R0 + ent(r("a", "D"), name="Z", extra='parentEntity="P"') + ent(r("z", "C"), name="B", extra='parentEntity="P"')),
 "x_nonopt": model(R0 + ent(r("x", "C", opt="NO"), name="C", extra='parentEntity="P"')),
 "x_ui": model(R0 + ent(r("x", "C", ex='versionHashModifier="m" renamingIdentifier="old"').replace("/>", '><userInfo><entry key="k" value="v"/><entry key="a" value="b"/></userInfo></relationship>'), name="C", extra='parentEntity="P"')),
 "x_rules": model(R0 + ent(r("x", "C", rule="Cascade", ex='minCount="0"'), name="C", extra='parentEntity="P"')),
 "x_deny": model(R0 + ent(r("x", "C", rule="Deny"), name="C", extra='parentEntity="P"')),
 "x_noaction": model(R0 + ent(r("x", "C", rule="No Action"), name="C", extra='parentEntity="P"')),
 "x_toone_nomax": model(R0 + ent('<relationship name="x" optional="YES" deletionRule="Nullify" destinationEntity="C"/>', name="C", extra='parentEntity="P"')),
 "r_dest_child_only": model(ent(at("q"), name="P") + ent(r("r", "C", many=True), name="Q") + ent(r("x", "C"), name="C", extra='parentEntity="P"') + ent(at("g"), name="G", extra='parentEntity="C"')),
 "x_on_parent_dest_child": model(ent(r("r", "P", many=True) + r("x", "P"), name="P") + ent(at("c"), name="C", extra='parentEntity="P"')),
 "multi_version_cur": model(R0 + ent(r("x", "C"), name="C", extra='parentEntity="P"')),
}
cases = [case(k, make(k, {"A": v})) for k, v in P.items()]
if __name__ == "__main__":
    res = harness.run(cases, sys.argv[1] if len(sys.argv) > 1 else "dg9"); report(res, verbose=False)
