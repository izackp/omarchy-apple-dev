import sys; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
from cgprobe import *
import harness
src = open("cg1.py").read().split("body = '''")[1].split("'''")[0]
SDK = harness.DEFAULT_ARGS
V = {"v_none": SDK, "v4": SDK + ["--swift-version", "4"], "v42": SDK + ["--swift-version", "4.2"], "v5": SDK + ["--swift-version", "5"], "v59": SDK + ["--swift-version", "5.9"],
     "v6": SDK + ["--swift-version", "6"], "v3": SDK + ["--swift-version", "3"], "vgarb": SDK + ["--swift-version", "garbage"], "v7": SDK + ["--swift-version", "7"],
     "nomod": ["--sdkroot", "{SDKI}", "--iphoneos-deployment-target", "16.6", "--swift-version", "5"],
     "mod_Mymod": ["--sdkroot", "{SDKI}", "--iphoneos-deployment-target", "16.6", "--module", "Mymod", "--swift-version", "5"],
     "mac": ["--sdkroot", "{SDKM}", "--macosx-deployment-target", "13.0", "--module", "M", "--swift-version", "5"],
     "watch": ["--sdkroot", "{SDKW}", "--watchos-deployment-target", "9.0", "--module", "M", "--swift-version", "5"],
     "nosdk": ["--module", "M", "--swift-version", "5"],
     "bare": [],
     "iosold": ["--sdkroot", "{SDKI}", "--iphoneos-deployment-target", "9.0", "--module", "M", "--swift-version", "5"],
     "nowarn": SDK + ["--no-warnings", "--swift-version", "5"],
     }
cases = []
for n, args in V.items():
    for lang in ["sw", "oc"]:
        nm = f"{n}_{lang}"
        cases.append(case(nm, make(nm, {"A": model(src, **({"lang": "Objective-C"} if lang == "oc" else {}))}, d=harness.SCRATCH / "cgsrc" / "cg11"), mode="generate", args=args))
res = harness.run(cases, "cg11"); report(res, False)
