"""Diagnostics probes, third batch (momc-diag): derived attribute key paths, composite ordering."""
import sys; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
from probelib import *
import harness
def ent(body="", name="E", extra=""): return f'<entity name="{name}" representedClassName="{name}" syncable="YES" {extra}>{body}</entity>'
at = lambda n, t="String", ex="": f'<attribute name="{n}" optional="YES" attributeType="{t}" {ex}/>'
rel = lambda n, d="F", ex="": f'<relationship name="{n}" optional="YES" maxCount="1" deletionRule="Nullify" destinationEntity="{d}" {ex}/>'
tomany = lambda n, d="F", ex="": f'<relationship name="{n}" optional="YES" toMany="YES" deletionRule="Nullify" destinationEntity="{d}" {ex}/>'
F = ent(at("a") + at("n", "Integer 32"), name="F")
comp = lambda n, body: f'<composite name="{n}">{body}</composite>'
cattr = lambda n, c: at(n, "Composite", f'composite="{c}"')
T17 = harness.DEFAULT_ARGS[:3] + ["17.0"] + harness.DEFAULT_ARGS[4:]
P = {}
def add(k, v, args=None): P[k] = (v, args)
def der(expr, t="String", extra_body="", name="d"):
    return model(ent(at("a") + at("n", "Integer 32") + tomany("kids") + rel("r") + at(name, t, f'derived="YES" derivationExpression="{expr}"') + extra_body) + F)
