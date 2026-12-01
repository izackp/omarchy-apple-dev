import sys; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
from probelib import *
import harness
E = '<entity name="E" representedClassName="E" syncable="YES"><attribute name="uid" optional="YES" attributeType="Integer 32" indexed="YES"/></entity>'
P = {}
for l in [3000, 5064, 6000, 7000, 8000, 9000, 10000, 11000, 12000, 13000, 14000, 14490, 16000]:
    P[f"lst{l}"] = model(E, lst=str(l))
for m in ["Xcode 3.2", "Xcode 4.1", "Xcode 4.3", "Xcode 4.5", "Xcode 6.0", "Xcode 7.0", "Xcode 8.0", "Xcode 9.0", "Xcode 10.0", "Xcode 12.0", "Xcode 14.0", "Xcode 15.0", "Automatic"]:
    P["mtv" + m.replace(" ", "_")] = model(E, mtv=m)
cases = [case(k, make(k, {"A": v})) for k, v in P.items()]
res = harness.run(cases, "pr3"); report(res)
