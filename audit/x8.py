from xp import *
def a(t="Integer 16", ex=""): return f'<attribute name="x" optional="YES" attributeType="{t}" {ex}/>'
P={
 "v_plain": model(ent(a(ex='minValueString="0" maxValueString="100"'))),
 "v_trans": model(ent(a(ex='transient="YES" minValueString="0" maxValueString="100"'))),
 "v_trans_def": model(ent(a(ex='transient="YES" defaultValueString="-3" minValueString="0" maxValueString="100"'))),
 "v_def_out": model(ent(a(ex='defaultValueString="-3" minValueString="0" maxValueString="100"'))),
 "v_def_in": model(ent(a(ex='defaultValueString="5" minValueString="0" maxValueString="100"'))),
 "v_def_out_min": model(ent(a(ex='defaultValueString="-3" minValueString="0"'))),
 "v_def_out_max": model(ent(a(ex='defaultValueString="300" maxValueString="100"'))),
 "v_trans_min": model(ent(a(ex='transient="YES" minValueString="0"'))),
 "v_trans_str": model(ent(a("String",'transient="YES" minValueString="1" maxValueString="5" defaultValueString="abcdefgh"'))),
 "v_str_out": model(ent(a("String",'minValueString="3" maxValueString="5" defaultValueString="abcdefgh"'))),
 "v_str_short": model(ent(a("String",'minValueString="3" defaultValueString="ab"'))),
 "v_idx_trans": model(ent(a(ex='transient="YES" indexed="YES"'))),
 "v_dbl_out": model(ent(a("Double",'defaultValueString="1.5" maxValueString="1"'))),
 "v_date_out": model(ent(a("Date",'defaultDateTimeInterval="1000" maxDateTimeInterval="500"'))),
 "v_dec_out": model(ent(a("Decimal",'defaultValueString="5" maxValueString="1"'))),
 "v_minmax_swapped": model(ent(a(ex='minValueString="10" maxValueString="2" defaultValueString="5"'))),
}
run_probes("xe8", P, verbose=False)
