from xp import *
def a(t="Integer 16", ex=""): return f'<attribute name="x" optional="YES" attributeType="{t}" {ex}/>'
P={
 "w1": model(ent(a(ex='defaultValueString="-3" usesScalarValueType="NO" transient="YES" indexed="YES" minValueString="0" maxValueString="100"'))),
 "w2": model(ent(a(ex='transient="YES" indexed="YES" minValueString="0" maxValueString="100"'))),
 "w3": model(ent(a(ex='indexed="YES" minValueString="0" maxValueString="100"'))),
 "w4": model(ent(a(ex='indexed="YES" minValueString="0"'))),
 "w5": model(ent(a(ex='transient="YES" indexed="YES" minValueString="0"'))),
 "w6": model(ent(a(ex='transient="YES" indexed="YES" defaultValueString="-3"'))),
 "w7": model(ent(a(ex='indexed="YES" defaultValueString="-3" minValueString="0" maxValueString="100"'))),
 "w8": model(ent(a(ex='transient="YES" usesScalarValueType="NO" minValueString="0" maxValueString="100"'))),
}
run_probes("xe9", P, verbose=False)
