"""Diagnostics probes, second batch (momc-diag): composites at iOS 17, inverse lookup, flags, ranges."""
import sys; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
from probelib import *
import harness
def ent(body="", name="E", extra=""): return f'<entity name="{name}" representedClassName="{name}" syncable="YES" {extra}>{body}</entity>'
at = lambda n, t="String", ex="": f'<attribute name="{n}" optional="YES" attributeType="{t}" {ex}/>'
rel = lambda n, d="F", ex="": f'<relationship name="{n}" optional="YES" maxCount="1" deletionRule="Nullify" destinationEntity="{d}" {ex}/>'
tomany = lambda n, d="F", ex="": f'<relationship name="{n}" optional="YES" toMany="YES" deletionRule="Nullify" destinationEntity="{d}" {ex}/>'
F = ent(at("a"), name="F")
comp = lambda n, body: f'<composite name="{n}">{body}</composite>'
cattr = lambda n, c: at(n, "Composite", f'composite="{c}"')
T17 = harness.DEFAULT_ARGS[:3] + ["17.0"] + harness.DEFAULT_ARGS[4:]
assert "17.0" in T17 and "--module" in T17
P = {}   # name -> (text, args)
def add(k, v, args=None): P[k] = (v, args)
for k, v in {
 "c_rec": model(ent(cattr("c", "A")) + comp("A", cattr("x", "A"))),
 "c_rec2": model(ent(cattr("c", "A")) + comp("A", cattr("x", "B")) + comp("B", cattr("y", "A"))),
 "c_rec3": model(ent(cattr("c", "A")) + comp("A", cattr("x", "B")) + comp("B", cattr("y", "C")) + comp("C", cattr("z", "A"))),
 "c_objid": model(ent(cattr("c", "A")) + comp("A", at("x", "ObjectID"))),
 "c_ext": model(ent(cattr("c", "A")) + comp("A", at("x", "Binary", 'allowsExternalBinaryDataStorage="YES"'))),
 "c_undef": model(ent(cattr("c", "A")) + comp("A", '<attribute name="x" optional="YES"/>')),
 "c_dupname": model(ent(cattr("c", "A")) + comp("A", at("x")) + comp("A", at("y"))),
 "c_dupattr": model(ent(cattr("c", "A")) + comp("A", at("x") + at("x"))),
 "c_derived": model(ent(at("x") + cattr("c", "A").replace("/>", ' derived="YES" derivationExpression="x"/>')) + comp("A", at("x"))),
 "c_unknown": model(ent(cattr("c", "Nope"))),
 "c_empty": model(ent(cattr("c", "A")) + comp("A", "")),
 "c_nested": model(ent(cattr("c", "A")) + comp("A", cattr("x", "B")) + comp("B", at("y"))),
 "c_nested_empty": model(ent(cattr("c", "A")) + comp("A", cattr("x", "B")) + comp("B", "")),
 "c_unused_rec": model(ent(at("a")) + comp("A", cattr("x", "A"))),
 "c_noname_el": model(ent(cattr("c", "A")) + comp("A", '<attribute optional="YES" attributeType="String"/>')),
 "c_ent_then_comp": model(ent(cattr("c", "A") + rel("r", "Nope")) + comp("A", at("x", "ObjectID"))),
 "c_comp_then_ent": model(comp("A", at("x", "ObjectID")) + ent(cattr("c", "A") + rel("r", "Nope"))),
 "c_two_ents": model(ent(cattr("c", "A") + rel("r", "Nope"), name="E1") + ent(at("p", "Foo"), name="E2") + comp("A", cattr("x", "A"))),
 "c_transformable": model(ent(cattr("c", "A")) + comp("A", at("x", "Transformable"))),
 "c_nocomp_attr": model(ent(at("c", "Composite"))),
 "c_comp_ordered": model(ent(cattr("c", "A")) + comp("A", at("x") + at("w", "Date", 'minDateTimeInterval="9" maxDateTimeInterval="1"'))),
}.items(): add(k, v, T17)
for k, v in {
 "inv_b": model(ent(rel("r", "C", ex='inverseName="s" inverseEntity="P"'), name="E") + ent(rel("s", "E", ex='inverseName="r" inverseEntity="E"'), name="P") + ent(at("z"), name="C", extra='parentEntity="P"')),
 "inv_c": model(ent(rel("r", "P", ex='inverseName="s" inverseEntity="P"'), name="E") + ent(rel("s", "E", ex='inverseName="r" inverseEntity="E"'), name="P") + ent(at("z"), name="C", extra='parentEntity="P"')),
 "inv_d": model(ent(rel("r", "C", ex='inverseName="s"'), name="E") + ent(rel("s", "E", ex='inverseName="r" inverseEntity="E"'), name="P") + ent(at("z"), name="C", extra='parentEntity="P"')),
 "inv_e": model(ent(rel("r", "C", ex='inverseName="s" inverseEntity="C"'), name="E") + ent(rel("s", "E", ex='inverseName="r" inverseEntity="E"'), name="P") + ent(rel("t", "E"), name="C", extra='parentEntity="P"')),
 "inv_f": model(ent(rel("r", "P", ex='inverseName="s" inverseEntity="C"'), name="E") + ent(rel("s", "E", ex='inverseName="r" inverseEntity="E"'), name="C") + ent(at("z"), name="P")),
 "inv_g": model(ent(rel("r", "P", ex='inverseName="s" inverseEntity="P"'), name="E") + ent(rel("s", "E", ex='inverseName="r" inverseEntity="E"'), name="P") + ent(at("z"), name="C", extra='parentEntity="P"')),
 "inv_from_child": model(ent(rel("r", "E", ex='inverseName="s" inverseEntity="E"'), name="C", extra='parentEntity="P"') + ent(rel("s", "C", ex='inverseName="r" inverseEntity="C"'), name="E") + ent(at("z"), name="P")),
 "inv_rel_on_parent_child_dest": model(ent(rel("r", "E", ex='inverseName="s" inverseEntity="E"'), name="P") + ent(rel("s", "P", ex='inverseName="r" inverseEntity="P"'), name="E") + ent(at("z"), name="C", extra='parentEntity="P"')),
 "inv_tomany_noinv": model(ent(tomany("r")) + F),
 "inv_dangling": model(ent(rel("r", ex='inverseName="zz" inverseEntity="F"')) + F),
 "inv_dangling_tomany": model(ent(tomany("r", ex='inverseName="zz" inverseEntity="F"')) + F),
 "inv_nonrecip": model(ent(rel("r", ex='inverseName="s" inverseEntity="F"')) + ent(rel("s", "E"), name="F")),
 "inv_nonrecip_tomany": model(ent(tomany("r", ex='inverseName="s" inverseEntity="F"')) + ent(tomany("s", "E"), name="F")),
 "inv_noaction": model(ent(rel("r", ex='deletionRule="No Action"'.replace('deletionRule="No Action"', '')).replace('deletionRule="Nullify"', 'deletionRule="No Action"')) + F),
 "rc_toone_min3_max5": model(ent('<relationship name="r" optional="YES" minCount="3" maxCount="5" deletionRule="Nullify" destinationEntity="F"/>') + F),
 "rc_tomany_min2_max1": model(ent('<relationship name="r" optional="YES" toMany="YES" minCount="2" maxCount="1" deletionRule="Nullify" destinationEntity="F"/>') + F),
 "rc_tomany_max0": model(ent('<relationship name="r" optional="YES" toMany="YES" maxCount="0" deletionRule="Nullify" destinationEntity="F"/>') + F),
 "rc_tomany_min1_max1": model(ent('<relationship name="r" optional="YES" toMany="YES" minCount="1" maxCount="1" deletionRule="Nullify" destinationEntity="F"/>') + F),
 "rc_tomany_max1_noaction": model(ent('<relationship name="r" optional="YES" toMany="YES" maxCount="1" deletionRule="No Action" destinationEntity="F"/>') + F),
 "rc_toone_min2_noaction": model(ent('<relationship name="r" optional="YES" minCount="2" maxCount="1" deletionRule="No Action" destinationEntity="F"/>') + F),
 "rc_toone_max3_inv": model(ent('<relationship name="r" optional="YES" maxCount="3" minCount="2" deletionRule="Nullify" destinationEntity="F" inverseName="s" inverseEntity="F"/>') + ent('<relationship name="s" optional="YES" toMany="YES" deletionRule="Nullify" destinationEntity="E" inverseName="r" inverseEntity="E"/>', name="F")),
 "rg_int_abc": model(ent(at("i", "Integer 32", 'minValueString="abc" maxValueString="xyz"'))),
 "rg_dbl_abc": model(ent(at("d", "Double", 'minValueString="abc" maxValueString="xyz"'))),
 "rg_dec_abc": model(ent(at("d", "Decimal", 'minValueString="abc" maxValueString="xyz"'))),
 "rg_str_abc": model(ent(at("s", "String", 'minValueString="abc" maxValueString="xyz"'))),
 "rg_int_frac": model(ent(at("i", "Integer 32", 'minValueString="1.9" maxValueString="1.1" defaultValueString="1"'))),
 "rg_int_neg": model(ent(at("i", "Integer 64", 'minValueString="-1.9" maxValueString="-1.1" defaultValueString="-2"'))),
 "rg_int_big": model(ent(at("i", "Integer 16", 'minValueString="99999" maxValueString="5"'))),
 "rg_i64_big": model(ent(at("i", "Integer 64", 'minValueString="99999999999999999999" maxValueString="5"'))),
 "rg_dbl_big": model(ent(at("d", "Double", 'minValueString="1e400" maxValueString="5"'))),
 "rg_float": model(ent(at("d", "Float", 'minValueString="0.3" maxValueString="0.1" defaultValueString="0.2"'))),
 "rg_str_frac": model(ent(at("s", "String", 'minValueString="2.5" maxValueString="1.5" defaultValueString="ab"'))),
 "rg_str_def": model(ent(at("s", "String", 'minValueString="3" maxValueString="5" defaultValueString="ab"'))),
 "rg_str_def2": model(ent(at("s", "String", 'minValueString="1" maxValueString="2" defaultValueString="abcd"'))),
 "rg_date_def": model(ent(at("d", "Date", 'minDateTimeInterval="1000" maxDateTimeInterval="2000" defaultDateTimeInterval="5000"'))),
 "rg_date_def2": model(ent(at("d", "Date", 'minDateTimeInterval="1000" maxDateTimeInterval="2000" defaultDateTimeInterval="1"'))),
 "rg_bool": model(ent(at("b", "Boolean", 'defaultValueString="YES" minValueString="2"'))),
 "rg_uuid": model(ent(at("b", "UUID", 'minValueString="2"'))),
 "rg_binary": model(ent(at("b", "Binary", 'minValueString="2"'))),
 "rg_uri": model(ent(at("b", "URI", 'minValueString="2"'))),
 "rg_trans": model(ent(at("b", "Transformable", 'minValueString="2"'))),
 "rg_decimal_def": model(ent(at("d", "Decimal", 'minValueString="1.5" maxValueString="2.5" defaultValueString="3"'))),
 "rg_only_min": model(ent(at("i", "Integer 16", 'minValueString="10" defaultValueString="5"'))),
 "rg_only_max": model(ent(at("i", "Integer 16", 'maxValueString="10" defaultValueString="50"'))),
 "rg_eq_zero": model(ent(at("i", "Integer 16", 'minValueString="0" maxValueString="0" defaultValueString="0"'))),
}.items(): add(k, v)
for src in ("inv_tomany_noinv", "inv_dangling", "inv_nonrecip", "inv_noaction", "rc_tomany_max1_noaction", "rc_toone_min2_noaction"):
    for fk, fl in {"noinv": "--no-inverse-relationship-warnings", "nodel": "--no-delete-rule-warnings", "nowarn": "--no-warnings"}.items():
        add(f"{src}__{fk}", P[src][0], harness.DEFAULT_ARGS + [fl])
add("many_100plus_all", P["inv_tomany_noinv"][0].replace("<entity", "<entity", 1))
add("manyp_nomax_inv", model(ent("".join(at(f"p{i}") for i in range(101)) + rel("r")) + F), harness.DEFAULT_ARGS + ["--no-max-property-count-warnings"])
add("manyp_ws", model(ent("".join(at(f"p{i}") for i in range(101)) + rel("r")) + F), harness.DEFAULT_ARGS + ["--no-warnings"])
add("flags_all", model(ent("".join(at(f"p{i}") for i in range(101)) + rel("r", ex='deletionRule="No Action"'.replace('deletionRule="No Action"',''))) + F),
    harness.DEFAULT_ARGS + ["--no-max-property-count-warnings", "--no-delete-rule-warnings", "--no-inverse-relationship-warnings"])
cases = [case(k, make(k, {"A": v[0]}), **({"args": v[1]} if v[1] else {})) for k, v in P.items()]
if __name__ == "__main__":
    tag = sys.argv[1] if len(sys.argv) > 1 else "dg2"
    res = harness.run(cases, tag); report(res, verbose=False)
