from xp import *
def FP(opt, ui, vhm=False, trans=False):
    return ('<fetchedProperty name="fp"' + (' optional="YES"' if opt else '') + (' versionHashModifier="m"' if vhm else '') + (' syncable="YES"') + '><fetchRequest name="fp" entity="E" predicateString="x == 1"/>' + ('<userInfo><entry key="k" value="v"/></userInfo>' if ui else '') + '</fetchedProperty>')
P = {}
for opt in (False, True):
    for ui in (False, True):
        for vhm in (False, True):
            P[f"f_{int(opt)}{int(ui)}{int(vhm)}"] = model(ent(at("x") + FP(opt, ui, vhm), syncable=True))
run_probes("xe28", P, verbose=False)
