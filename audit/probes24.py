"""Diagnostics probes (momc-diag): two to-many relationships without inverse in one hierarchy (SQL layout crash)."""
import sys; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
from probelib import *
import harness
def ent(body="", name="E", extra=""): return f'<entity name="{name}" representedClassName="{name}" syncable="YES" {extra}>{body}</entity>'
at = lambda n, t="String", ex="": f'<attribute name="{n}" optional="YES" attributeType="{t}" {ex}/>'
def r(n, d, inv=None, many=False, ex="", rule="Nullify"):
    i = f' inverseName="{inv[0]}" inverseEntity="{inv[1]}"' if inv else ""
    return f'<relationship name="{n}" optional="YES" {"toMany=\"YES\"" if many else "maxCount=\"1\""} deletionRule="{rule}" destinationEntity="{d}"{i} {ex}/>'
C = lambda body="": ent(at("c") + body, name="C", extra='parentEntity="P"')
P = {
 "t1_P_P__C_P": model(ent(r("r", "P", many=True), name="P") + C(r("s", "P", many=True))),
 "t2_P_P__C_C": model(ent(r("r", "P", many=True), name="P") + C(r("s", "C", many=True))),
 "t3_P_C__C_P": model(ent(r("r", "C", many=True), name="P") + C(r("s", "P", many=True))),
 "t4_P_P__Q_P": model(ent(r("r", "P", many=True), name="P") + ent(r("s", "P", many=True), name="Q") + C()),
 "t5_same_ent": model(ent(r("r", "P", many=True) + r("s", "P", many=True), name="P") + C()),
 "t6_P_P__P_C": model(ent(r("r", "P", many=True) + r("s", "C", many=True), name="P") + C()),
 "t7_with_toone": model(ent(r("r", "P", many=True), name="P") + C(r("s", "P", many=True) + r("x", "P"))),
 "t8_two_roots": model(ent(r("r", "P", many=True), name="P") + C() + ent(r("r", "Q", many=True), name="Q") + ent(at("c"), name="D", extra='parentEntity="Q"')),
 "t9_three": model(ent(r("r", "P", many=True), name="P") + C(r("s", "P", many=True)) + ent(r("t", "P", many=True), name="D", extra='parentEntity="C"')),
 "t10_dest_child_only": model(ent(r("r", "C", many=True), name="P") + C(r("s", "C", many=True)) + ent(at("d"), name="D", extra='parentEntity="C"')),
 "t11_P_P__C_P_inv": model(ent(r("r", "P", many=True), name="P") + C(r("s", "P", ("t", "P"), many=True)) ),
 "t12_P_P__C_P_ordered": model(ent(r("r", "P", many=True), name="P") + C(r("s", "P", many=True, ex='ordered="YES"'))),
}
cases = [case(k, make(k, {"A": v})) for k, v in P.items()]
if __name__ == "__main__":
    res = harness.run(cases, sys.argv[1] if len(sys.argv) > 1 else "dg14"); report(res, verbose=False)
