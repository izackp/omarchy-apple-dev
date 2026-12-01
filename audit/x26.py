from xp import *
def UC(*names): return '<uniquenessConstraints><uniquenessConstraint>' + "".join(f'<constraint value="{n}"/>' for n in names) + '</uniquenessConstraint></uniquenessConstraints>'
def fwd(name, owner, back): return f'<relationship name="{name}" optional="YES" toMany="YES" deletionRule="Nullify" destinationEntity="R" inverseName="{back}" inverseEntity="R"/>'
def R(*pairs):   # R.back_i -> owner_i, mandatory to-one
    return ent("".join(f'<relationship name="{b}" maxCount="1" deletionRule="Nullify" destinationEntity="{o}" inverseName="{f}" inverseEntity="{o}"/>' for f, b, o in pairs), name="R")
def E(name, body="", parent=None, abstract=False, u=False):
    ex = (f'parentEntity="{parent}" ' if parent else '') + ('isAbstract="YES"' if abstract else '')
    return ent((at("u") if not parent else "") + body, name=name, extra=ex)
P = {
 "k1_grand": model(E("G", UC("u")) + E("P", parent="G") + E("X", fwd("f", "X", "b"), parent="P") + R(("f", "b", "X"))),
 "k2_sibling": model(E("P", UC("u")) + E("X", fwd("f", "X", "b"), parent="P") + E("S", parent="P") + R(("f", "b", "X"))),
 "k3_several": model(E("G", UC("u")) + E("P", fwd("f1", "P", "b1"), parent="G") + E("X", fwd("f2", "X", "b2"), parent="P") + R(("f1", "b1", "P"), ("f2", "b2", "X"))),
 "k4_root": model(E("X", fwd("f", "X", "b") + UC("u")) + R(("f", "b", "X"))),
 "k5_abstract_parent": model(E("A", UC("u"), abstract=True) + E("X", fwd("f", "X", "b"), parent="A") + R(("f", "b", "X"))),
 "k6_below_failing": model(E("G", UC("u")) + E("P", fwd("f", "P", "b"), parent="G") + E("L", parent="P") + R(("f", "b", "P"))),
 "k7_constraint_on_child": model(E("P", fwd("f", "P", "b")) + E("X", UC("u"), parent="P") + R(("f", "b", "P"))),
 "k8_two_trees": model(E("G", UC("u")) + E("X", fwd("f", "X", "b"), parent="G") + E("H", UC("u")) + E("Y", parent="H") + R(("f", "b", "X"))),
 "k9_great": model(E("G", UC("u")) + E("P", parent="G") + E("Q", parent="P") + E("X", fwd("f", "X", "b"), parent="Q") + E("Z", parent="Q") + R(("f", "b", "X"))),
}
run_probes("xe31", P, verbose=False)
