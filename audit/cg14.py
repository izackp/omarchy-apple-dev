import sys; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
from cgprobe import *
import harness
E = '<entity name="E" representedClassName="E" syncable="YES" codeGenerationType="class"><attribute name="s" optional="YES" attributeType="String"/></entity>'
combos = []
for v in ["8.0", "12.0", "12.9", "12.99", "13", "13.0", "13.1", "16.6", "9"]:
    combos.append(("iphoneos", "{SDKI}", v))
for v in ["10.9", "10.14", "10.14.9", "10.15", "10.15.1", "11.0", "11", "10.100", "12.0"]:
    combos.append(("macosx", "{SDKM}", v))
for v in ["5.0", "5.9", "6.0", "6", "9.0"]:
    combos.append(("watchos", "{SDKW}", v))
for v in ["12.0", "13.0"]:
    combos.append(("appletvos", "{SDKT}", v))
for v in ["1.0", "2.0"]:
    combos.append(("xros", "{SDKX}", v))
for v in ["19.0", "20.0"]:
    combos.append(("driverkit", "{SDKM}", v))
combos += [("iphoneos", "{SDKM}", "12.0"), ("macosx", "{SDKI}", "10.14"), ("iphoneos", "{SDKI}", "garbage"), ("iphoneos", "{SDKI}", "")]
cases = []
for i, (p, sdk, v) in enumerate(combos):
    nm = f"t{i}"
    cases.append(case(nm, make(nm, {"A": model(E)}, d=harness.SCRATCH / "cgsrc" / "cg14"), mode="generate", args=["--sdkroot", sdk, f"--{p}-deployment-target", v, "--module", "M", "--swift-version", "5"]))
# two targets at once, target without sdk
cases.append(case("tt1", make("tt1", {"A": model(E)}, d=harness.SCRATCH / "cgsrc" / "cg14"), mode="generate", args=["--sdkroot", "{SDKI}", "--iphoneos-deployment-target", "12.0", "--macosx-deployment-target", "10.15", "--swift-version", "5"]))
cases.append(case("tt2", make("tt2", {"A": model(E)}, d=harness.SCRATCH / "cgsrc" / "cg14"), mode="generate", args=["--iphoneos-deployment-target", "12.0", "--swift-version", "5"]))
combos += [("two", "", "ios12+mac1015"), ("nosdk", "", "ios12")]
res = harness.run(cases, "cg14")
S = harness.SCRATCH / "cg14/apple"
for i, c in enumerate(combos):
    nm = f"t{i}" if i < len(combos) - 2 else ["tt1", "tt2"][i - len(combos) + 2]
    f = list((S / nm).glob("*Properties.swift"))
    print(c, (S / f"{nm}.rc").read_text().strip(), "Identifiable" in f[0].read_text() if f else "nofile " + (S / f"{nm}.stderr").read_text()[-90:], "OK" if not res[nm] else "DIFF")
