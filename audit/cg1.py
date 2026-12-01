import sys; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
from cgprobe import *
body = '''
<entity name="Base" representedClassName="Base" isAbstract="YES" syncable="YES" codeGenerationType="class">
 <attribute name="uid" attributeType="UUID" usesScalarValueType="NO"/>
 <attribute name="created" attributeType="Date" optional="YES" usesScalarValueType="YES"/>
</entity>
<entity name="Kid" parentEntity="Base" representedClassName="Kid" syncable="YES" codeGenerationType="class">
 <attribute name="s" attributeType="String"/>
 <attribute name="so" attributeType="String" optional="YES"/>
 <attribute name="i16" attributeType="Integer 16" defaultValueString="0" usesScalarValueType="YES"/>
 <attribute name="i32" attributeType="Integer 32" defaultValueString="0" usesScalarValueType="NO"/>
 <attribute name="i64" attributeType="Integer 64" optional="YES" usesScalarValueType="YES"/>
 <attribute name="f" attributeType="Float" usesScalarValueType="YES"/>
 <attribute name="d" attributeType="Double" usesScalarValueType="YES"/>
 <attribute name="b" attributeType="Boolean" usesScalarValueType="YES"/>
 <attribute name="bn" attributeType="Boolean" optional="YES"/>
 <attribute name="dec" attributeType="Decimal"/>
 <attribute name="dat" attributeType="Date" usesScalarValueType="NO"/>
 <attribute name="bin" attributeType="Binary"/>
 <attribute name="url" attributeType="URI"/>
 <attribute name="tr" attributeType="Transformable" optional="YES"/>
 <attribute name="tr2" attributeType="Transformable" optional="YES" valueTransformerName="NSSecureUnarchiveFromData" customClassName="[String]"/>
 <attribute name="tr3" attributeType="Transformable" optional="YES" customClassName="UIColor"/>
 <attribute name="tr4" attributeType="Transformable" optional="YES" customClassName="NSArray"/>
 <attribute name="Cap" attributeType="String" optional="YES"/>
 <attribute name="URL" attributeType="String" optional="YES"/>
 <attribute name="x_y" attributeType="String" optional="YES"/>
 <attribute name="class_" attributeType="String" optional="YES"/>
 <relationship name="parent" maxCount="1" deletionRule="Nullify" destinationEntity="Base"/>
 <relationship name="pets" optional="YES" toMany="YES" deletionRule="Nullify" destinationEntity="Pet" inverseName="owner" inverseEntity="Pet"/>
 <relationship name="ordered" optional="YES" toMany="YES" ordered="YES" deletionRule="Nullify" destinationEntity="Pet"/>
 <relationship name="reqmany" toMany="YES" deletionRule="Nullify" destinationEntity="Pet"/>
 <relationship name="cat" optional="YES" maxCount="1" deletionRule="Nullify" destinationEntity="Cat"/>
 <relationship name="man" optional="YES" maxCount="1" deletionRule="Nullify" destinationEntity="Man"/>
</entity>
<entity name="Pet" representedClassName="Pet" syncable="YES" codeGenerationType="class">
 <relationship name="owner" optional="YES" maxCount="1" deletionRule="Nullify" destinationEntity="Kid" inverseName="pets" inverseEntity="Kid"/>
</entity>
<entity name="Cat" representedClassName="Cat" syncable="YES" codeGenerationType="category">
 <attribute name="n" optional="YES" attributeType="String"/>
</entity>
<entity name="Man" representedClassName="Man" syncable="YES" codeGenerationType="none">
 <attribute name="n" optional="YES" attributeType="String"/>
</entity>
<entity name="Dflt" representedClassName="Dflt" syncable="YES">
 <attribute name="n" optional="YES" attributeType="String"/>
</entity>
<entity name="Modc" representedClassName="Mymod.Modc" syncable="YES" codeGenerationType="class">
 <attribute name="n" optional="YES" attributeType="String"/>
 <relationship name="k" optional="YES" maxCount="1" deletionRule="Nullify" destinationEntity="Kid"/>
</entity>
<fetchRequest name="FR" entity="Kid" predicateString="s == 'a'"/>
'''
m = {"sw": body, "oc": (body, {"lang": "Objective-C"})}
run(m, "cg1")
