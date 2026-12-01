"""Diagnostics probes (momc-diag): where an entity's fetch index messages sit among its other messages."""
import sys; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
from probelib import *
import harness
def ent(body="", name="E", extra=""): return f'<entity name="{name}" representedClassName="{name}" syncable="YES" {extra}>{body}</entity>'
at = lambda n, t="String", ex="": f'<attribute name="{n}" optional="YES" attributeType="{t}" {ex}/>'
relno = '<relationship name="r" optional="YES" maxCount="1" deletionRule="Nullify" destinationEntity="E"/>'
bad_ix = '<fetchIndex name="i"><fetchIndexElement property="zz" type="Binary" order="ascending"/></fetchIndex>'
empty_ix = '<fetchIndex name="j"></fetchIndex>'
bad_uc = '<uniquenessConstraints><uniquenessConstraint><constraint value="zz"/></uniquenessConstraint></uniquenessConstraints>'
many = "".join(at(f"p{i}") for i in range(101))
P = {
 "abs_ix": model(ent(at("a") + relno + bad_ix, extra='isAbstract="YES"')),
 "many_ix": model(ent(many + relno + bad_ix)),
 "uc_ix": model(ent(at("a") + relno + bad_ix + bad_uc)),
 "ix_empty_uc": model(ent(at("a") + relno + empty_ix + bad_uc)),
 "all4": model(ent(many + relno + bad_ix + bad_uc, extra='isAbstract="YES"')),
 "two_ents": model(ent(at("a") + bad_ix, name="E1") + ent(relno.replace('"E"', '"E2"'), name="E2")),
 "two_ents_rev": model(ent(relno.replace('"E"', '"E2"'), name="E1") + ent(at("a") + bad_ix, name="E2")),
 "child_parent": model(ent(at("a") + bad_ix, name="P") + ent(relno.replace('"E"', '"P"') + bad_ix.replace('"i"', '"k"'), name="C", extra='parentEntity="P"')),
 "empty_only": model(ent(at("a") + relno + empty_ix)),
 "rtree": model(ent(at("a") + relno + '<fetchIndex name="i"><fetchIndexElement property="a" type="RTree" order="ascending"/></fetchIndex>')),
 "idx_with_warn_after": model(ent(at("a") + bad_ix, name="B") + ent(at("b") + relno.replace('"E"', '"A"'), name="A")),
}
cases = [case(k, make(k, {"A": v})) for k, v in P.items()]
if __name__ == "__main__":
    res = harness.run(cases, sys.argv[1] if len(sys.argv) > 1 else "dg10"); report(res, verbose=False)
