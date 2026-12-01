import sys; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
from probelib import *
import harness
E = '<entity name="E" representedClassName="E" syncable="YES"><attribute name="uid" optional="YES" attributeType="Integer 32" indexed="YES" syncable="YES"/><attribute name="w" optional="YES" attributeType="String"/><relationship name="r" optional="YES" toMany="YES" deletionRule="Nullify" destinationEntity="E" inverseName="s" inverseEntity="E"/><relationship name="s" optional="YES" maxCount="1" deletionRule="Nullify" destinationEntity="E" inverseName="r" inverseEntity="E"/></entity>'
P = {}
for l in [11000, 11500, 11700, 11900, 12000, 12500]:
    P[f"lst{l}"] = model(E, lst=str(l))
for m in ["Xcode 8.0", "Xcode 8.3", "Xcode 9.0", "Xcode 10.0", "Xcode 11.0", "Xcode 11.4", "Xcode 12.0", "Automatic"]:
    P["mtv" + m.replace(" ", "_")] = model(E, mtv=m)
for l in [11000, 22522]:
    for m in ["Xcode 4.3", "Automatic"]:
        P[f"both{l}_{m[:5]}"] = model(E, mtv=m, lst=str(l))
cases = [case(k, make(k, {"A": v})) for k, v in P.items()]
res = harness.run(cases, "pr4"); report(res)
