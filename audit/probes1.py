import sys; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
from probelib import *
import harness
E1 = '''<entity name="E" representedClassName="E" syncable="YES">
  <attribute name="uid" attributeType="Integer 32" indexed="YES" syncable="YES"/>
  <attribute name="n" optional="YES" attributeType="String" syncable="YES"/>
</entity>'''
SELF = '''<entity name="E" representedClassName="E" syncable="YES">
  <relationship name="many" optional="YES" toMany="YES" deletionRule="Nullify" destinationEntity="E" inverseName="many" inverseEntity="E" syncable="YES"/>
  <relationship name="one" optional="YES" maxCount="1" deletionRule="Nullify" destinationEntity="E" inverseName="one" inverseEntity="E" syncable="YES"/>
</entity>'''
SELF2 = '''<entity name="E" representedClassName="E" syncable="YES">
  <relationship name="parent" optional="YES" maxCount="1" deletionRule="Nullify" destinationEntity="E" inverseName="kids" inverseEntity="E" syncable="YES"/>
  <relationship name="kids" optional="YES" toMany="YES" deletionRule="Nullify" destinationEntity="E" inverseName="parent" inverseEntity="E" syncable="YES"/>
</entity>'''
old = dict(raw_header='<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<model userDefinedModelVersionIdentifier="" type="com.apple.IDECoreDataModeler.DataModel" documentVersion="1.0" lastSavedToolsVersion="5064" systemVersion="13E28" minimumToolsVersion="Xcode 4.3" macOSVersion="Automatic" iOSVersion="Automatic">\n')
P = {
 "idx_new": model(E1),
 "idx_old": model(E1, **old),
 "idx_lst5064": model(E1, lst="5064"),
 "idx_mtv43": model(E1, mtv="Xcode 4.3"),
 "idx_lst14": model(E1, lst="14490"),
 "self_inv_new": model(SELF),
 "self_inv_old": model(SELF, **old),
 "self_inv2": model(SELF2),
}
cases = [case(k, make(k, {"A": v})) for k, v in P.items()]
res = harness.run(cases, "pr1"); report(res)
