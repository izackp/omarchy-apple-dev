"""Diagnostics probes (momc-diag): spellings of attributeType."""
import sys; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
from probelib import *
import harness
def ent(body="", name="E", extra=""): return f'<entity name="{name}" representedClassName="{name}" syncable="YES" {extra}>{body}</entity>'
at = lambda n, t: f'<attribute name="{n}" optional="YES" attributeType="{t}"/>'
types = ["ObjectID", "Object ID", "Object Id", "NSObjectIDAttributeType", "Undefined", "Integer", "Binary Data", "Float32", "Date", "Decimal", "integer 16", "String ", "Transformable", "Int", "2000", "Composite"]
P = {f"ty{i}": model(ent(at("a", t))) for i, t in enumerate(types)}
cases = [case(k, make(k, {"A": v})) for k, v in P.items()]
if __name__ == "__main__":
    res = harness.run(cases, sys.argv[1] if len(sys.argv) > 1 else "dg16"); report(res, verbose=False)
