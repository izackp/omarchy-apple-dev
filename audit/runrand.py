import sys, json, collections; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
from probelib import *
import harness, randgen
start, n, tag = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
mode = sys.argv[4] if len(sys.argv) > 4 else "compile"
cases, tagmap = [], {}
for s in range(start, start + n):
    xml, tags = randgen.gen(s)
    nm = f"r{s}"
    tagmap[nm] = sorted(tags)
    import os, random, re
    rr = random.Random(s)
    def oldhdr(x):
        lst = rr.choice(["3000", "5064", "7000", "9000", "11000", "11116", "11117", "14490"])
        mtv = rr.choice(["Automatic", "Xcode 4.3", "Xcode 7.0", "Xcode 8.0", "Xcode 9.0", "Xcode 10.0", "Xcode 11.0", "macOS 10.12", "iOS 9"])
        x = re.sub(r'lastSavedToolsVersion="[^"]*"', f'lastSavedToolsVersion="{lst}"', x)
        return re.sub(r'minimumToolsVersion="[^"]*"', f'minimumToolsVersion="{mtv}"', x)
    if os.environ.get("OLD"):
        xml = oldhdr(xml); tagmap[nm].append("oldhdr")
    versions = {"A": xml}
    if os.environ.get("MULTI"):
        for v, off in (("B", 5000), ("C", 9000)):
            x2, t2 = randgen.gen(s + off)
            versions[v] = oldhdr(x2) if os.environ.get("OLD") else x2
        tagmap[nm].append("multi")
    cases.append(case(nm, make(nm, versions), mode=mode, args=harness.DEFAULT_ARGS + (["--swift-version", "5"] if mode != "compile" else [])))
res = harness.run(cases, tag)
bad = {k: v for k, v in res.items() if v}
print(f"{len(res)-len(bad)}/{len(res)} identical")
json.dump({"res": res, "tags": tagmap}, open(harness.SCRATCH / f"{tag}.json", "w"))
# failure rate by tag
tot, fail = collections.Counter(), collections.Counter()
for k, t in tagmap.items():
    for x in t:
        tot[x] += 1; fail[x] += bool(res[k])
for x in sorted(tot, key=lambda x: -fail[x] / tot[x]): print(f"{x:20s} {fail[x]}/{tot[x]}")
import classify
sigs = collections.defaultdict(list)
for k, v in bad.items():
    for s in classify.signature(tag, k, v): sigs[s].append(k)
print("\nSIGNATURES")
for s, ks in sorted(sigs.items(), key=lambda x: -len(x[1]))[:40]: print(len(ks), s, ks[:4])
