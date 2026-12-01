import sys; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
from probelib import *
import harness
def ent(body, name="E", extra=""): return f'<entity name="{name}" representedClassName="{name}" syncable="YES" {extra}>{body}</entity>'
A = '<attribute name="a" optional="YES" attributeType="String"/><attribute name="b" optional="YES" attributeType="Integer 32" defaultValueString="0" usesScalarValueType="YES"/>'
FR = lambda extra: model(ent(A) + f'<fetchRequest name="fr" entity="E" predicateString="b &gt; 3" {extra}/>')
P = {
 "usedSwiftData": model(ent(A), extra='usedWithSwiftData="YES"'),
 "usedSwiftDataNo": model(ent(A), extra='usedWithSwiftData="NO"'),
 "usedCloudKitCfg": model(ent(A) + '<configuration name="C" usedWithCloudKit="YES"><memberEntity name="E"/></configuration>'),
 "modelName": model(ent(A), extra='name="Foo"'),
 "spotlight": model(ent(A, extra='coreSpotlightDisplayNameExpression="a"')),
 "compoundIdx": model(ent(A + '<compoundIndexes><compoundIndex><index value="a"/><index value="b"/></compoundIndex></compoundIndexes>')),
 "partialIdx": model(ent(A + '<fetchIndex name="byA" partialIndexPredicate="b &gt; 3"><fetchIndexElement property="a" type="Binary" order="ascending"/></fetchIndex>')),
 "rtreeIdx": model(ent('<attribute name="x" optional="YES" attributeType="Double" defaultValueString="0.0" usesScalarValueType="YES"/><attribute name="y" optional="YES" attributeType="Double" defaultValueString="0.0" usesScalarValueType="YES"/><fetchIndex name="byR"><fetchIndexElement property="x" type="RTree" order="ascending"/><fetchIndexElement property="y" type="RTree" order="ascending"/></fetchIndex>')),
 "fr_limit": FR('fetchLimit="5"'),
 "fr_offset": FR('fetchOffset="2"'),
 "fr_batch": FR('fetchBatchSize="20"'),
 "fr_subent": FR('includeSubentities="NO"'),
 "fr_propvals": FR('includePropertyValues="NO"'),
 "fr_pending": FR('includesPendingChanges="NO"'),
 "fr_faults": FR('returnObjectsAsFaults="NO"'),
 "fr_distinct": FR('returnDistinctResults="YES"'),
 "fr_rt_count": FR('resultType="Count"'),
 "fr_rt_ids": FR('resultType="Object IDs"'),
 "fr_rt_dict": FR('resultType="Dictionary"'),
 "fr_all": FR('fetchLimit="5" fetchOffset="2" fetchBatchSize="20" includeSubentities="NO" includePropertyValues="NO" includesPendingChanges="NO" returnObjectsAsFaults="NO" returnDistinctResults="YES" resultType="Dictionary"'),
 "syncNO": model('<entity name="E" representedClassName="E" syncable="NO">' + A + '</entity>'),
 "noSyncable": model('<entity name="E" representedClassName="E">' + A + '</entity>'),
 "ent_userinfo": model(ent(A + '<userInfo><entry key="k" value="v"/></userInfo>')),
 "model_userinfo": model(ent(A) + '<userInfo><entry key="mk" value="mv"/></userInfo>'),
 "unknown_attr": model(ent(A, extra='bogusAttr="1"')),
 "elements": model(ent(A) + '<elements><element name="E" positionX="10" positionY="20" width="128" height="88"/></elements>'),
 "no_rep_class": model('<entity name="E" syncable="YES">' + A + '</entity>'),
 "lang_objc": model(ent(A), lang="Objective-C"),
 "cg_none": model(ent(A, extra='codeGenerationType="none"')),
 "cg_class": model(ent(A, extra='codeGenerationType="class"')),
 "cg_cat": model(ent(A, extra='codeGenerationType="category"')),
 "cg_bogus": model(ent(A, extra='codeGenerationType="weird"')),
 "ident_model": model(ent(A), extra='userDefinedModelVersionIdentifier="v1 beta"'),
}
cases = [case(k, make(k, {"A": v})) for k, v in P.items()]
res = harness.run(cases, "pr6"); report(res)
