"""Random models for code generation: python3 cgen.py START N TAG. Each model gets its own flags."""
import sys, random, re
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from xml.sax.saxutils import quoteattr as q
import harness
from probelib import case, make, report

TYPES = ["Integer 16", "Integer 32", "Integer 64", "Decimal", "Double", "Float", "String", "Boolean", "Date", "Binary", "UUID", "URI", "Transformable"]
WORDS = ["alpha", "beta", "gamma", "delta", "kappa", "name", "date", "info", "count", "x", "y", "a", "kids", "parent", "owner", "items", "ID", "URL", "Cap", "my_rel", "i18n", "_u", "class_", "isOn", "value2", "photos", "tags", "NSThing"]
ENT = ["Person", "Pet", "Dog", "Order", "Item", "Shop", "Thing", "Node", "Tag", "Photo", "Album", "A", "B", "Zed", "account", "Log", "lower", "My_Ent", "X1", "Y2"]
CUST = ["NSArray", "NSDictionary", "NSString", "UIColor", "[String]", "Foo.Bar", "NSObject", "NSSet", "CGPoint", "my.mod.Cls", "NSMutableArray", "Array<String>"]
MODS = ["Mm", "Other", "", ""]  # "" -> ".Name"


def gen(seed):
    r = random.Random(seed)
    n = r.choice([1, 2, 2, 3, 4, 5, 6])
    names = r.sample(ENT, n)
    ents = {}
    for nm in names:
        mode = r.random()
        if mode < 0.55: rep = nm
        elif mode < 0.65: rep = "NSManagedObject"
        elif mode < 0.72: rep = None
        elif mode < 0.85: rep = r.choice(["Mm", "Other"]) + "." + nm
        elif mode < 0.92: rep = "." + nm
        else: rep = nm + "Obj"
        cg = r.choice(["class", "class", "class", "category", "none", None])
        ents[nm] = {"rep": rep, "cg": cg, "parent": None, "abstract": False, "attrs": [], "rels": []}
    # NSManagedObject duplicates make Apple race: allow at most one
    seen = False
    for nm in names:
        if ents[nm]["rep"] == "NSManagedObject":
            if seen: ents[nm]["rep"] = nm
            seen = True
    if n > 1 and r.random() < 0.5:
        for i, nm in enumerate(names[1:], 1):
            if r.random() < 0.6:
                ents[nm]["parent"] = r.choice(names[:i])
    used = set()
    def pn():
        while True:
            w = r.choice(WORDS) + (str(r.randint(1, 9)) if r.random() < 0.3 else "")
            if w not in used: used.add(w); return w
    for nm in names:
        e = ents[nm]
        for _ in range(r.choice([0, 1, 2, 4, 6])):
            t = r.choice(TYPES)
            at = {}
            if r.random() < 0.6: at["optional"] = "YES"
            if t in ("Integer 16", "Integer 32", "Integer 64", "Double", "Float", "Boolean", "Date") and r.random() < 0.6:
                at["usesScalarValueType"] = r.choice(["YES", "NO"])
            if t == "Transformable":
                if r.random() < 0.7: at["customClassName"] = r.choice(CUST)
                if r.random() < 0.3: at["valueTransformerName"] = "NSSecureUnarchiveFromData"
            if r.random() < 0.05 and t in ("String", "Integer 32"): at["derived"] = "YES"; at["derivationExpression"] = "1"
            if r.random() < 0.05: at["transient"] = "YES"
            e["attrs"].append((pn(), t, at))
        for _ in range(r.choice([0, 0, 1, 2, 3])):
            d = r.choice(names)
            at = {"optional": "YES", "deletionRule": "Nullify", "destinationEntity": d}
            if r.random() < 0.5:
                at["toMany"] = "YES"
                if r.random() < 0.3: at["ordered"] = "YES"
            else: at["maxCount"] = "1"
            e["rels"].append((pn(), at))
    body = []
    for nm in names:
        e = ents[nm]
        at = [f"name={q(nm)}"]
        if e["rep"] is not None: at.append(f"representedClassName={q(e['rep'])}")
        if e["parent"]: at.append(f"parentEntity={q(e['parent'])}")
        if r.random() < 0.15: at.append('isAbstract="YES"')
        at.append('syncable="YES"')
        if e["cg"]: at.append(f"codeGenerationType={q(e['cg'])}")
        inner = "".join(f'<attribute name={q(a)} attributeType={q(t)} ' + " ".join(f"{k}={q(v)}" for k, v in x.items()) + "/>" for a, t, x in e["attrs"])
        inner += "".join(f'<relationship name={q(a)} ' + " ".join(f"{k}={q(v)}" for k, v in x.items()) + "/>" for a, x in e["rels"])
        body.append(f"<entity {' '.join(at)}>{inner}</entity>")
    lang = r.choice(["Swift", "Swift", "Objective-C", "Objective-C", None, "objective-c"])
    lst = r.choice(["22522", "22522", "22522", "6252", "11116", "11117", "14490"])
    mtv = r.choice(["Automatic", "Automatic", "Automatic", "Xcode 4.3", "Xcode 8.0", "Xcode 12.0"])
    hdr = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<model type="com.apple.IDECoreDataModeler.DataModel" documentVersion="1.0" '
           f'lastSavedToolsVersion="{lst}" systemVersion="23A344" minimumToolsVersion="{mtv}"' + (f' sourceLanguage="{lang}"' if lang else "") + '>\n')
    xml = hdr + "\n".join(body) + "\n</model>\n"
    # flags
    args = []
    sdk = r.choice(["{SDKI}", "{SDKI}", "{SDKM}", "{SDKW}", None])
    if sdk: args += ["--sdkroot", sdk]
    for _ in range(r.choice([1, 1, 1, 2])):
        p, vs = r.choice([("iphoneos", ["12.0", "13.0", "16.6", "17.0"]), ("macosx", ["10.14", "10.15", "13.0", "14.0"]), ("watchos", ["5.0", "6.0", "10.0"]), ("appletvos", ["12.0", "16.0"])])
        args += [f"--{p}-deployment-target", r.choice(vs)]
    if r.random() < 0.7: args += ["--module", r.choice(["M", "Mm", "App Name", "My-App"])]
    if r.random() < 0.8: args += ["--swift-version", r.choice(["5", "5", "4", "4.2", "6", "3"])]
    return xml, args, (lang, e_summary(ents))


def e_summary(ents):
    return {k: (v["rep"], v["cg"], v["parent"]) for k, v in ents.items()}


def main():
    start, n, tag = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    cases = []
    import os
    ext = os.environ.get("CGEN_EXT")          # 1: model names with spaces and accents, several versions
    for s in range(start, start + n):
        xml, args, _ = gen(s)
        r = random.Random(s)
        pre = r.choice(["g", "Caf\u00e9 ", "My Model-", "m_", "A1B"]) if ext else "g"
        versions = {"A": xml}
        cur = None
        if ext and r.random() < 0.3:
            versions["B"] = gen(s + 7000)[0]
            cur = r.choice(["A", "B"])
        for kind, mode in (("g", "generate"), ("d", "dry")):
            nm = f"{kind}{pre}{s}" if ext else f"{kind}{s}"
            cases.append(case(nm, make(nm, versions, current=cur, d=harness.SCRATCH / "cgsrc" / tag), mode=mode, args=args))
    res = harness.run(cases, tag)
    report(res, False)

if __name__ == "__main__":
    main()
