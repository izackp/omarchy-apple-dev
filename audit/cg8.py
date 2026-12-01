import sys; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
from cgprobe import *
E = '<entity name="E" representedClassName="E" syncable="YES" codeGenerationType="class"><attribute name="i" optional="YES" attributeType="Integer 32"/></entity>'
M = {}
mtvs = ["Xcode 3.2", "Xcode 4.0", "Xcode 4.3", "Xcode 4.6", "Xcode 5.0", "Xcode 6.0", "Xcode 6.1", "Xcode 7.0", "Xcode 7.3", "Xcode 8.0", "Xcode 8.1", "Xcode 9.0", "macOS 10.12", "macOS 10.13", "iOS 9", "iOS 10", "iOS 11", "macOS 12", "Xcode 4", "Xcode 8", "Xcode 12.0", "Xcode 99", "garbage", "Xcode 6.2.3"]
for i, mtv in enumerate(mtvs):
    M[f"m{i}"] = (E, {"lst": "22522", "mtv": mtv})
for i, lst in enumerate(["11100", "11116", "11117", "11118", "11150", "11200", "1", "2", "0", "abc", ""]):
    M[f"s{i}"] = (E, {"lst": lst, "mtv": "Automatic"})
res = run(M, "cg8", verbose=False)
import harness
for n in M:
    d = harness.SCRATCH / "cg8/apple" / n
    f = list(d.glob("*Properties.swift"))
    print(n, M[n][1], [l.split()[-1] for p in f for l in p.read_text().splitlines() if "@NSManaged" in l] or (harness.SCRATCH / "cg8/apple" / (n + ".stderr")).read_text()[:100])
