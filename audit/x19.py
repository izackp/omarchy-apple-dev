from xp import *
def A(t, ex="", n="x"): return f'<attribute name="{n}" optional="YES" attributeType="{t}" {ex}/>'
R = '<relationship name="r" optional="YES" toMany="YES" deletionRule="Nullify" destinationEntity="E" inverseName="s" inverseEntity="E" %s/><relationship name="s" optional="YES" maxCount="1" deletionRule="Nullify" destinationEntity="E" inverseName="r" inverseEntity="E"/>'
F = {
 "int16": A("Integer 16"), "int32": A("Integer 32"), "int64": A("Integer 64"), "dec": A("Decimal"), "dbl": A("Double"), "flt": A("Float"),
 "str": A("String"), "bool": A("Boolean"), "date": A("Date"), "bin": A("Binary"), "uuid": A("UUID"), "uri": A("URI"),
 "transf": A("Transformable"), "transf_sec": A("Transformable", 'valueTransformerName="NSSecureUnarchiveFromData" customClassName="NSArray"'),
 "ext": A("Binary", 'allowsExternalBinaryDataStorage="YES"'), "preserve": A("String", 'preserveAfterDeletion="YES"'),
 "cloudenc": A("String", 'allowsCloudEncryption="YES"'), "spot": A("String", 'spotlightIndexingEnabled="YES"'),
 "indexed": A("String", 'indexed="YES"'), "scalar": A("Integer 32", 'usesScalarValueType="YES"'), "scalarNO": A("Integer 32", 'usesScalarValueType="NO"'),
 "elementid": A("String", 'elementID="o"'), "minmax": A("Integer 32", 'minValueString="0" maxValueString="5"'), "regex": A("String", 'regularExpressionString="a+"'),
 "default": A("String", 'defaultValueString="q"'), "derived": A("Integer 32", 'derived="YES" derivationExpression="y.@count"'),
 "transient": A("String", 'transient="YES"'), "hashmod": A("String", 'versionHashModifier="m"'), "uinfo": A("String") .replace("/>", "><userInfo><entry key=\"k\" value=\"v\"/></userInfo></attribute>"),
 "unique": A("String") + '<uniquenessConstraints><uniquenessConstraint><constraint value="x"/></uniquenessConstraint></uniquenessConstraints>',
 "fetchidx": A("String") + '<fetchIndex name="i"><fetchIndexElement property="x" type="Binary" order="ascending"/></fetchIndex>',
 "ordered": A("String") + R % 'ordered="YES"', "tomany": A("String") + R % "", "mincount": A("String") + R % 'minCount="1" maxCount="3"',
 "cascade": A("String") + (R % "").replace('deletionRule="Nullify" destinationEntity="E" inverseName="s"', 'deletionRule="Cascade" destinationEntity="E" inverseName="s"'),
 "deny": A("String") + (R % "").replace('deletionRule="Nullify" destinationEntity="E" inverseName="s"', 'deletionRule="Deny" destinationEntity="E" inverseName="s"'),
 "noaction": A("String") + (R % "").replace('deletionRule="Nullify" destinationEntity="E" inverseName="s"', 'deletionRule="No Action" destinationEntity="E" inverseName="s"'),
 "abstract": A("String"), "parent": A("String"),
}
P = {}
for k, v in F.items():
    body = ent(v)
    if k == "abstract": body = ent(v, extra='isAbstract="YES"') + ent("", name="K", extra='parentEntity="E"')
    if k == "parent": body = ent(v) + ent("", name="K", extra='parentEntity="E"')
    P["f_" + k] = model(body, lst="11117", mtv="Xcode 3.2")
P["f_entuserinfo"] = model(ent(A("String") + '<userInfo><entry key="k" value="v"/></userInfo>'), lst="11117", mtv="Xcode 3.2")
P["f_config"] = model(ent(A("String")) + '<configuration name="C"><memberEntity name="E"/></configuration>', lst="11117", mtv="Xcode 3.2")
P["f_fetchreq"] = model(ent(A("String")) + '<fetchRequest name="fr" entity="E" predicateString="x == 1"/>', lst="11117", mtv="Xcode 3.2")
P["f_spotexpr"] = model(ent(A("String"), extra='coreSpotlightDisplayNameExpression="x"'), lst="11117", mtv="Xcode 3.2")
P["f_fetched"] = model(ent(A("String") + '<fetchedProperty name="fp"><fetchRequest name="fp" entity="E" predicateString="x == 1"/></fetchedProperty>'), lst="11117", mtv="Xcode 3.2")
run_probes("xe21", P, verbose=False)
