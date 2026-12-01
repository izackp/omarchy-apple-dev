from xp import *
P = {
 "p_self_noprop": model(ent("", extra='parentEntity="E"')),
 "p_self_rel": model(ent(rel("r"), extra='parentEntity="E"')),
 "p_cycle_noprop": model(ent("", name="A", extra='parentEntity="B"') + ent("", name="B", extra='parentEntity="A"')),
 "p_cycle3": model(ent(at("a"), name="A", extra='parentEntity="B"') + ent(at("b"), name="B", extra='parentEntity="C"') + ent(at("c"), name="C", extra='parentEntity="A"')),
 "p_unknown_attr": model(ent(at("a"), name="C", extra='parentEntity="Nope"')),
 "p_unknown_child": model(ent(at("a"), name="C", extra='parentEntity="Nope"') + ent(at("b"), name="D", extra='parentEntity="C"')),
 "p_cycle_tail": model(ent(at("a"), name="A") + ent(at("b"), name="B", extra='parentEntity="C"') + ent(at("c"), name="C", extra='parentEntity="B"')),
 "p_abs_self": model(ent(at("a"), extra='parentEntity="E" isAbstract="YES"')),
 "d_noversions": None,
}
del P["d_noversions"]
run_probes("xe1", P)
