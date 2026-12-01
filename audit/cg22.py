import sys; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
from cgprobe import *
import harness, unicodedata
E = '<entity name="E" representedClassName="E" syncable="YES" codeGenerationType="class"><attribute name="a" optional="YES" attributeType="String"/></entity>'
names = ["日本", "Ωmega", "straße", "ñ", "Ünï", "x²", "a١b", "æon", "Łódź", "caféé", "AbⅠ", "İstanbul", "øre", "ﬁle", "a​b", "😀x", "xyz"]
M = {n: E for n in names}
res = run(M, "cg22", verbose=False)
for n in names:
    d = harness.SCRATCH / "cg22/apple" / n
    for f in d.glob("*Model*"):
        print(repr(n), [l.split()[2] for l in f.read_text().splitlines() if "typealias" in l][:1])
