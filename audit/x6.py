from xp import *
pairs=[("r","s"),("s","r"),("children","parent"),("items","owner"),("a","b"),("b","a"),("x","y"),("p","q"),("kids","up"),("alpha","beta"),("beta","alpha"),("many","one"),("m","o"),("subs","sup"),("t","u"),("c","d"),("e","f"),("g","h"),("i","j"),("k","l"),("members","leader"),("n","o2"),("zeta","eta"),("friends","bestFriend"),("tags","parentTag"),("w","z"),("rr","ss"),("qq","pp"),("u1","v1"),("v1","u1")]
P={}
for i,(many,one) in enumerate(pairs):
    for flip in (0,1):
        m=f'<relationship name="{many}" optional="YES" toMany="YES" deletionRule="Nullify" destinationEntity="E" inverseName="{one}" inverseEntity="E"/>'
        o=f'<relationship name="{one}" optional="YES" maxCount="1" deletionRule="Nullify" destinationEntity="E" inverseName="{many}" inverseEntity="E"/>'
        P[f"sp{i}_{flip}"]=model(ent(m+o if not flip else o+m))
run_probes("xe6", P, verbose=False)