for k, (expr, t) in {
 "d_a": ("a", "String"), "d_zz": ("zz", "String"), "d_r_a": ("r.a", "String"), "d_r_zz": ("r.zz", "String"),
 "d_r": ("r", "String"), "d_kids_count": ("kids.@count", "Integer 32"), "d_kids_a": ("kids.a", "String"),
 "d_upper": ("uppercase:(a)", "String"), "d_upper_zz": ("uppercase:(zz)", "String"), "d_canon_n": ("canonical:(n)", "Integer 32"),
 "d_now": ("now()", "Date"), "d_a_b": ("a.b", "String"), "d_self": ("d", "String"), "d_type_mismatch": ("n", "String"),
 "d_type_mismatch2": ("a", "Integer 32"), "d_lower_n": ("lowercase:(n)", "String"), "d_count_a": ("kids.@sum.n", "Integer 32"),
 "d_sum_n": ("kids.@count", "String"), "d_empty": ("", "String"), "d_space": (" a ", "String"), "d_dollar": ("$a", "String"),
 "d_r_r": ("r.r", "String"), "d_atcount": ("@count", "Integer 32"),
}.items(): add(k, der(expr, t))
add("d_nonderived_expr", model(ent(at("a") + at("d", "String", 'derivationExpression="zz"')) + F))
add("d_comp_in", model(ent(cattr("c", "A") + at("d", "String", 'derived="YES" derivationExpression="c.x"')) + comp("A", at("x"))), T17)
add("d_comp_in2", model(ent(cattr("c", "A") + at("d", "String", 'derived="YES" derivationExpression="x"')) + comp("A", at("x"))), T17)
add("d_inherit", model(ent(at("pa"), name="P") + ent(at("d", "String", 'derived="YES" derivationExpression="pa"'), name="E", extra='parentEntity="P"')))
add("d_transient", model(ent(at("a") + at("d", "String", 'derived="YES" transient="YES" derivationExpression="a"'))))
add("d_nounder", model(ent(at("a") + at("d", "String", 'derived="YES"'))))
add("d_fetched", model(ent(at("a") + at("d", "String", 'derived="YES" derivationExpression="a"') + '<fetchedProperty name="fp"><fetchRequest name="fp" entity="E"/></fetchedProperty>')))
# composite ordering
add("c_rec_el", model(ent(cattr("c", "A")) + comp("A", cattr("x", "A") + '<attribute name="y" optional="YES"/>')), T17)
add("c_empty_ent_warn", model(ent(rel("r")) + F + comp("A", "") + ent(rel("s"), name="G")), T17)
add("c_ent_idxerr", model(ent(at("a") + '<fetchIndex name="i"><fetchIndexElement property="zz" type="Binary" order="ascending"/></fetchIndex>') + comp("A", at("x", "Binary", 'allowsExternalBinaryDataStorage="YES"'))), T17)
add("c_gate_ent_warn", model(ent(rel("r")) + F + comp("A", "")))
add("c_gate_warn_empty", model(ent(at("a")) + comp("A", "") + comp("B", at("x"))))
add("c_ent_abstract", model(ent(at("a"), extra='isAbstract="YES"') + comp("A", at("x", "Foo"))), T17)
add("c_objid2", model(ent(cattr("c", "A")) + comp("A", at("x", "Object ID"))), T17)
add("c_objid_ent", model(ent(at("o", "Object ID"))))
add("c_el_dup_rsv", model(ent(cattr("c", "A")) + comp("A", at("description") + at("x", "Transformable"))), T17)
add("c_composite_el_comp", model(ent(cattr("c", "A")) + comp("A", cattr("x", "Nope"))), T17)
# relationship edge cases
add("inv_noent", model(ent(rel("r", ex='inverseName="s"')) + ent(rel("s", "E", ex='inverseName="r" inverseEntity="E"'), name="F")))
add("inv_ent_noname", model(ent(rel("r", ex='inverseEntity="F"')) + F))
add("inv_to_missing_ent", model(ent(rel("r", ex='inverseName="s" inverseEntity="Nope"')) + F))
add("inv_dest_missing_has_inv", model(ent(rel("r", d="Nope", ex='inverseName="s" inverseEntity="F"')) + ent(rel("s", "E", ex='inverseName="r" inverseEntity="E"'), name="F")))
add("mm_nonrecip", model(ent(tomany("r", ex='inverseName="s" inverseEntity="F"')) + ent(tomany("s", "E"), name="F")))
add("mm_nonrecip2", model(ent(tomany("r", ex='inverseName="s" inverseEntity="F"')) + ent(tomany("s", "E", ex='inverseName="q" inverseEntity="E"') + tomany("q", "F"), name="F")))
add("mm_ok", model(ent(tomany("r", ex='inverseName="s" inverseEntity="F"')) + ent(tomany("s", "E", ex='inverseName="r" inverseEntity="E"'), name="F")))
add("oneway_tomany_toone", model(ent(tomany("r", ex='inverseName="s" inverseEntity="F"')) + ent(rel("s", "E"), name="F")))
add("toone_nonrecip_toone", model(ent(rel("r", ex='inverseName="s" inverseEntity="F"')) + ent(rel("s", "E"), name="F")))
add("nonrecip_other", model(ent(rel("r", ex='inverseName="s" inverseEntity="F"')) + ent(rel("s", "E", ex='inverseName="q" inverseEntity="E"') + rel("q", "F"), name="F")))
add("selfinv_wrong", model(ent(rel("r", "E", ex='inverseName="s" inverseEntity="E"') + rel("s", "E"))))
add("name_clash_attr_rel_sub", model(ent(at("x"), name="P") + ent(rel("x"), name="E", extra='parentEntity="P"') + F))
add("name_clash_child_child", model(ent(at("a"), name="P") + ent(at("x"), name="C1", extra='parentEntity="P"') + ent(at("x"), name="C2", extra='parentEntity="P"')))
add("name_clash_grand", model(ent(at("x"), name="P") + ent(at("y"), name="C", extra='parentEntity="P"') + ent(at("x"), name="G", extra='parentEntity="C"')))
add("res_rel", model(ent(rel("description")) + F))
add("res_tomany", model(ent(tomany("hash") + rel("class")) + F))
add("res_fetched", model(ent(at("a") + '<fetchedProperty name="description"><fetchRequest name="fp" entity="E"/></fetchedProperty>')))
add("res_ci", model(ent(at("Description") + at("OBJECTID") + at("Entity"))))
add("res_underscore", model(ent(at("_isKVOA") + at("zone") + at("willSave") + at("isInserted") + at("copy") + at("mutableCopy"))))
add("res_apple_more", model(ent(at("className") + at("classDescription") + at("superclass") + at("isa") + at("debugDescription") + at("changedValues") + at("faultingState"))))
cases = [case(k, make(k, {"A": v[0]}), **({"args": v[1]} if v[1] else {})) for k, v in P.items()]
if __name__ == "__main__":
    tag = sys.argv[1] if len(sys.argv) > 1 else "dg3"
    res = harness.run(cases, tag); report(res, verbose=False)
