from xp import *
def E(n): return ent(at("a"), name=n)
P={"mix1": model(E("apple")+E("Banana")+E("cherry")+E("Date")), "mix2": model(E("a")+E("B")), "mix3": model(E("Ab")+E("aB")+E("c")), "mix4": model(E("_x")+E("Y")+E("z")+E("A1")+E("a2"))}
run_probes("xe24", P, verbose=False)
