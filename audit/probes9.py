import sys; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
from probelib import *
import harness
PET = '<entity name="Pet" representedClassName="Pet" syncable="YES"><attribute name="kind" optional="YES" attributeType="String"/></entity>'
DOG = '<entity name="Dog" parentEntity="Pet" representedClassName="Dog" syncable="YES"/>'
def P(rel): return f'<entity name="Person" representedClassName="Person" syncable="YES">{rel}</entity>'
V = {
 "tm_noinv_dest_children": P('<relationship name="pets" optional="YES" toMany="YES" deletionRule="Nullify" destinationEntity="Pet"/>') + PET + DOG,
 "to1_noinv_dest_children": P('<relationship name="pet" optional="YES" maxCount="1" deletionRule="Nullify" destinationEntity="Pet"/>') + PET + DOG,
 "tm_noinv_dest_leaf": P('<relationship name="pets" optional="YES" toMany="YES" deletionRule="Nullify" destinationEntity="Dog"/>') + PET + DOG,
 "tm_ordered_noinv_children": P('<relationship name="pets" optional="YES" toMany="YES" ordered="YES" deletionRule="Nullify" destinationEntity="Pet"/>') + PET + DOG,
 "tm_inv_children": P('<relationship name="pets" optional="YES" toMany="YES" deletionRule="Nullify" destinationEntity="Pet" inverseName="owner" inverseEntity="Pet"/>') + PET.replace('</entity>', '<relationship name="owner" optional="YES" maxCount="1" deletionRule="Nullify" destinationEntity="Person" inverseName="pets" inverseEntity="Person"/></entity>') + DOG,
 "tm_noinv_children_Zname": P('<relationship name="zpets" optional="YES" toMany="YES" deletionRule="Nullify" destinationEntity="Pet"/>') + PET + DOG,
}
cases = [case(k, make(k, {"A": model(v)})) for k, v in V.items()]
res = harness.run(cases, "pr9"); report(res)
