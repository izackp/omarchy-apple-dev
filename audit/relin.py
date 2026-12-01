#!/usr/bin/env python3
"""Re-run only tools/momc over a staged audit tag (Apple outputs already cached in SCRATCH/<tag>/apple).
usage: relin.py TAG [TAG...] [-v] [-n NAME]   -> prints identical count and the differing cases."""
import sys, shlex, re, collections
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import harness, classify

def cases_of(tag):
    cs = []
    for line in (harness.SCRATCH / tag / "run.sh").read_text().splitlines():
        if not line.startswith("xcrun momc"): continue
        cmd = line.split(" > ")[0]
        t = shlex.split(cmd)[2:]
        out, src = t[-1], t[-2]
        mode = "compile"
        if "--dry-run" in t: mode = "dry"; t = [x for x in t if x != "--dry-run"]
        if "--action" in t:
            i = t.index("--action")
            if t[i + 1] == "generate" and mode != "dry": mode = "generate"
            del t[i:i + 2]
        n = out.split("/")[-1]
        model = src.replace(harness.mbase(tag) + "/" + tag + "/in/", str(harness.SCRATCH / tag / "in") + "/")
        cs.append({"name": n, "model": model, "args": t[:-2], "mode": mode})
    return cs

if __name__ == "__main__":
    tags = [a for a in sys.argv[1:] if not a.startswith("-")]
    verbose = "-v" in sys.argv
    only = None
    if "-n" in sys.argv: only = sys.argv[sys.argv.index("-n") + 1]; tags = [a for a in tags if a != only]
    tot = ok = 0
    for tag in tags:
        cs = [c for c in cases_of(tag) if not only or c["name"] == only]
        harness.run_linux(cs, tag)
        res = harness.compare(cs, tag)
        for n, d in res.items():
            tot += 1; ok += not d
            if d:
                sig = classify.signature(tag, n, d)
                print("DIFF", tag, n, sig if sig else "")
                if verbose:
                    for x in d: print("     ", x[:600])
    print(f"{ok}/{tot} identical")
