from xp import *
def R(mn, mx, extra=""): return model(ent('<relationship name="r" optional="YES" toMany="YES" %s %s deletionRule="Nullify" destinationEntity="F"/>' % ((f'minCount="{mn}"' if mn is not None else ''), (f'maxCount="{mx}"' if mx is not None else ''))) + ent("", name="F"))
P = {"n_m1_x": R(-1,None), "n_m5_x": R(-5,None), "n_x_m1": R(None,-1), "n_x_m3": R(None,-3), "n_x_m7": R(None,-7), "n_m2_m3": R(-2,-3), "n_0_m3":R(0,-3), "n_2_m3":R(2,-3), "n_x_0": R(None,0), "n_x_big": R(None,5000000000), "n_big_x": R(5000000000,None)}
run_probes("xe22", P, verbose=False)
