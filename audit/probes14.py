"""Diagnostics probes (momc-diag): aggregate operators at the end of a derived key path."""
import sys; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
from probelib import *
import harness
def ent(body="", name="E", extra=""): return f'<entity name="{name}" representedClassName="{name}" syncable="YES" {extra}>{body}</entity>'
at = lambda n, t="String", ex="": f'<attribute name="{n}" optional="YES" attributeType="{t}" {ex}/>'
kids = '<relationship name="kids" optional="YES" toMany="YES" deletionRule="Nullify" destinationEntity="F" inverseName="p" inverseEntity="F"/>'
F = ent(at("k", "Integer 32") + '<relationship name="p" optional="YES" maxCount="1" deletionRule="Nullify" destinationEntity="E" inverseName="kids" inverseEntity="E"/>', name="F")
def der(expr): return model(ent(at("a", "Integer 32") + kids + at("n", "Integer 32", f'derived="YES" derivationExpression="{expr}"')) + F)
P = {f"op{i}": der(x) for i, x in enumerate(["kids.k.@sum", "kids.k.@max", "kids.k.@bogus", "kids.@count", "kids.@sum", "a.@sum", "kids.p.@count", "kids.zz.@sum", "zz.k.@sum", "kids.k.@sum.x", "kids.@count.k", "kids.k.@count"])}
cases = [case(k, make(k, {"A": v})) for k, v in P.items()]
if __name__ == "__main__":
    res = harness.run(cases, sys.argv[1] if len(sys.argv) > 1 else "dg4"); report(res, verbose=False)
