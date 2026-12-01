"""Diagnostics probes (momc-diag): depth of the subentity holding the to-one when the SQL layout fails."""
import sys; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
from probelib import *
import harness
def ent(body="", name="E", extra=""): return f'<entity name="{name}" representedClassName="{name}" syncable="YES" {extra}>{body}</entity>'
at = lambda n, t="String", ex="": f'<attribute name="{n}" optional="YES" attributeType="{t}" {ex}/>'
def r(n, d, inv=None, many=False, ex="", rule="Nullify"):
    i = f' inverseName="{inv[0]}" inverseEntity="{inv[1]}"' if inv else ""
    return f'<relationship name="{n}" optional="YES" {"toMany=\"YES\"" if many else "maxCount=\"1\""} deletionRule="{rule}" destinationEntity="{d}"{i} {ex}/>'
names = ["E0", "E1", "E2", "E3", "E4"]
def chain(depth, x_on, abstract_mid=False, dest="E0", with_inv=False):
    es = []
    for i in range(depth + 1):
        body = at(f"a{i}")
        if i == 0: body += r("r", dest, many=True)
        if i == x_on: body += r("x", "E0")
        extra = f'parentEntity="{names[i-1]}"' if i else ""
        if abstract_mid and 0 < i < depth: extra += ' isAbstract="YES"'
        es.append(ent(body, name=names[i], extra=extra))
    return model("".join(es))
P = {f"d{d}_x{x}": chain(d, x) for d in (1, 2, 3, 4) for x in range(1, d + 1)}
P["d3_x3_abs"] = chain(3, 3, abstract_mid=True)
P["d3_x2_dest_E1"] = chain(3, 2, dest="E1")
P["d3_x3_dest_E1"] = chain(3, 3, dest="E1")
P["d3_x3_dest_E2"] = chain(3, 3, dest="E2")
P["d3_x2_dest_E2"] = chain(3, 2, dest="E2")
cases = [case(k, make(k, {"A": v})) for k, v in P.items()]
if __name__ == "__main__":
    res = harness.run(cases, sys.argv[1] if len(sys.argv) > 1 else "dg11"); report(res, verbose=False)
