import sys; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
from cgprobe import *
import harness
E = '<entity name="E" representedClassName="E" syncable="YES" codeGenerationType="class"><attribute name="dat" optional="YES" attributeType="Date"/><attribute name="bin" optional="YES" attributeType="Binary"/><attribute name="u" optional="YES" attributeType="UUID"/><attribute name="url" optional="YES" attributeType="URI"/><attribute name="ts" attributeType="Date" usesScalarValueType="YES"/><attribute name="d" optional="YES" attributeType="Decimal"/><attribute name="s" optional="YES" attributeType="String"/></entity>'
vers = ["1", "2", "3", "3.0", "3.1", "3.2", "4", "4.0", "4.1", "4.2", "5", "5.0", "5.1", "5.10", "6", "6.0", "6.1", "7", "10", "v5", "5.", " 5", "", "3.9", "4.9", "0", "-1", "5.0.1", "4.2.1", "2.9", "1.0"]
cases = []
for i, v in enumerate(vers):
    nm = f"sv{i}"
    cases.append(case(nm, make(nm, {"A": model(E)}, d=harness.SCRATCH / "cgsrc" / "cg12"), mode="generate", args=harness.DEFAULT_ARGS + ["--swift-version", v]))
res = harness.run(cases, "cg12")
for i, v in enumerate(vers):
    nm = f"sv{i}"
    d = harness.SCRATCH / "cg12/apple" / nm
    f = list(d.glob("*Properties.swift"))
    rc = (harness.SCRATCH / "cg12/apple" / (nm + ".rc")).read_text().strip()
    print(repr(v), rc, [l.split(":")[-1].strip() for l in f[0].read_text().splitlines() if "@NSManaged" in l][:4] if f else (harness.SCRATCH / "cg12/apple" / (nm + ".stderr")).read_text().split("error:")[-1][:100], "OK" if not res[nm] else "DIFF")
