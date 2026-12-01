from xp import *
def UI(*kv): return '<userInfo>' + "".join(f'<entry key="{k}" value="{v}"/>' for k, v in kv) + '</userInfo>'
P = {
 "u1": model(ent(at("a") + UI(("XDPMUniquenessConstraints", "v")))),
 "u2": model(ent(at("a") + UI(("k", "XDPMUniquenessConstraints")))),
 "u3": model(ent(at("a") + UI(("abcdefghijklmnopqrstuvwxyz", "v"), ("k2", "value number two is longer than eleven")))),
 "u4": model(ent(at("a") + UI(("a1", "b1"), ("a2", "b2"), ("a3", "b3")))),
 "u5": model(ent(at("a") + UI(("XDPMUniquenessConstraints", "v"), ("XDPMOtherLongKeyName", "w")))),
 "u6": model(ent(at("a", ex="").replace("/>", ">" + UI(("XDPMUniquenessConstraints", "v")) + "</attribute>"))),
}
run_probes("xe29", P, verbose=False)
