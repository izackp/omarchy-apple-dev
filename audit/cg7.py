import sys; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
from cgprobe import *
E = '<entity name="E" representedClassName="E" syncable="YES" codeGenerationType="class"><attribute name="i" optional="YES" attributeType="Integer 32"/><attribute name="d" optional="YES" attributeType="Date"/><attribute name="b" optional="YES" attributeType="Boolean"/><attribute name="f" attributeType="Float"/></entity>'
M = {}
for lst in ["3000", "5064", "6252", "7000", "7701", "9525", "10116", "11000", "11232", "11758", "12000", "14490", "17000", "22522"]:
    for mtv in ["Automatic", "Xcode 4.3", "Xcode 8.0", "Xcode 12.0"]:
        M[f"l{lst}_{mtv.replace(' ', '').replace('.', '')}"] = (E, {"lst": lst, "mtv": mtv})
res = run(M, "cg7", verbose=False)
import harness
for n in M:
    d = harness.SCRATCH / "cg7/apple" / n
    f = list(d.glob("*Properties.swift")) + list(d.glob("*Properties.h"))
    if not f: print(n, "nofile", (harness.SCRATCH / "cg7/apple" / (n + ".stderr")).read_text()[:100]); continue
    print(n, f[0].suffix, [l.split()[-1].rstrip(";") if f[0].suffix == ".swift" else " ".join(l.split()[2:-1]) for l in f[0].read_text().splitlines() if "@NSManaged" in l or "@property" in l])
