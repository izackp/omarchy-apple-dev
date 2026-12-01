import sys; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
from probelib import *
import harness
def ent(body, name="E", extra=""): return f'<entity name="{name}" representedClassName="{name}" syncable="YES" {extra}>{body}</entity>'
U = '<attribute name="uid" optional="YES" attributeType="Integer 32" indexed="YES"/>'
W = '<attribute name="w" optional="YES" attributeType="String"/>'
RS = '<relationship name="r" optional="YES" toMany="YES" deletionRule="Nullify" destinationEntity="E" inverseName="s" inverseEntity="E"/><relationship name="s" optional="YES" maxCount="1" deletionRule="Nullify" destinationEntity="E" inverseName="r" inverseEntity="E"/>'
P = {
 "uRS": model(ent(U + RS)),
 "RS": model(ent(RS)),
 "uW": model(ent(U + W)),
 "uWRS": model(ent(U + W + RS)),
 "WRS": model(ent(W + RS)),
 "URonly": model(ent(U + '<relationship name="r" optional="YES" toMany="YES" deletionRule="Nullify" destinationEntity="F" inverseName="s" inverseEntity="F"/>') + ent('<relationship name="s" optional="YES" maxCount="1" deletionRule="Nullify" destinationEntity="E" inverseName="r" inverseEntity="E"/>', "F")),
}
cases = [case(k, make(k, {"A": v})) for k, v in P.items()]
res = harness.run(cases, "pr5"); report(res)
