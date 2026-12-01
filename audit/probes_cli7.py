"""More deployment-target gates: one feature per model, at the lowest targets."""
import sys; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
import shutil, os
import clirun
from probelib import model, make
def ent(body, extra="", name="E"): return f'<entity name="{name}" representedClassName="{name}" syncable="YES" {extra}>{body}</entity>'
AT = '<attribute name="a" optional="YES" attributeType="String"/><attribute name="n" optional="YES" attributeType="Integer 32"/>'
F = ent("", name="F")
M = {
 "expr_idx": ent(AT + '<fetchIndex name="ex"><fetchIndexElement expression="a" expressionType="String" order="ascending"/></fetchIndex>'),
 "partial_idx": ent(AT + '<fetchIndex name="pi" partialIndexPredicate="n &gt; 1"><fetchIndexElement property="a" type="Binary" order="ascending"/></fetchIndex>'),
 "fetched": ent(AT + '<fetchedProperty name="fp"><fetchRequest name="fpr" entity="F" predicateString="a == 1"/></fetchedProperty>') + F,
 "fetchreq": ent(AT) + '<fetchRequest name="fr" entity="E" predicateString="a == 1"/>',
 "fetchreq_opts": ent(AT) + '<fetchRequest name="fr" entity="E" predicateString="a == 1" fetchLimit="3" fetchBatchSize="2" includeSubentities="NO" returnDistinctResults="YES" resultType="2"/>',
 "config": ent(AT) + '<configuration name="C1"><memberEntity name="E"/></configuration>',
 "cloud": ent('<attribute name="a" optional="YES" attributeType="Binary" allowsCloudEncryption="YES"/>'),
 "decimal": ent('<attribute name="a" optional="YES" attributeType="Decimal"/>'),
 "int64": ent('<attribute name="a" optional="YES" attributeType="Integer 64"/>'),
 "scalar": ent('<attribute name="a" optional="YES" attributeType="Integer 32" usesScalarValueType="YES"/>'),
 "spotlight": ent('<attribute name="a" optional="YES" attributeType="String" spotlightIndexingEnabled="YES"/>'),
 "indexed": ent('<attribute name="a" optional="YES" attributeType="String" indexed="YES"/>'),
 "derived_rel": ent(AT + '<relationship name="r" optional="YES" toMany="YES" deletionRule="Nullify" destinationEntity="F"/>') + F,
 "csd": ent(AT, 'coreSpotlightDisplayNameExpression="a"'),
 "abstract_sub": ent(AT, 'isAbstract="YES"') + '<entity name="G" parentEntity="E" representedClassName="G" syncable="YES"/>',
 "rel_cascade": ent('<relationship name="r" optional="YES" maxCount="1" deletionRule="Cascade" destinationEntity="F" inverseName="e" inverseEntity="F"/>') + ent('<relationship name="e" optional="YES" maxCount="1" deletionRule="Nullify" destinationEntity="E" inverseName="r" inverseEntity="E"/>', name="F"),
 "versionhash": ent('<attribute name="a" optional="YES" attributeType="String" versionHashModifier="v2" renamingIdentifier="old"/>', 'versionHashModifier="m" elementID="x"'),
 "validation": ent('<attribute name="a" optional="YES" attributeType="Integer 32" minValueString="0" maxValueString="9" defaultValueString="1"/>'),
 "transformable": ent('<attribute name="a" optional="YES" attributeType="Transformable" valueTransformerName="NSSecureUnarchiveFromData" customClassName="NSArray"/>'),
 "date_default": ent('<attribute name="a" optional="YES" attributeType="Date" defaultDateTimeInterval="1"/>'),
 "binary": ent('<attribute name="a" optional="YES" attributeType="Binary"/>'),
 "boolean": ent('<attribute name="a" optional="YES" attributeType="Boolean"/>'),
 "elements_comp": ent('<attribute name="c" optional="YES" attributeType="Composite" composite="CA"/>') + '<composite name="CA"><attribute name="x" optional="YES" attributeType="String"/></composite>',
 "uri_in_comp": ent('<attribute name="c" optional="YES" attributeType="Composite" composite="CA"/>') + '<composite name="CA"><attribute name="x" optional="YES" attributeType="URI"/></composite>',
 "uuid_in_comp": ent('<attribute name="c" optional="YES" attributeType="Composite" composite="CA"/>') + '<composite name="CA"><attribute name="x" optional="YES" attributeType="UUID"/></composite>',
 "idx_rel": ent('<relationship name="r" optional="YES" maxCount="1" deletionRule="Nullify" destinationEntity="F"/><fetchIndex name="ri"><fetchIndexElement property="r" type="Binary" order="ascending"/></fetchIndex>') + F,
 "history_derived": ent('<attribute name="a" optional="YES" attributeType="String"/><attribute name="d" optional="YES" attributeType="String" derived="YES" derivationExpression="a" preserveAfterDeletion="YES"/>'),
}
def stage(d):
    for nm, body in M.items():
        make(nm, {"A": model(body)}, d=d / "_")
        shutil.move(str(d / "_" / nm / f"{nm}.xcdatamodeld"), str(d / f"{nm}.xcdatamodeld"))
        shutil.rmtree(d / "_", ignore_errors=True)
    (d / "outdir").mkdir()
C = []
def c(n, cmd): C.append({"name": n, "cmd": cmd, "vp": None})
for nm in M:
    for plat, v in [("iphoneos", "1.0"), ("macosx", "10.0"), ("watchos", "1.0"), ("appletvos", "1.0")]:
        c(f"{nm}_{plat}", f"$MOMC --sdkroot $SDK --{plat}-deployment-target {v} --module M {nm}.xcdatamodeld outdir")
if __name__ == "__main__":
    only = sys.argv[1:]
    cases = [x for x in C if not only or any(o in x["name"] for o in only)]
    fn = clirun.lin_only if os.environ.get("LINONLY") else (lambda cc, tg, st: clirun.run(cc, tg, st))
    clirun.report(fn(cases, "p7", stage), verbose=bool(only))
