import sys; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
from cgprobe import *
import harness
E = '<entity name="E" representedClassName="E" syncable="YES" codeGenerationType="class"><attribute name="s" optional="YES" attributeType="String"/></entity>'
combos = {"sdk_only": ["--sdkroot", "{SDKI}"], "ios16_nosdk": ["--iphoneos-deployment-target", "16.6"], "macsdk_only": ["--sdkroot", "{SDKM}"], "none": [],
          "ios16_mac10": ["--iphoneos-deployment-target", "16.6", "--macosx-deployment-target", "10.9"], "ios16_ios12": ["--iphoneos-deployment-target", "16.6", "--iphoneos-deployment-target", "12.0"], "ios12_ios16": ["--iphoneos-deployment-target", "12.0", "--iphoneos-deployment-target", "16.6"],
          "xros_only": ["--xros-deployment-target", "1.0"], "driver_only": ["--driverkit-deployment-target", "19.0"], "eq": ["--iphoneos-deployment-target=16.6"], "oldsdk": ["--sdkroot", "/nonexistent/iPhoneOS12.0.sdk"], "sdk26": ["--sdkroot", "{SDKI}", "--module", "M"]}
cases = []
for n, a in combos.items():
    cases.append(case(n, make(n, {"A": model(E)}, d=harness.SCRATCH / "cgsrc" / "cg15"), mode="generate", args=a + ["--swift-version", "5"]))
res = harness.run(cases, "cg15")
S = harness.SCRATCH / "cg15/apple"
for n in combos:
    f = list((S / n).glob("*Properties.swift"))
    print(n, (S / f"{n}.rc").read_text().strip(), "Identifiable" in f[0].read_text() if f else "nofile " + (S / f"{n}.stderr").read_text()[-90:], "OK" if not res[n] else "DIFF")
