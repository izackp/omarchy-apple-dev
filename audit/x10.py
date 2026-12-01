from xp import *
def a(t="Integer 16", ex=""): return f'<attribute name="x" attributeType="{t}" {ex}/>'
P={
 "n1": model(ent(a(ex='minValueString="0" maxValueString="100"'))),
 "n2": model(ent(a(ex='transient="YES" minValueString="0" maxValueString="100"'))),
 "n3": model(ent(a(ex='minValueString="0"'))),
 "n4": model(ent(a("String", ex='minValueString="1"'))),
 "n5": model(ent(a("Double", ex='minValueString="0.5"'))),
 "n6": model(ent(a("Date", ex='minDateTimeInterval="1000"'))),
 "n7": model(ent(a("Integer 16", ex='defaultValueString="-3" transient="YES" indexed="YES" minValueString="0" maxValueString="100"'))),
}
run_probes("xe10", P, verbose=False)
