import sys, json, collections
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import harness, classify, relin
tag = sys.argv[1]
cs = relin.cases_of(tag)
harness.run_linux(cs, tag)
res = harness.compare(cs, tag)
sigs = collections.defaultdict(list)
for k, v in res.items():
    for s in classify.signature(tag, k, v): sigs[s].append(k)
print(sum(1 for v in res.values() if not v), "/", len(res), "identical")
for s, ks in sorted(sigs.items(), key=lambda x: -len(x[1]))[:int(sys.argv[2]) if len(sys.argv) > 2 else 30]: print(len(ks), s, ks[:5])
