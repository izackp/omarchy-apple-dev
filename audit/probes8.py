import sys; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
from probelib import *
import harness
PARTS = {
 "name": '<attribute name="name" attributeType="String" defaultValueString="x"/>',
 "age": '<attribute name="age" optional="YES" attributeType="Integer 16" defaultValueString="0" usesScalarValueType="YES"/>',
 "tags": '<attribute name="tags" optional="YES" attributeType="Transformable" valueTransformerName="NSSecureUnarchiveFromData" customClassName="NSArray"/>',
 "blob": '<attribute name="blob" optional="YES" attributeType="Binary" allowsExternalBinaryDataStorage="YES"/>',
 "id": '<attribute name="id" optional="YES" attributeType="UUID" usesScalarValueType="NO"/>',
 "home": '<attribute name="home" optional="YES" attributeType="URI"/>',
 "pets": '<relationship name="pets" optional="YES" toMany="YES" deletionRule="No Action" destinationEntity="Pet"/>',
 "best": '<relationship name="best" optional="YES" maxCount="1" deletionRule="Nullify" destinationEntity="Person" inverseName="fans" inverseEntity="Person"/>',
 "fans": '<relationship name="fans" optional="YES" toMany="YES" deletionRule="Cascade" ordered="YES" destinationEntity="Person" inverseName="best" inverseEntity="Person"/>',
}
def person(keys): return '<entity name="Person" representedClassName="Person" syncable="YES">' + "".join(PARTS[k] for k in keys) + '</entity>'
PET = '<entity name="Pet" representedClassName="Pet" syncable="YES"><attribute name="kind" optional="YES" attributeType="String"/></entity>'
DOG = '<entity name="Dog" parentEntity="Pet" representedClassName="Dog" syncable="YES"/>'
V = {
 "all": person(PARTS) + PET + DOG,
 "noDog": person(PARTS) + PET,
 "noPetDog": person([k for k in PARTS if k != "pets"]),
 "noSelf": person([k for k in PARTS if k not in ("best", "fans")]) + PET + DOG,
 "noSelfNoDog": person([k for k in PARTS if k not in ("best", "fans")]) + PET,
 "attrsOnly": person(["name", "age", "tags", "blob", "id", "home"]),
 "selfOnly": person(["best", "fans"]),
 "selfOnlyNames": person(["best", "fans"]).replace("fans", "kids"),
 "inh": PET + DOG,
 "personAttrsInh": person(["name"]) + PET + DOG,
 "tags": person(["tags"]), "blob": person(["blob"]), "id": person(["id"]), "home": person(["home"]), "age": person(["age"]),
}
cases = [case(k, make(k, {"A": model(v)})) for k, v in V.items()]
res = harness.run(cases, "pr8"); report(res)
