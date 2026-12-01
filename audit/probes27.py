"""Diagnostics probes (momc-diag): "CoreData: error: Cannot use uniqueness constraints ..." (printed while Core Data builds the .omo)."""
import sys; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
from probelib import *
import harness
def ent(body="", name="E", extra=""): return f'<entity name="{name}" representedClassName="{name}" syncable="YES" {extra}>{body}</entity>'
at = lambda n, t="String": f'<attribute name="{n}" optional="YES" attributeType="{t}"/>'
def uc(*tuples): return "<uniquenessConstraints>" + "".join("<uniquenessConstraint>" + "".join(f'<constraint value="{v}"/>' for v in t) + "</uniquenessConstraint>" for t in tuples) + "</uniquenessConstraints>"
def r(n, d, inv, many=False, rule="Nullify", opt=True, ex=""):
    return (f'<relationship name="{n}" {"optional=\"YES\" " if opt else ""}{"toMany=\"YES\"" if many else "maxCount=\"1\""} deletionRule="{rule}" '
            f'destinationEntity="{d}" inverseName="{inv[0]}" inverseEntity="{inv[1]}" {ex}/>')
def pair(owner, dest, name="r", inv="s", many=True, rule="Nullify", mand=True):
    """(rel on owner, rel on dest): owner.name to-many/one with mandatory to-one inverse dest.inv"""
    return r(name, dest, (inv, dest), many=many, rule=rule), r(inv, owner, (name, owner), many=False, opt=not mand)
def mk(owner_extra="", dest_extra="", **kw):
    a, b = pair("P", "B", **kw)
    return a, b
P = {}
a, b = pair("P", "B"); P["a_own"] = model(ent(at("x") + a + uc(("x",)), name="P") + ent(b, name="B"))
a, b = pair("P", "B", rule="Cascade"); P["b_own_cascade"] = model(ent(at("x") + a + uc(("x",)), name="P") + ent(b, name="B"))
a, b = pair("C", "B"); P["c_child_rel_parent_uc"] = model(ent(at("x") + uc(("x",)), name="P") + ent(a, name="C", extra='parentEntity="P"') + ent(b, name="B"))
a, b = pair("C", "B", rule="Cascade"); P["c2_cascade"] = model(ent(at("x") + uc(("x",)), name="P") + ent(a, name="C", extra='parentEntity="P"') + ent(b, name="B"))
a, b = pair("P", "B"); P["d_parent_rel_child_uc"] = model(ent(a, name="P") + ent(at("x") + uc(("x",)), name="C", extra='parentEntity="P"') + ent(b, name="B"))
a, b = pair("P", "B", rule="Cascade"); P["d2_cascade"] = model(ent(a, name="P") + ent(at("x") + uc(("x",)), name="C", extra='parentEntity="P"') + ent(b, name="B"))
a, b = pair("C", "B"); P["e_multi_uc"] = model(ent(at("x") + at("y") + at("z") + uc(("x", "y"), ("z",), ("x", "y", "z")), name="P") + ent(a, name="C", extra='parentEntity="P"') + ent(b, name="B"))
a1, b1 = pair("C", "B", name="r1", inv="s1"); a2, b2 = pair("C", "B", name="r0", inv="s0")
P["f_two_rels"] = model(ent(at("x") + uc(("x",)), name="P") + ent(a1 + a2, name="C", extra='parentEntity="P"') + ent(b1 + b2, name="B"))
a, b = pair("Q", "B"); P["g_other_tree"] = model(ent(at("x") + uc(("x",)), name="P") + ent(a, name="Q") + ent(b, name="B"))
a, b = pair("P", "B"); P["i_siblings"] = model(ent(a, name="P") + ent(at("x") + uc(("x",)), name="C1", extra='parentEntity="P"') + ent(at("y"), name="C2", extra='parentEntity="P"') + ent(b, name="B"))
a, b = pair("P", "B", many=False); P["h_one_to_one"] = model(ent(at("x") + a + uc(("x",)), name="P") + ent(b, name="B"))
a, b = pair("C", "B", many=False); P["h2_one_to_one_child"] = model(ent(at("x") + uc(("x",)), name="P") + ent(a, name="C", extra='parentEntity="P"') + ent(b, name="B"))
a, b = pair("C", "B", mand=False); P["j_optional_inverse"] = model(ent(at("x") + uc(("x",)), name="P") + ent(a, name="C", extra='parentEntity="P"') + ent(b, name="B"))
a, b = pair("C", "B", rule="Deny"); P["k_deny"] = model(ent(at("x") + uc(("x",)), name="P") + ent(a, name="C", extra='parentEntity="P"') + ent(b, name="B"))
a, b = pair("C", "B", rule="No Action"); P["k2_noaction"] = model(ent(at("x") + uc(("x",)), name="P") + ent(a, name="C", extra='parentEntity="P"') + ent(b, name="B"))
a, b = pair("G", "B"); P["l_grandchild"] = model(ent(at("x") + uc(("x",)), name="P") + ent(at("c"), name="C", extra='parentEntity="P"') + ent(a, name="G", extra='parentEntity="C"') + ent(b, name="B"))
a, b = pair("C", "B"); P["m_uc_on_both"] = model(ent(at("x") + uc(("x",)), name="P") + ent(at("y") + a + uc(("y",)), name="C", extra='parentEntity="P"') + ent(b, name="B"))
a, b = pair("C", "B"); P["n_ordered"] = model(ent(at("x") + uc(("x",)), name="P") + ent(a.replace('toMany="YES"', 'toMany="YES" ordered="YES"'), name="C", extra='parentEntity="P"') + ent(b, name="B"))
a, b = pair("C", "B"); P["o_transient_rel"] = model(ent(at("x") + uc(("x",)), name="P") + ent(a.replace('/>', ' transient="YES"/>'), name="C", extra='parentEntity="P"') + ent(b, name="B"))
cases = [case(k, make(k, {"A": v})) for k, v in P.items()]
if __name__ == "__main__":
    res = harness.run(cases, sys.argv[1] if len(sys.argv) > 1 else "dg17"); report(res, verbose=False)
