from xp import *
names=["é","aé","éa","Éa","ö","ñ","日","日本","a日","ß","ü1","Ωmega","çx","x́","é","éa","😀","a😀"]
P={}
for i,n in enumerate(names):
    P[f"ue{i}"]=model(ent(at("a"), name=n))
    P[f"ua{i}"]=model(ent(at(n)))
run_probes("xe3", P, verbose=False)
