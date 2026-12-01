import sys, re, plistlib, json
from pathlib import Path
sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit"); sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/tools")
import harness, omo_decode as od

def res(objs, o, stack=()):
    from plistlib import UID
    if isinstance(o, UID): return "<cyc>" if o.data in stack else res(objs, objs[o.data], stack + (o.data,))
    if isinstance(o, dict):
        if "NS.keys" in o: return {str(res(objs, k, stack)): res(objs, v, stack) for k, v in zip(o["NS.keys"], o["NS.objects"])}
        if "NS.objects" in o: return [res(objs, v, stack) for v in o["NS.objects"]]
        return {k: res(objs, v, stack) for k, v in o.items() if k != "$class"}
    if isinstance(o, list): return [res(objs, v, stack) for v in o]
    return o
def load(p):
    d = plistlib.load(open(p, "rb")); return res(d["$objects"], d["$top"]["root"]), d["$objects"]

def sdiff(a, b, path, out):
    if type(a) != type(b): out.append(path + ":TYPE"); return
    if isinstance(a, dict):
        for k in set(a) | set(b):
            kk = re.sub(r"\[\d+\]", "[]", k)
            if k not in a: out.append(f"{path}/{k}:linux-only")
            elif k not in b: out.append(f"{path}/{k}:apple-only")
            else: sdiff(a[k], b[k], f"{path}/{k}" if path.count("/") < 3 else path, out)
    elif isinstance(a, list):
        if len(a) != len(b): out.append(f"{path}:LEN")
        for x, y in zip(a, b): sdiff(x, y, path, out)
    elif a != b: out.append(f"{path}:VAL")

def norm(p):  # generalise entity/prop names out of path
    p = re.sub(r"/NSConfigurations/[^/]+", "/CFG", p)
    p = re.sub(r"/NSEntities/[^/]+", "/ENT", p)
    p = re.sub(r"/NSProperties/[^/:]+", "/PROP", p)
    p = re.sub(r"/NSUserInfo/[^/:]+", "/NSUserInfo/K", p)
    return p

def signature(tag, name, diffs):
    d = Path(harness.SCRATCH) / tag
    sig = set()
    for x in diffs:
        if x.startswith("rc:"): sig.add("RC")
        elif x.startswith("stderr:"): sig.add("STDERR")
        elif x.startswith("stdout:"): sig.add("STDOUT")
        elif x.startswith("files:"): sig.add("FILES")
        elif x.startswith("bytes differ"):
            m = re.match(r"bytes differ: (\S.*?) \(apple", x); f = m.group(1)
            ap, li = d / "apple" / name / f, d / "lin" / name / f
            if f.endswith(".mom"):
                try:
                    (A, ao), (B, bo) = load(ap), load(li); o = []; sdiff(A, B, "", o)
                    if o: sig.update("MOMSTRUCT" + norm(p) for p in o)
                    else:
                        # order only: find first differing dict key order
                        ka = [list(x) for x in ao if isinstance(x, dict)]; kb = [list(x) for x in bo if isinstance(x, dict)]
                        for x, y in zip(ka, kb):
                            if x != y: sig.add("MOMORDER:" + ",".join(sorted(k for k in x if k.startswith("NS"))[:3]) + f":n={len(x)}"); break
                        else: sig.add("MOMBYTES-other")
                except Exception as e: sig.add("MOMERR")
            elif f.endswith(".omo"):
                try:
                    a, b = ap.read_bytes(), li.read_bytes(); sb = od.section_bounds(a)
                    secs = set()
                    for i in range(min(len(a), len(b))):
                        if a[i] != b[i]:
                            for s, (x1, y1) in sb.items():
                                if x1 <= i < y1: secs.add(s)
                    sig.add("OMO:" + ("+".join(sorted(secs)) or "len") + (":size" if len(a) != len(b) else ":same-size"))
                except Exception as e: sig.add("OMOERR")
            elif f.endswith("VersionInfo.plist"): sig.add("VERSIONINFO")
            else: sig.add("BYTES:" + f.rsplit(".", 1)[-1])
    return sorted(sig)
