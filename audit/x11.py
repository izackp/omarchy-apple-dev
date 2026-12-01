from xp import *
d='<attribute name="eta" attributeType="Double" defaultValueString="3.14" minValueString="0.5"/>'
nd='<attribute name="eta" attributeType="Double" minValueString="0.5"/>'
i16='<attribute name="eta" attributeType="Integer 16" minValueString="0"/>'
def tm(): return '<relationship name="date6" optional="YES" toMany="YES" deletionRule="Nullify" destinationEntity="Person" inverseName="items" inverseEntity="Person"/>'
def to(): return '<relationship name="date6" optional="YES" maxCount="1" deletionRule="Nullify" destinationEntity="Person" inverseName="items" inverseEntity="Person"/>'
per_to='<entity name="Person" representedClassName="Person" syncable="YES"><relationship name="items" optional="YES" maxCount="1" deletionRule="Nullify" destinationEntity="Thing" inverseName="date6" inverseEntity="Thing"/></entity>'
per_tm='<entity name="Person" representedClassName="Person" syncable="YES"><relationship name="items" optional="YES" toMany="YES" deletionRule="Nullify" destinationEntity="Thing" inverseName="date6" inverseEntity="Thing"/></entity>'
selfr='<relationship name="a" optional="YES" maxCount="1" deletionRule="Nullify" destinationEntity="Thing" inverseName="b" inverseEntity="Thing"/><relationship name="b" optional="YES" maxCount="1" deletionRule="Nullify" destinationEntity="Thing" inverseName="a" inverseEntity="Thing"/>'
P={
 "a1": model(ent(nd+tm(),name="Thing")+per_tm),
 "a2": model(ent(d+to(),name="Thing")+per_to),
 "a3": model(ent(d+selfr,name="Thing")),
 "a4": model(ent(i16+tm(),name="Thing")+per_tm),
 "a5": model(ent(i16+selfr,name="Thing")),
 "a6": model(ent(nd+selfr,name="Thing")),
 "a7": model(ent(nd+to(),name="Thing")+per_to),
 "a8": model(ent(i16+to(),name="Thing")+per_to),
}
run_probes("xe13", P, verbose=False)
