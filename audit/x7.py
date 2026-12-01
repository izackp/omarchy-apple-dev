from xp import *
def many(n,dest,inv,ex=""): return f'<relationship name="{n}" optional="YES" toMany="YES" deletionRule="Nullify" destinationEntity="{dest}" inverseName="{inv}" inverseEntity="{dest}" {ex}/>'
P={
 "mm_two": model(ent(many("fs","F","es"), name="E")+ent(many("es","E","fs"), name="F")),
 "mm_two_attr": model(ent(at("a")+many("fs","F","es"), name="E")+ent(at("b")+many("es","E","fs"), name="F")),
 "mm_self": model(ent(many("up","E","dn")+many("dn","E","up"))),
 "mm_ordered": model(ent(many("fs","F","es","ordered=\"YES\""), name="E")+ent(many("es","E","fs"), name="F")),
 "mm_noinv": model(ent(f'<relationship name="fs" optional="YES" toMany="YES" deletionRule="Nullify" destinationEntity="F"/>', name="E")+ent(at("b"), name="F")),
 "mm_children": model(ent(many("fs","F","es"), name="E")+ent(many("es","E","fs"), name="F")+ent(at("c"), name="G", extra='parentEntity="F"')),
 "mm_three": model(ent(many("fs","F","es")+many("gs","G","es"), name="E")+ent(many("es","E","fs"), name="F")+ent(many("es","E","gs"), name="G")),
}
run_probes("xe7", P, verbose=False)
