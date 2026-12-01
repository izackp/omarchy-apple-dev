"""Diagnostics probes (momc-diag): fourth batch."""
import sys; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
from probelib import *
import harness
def ent(body="", name="E", extra=""): return f'<entity name="{name}" representedClassName="{name}" syncable="YES" {extra}>{body}</entity>'
at = lambda n, t="String", ex="": f'<attribute name="{n}" optional="YES" attributeType="{t}" {ex}/>'
F = ent(at("a"), name="F")
P = {
 "toone_nomax": model(ent('<relationship name="r" optional="YES" deletionRule="Nullify" destinationEntity="F"/>') + F),
 "toone_nomax_min1": model(ent('<relationship name="r" optional="YES" minCount="1" deletionRule="Nullify" destinationEntity="F"/>') + F),
 "toone_max0": model(ent('<relationship name="r" optional="YES" maxCount="0" deletionRule="Nullify" destinationEntity="F"/>') + F),
 "tomany_nomax": model(ent('<relationship name="r" optional="YES" toMany="YES" deletionRule="Nullify" destinationEntity="F"/>') + F),
 "tomany_max2": model(ent('<relationship name="r" optional="YES" toMany="YES" maxCount="2" deletionRule="Nullify" destinationEntity="F"/>') + F),
 "toone_max2_toManyNO": model(ent('<relationship name="r" optional="YES" toMany="NO" maxCount="2" deletionRule="Nullify" destinationEntity="F"/>') + F),
 "ui_two": model(ent(at("a") + '<userInfo><entry key="a" value="1"/></userInfo><userInfo><entry key="b" value="2"/></userInfo>')),
 "fi_expr": model(ent(at("a") + '<fetchIndex name="i"><fetchIndexElement type="Binary" order="ascending" expression="a"/></fetchIndex>')),
 "fi_expr_path": model(ent(at("a") + '<relationship name="r" optional="YES" maxCount="1" deletionRule="Nullify" destinationEntity="F"/><fetchIndex name="i"><fetchIndexElement type="Binary" order="ascending" expression="r.a"/></fetchIndex>')),
 "fi_expr_bad": model(ent(at("a") + '<fetchIndex name="i"><fetchIndexElement type="Binary" order="ascending" expression="zz"/></fetchIndex>')),
 "fi_expr_rtree": model(ent(at("a", "Integer 32") + '<fetchIndex name="i"><fetchIndexElement type="RTree" order="ascending" expression="a"/></fetchIndex>')),
 "fi_expr_type": model(ent(at("a") + '<fetchIndex name="i"><fetchIndexElement type="Binary" order="ascending" expression="a" expressionType="String"/></fetchIndex>')),
 "fi_expr_func": model(ent(at("a") + '<fetchIndex name="i"><fetchIndexElement type="Binary" order="ascending" expression="uppercase:(a)" expressionType="String"/></fetchIndex>')),
 "ent_dup_prop_frs": model(ent(at("a")) + '<fetchRequest name="f" entity="E" predicateString="a == 1"/><fetchRequest name="g" entity="E" fetchLimit="-1"/>'),
 "abstract_child_dup": model(ent(at("a"), name="P", extra='isAbstract="YES"') + ent(at("b"), name="C", extra='parentEntity="P"')),
 "twoModels_dupname": model(ent(at("a")) + ent(at("a"), name="E2")),
 "rel_ordered_inv": model(ent('<relationship name="r" optional="YES" toMany="YES" ordered="YES" deletionRule="Nullify" destinationEntity="F" inverseName="s" inverseEntity="F"/>') + ent('<relationship name="s" optional="YES" toMany="YES" ordered="YES" deletionRule="Nullify" destinationEntity="E" inverseName="r" inverseEntity="E"/>', name="F")),
 "rel_ordered_mismatch": model(ent('<relationship name="r" optional="YES" toMany="YES" ordered="YES" deletionRule="Nullify" destinationEntity="F" inverseName="s" inverseEntity="F"/>') + ent('<relationship name="s" optional="YES" maxCount="1" deletionRule="Nullify" destinationEntity="E" inverseName="r" inverseEntity="E"/>', name="F")),
 "rel_cascade_both": model(ent('<relationship name="r" optional="YES" maxCount="1" deletionRule="Cascade" destinationEntity="F" inverseName="s" inverseEntity="F"/>') + ent('<relationship name="s" optional="YES" maxCount="1" deletionRule="Cascade" destinationEntity="E" inverseName="r" inverseEntity="E"/>', name="F")),
 "rel_transient": model(ent('<relationship name="r" optional="YES" maxCount="1" transient="YES" deletionRule="Nullify" destinationEntity="F"/>') + F),
 "rel_nonopt_tomany": model(ent('<relationship name="r" toMany="YES" deletionRule="Nullify" destinationEntity="F"/>') + F),
 "rel_minmax_ok": model(ent('<relationship name="r" optional="YES" toMany="YES" minCount="1" maxCount="5" deletionRule="Nullify" destinationEntity="F"/>') + F),
 "rel_negcount": model(ent('<relationship name="r" optional="YES" toMany="YES" minCount="-1" maxCount="-3" deletionRule="Nullify" destinationEntity="F"/>') + F),
 "rel_badcount": model(ent('<relationship name="r" optional="YES" toMany="YES" minCount="x" maxCount="y" deletionRule="Nullify" destinationEntity="F"/>') + F),
 "attr_optional_bad": model(ent('<attribute name="a" optional="maybe" attributeType="String"/>')),
 "attr_default_trans": model(ent(at("a", "String", 'defaultValueString="x" transient="YES"'))),
 "ent_nonopt_nodefault": model(ent('<attribute name="a" attributeType="Integer 32"/><attribute name="b" attributeType="String"/>')),
 "ent_abstract_attr_rule": model(ent(at("a"), name="P", extra='isAbstract="YES"') + ent(at("a"), name="C", extra='parentEntity="P"')),
}
cases = [case(k, make(k, {"A": v})) for k, v in P.items()]
if __name__ == "__main__":
    res = harness.run(cases, sys.argv[1] if len(sys.argv) > 1 else "dg5"); report(res, verbose=False)
