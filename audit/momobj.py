import sys, plistlib
S = "/tmp/claude-1000/-home-izackp-WorkProjects-photoday-mobile/f7b98d4d-7a92-4086-bef2-dd4302bf8d73/scratchpad/momc-audit"
def first(tag, name, n=3):
    import glob
    a = glob.glob(f"{S}/{tag}/apple/{name}/*.momd/*.mom") or glob.glob(f"{S}/{tag}/apple/{name}/*.mom")
    out = []
    for ap in a:
        lp = ap.replace("/apple/", "/lin/")
        A = plistlib.loads(open(ap, "rb").read())["$objects"]; B = plistlib.loads(open(lp, "rb").read())["$objects"]
        print(name, ap.rsplit("/", 1)[1], len(A), len(B))
        shown = 0
        for i, (x, y) in enumerate(zip(A, B)):
            if x != y:
                print(f"  obj {i}\n    apple {str(x)[:230]}\n    lin   {str(y)[:230]}"); shown += 1
                if shown >= n: break
if __name__ == "__main__":
    for nm in sys.argv[2:]: first(sys.argv[1], nm)

def extra(tag, name):
    import glob, collections
    ap = (glob.glob(f"{S}/{tag}/apple/{name}/*.momd/*.mom") or glob.glob(f"{S}/{tag}/apple/{name}/*.mom"))[0]
    lp = ap.replace("/apple/", "/lin/")
    A = plistlib.loads(open(ap, "rb").read())["$objects"]; B = plistlib.loads(open(lp, "rb").read())["$objects"]
    def norm(o): return repr(o) if not isinstance(o, dict) else repr(sorted((k, v if not hasattr(v, "data") else "U") for k, v in o.items()))
    ca, cb = collections.Counter(map(norm, A)), collections.Counter(map(norm, B))
    print(name, len(A), len(B))
    for k in (ca - cb): print("  apple-only", k[:200])
    for k in (cb - ca): print("  lin-only  ", k[:200])
