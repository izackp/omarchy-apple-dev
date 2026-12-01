import sys; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
from probelib import *
import harness
def ent(name, body, extra=''): return f'<entity name="{name}" representedClassName="{name}" syncable="YES" {extra}>\n{body}\n</entity>'
A = lambda n, extra='': f'<attribute name="{n}" attributeType="String" {extra}/>'
P = {
 "i_opt": model(ent("E", '<attribute name="uid" optional="YES" attributeType="Integer 32" indexed="YES"/>')),
 "i_nonopt_str": model(ent("E", '<attribute name="uid" attributeType="String" indexed="YES"/>')),
 "i_two": model(ent("E", '<attribute name="a" attributeType="String" indexed="YES"/><attribute name="b" optional="YES" attributeType="String" indexed="YES"/>')),
 "i_name_E": model(ent("Thing", '<attribute name="uid" attributeType="Integer 32" indexed="YES"/>')),
 "i_noattr2": model(ent("E", '<attribute name="uid" attributeType="Integer 32" indexed="YES"/><attribute name="z" attributeType="Date"/>')),
 "i_class": model(ent("E", '<attribute name="uid" attributeType="Integer 32" indexed="YES"/>', 'codeGenerationType="class"')),
 "plain": model(ent("E", '<attribute name="uid" attributeType="Integer 32"/>')),
 "fi_explicit": model(ent("E", '<attribute name="uid" attributeType="Integer 32"/><fetchIndex name="byUid"><fetchIndexElement property="uid" type="Binary" order="ascending"/></fetchIndex>')),
}
cases = [case(k, make(k, {"A": v})) for k, v in P.items()]
res = harness.run(cases, "pr2"); report(res)
