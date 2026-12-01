import sys, glob
sys.path.insert(0, "tools")
import omo_decode as O
S = "/tmp/claude-1000/-home-izackp-WorkProjects-photoday-mobile/f7b98d4d-7a92-4086-bef2-dd4302bf8d73/scratchpad/momc-audit"
def words(d, sec):
    a, b = O.section_bounds(d)[sec]
    return [O.u32(d, o) for o in range(a, b - 3, 4)]
def diff(tag, name):
    ap = glob.glob(f"{S}/{tag}/apple/{name}/*.momd/*.omo")[0]
    lp = ap.replace("/apple/", "/lin/")
    A, B = open(ap, "rb").read(), open(lp, "rb").read()
    print(name, len(A), len(B), "header", [x for x in zip(O.header(A), O.header(B)) if x[0] != x[1]][:12])
    for sec in ("U16", "ASC", "BLOB", "S4", "PROP", "ENT", "TAIL"):
        a, b = O.section_bounds(A)[sec], O.section_bounds(B)[sec]
        sa, sb = A[a[0]:a[1]], B[b[0]:b[1]]
        if sa == sb: continue
        print(" ", sec, "apple", len(sa), "lin", len(sb))
        if sec == "ASC":
            print("   apple", O.parse_asc(A)); print("   lin  ", O.parse_asc(B))
        elif sec in ("PROP", "ENT", "TAIL", "S4"):
            wa, wb = words(A, sec), words(B, sec)
            k = next((i for i, (x, y) in enumerate(zip(wa, wb)) if x != y), None)
            if k is None: print("   same words prefix; lens", len(wa), len(wb)); continue
            lo = max(0, k - 12)
            print("   first diff at word", k, "of", len(wa)); print("   apple", wa[lo:k + 14]); print("   lin  ", wb[lo:k + 14])
if __name__ == "__main__":
    for n in sys.argv[2:]: diff(sys.argv[1], n)

def prop_recs(d):
    a, b = O.section_bounds(d)["PROP"]
    ws = [O.u32(d, o) for o in range(a, b - 3, 4)]
    n = ws[0]; i = 1; recs = []
    # records are size-prefixed (bytes) except the first words; walk generically
    return ws

def recs(tag, name):
    ap = glob.glob(f"{S}/{tag}/apple/{name}/*.momd/*.omo")[0]; lp = ap.replace("/apple/", "/lin/")
    out = []
    for p in (ap, lp):
        d = open(p, "rb").read(); a, b = O.section_bounds(d)["PROP"]
        ws = [O.u32(d, o) for o in range(a, b - 3, 4)]
        # find record starts by size prefix: ws[i] = byte size of record incl. this word; first record at 0 after count? try from 0
        i = 5; r = []
        while i < len(ws) - 2:
            sz = ws[i]
            if sz < 16 or sz % 4 or sz > 400: break
            r.append(ws[i:i + sz // 4]); i += sz // 4
        out.append(r)
    A, B = out
    print(name, len(A), len(B))
    for k, (x, y) in enumerate(zip(A, B)):
        if x != y: print(" rec", k, "\n  apple", x, "\n  lin  ", y)

def tail_arrays(d):
    a, b = O.section_bounds(d)["TAIL"]
    tw = [O.u32(d, o) for o in range(a, b - 3, 4)]
    out = []; i = 0
    while i < len(tw) - 6:
        if tw[i:i + 5] == [0, 0, 0, 0, 0] and 0 < tw[i + 5] < 200 and i + 6 + 2 * tw[i + 5] <= len(tw):
            n = tw[i + 5]
            if all(tw[i + 6 + 2 * j] == 0 for j in range(n)):
                out.append([tw[i + 7 + 2 * j] for j in range(n)]); i += 6 + 2 * n; continue
        i += 1
    return out

def sqlcmp(tag, name):
    ap = glob.glob(f"{S}/{tag}/apple/{name}/*.momd/*.omo")[0]; lp = ap.replace("/apple/", "/lin/")
    A, B = open(ap, "rb").read(), open(lp, "rb").read()
    aa, ab = O.parse_asc(A), O.parse_asc(B)
    for x, y in zip(tail_arrays(A), tail_arrays(B)):
        nx, ny = [aa[i] for i in x], [ab[i] for i in y]
        if nx != ny: print(" apple", nx, "\n lin  ", ny)
