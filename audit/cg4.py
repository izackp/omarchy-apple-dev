import sys; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
from cgprobe import *
def ent(name, body="", cls=None, cg="class", extra=""):
    rc = f' representedClassName="{cls}"' if cls is not None else ""
    return f'<entity name="{name}"{rc} syncable="YES" codeGenerationType="{cg}"{extra}>{body}</entity>'
A = lambda n, t="String", x="optional=\"YES\"": f'<attribute name="{n}" attributeType="{t}" {x}/>'
R = lambda n, d, x='optional="YES" maxCount="1"': f'<relationship name="{n}" deletionRule="Nullify" destinationEntity="{d}" {x}/>'
M = {}
body = ""
i = 0
for t in ["Integer 16", "Integer 32", "Integer 64", "Float", "Double", "Boolean", "Date", "Decimal", "String", "Binary", "UUID", "URI", "Transformable"]:
    for sc in ["", 'usesScalarValueType="YES"', 'usesScalarValueType="NO"']:
        for opt in ['optional="YES"', ""]:
            i += 1
            body += A(f"a{i}_{t.replace(' ', '')}_{'sc' if 'YES' in sc else 'ns' if sc else 'df'}_{'o' if opt else 'r'}", t, f"{opt} {sc}")
M["types"] = ent("T", body, "T")
cls = ["NSString", "NSNumber", "NSDate", "NSData", "NSURL", "NSUUID", "NSDecimalNumber", "NSDictionary", "NSArray", "NSSet", "NSMutableArray", "NSMutableDictionary", "UIColor", "UIImage", "NSColor", "NSValue", "NSObject", "id", "Foo.Bar", "[String]", "[String: Any]", "Dictionary<String, Int>", "Array<String>", "NSArray<NSString *>", "NSObject<NSCoding>", "String", "Int", "Date", "UUID", "URL", "Data", "CGPoint", "NSMutableString", "Foo", "NSCoding", "SomeClass *", "my.mod.Cls", "NSString *", "NSAttributedString", "NSCharacterSet", "NSError", "NSIndexPath", "NSTimeZone", "NSLocale"]
b2 = ""
for k, c in enumerate(cls):
    b2 += A(f"c{k}", "Transformable", f'optional="YES" customClassName="{c.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")}"')
M["cust"] = ent("T", b2, "T")
# transformer variants
M["xform"] = ent("T", A("t1", "Transformable", 'optional="YES" valueTransformerName="MyT"') + A("t2", "Transformable", 'optional="YES" valueTransformerName="MyT" customClassName="NSArray"') + A("t3", "Transformable", 'valueTransformerName="NSSecureUnarchiveFromDataTransformer"') + A("t4", "Transformable", 'customClassName="NSDictionary"'), "T")
# binary external, derived, spotlight etc
M["flags"] = ent("T", A("b1", "Binary", 'optional="YES" allowsExternalBinaryDataStorage="YES"') + A("s1", "String", 'optional="YES" indexed="YES"') + A("t1", "String", 'optional="YES" transient="YES"') + A("d1", "Integer 32", 'optional="YES" derived="YES" derivationExpression="s1.length" usesScalarValueType="YES"') + A("d2", "String", 'optional="YES" derived="YES" derivationExpression="lowercase:(s1)"') + A("z1", "Integer 16", 'optional="YES" minValueString="0" maxValueString="5" defaultValueString="3"') + A("o2", "Date", 'optional="YES" defaultDateTimeInterval="12345"'), "T")
res = {}
for n, b in M.items():
    res[n + "_s"] = b; res[n + "_o"] = (b, {"lang": "Objective-C"})
run(res, "cg4", verbose=False)
