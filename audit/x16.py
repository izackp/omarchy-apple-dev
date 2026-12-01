from xp import *
E = '<entity name="E" representedClassName="E"><attribute name="uid" optional="YES" attributeType="Integer 32" indexed="YES"/></entity>'
P = {}
for m in ["macOS 10.9","macOS 10.10","macOS 10.11","macOS 10.12","macOS 10.13","macOS 10.14","macOS 10.15","macOS 11.0","macOS 12.0",
          "iOS 7","iOS 8","iOS 9","iOS 10","iOS 11","iOS 12","iOS 13","iOS 14","tvOS 9","watchOS 2","Xcode 7.3","Xcode 8.2","Xcode 9.2","Xcode 10.1","Xcode 11.0"]:
    P["m_" + m.replace(" ", "_").replace(".", "_")] = model(E, mtv=m)
for l in range(11111, 11120): P[f"lst{l}"] = model(E, lst=str(l))
run_probes("xe18", P, verbose=False)
