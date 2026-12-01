from xp import *
def child(n, parent="R", rels=""): return f'<entity name="{n}" representedClassName="{n}" parentEntity="{parent}" syncable="YES">{rels}</entity>'
def r1(name, dest, inv=None): return f'<relationship name="{name}" optional="YES" maxCount="1" deletionRule="Nullify" destinationEntity="{dest}"' + (f' inverseName="{inv}" inverseEntity="{{INVE}}"' if inv else '') + '/>'
def tm(name, dest, inv): return f'<relationship name="{name}" optional="YES" toMany="YES" deletionRule="Nullify" destinationEntity="{dest}" inverseName="{inv}" inverseEntity="{dest}"/>'
def r1i(name,dest,inv): return f'<relationship name="{name}" optional="YES" maxCount="1" deletionRule="Nullify" destinationEntity="{dest}" inverseName="{inv}" inverseEntity="{dest}"/>'
def r1n(name,dest): return f'<relationship name="{name}" optional="YES" maxCount="1" deletionRule="Nullify" destinationEntity="{dest}"/>'
R=ent('<attribute name="id" optional="YES" attributeType="String"/>',name="R")
F2=lambda *x: ent("".join(x),name="F")
P={
 "q1": model(R+child("A",rels=r1i("fam","F","as_"))+child("B",rels=r1i("fam","F","bs"))+F2(tm("as_","A","fam"),tm("bs","B","fam"))),
 "q2": model(R+child("A",rels=r1i("fam","F","as_"))+child("B",rels=r1i("fam","F","bs"))+child("C",rels=r1i("fam","F","cs"))+F2(tm("as_","A","fam"),tm("bs","B","fam"),tm("cs","C","fam"))),
 "q3": model(R+child("A",rels=r1n("fam","F"))+child("B",rels=r1n("fam","F"))+F2()),
 "q4": model(R+child("A",rels=r1n("fam","F"))+child("B",rels=r1n("fam","G"))+F2()+ent("",name="G")),
 "q5": model(R+child("A",rels=r1n("fam","F"))+F2()),
 "q6": model(R+child("A",rels=r1n("fam","F"))+child("B",rels=r1n("fam","F"))+child("C",rels=r1n("fam","F"))+F2()),
}
run_probes("xe14", P, verbose=False)
