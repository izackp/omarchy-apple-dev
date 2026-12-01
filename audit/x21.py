from xp import *
def E(n): return ent(at("a"), name=n)
pairs=[('E','e'),('A','a'),('AB','ab'),('Zed','zed'),('Zed','ZED'),('zed','ZED'),('node','NODE'),('B','b')]
P={}
for i,(x,y) in enumerate(pairs):
    P[f"p{i}a"]=model(E(x)+E(y)); P[f"p{i}b"]=model(E(y)+E(x))
run_probes("xe25", P, verbose=False)
