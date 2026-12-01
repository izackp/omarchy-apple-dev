"""Deployment target gating harvest: which "feature requires ... deployment target" errors Apple gives per platform/version."""
import sys; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
import shutil, os
import clirun
from probelib import model, make

GATE = '''<entity name="E" representedClassName="E" syncable="YES" codeGenerationType="class">
 <attribute name="a" optional="YES" attributeType="String" indexed="YES"/>
 <attribute name="u" optional="YES" attributeType="UUID"/>
 <attribute name="r" optional="YES" attributeType="URI"/>
 <attribute name="d" optional="YES" attributeType="Decimal"/>
 <attribute name="x" optional="YES" attributeType="Binary" allowsExternalBinaryDataStorage="YES"/>
 <attribute name="e" optional="YES" attributeType="Binary" allowsCloudEncryption="YES"/>
 <attribute name="dv" optional="YES" derived="YES" derivationExpression="a" attributeType="String"/>
 <attribute name="c" optional="YES" attributeType="Composite" composite="CA"/>
 <attribute name="pd" optional="YES" attributeType="String" preserveAfterDeletion="YES"/>
 <attribute name="si" optional="YES" attributeType="String" spotlightIndexingEnabled="YES"/>
 <attribute name="tf" optional="YES" attributeType="String" storedInTruthFile="YES"/>
 <attribute name="tt" optional="YES" attributeType="Transformable" valueTransformerName="NSSecureUnarchiveFromData" customClassName="NSArray"/>
 <attribute name="sc" optional="YES" attributeType="Integer 32" usesScalarValueType="YES"/>
 <attribute name="vm" optional="YES" attributeType="Integer 32" minValueString="0" maxValueString="9"/>
 <relationship name="o" optional="YES" toMany="YES" ordered="YES" deletionRule="Nullify" destinationEntity="F"/>
 <relationship name="m" optional="YES" toMany="YES" minCount="1" maxCount="3" deletionRule="Nullify" destinationEntity="F"/>
 <fetchIndex name="byA"><fetchIndexElement property="a" type="Binary" order="ascending"/></fetchIndex>
 <fetchIndex name="rt"><fetchIndexElement property="sc" type="RTree" order="ascending"/></fetchIndex>
 <uniquenessConstraints><uniquenessConstraint><constraint value="a"/></uniquenessConstraint></uniquenessConstraints>
 <compoundIndexes><compoundIndex><index value="a"/><index value="u"/></compoundIndex></compoundIndexes>
</entity>
<entity name="F" representedClassName="F" syncable="YES"/>
<entity name="G" representedClassName="G" parentEntity="F" syncable="YES"/>
<composite name="CA"><attribute name="x" optional="YES" attributeType="String"/></composite>
<configuration name="C1"><memberEntity name="E"/></configuration>
<fetchRequest name="fr" entity="E" predicateString="a == 1"/>'''

def stage(d):
    make("Gate", {"A": model(GATE)}, d=d / "_")
    shutil.move(str(d / "_" / "Gate" / "Gate.xcdatamodeld"), str(d / "Gate.xcdatamodeld"))
    shutil.rmtree(d / "_", ignore_errors=True)
    make("Gate2", {"A": model(GATE.replace('<attribute name="c" optional="YES" attributeType="Composite" composite="CA"/>', "").replace('<composite name="CA"><attribute name="x" optional="YES" attributeType="String"/></composite>', ""))}, d=d / "_")
    shutil.move(str(d / "_" / "Gate2" / "Gate2.xcdatamodeld"), str(d / "Gate2.xcdatamodeld"))
    shutil.rmtree(d / "_", ignore_errors=True)
    (d / "outdir").mkdir()

C = []
def c(n, cmd): C.append({"name": n, "cmd": cmd, "vp": None})
PLAT = {"iphoneos": ["2.0", "3.0", "4.0", "5.0", "6.0", "7.0", "8.0", "9.0", "10.0", "11.0", "12.0", "13.0", "14.0", "15.0", "16.0", "17.0"],
        "macosx": ["10.4", "10.5", "10.6", "10.7", "10.8", "10.9", "10.10", "10.11", "10.12", "10.13", "10.14", "10.15", "11.0", "12.0", "13.0", "14.0"],
        "watchos": ["1.0", "2.0", "3.0", "4.0", "5.0", "6.0", "7.0", "8.0", "9.0", "10.0"],
        "appletvos": ["9.0", "10.0", "11.0", "12.0", "13.0", "14.0", "15.0", "16.0", "17.0"],
        "xros": ["1.0"], "driverkit": ["19.0", "21.0"]}
