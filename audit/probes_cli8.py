"""Does the deployment target change the bytes? Group Apple's .mom/.omo hashes by target."""
import sys; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
import shutil, os, re
import clirun
from probelib import model, make
BODY = '''<entity name="E" representedClassName="E">
 <attribute name="a" optional="YES" attributeType="String" indexed="YES"/>
 <attribute name="n" attributeType="Integer 32" defaultValueString="0" usesScalarValueType="YES"/>
 <attribute name="d" optional="YES" attributeType="Date"/>
 <attribute name="t" optional="YES" attributeType="Transformable" customClassName="NSArray"/>
 <attribute name="s" optional="YES" attributeType="String" syncable="YES"/>
 <relationship name="r" optional="YES" maxCount="1" deletionRule="Nullify" destinationEntity="F" inverseName="e" inverseEntity="F"/>
 <fetchIndex name="byA"><fetchIndexElement property="a" type="Binary" order="ascending"/></fetchIndex>
 <fetchIndex name="byN"><fetchIndexElement property="n" type="Binary" order="ascending"/><fetchIndexElement property="a" type="Binary" order="ascending"/></fetchIndex>
</entity>
<entity name="F" representedClassName="F" syncable="YES">
 <attribute name="x" optional="YES" attributeType="String"/>
 <relationship name="e" optional="YES" toMany="YES" deletionRule="Nullify" destinationEntity="E" inverseName="r" inverseEntity="E"/>
</entity>'''
def stage(d):
    make("T", {"A": model(BODY)}, d=d / "_")
    shutil.move(str(d / "_" / "T" / "T.xcdatamodeld"), str(d / "T.xcdatamodeld")); shutil.rmtree(d / "_", ignore_errors=True)
    (d / "outdir").mkdir()
C = []
def c(n, cmd): C.append({"name": n, "cmd": cmd, "vp": None})
PLAT = {"iphoneos": ["8.0", "9.0", "10.0", "10.3", "11.0", "11.4", "12.0", "13.0", "14.0", "15.0", "16.0", "16.6", "17.0", "18.0", "26.0"],
        "macosx": ["10.10", "10.11", "10.12", "10.13", "10.14", "10.15", "11.0", "12.0", "13.0", "14.0", "15.0", "26.0"],
        "watchos": ["2.0", "3.0", "4.0", "5.0", "6.0", "7.0", "8.0", "9.0", "10.0", "11.0"],
        "appletvos": ["9.0", "10.0", "11.0", "12.0", "13.0", "14.0", "15.0", "17.0"],
        "xros": ["1.0", "2.0"], "driverkit": ["19.0", "21.0", "23.0"]}
for plat, vs in PLAT.items():
    for v in vs:
        c(f"{plat}_{v}", f"$MOMC --sdkroot $SDK --{plat}-deployment-target {v} --module M T.xcdatamodeld outdir")
c("none", "$MOMC --sdkroot $SDK --module M T.xcdatamodeld outdir")
c("nosdk_none", "$MOMC T.xcdatamodeld outdir")
if __name__ == "__main__":
    only = sys.argv[1:]
    cases = [x for x in C if not only or any(o in x["name"] for o in only)]
    fn = clirun.lin_only if os.environ.get("LINONLY") else (lambda cc, tg, st: clirun.run(cc, tg, st))
    res = fn(cases, "p8", stage)
    S = clirun.SCRATCH / "p8"
    import collections
    for side in ("apple", "lin"):
        groups = collections.defaultdict(list)
        for c_ in cases:
            n = c_["name"]; t = (S / side / f"{n}.tree").read_text()
            h = tuple(l.split()[0][:8] for l in t.splitlines() if "T.momd/" in l)
            groups[h].append(n)
        print("==", side)
        for h, ns in groups.items(): print(" ", h, ns if len(ns) < 30 else len(ns))
