"""Diagnostics probes (momc-diag): messages in Apple's IDEModelFoundation strings that probes10 did not reach."""
import sys; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
from probelib import *
import harness
def ent(body="", name="E", extra=""): return f'<entity name="{name}" representedClassName="{name}" syncable="YES" {extra}>{body}</entity>'
at = lambda n, t="String", ex="": f'<attribute name="{n}" optional="YES" attributeType="{t}" {ex}/>'
rel = lambda n, d="F", ex="": f'<relationship name="{n}" optional="YES" maxCount="1" deletionRule="Nullify" destinationEntity="{d}" {ex}/>'
F = ent(at("a"), name="F")
FLAGS = {"nowarn": ["--no-warnings"], "noinv": ["--no-inverse-relationship-warnings"], "nodel": ["--no-delete-rule-warnings"],
         "nomax": ["--no-max-property-count-warnings"]}
manyp = ent("".join(at(f"p{i}") for i in range(120)))
nodelinv = model(ent(rel("r", ex='deletionRule="No Action"').replace('deletionRule="Nullify" ', '') ) + F)
P = {
 "truth": model(ent(at("a", ex='storedInTruthFile="YES"'))),
 "truth_cs": model(ent(at("a", ex='storedInTruthFile="YES"'), extra='coreSpotlightDisplayNameExpression="a"')),
 "truth_spot": model(ent(at("a", ex='storedInTruthFile="YES" spotlightIndexingEnabled="YES"'))),
 "rel_toone_min2": model(ent(rel("r", ex='minCount="2"')) + F),
 "rel_toone_min2_nomax": model(ent('<relationship name="r" optional="YES" minCount="2" deletionRule="Nullify" destinationEntity="F"/>') + F),
 "rel_tomany_max1": model(ent('<relationship name="r" optional="YES" toMany="YES" maxCount="1" deletionRule="Nullify" destinationEntity="F"/>') + F),
 "rel_toone_min_gt_max": model(ent(rel("r", ex='minCount="3"')) + F),
 "rel_nonopt_toone_min0": model(ent('<relationship name="r" maxCount="1" minCount="0" deletionRule="Nullify" destinationEntity="F"/>') + F),
 "comp_rec": model(ent(at("c", "Composite", 'composite="A"')) + '<composite name="A"><attribute name="x" optional="YES" attributeType="Composite" composite="A"/></composite>'),
 "comp_rec2": model(ent(at("c", "Composite", 'composite="A"')) + '<composite name="A"><attribute name="x" optional="YES" attributeType="Composite" composite="B"/></composite><composite name="B"><attribute name="y" optional="YES" attributeType="Composite" composite="A"/></composite>'),
 "comp_objid": model(ent(at("c", "Composite", 'composite="A"')) + '<composite name="A"><attribute name="x" optional="YES" attributeType="ObjectID"/></composite>'),
 "comp_ext": model(ent(at("c", "Composite", 'composite="A"')) + '<composite name="A"><attribute name="x" optional="YES" attributeType="Binary" allowsExternalBinaryDataStorage="YES"/></composite>'),
 "comp_undef": model(ent(at("c", "Composite", 'composite="A"')) + '<composite name="A"><attribute name="x" optional="YES"/></composite>'),
 "comp_unknown": model(ent(at("c", "Composite", 'composite="Nope"'))),
 "comp_dupname": model(ent(at("c", "Composite", 'composite="A"')) + '<composite name="A"><attribute name="x" optional="YES" attributeType="String"/></composite><composite name="A"><attribute name="y" optional="YES" attributeType="String"/></composite>'),
 "comp_dupattr": model(ent(at("c", "Composite", 'composite="A"')) + '<composite name="A"><attribute name="x" optional="YES" attributeType="String"/><attribute name="x" optional="YES" attributeType="String"/></composite>'),
 "comp_transient": model(ent(at("c", "Composite", 'composite="A" transient="YES"')) + '<composite name="A"><attribute name="x" optional="YES" attributeType="String"/></composite>'),
 "comp_indexed": model(ent(at("c", "Composite", 'composite="A" indexed="YES"')) + '<composite name="A"><attribute name="x" optional="YES" attributeType="String"/></composite>'),
 "comp_derived": model(ent(at("c", "Composite", 'composite="A" derived="YES" derivationExpression="x"')) + '<composite name="A"><attribute name="x" optional="YES" attributeType="String"/></composite>'),
 "compound_bad": model(ent(at("a") + '<compoundIndexes><compoundIndex><index value="a"/><index value="zz"/></compoundIndex></compoundIndexes>')),
 "compound_empty": model(ent(at("a") + '<compoundIndexes><compoundIndex></compoundIndex></compoundIndexes>')),
 "compound_one": model(ent(at("a") + '<compoundIndexes><compoundIndex><index value="a"/></compoundIndex></compoundIndexes>')),
 "compound_rel": model(ent(at("a") + rel("r") + '<compoundIndexes><compoundIndex><index value="a"/><index value="r"/></compoundIndex></compoundIndexes>') + F),
 "cfg_dup": model(ent(at("a")) + '<configuration name="C"><memberEntity name="E"/></configuration><configuration name="C"><memberEntity name="E"/></configuration>'),
 "cfg_default_name": model(ent(at("a")) + '<configuration name="Default"><memberEntity name="E"/></configuration>'),
 "cfg_empty_name": model(ent(at("a")) + '<configuration name=""><memberEntity name="E"/></configuration>'),
 "cfg_dup_member": model(ent(at("a")) + '<configuration name="C"><memberEntity name="E"/><memberEntity name="E"/></configuration>'),
 "attr_bad_type": model(ent(at("a", "Foo"))),
 "attr_no_name": model(ent('<attribute optional="YES" attributeType="String"/>')),
 "rel_no_name": model(ent('<relationship optional="YES" maxCount="1" deletionRule="Nullify" destinationEntity="F"/>') + F),
 "ent_case_dup": model(ent(at("a"), name="E") + ent(at("a"), name="e")),
 "attr_case_dup": model(ent(at("a") + at("A"))),
 "ren_dup": model(ent(at("a", ex='elementID="x"') + at("b", ex='elementID="x"'))),
 "inv_wrong_entity": model(ent(rel("r", ex='inverseName="s" inverseEntity="G"')) + ent(rel("s", "E", ex='inverseName="r" inverseEntity="E"'), name="F") + ent(at("a"), name="G")),
 "inv_to_attr": model(ent(rel("r", ex='inverseName="a" inverseEntity="F"')) + F),
 "rel_to_abstract": model(ent(rel("r")) + ent(at("a"), name="F", extra='isAbstract="YES"')),
 "inv_inherited": model(ent(rel("r", ex='inverseName="s" inverseEntity="P"'), name="E") + ent(rel("s", "E", ex='inverseName="r" inverseEntity="E"'), name="P") + ent(at("z"), name="C", extra='parentEntity="P"')),
 "inv_to_child": model(ent(rel("r", "C", ex='inverseName="s" inverseEntity="C"'), name="E") + ent(rel("s", "E", ex='inverseName="r" inverseEntity="E"'), name="P") + ent(at("z"), name="C", extra='parentEntity="P"')),
 "min_gt_max_all": model(ent(at("i", "Integer 32", 'minValueString="10" maxValueString="1"') + at("d", "Double", 'minValueString="10" maxValueString="1" defaultValueString="50"') + at("s", "String", 'minValueString="10" maxValueString="1"') + at("t", "Date", 'minDateTimeInterval="100" maxDateTimeInterval="10"') + at("dec", "Decimal", 'minValueString="10" maxValueString="1" defaultValueString="5"'))),
 "range_bool": model(ent(at("b", "Boolean", 'minValueString="1" maxValueString="0"'))),
 "range_bad_str": model(ent(at("i", "Integer 32", 'minValueString="abc" maxValueString="xyz"') + at("s", "String", 'minValueString="a" maxValueString="b"'))),
 "range_int_float_str": model(ent(at("i", "Integer 16", 'minValueString="1.5" maxValueString="0.5" defaultValueString="1"'))),
 "range_default_eq": model(ent(at("i", "Integer 16", 'minValueString="5" maxValueString="5" defaultValueString="5"'))),
 "range_regex_bad": model(ent(at("s", "String", 'regularExpressionString="(["'))),
 "range_neg_len": model(ent(at("s", "String", 'minValueString="-1" maxValueString="-5"'))),
 "range_uuid": model(ent(at("u", "UUID", 'minValueString="1" maxValueString="0"'))),
 "range_binary": model(ent(at("u", "Binary", 'minValueString="10" maxValueString="1"'))),
 "range_transient": model(ent(at("i", "Integer 32", 'minValueString="10" maxValueString="1" transient="YES"'))),
 "tx_nil_transient": model(ent(at("t", "Transformable", 'transient="YES"'))),
 "tx_named": model(ent(at("t", "Transformable", 'valueTransformerName="NSSecureUnarchiveFromData"'))),
 "tx_bad_name": model(ent(at("t", "Transformable", 'valueTransformerName="Nope"'))),
 "tx_derived": model(ent(at("t", "Transformable", 'derived="YES" derivationExpression="a"') + at("a"))),
 "abstract_noinv": model(ent(at("a"), extra='isAbstract="YES"') + ent(at("b"), name="C", extra='parentEntity="E"')),
 "toone_nonopt_def": model(ent('<attribute name="a" attributeType="String"/>')),
 "nodel_rule": nodelinv,
 "manyp": model(manyp),
 "manyp_inh": model(ent("".join(at(f"p{i}") for i in range(60)), name="P") + ent("".join(at(f"q{i}") for i in range(60)), name="C", extra='parentEntity="P"')),
 "manyp_fetched": model(ent("".join(at(f"p{i}") for i in range(100)) + '<fetchedProperty name="fp"><fetchRequest name="fp" entity="E"/></fetchedProperty>')),
 "manyp_100": model(ent("".join(at(f"p{i}") for i in range(100)))),
 "manyp_101": model(ent("".join(at(f"p{i}") for i in range(101)))),
 "fr_abstract": model(ent(at("a"), extra='isAbstract="YES"') + ent(at("b"), name="C", extra='parentEntity="E"') + '<fetchRequest name="f" entity="E"/>'),
 "ent_codegen_cat_noclass": model(ent(at("a"), extra='codeGenerationType="category"')),
 "ent_codegen_empty": model(ent(at("a"), extra='codeGenerationType=""')),
 "ent_codegen_none": model(ent(at("a"), extra='codeGenerationType="none"')),
 "ent_codegen_upper": model(ent(at("a"), extra='codeGenerationType="Class"')),
 "ent_codegen_weird_gen": model(ent(at("a"), extra='codeGenerationType="weird"')),
 "userinfo_dup_key": model(ent(at("a") + '<userInfo><entry key="k" value="1"/><entry key="k" value="2"/></userInfo>')),
 "fetched_noreq": model(ent(at("a") + '<fetchedProperty name="fp"/>')),
 "fetched_two_req": model(ent(at("a") + '<fetchedProperty name="fp"><fetchRequest name="fp" entity="E"/><fetchRequest name="fp2" entity="E"/></fetchedProperty>')),
 "fetched_unknown_ent": model(ent(at("a") + '<fetchedProperty name="fp"><fetchRequest name="fp" entity="Nope"/></fetchedProperty>')),
 "fetched_dupname": model(ent(at("fp") + '<fetchedProperty name="fp"><fetchRequest name="fp" entity="E"/></fetchedProperty>')),
 "ent_no_class": model('<entity name="E" syncable="YES">' + at("a") + '</entity>'),
}
cases = []
for k, v in P.items():
    cases.append(case(k, make(k, {"A": v})))
base = harness.DEFAULT_ARGS
for fk, fl in FLAGS.items():
    for src in ("manyp", "nodel_rule", "rel_toone_min2", "min_gt_max_all", "attr_override_flag"):
        if src not in P: continue
        cases.append(case(f"{src}__{fk}", make(f"{src}__{fk}", {"A": P[src]}), args=base + fl))
if __name__ == "__main__":
    tag = sys.argv[1] if len(sys.argv) > 1 else "dg1"
    res = harness.run(cases, tag); report(res)