for plat, vs in PLAT.items():
    for v in vs:
        c(f"{plat}_{v}", f"$MOMC --sdkroot $SDK --{plat}-deployment-target {v} --module M Gate2.xcdatamodeld outdir")
        c(f"c_{plat}_{v}", f"$MOMC --sdkroot $SDK --{plat}-deployment-target {v} --module M Gate.xcdatamodeld outdir")
# priority between platforms
PAIRS = [("iphoneos", "8.0", "macosx", "10.5"), ("macosx", "10.5", "iphoneos", "8.0"), ("macosx", "10.5", "watchos", "1.0"), ("watchos", "1.0", "macosx", "10.5"),
         ("appletvos", "9.0", "watchos", "1.0"), ("watchos", "1.0", "appletvos", "9.0"), ("xros", "1.0", "appletvos", "9.0"), ("driverkit", "19.0", "macosx", "10.5"),
         ("macosx", "10.5", "driverkit", "19.0"), ("macosx", "10.5", "xros", "1.0"), ("xros", "1.0", "macosx", "10.5"), ("appletvos", "9.0", "iphoneos", "8.0"), ("iphoneos", "8.0", "appletvos", "9.0"),
         ("iphoneos", "8.0", "iphoneos", "12.0"), ("iphoneos", "12.0", "iphoneos", "8.0")]
for p1, v1, p2, v2 in PAIRS:
    c(f"pair_{p1}{v1}_{p2}{v2}", f"$MOMC --sdkroot $SDK --{p1}-deployment-target {v1} --{p2}-deployment-target {v2} --module M Gate2.xcdatamodeld outdir")
c("sdk_mac_no_target", "$MOMC --sdkroot /Applications/Xcode.app/Contents/Developer/Platforms/MacOSX.platform/Developer/SDKs/MacOSX26.5.sdk Gate2.xcdatamodeld outdir")
c("sdk_none_no_target", "$MOMC Gate2.xcdatamodeld outdir")
c("target_abc", "$MOMC --sdkroot $SDK --iphoneos-deployment-target abc Gate2.xcdatamodeld outdir")
c("target_empty", "$MOMC --sdkroot $SDK --iphoneos-deployment-target '' Gate2.xcdatamodeld outdir")
c("target_16_6_1", "$MOMC --sdkroot $SDK --iphoneos-deployment-target 8.0.1 Gate2.xcdatamodeld outdir")
c("target_mac11", "$MOMC --sdkroot $SDK --macosx-deployment-target 10.15.7 Gate2.xcdatamodeld outdir")
c("target_ios_x", "$MOMC --sdkroot $SDK --iphoneos-deployment-target 12 Gate2.xcdatamodeld outdir")
c("target_ios_x13", "$MOMC --sdkroot $SDK --iphoneos-deployment-target 13 Gate2.xcdatamodeld outdir")
c("target_ios_neg", "$MOMC --sdkroot $SDK --iphoneos-deployment-target -1 Gate2.xcdatamodeld outdir")
c("target_ios_0", "$MOMC --sdkroot $SDK --iphoneos-deployment-target 0 Gate2.xcdatamodeld outdir")
c("target_ios_dotted", "$MOMC --sdkroot $SDK --iphoneos-deployment-target 1.2.3.4 Gate2.xcdatamodeld outdir")
c("target_ios_12_9", "$MOMC --sdkroot $SDK --iphoneos-deployment-target 12.9 Gate2.xcdatamodeld outdir")
c("target_ios_12_99", "$MOMC --sdkroot $SDK --iphoneos-deployment-target 12.99 Gate2.xcdatamodeld outdir")
if __name__ == "__main__":
    only = sys.argv[1:]
    cases = [x for x in C if not only or any(o in x["name"] for o in only)]
    fn = clirun.lin_only if os.environ.get("LINONLY") else (lambda cc, tg, st: clirun.run(cc, tg, st))
    clirun.report(fn(cases, "p5", stage), verbose=bool(only))
