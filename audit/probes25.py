"""Diagnostics probes (momc-diag): checks of the rule for the SQL layout crash (audit/probes24.py t3)."""
import sys; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
from probelib import *
import harness
exec(open("/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit/probes24.py").read().split("P = {")[0].split("import harness")[1])
C = lambda body="": ent(at("c") + body, name="C", extra='parentEntity="P"')
P = {
 "u1": model(ent(r("r", "C", many=True), name="P") + C() + ent(r("s", "P", many=True), name="Q")),
 "u2": model(ent(r("r", "C", many=True), name="P") + C(r("s", "C", many=True))),
 "u3": model(ent(r("r", "C", many=True), name="P") + C(r("s", "C", many=True)) + ent(at("d"), name="D", extra='parentEntity="C"')),
 "u4": model(ent(r("s", "P", many=True), name="P") + ent(r("r", "G", many=True), name="M", extra='parentEntity="P"') + ent(at("g"), name="G", extra='parentEntity="M"')),
 "u5": model(ent(r("r", "C", many=True), name="P") + C(r("s", "P", ("t", "C"), many=True) + r("t", "C", ("s", "P"), many=True))),
 "u6": model(ent(r("r", "C", many=True, ex='ordered="YES"'), name="P") + C(r("s", "P", many=True))),
 "u7": model(ent(r("r", "C", ("s", "P"), many=True), name="P") + C(r("s", "P", ("r", "C"), many=True))),
 "u8": model(ent(r("r", "C", many=True) + r("q", "P", many=True), name="P") + C()),
 "u9": model(ent(r("r", "C", many=True), name="P") + C() + ent(r("s", "P", many=True), name="D", extra='parentEntity="C"')),
 "u10": model(ent(r("r", "C", many=True, ex='transient="YES"'), name="P") + C(r("s", "P", many=True))),
 "u11": model(ent(r("r", "C", many=True), name="P") + C(r("s", "P", many=True, ex='transient="YES"'))),
}
cases = [case(k, make(k, {"A": v})) for k, v in P.items()]
if __name__ == "__main__":
    res = harness.run(cases, sys.argv[1] if len(sys.argv) > 1 else "dg15"); report(res, verbose=False)
