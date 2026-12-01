from xp import *
E = '<entity name="E" representedClassName="E"><attribute name="uid" optional="YES" attributeType="Integer 32" indexed="YES"/></entity>'
P = {}
for l in [0, 1, 2, 5, 10, 100, 500, 1000, 2000, 2999, 11110, 11120, 11150, 11190, 11199, 11200]:
    P[f"lst{l}"] = model(E, lst=str(l))
P["nolst"] = model(E, raw_header='<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<model type="com.apple.IDECoreDataModeler.DataModel" documentVersion="1.0" systemVersion="23A344" minimumToolsVersion="Automatic" sourceLanguage="Swift">\n')
P["lstabc"] = model(E, lst="abc")
P["mtv_abc"] = model(E, mtv="abc")
P["mtv_none"] = model(E, raw_header='<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<model type="com.apple.IDECoreDataModeler.DataModel" documentVersion="1.0" lastSavedToolsVersion="22522" systemVersion="23A344" sourceLanguage="Swift">\n')
P["mtv_xcode1"] = model(E, mtv="Xcode 1.0")
P["mtv_macos"] = model(E, mtv="macOS 10.12")
P["mtv_ios"] = model(E, mtv="iOS 9")
P["mtv_xcode10_5"] = model(E, mtv="Xcode 10.5")
run_probes("xe17", P, verbose=False)
