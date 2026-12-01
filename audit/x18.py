from xp import *
def U(name, attr="a"): return model(f'<entity name="{name}" representedClassName="{name}" syncable="YES"><attribute name="{attr}" optional="YES" attributeType="String"/></entity>')
P = {
 "u1": U("é"), "u2": U("aé"), "u3": U("Eé"), "u4": U("日本"), "u5": U("ñandú"), "u6": U("Ωmega"),
 "u7": U("E","é"), "u8": U("E","日本"), "u9": U("E","abéé"), "u10": U("Abéz"),
}
run_probes("xe20", P, verbose=False)
