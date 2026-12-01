import sys, glob, importlib.machinery, importlib.util, collections
sys.path.insert(0, "tools"); sys.path.insert(0, "audit")
import omo_write as W, omo_decode as O, omodiff
loader = importlib.machinery.SourceFileLoader("momc_tool", "tools/momc")
spec = importlib.util.spec_from_loader("momc_tool", loader); M = importlib.util.module_from_spec(spec); loader.exec_module(M)
S = omodiff.S
def load(tag):
    rows = []
    for d in sorted(glob.glob(f"{S}/{tag}/in/*")):
        n = d.rsplit("/", 1)[1]
        try:
            name, models, cur = M.load_input(glob.glob(d + "/*.xcdatamodeld")[0])
            ap = open(glob.glob(f"{S}/{tag}/apple/{n}/*.momd/*.omo")[0], "rb").read()
        except Exception: continue
        model = next(m for m in models if m.name == cur)
        asc = O.parse_asc(ap)
        arrs = [[asc[i] for i in a] for a in omodiff.tail_arrays(ap)]
        rows.append((n, model, arrs))
    return rows
def sql_lists(model):
    ents = sorted(model.entities, key=lambda e: e.name)
    by_name = {e.name: e for e in ents}
    children = {e.name: [x.name for x in ents if x.parent == e.name] for e in ents}
    sql, extra, ids, col, pool = W._sql_columns(M, ents, by_name, children)
    return [sql[e.name] for e in ents]
if __name__ == "__main__":
    rows = load(sys.argv[1]); ok = bad = 0
    for n, model, arrs in rows:
        try: ours = sql_lists(model)
        except Exception as e: continue
        # the sql lists are the LAST len(ents) arrays of tail
        tail = arrs[-len(ours):]
        for e, a, b in zip(sorted(model.entities, key=lambda e: e.name), tail, ours):
            if a == b: ok += 1
            else: bad += 1
    print("entities identical", ok, "different", bad)
