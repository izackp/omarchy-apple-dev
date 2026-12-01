import sys; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
from cgprobe import *
E = '<entity name="E" representedClassName="E" syncable="YES" codeGenerationType="class"><attribute name="a" optional="YES" attributeType="String"/></entity>'
names = ["m1", "My Model", "My-Model", "model_2", "9lives", "Café", "A1B2", "x", "MyModel2", "ab12cd", "a.b", "Ab_12", "_x", "12", "a1b"]
m = {n: E for n in names}
run(m, "cg2", verbose=False)
import subprocess, harness
for n in names:
    t = (harness.SCRATCH / "cg2/apple" / n).glob("*Model*")
    for f in t: print(repr(n), [l for l in f.read_text().splitlines() if "typealias" in l])
