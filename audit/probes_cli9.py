"""Legacy index shapes at a pre-fetch-index deployment target (iOS 8): Apple vs momc, index lists."""
import sys; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
import shutil, os, plistlib, subprocess
import clirun
from probelib import model, make
def ent(body): return f'<entity name="E" representedClassName="E" syncable="YES">{body}</entity>'
A = lambda n, ix="": f'<attribute name="{n}" optional="YES" attributeType="String" {ix}/>'
FI = lambda name, *els: f'<fetchIndex name="{name}">' + "".join(f'<fetchIndexElement property="{p}" type="Binary" order="ascending"/>' for p in els) + '</fetchIndex>'
M = {
 "x1": ent(A("a", 'indexed="YES"') + A("n") + FI("byA", "a")),
 "x2": ent(A("a", 'indexed="YES"') + A("n") + FI("byN", "n")),
 "x3": ent(A("a") + A("n") + FI("byA", "a") + FI("byN", "n")),
 "x4": ent(A("a", 'indexed="YES"') + A("n") + FI("byAN", "a", "n")),
 "x5": ent(A("a", 'indexed="YES"') + A("n", 'indexed="YES"') + FI("byA", "a")),
 "x6": ent(A("a") + A("n") + FI("one", "a") + FI("two", "a") ),
 "x7": ent(A("a") + A("n") + FI("byAN", "a", "n") + FI("byA", "a")),
 "x8": ent(A("b") + A("a") + A("n", 'indexed="YES"') + FI("zz", "b") + FI("aa", "a")),
 "x9": ent(A("a", 'indexed="YES"') + A("n") + '<compoundIndexes><compoundIndex><index value="a"/><index value="n"/></compoundIndex></compoundIndexes>'),
 "y1": ent(A("a", 'indexed="YES"') + A("n") + FI("m", "n", "a")),
 "y2": ent(A("a", 'indexed="YES"') + A("n") + A("b") + FI("m", "b", "n")),
 "y3": ent(A("a", 'indexed="YES"') + A("n", 'indexed="YES"') + FI("m", "a", "n")),
 "y4": ent(A("a") + A("n", 'indexed="YES"') + FI("m", "a", "n")),
 "y5": ent(A("a", 'indexed="YES"') + A("n") + A("b") + FI("m", "a", "n") + FI("m2", "a", "b")),
 "y6": ent(A("a", 'indexed="YES"') + A("n") + A("b") + FI("m", "a", "n", "b")),
 "y7": ent(A("a", 'indexed="YES"') + A("n") + A("b") + FI("m", "n", "b") + FI("m2", "a", "b")),
 "y8": ent(A("a") + A("n") + FI("s", "a") + FI("m", "a", "n")),
 "y9": ent(A("a") + A("n") + FI("s", "n") + FI("m", "a", "n")),
 "x10": ent(A("a", 'indexed="YES"') + A("n") + FI("byA", "a") + '<compoundIndexes><compoundIndex><index value="a"/></compoundIndex></compoundIndexes>'),
}
def stage(d):
    for nm, body in M.items():
        make(nm, {"A": model(body)}, d=d / "_")
        shutil.move(str(d / "_" / nm / f"{nm}.xcdatamodeld"), str(d / f"{nm}.xcdatamodeld")); shutil.rmtree(d / "_", ignore_errors=True)
    (d / "outdir").mkdir()
C = []
for nm in M:
    for plat, v in [("iphoneos", "8.0"), ("macosx", "10.9")]:
        C.append({"name": f"{nm}_{plat}", "cmd": f"$MOMC --sdkroot $SDK --{plat}-deployment-target {v} --module M {nm}.xcdatamodeld outdir", "vp": None})
def idx(p):
    d = plistlib.load(open(p, "rb")); o = d["$objects"]
    def nm(x):
        y = o[x.data] if hasattr(x, "data") else x
        return y["NS.string"] if isinstance(y, dict) else y
    return [(nm(x["NSIndexName"]), x["NSEntity"].data != 0) for x in o if isinstance(x, dict) and "NSIndexName" in x]
if __name__ == "__main__":
    only = sys.argv[1:]
    cases = [x for x in C if not only or any(o in x["name"] for o in only)]
    fn = clirun.lin_only if os.environ.get("LINONLY") else (lambda cc, tg, st: clirun.run(cc, tg, st))
    res = fn(cases, "p9", stage)
    S = clirun.SCRATCH / "p9"
    if not os.environ.get("LINONLY"):
        subprocess.run(["rsync", "-a", "--include=*/", "--include=*.mom", "--exclude=*", f"{clirun.MAC}:{clirun.MBASE}/p9/run/", str(S / "macrun") + "/"])
    for c_ in cases:
        n = c_["name"]; m = n.split("_")[0]
        try:
            a = idx(S / "macrun" / n / "outdir" / f"{m}.momd" / "A.mom"); l = idx(S / "run" / n / "outdir" / f"{m}.momd" / "A.mom")
        except Exception as e:
            a = l = repr(e)[:60]
        print(n, "OK" if a == l else f"DIFF\n   apple={a}\n   linux={l}")
