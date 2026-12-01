import sys; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
import shutil, os
import clirun
from probelib import model, make

def ent(body, extra=""): return f'<entity name="E" representedClassName="E" syncable="YES" {extra}>{body}</entity>'
AT = '<attribute name="a" optional="YES" attributeType="String"/><attribute name="n" optional="YES" attributeType="Integer 32"/>'
M = {
 "fi_binary": ent(AT + '<fetchIndex name="byA"><fetchIndexElement property="a" type="Binary" order="ascending"/></fetchIndex>'),
 "fi_rtree": ent(AT + '<fetchIndex name="rt"><fetchIndexElement property="n" type="RTree" order="ascending"/></fetchIndex>'),
 "fi_desc": ent(AT + '<fetchIndex name="byA"><fetchIndexElement property="a" type="Binary" order="descending"/></fetchIndex>'),
 "fi_compound": ent(AT + '<compoundIndexes><compoundIndex><index value="a"/><index value="n"/></compoundIndex></compoundIndexes>'),
 "fi_indexed": ent('<attribute name="a" optional="YES" attributeType="String" indexed="YES"/>'),
 "fi_none": ent(AT),
 "uc": ent(AT + '<uniquenessConstraints><uniquenessConstraint><constraint value="a"/></uniquenessConstraint></uniquenessConstraints>'),
 "multi_attr": ent('<attribute name="x" optional="YES" attributeType="UUID" preserveAfterDeletion="YES"/><attribute name="y" optional="YES" attributeType="URI" derived="YES" derivationExpression="x"/>'),
 "ordered_attr": ent('<relationship name="o" optional="YES" toMany="YES" ordered="YES" deletionRule="Nullify" destinationEntity="E" inverseName="p" inverseEntity="E"/><relationship name="p" optional="YES" toMany="YES" ordered="YES" deletionRule="Nullify" destinationEntity="E" inverseName="o" inverseEntity="E"/>'),
 "inherit": ent('<attribute name="u" optional="YES" attributeType="UUID"/>') + '<entity name="F" parentEntity="E" representedClassName="F" syncable="YES"><attribute name="v" optional="YES" attributeType="UUID"/></entity>',
 "abstract_attr": ent('<attribute name="u" optional="YES" attributeType="UUID"/>', 'isAbstract="YES"'),
 "transient_uuid": ent('<attribute name="u" optional="YES" transient="YES" attributeType="UUID"/>'),
 "tf": ent('<attribute name="a" optional="YES" attributeType="String" storedInTruthFile="YES"/>'),
}
def stage(d):
    for nm, body in M.items():
        make(nm, {"A": model(body)}, d=d / "_")
        shutil.move(str(d / "_" / nm / f"{nm}.xcdatamodeld"), str(d / f"{nm}.xcdatamodeld"))
        shutil.rmtree(d / "_", ignore_errors=True)
    (d / "outdir").mkdir()
    import probes_cli
    shutil.copytree(clirun.SCRATCH / "p1" / "in" / "R.xcdatamodeld", d / "R.xcdatamodeld") if (clirun.SCRATCH / "p1" / "in" / "R.xcdatamodeld").exists() else None

C = []
def c(n, cmd): C.append({"name": n, "cmd": cmd, "vp": None})
for nm in M:
    for plat, v in [("iphoneos", "8.0"), ("macosx", "10.9"), ("watchos", "1.0"), ("appletvos", "9.0")]:
        c(f"{nm}_{plat}", f"$MOMC --sdkroot $SDK --{plat}-deployment-target {v} --module M {nm}.xcdatamodeld outdir")
    c(f"{nm}_none", f"$MOMC --sdkroot $SDK --module M {nm}.xcdatamodeld outdir")
for tv in ["13", "13.", "13.0", "13.0.0", "013.0", "13.0abc", " 13.0", "13,0", "13.00", ".5", "13.0.", "13..0", "+13.0", "1e1", "0x0D.0", "13.0-beta", "13.0 ", "１３.0", "13.0.1", "12.99.99", "12.9.9"]:
    c("v_" + "".join(f"{ord(ch):02x}" if not ch.isalnum() else ch for ch in tv),
      f"$MOMC --sdkroot $SDK --iphoneos-deployment-target '{tv}' --module M fi_none.xcdatamodeld outdir; $MOMC --sdkroot $SDK --iphoneos-deployment-target '{tv}' --module M multi_attr.xcdatamodeld outdir")
c("bare_word_flag", "$MOMC no-warnings module M --sdkroot $SDK fi_none.xcdatamodeld outdir")
c("bare_word_module", "$MOMC --sdkroot $SDK module M multi_attr.xcdatamodeld outdir")
c("dash_only", "$MOMC - -- --- fi_none.xcdatamodeld outdir")
if __name__ == "__main__":
    only = sys.argv[1:]
    cases = [x for x in C if not only or any(o in x["name"] for o in only)]
    fn = clirun.lin_only if os.environ.get("LINONLY") else (lambda cc, tg, st: clirun.run(cc, tg, st))
    clirun.report(fn(cases, "p6", stage), verbose=bool(only))
