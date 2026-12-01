"""Random valid-model generator. gen(seed) -> (contents_xml, tags:set)"""
import random
from xml.sax.saxutils import quoteattr

TYPES = ["Integer 16", "Integer 32", "Integer 64", "Decimal", "Double", "Float", "String", "Boolean", "Date", "Binary", "UUID", "URI", "Transformable"]
WORDS = ["alpha", "beta", "gamma", "delta", "epsilon", "zeta", "eta", "theta", "iota", "kappa", "lambda", "mu", "nu", "xi", "omicron", "pi", "rho", "sigma", "tau", "upsilon", "phi", "chi", "psi", "omega", "id", "name", "date", "info", "count", "x", "y", "a", "b", "r", "s", "kids", "parent", "owner", "items"]
ENTW = ["Person", "Pet", "Dog", "Order", "Item", "Shop", "Thing", "Node", "Tag", "Photo", "Album", "A", "B", "C", "Zed", "Account", "Log"]
DEFAULTS = {"Integer 16": ["0", "5", "-3"], "Integer 32": ["0", "42", "-7"], "Integer 64": ["0", "9000000000"], "Decimal": ["0.0", "1.5", "-2.25"], "Double": ["0.0", "3.14", "-1.5"], "Float": ["0.0", "2.5"],
            "String": ["x", "hello world", ""], "Boolean": ["YES", "NO"]}


def q(s): return quoteattr(str(s))


def gen(seed, header="modern"):
    r = random.Random(seed)
    tags = set()
    nent = r.choice([1, 1, 2, 2, 3, 4, 5])
    names = r.sample(ENTW, nent)
    ents = {}
    for n in names:
        ents[n] = {"parent": None, "abstract": False, "attrs": [], "rels": [], "extra": [], "children": []}
    # inheritance
    if nent > 1 and r.random() < 0.4:
        tags.add("inherit")
        for i, n in enumerate(names[1:], 1):
            if r.random() < 0.6:
                p = r.choice(names[:i])
                ents[n]["parent"] = p; ents[p]["children"].append(n)
        for n in names:
            if ents[n]["children"] and r.random() < 0.4:
                ents[n]["abstract"] = True; tags.add("abstract")
    out = []
    used_props = {n: set() for n in names}

    def pname(n):
        # property names unique through hierarchy
        while True:
            w = r.choice(WORDS) + (str(r.randint(1, 9)) if r.random() < 0.3 else "")
            if all(w not in used_props[m] for m in names): 
                used_props[n].add(w); return w
    for n in names:
        e = ents[n]
        for _ in range(r.choice([0, 1, 2, 3, 4, 6])):
            t = r.choice(TYPES)
            a = {"name": pname(n), "type": t, "attrs": {}}
            at = a["attrs"]
            opt = r.random() < 0.6
            if opt: at["optional"] = "YES"
            else: tags.add("nonopt")
            if t in DEFAULTS and r.random() < 0.5:
                at["defaultValueString"] = r.choice(DEFAULTS[t]); tags.add("default")
            if t in ("Integer 16", "Integer 32", "Integer 64", "Double", "Float", "Boolean") and r.random() < 0.6:
                at["usesScalarValueType"] = r.choice(["YES", "NO"]); tags.add("scalar")
            if t == "Transformable":
                if r.random() < 0.6:
                    at["valueTransformerName"] = r.choice(["NSSecureUnarchiveFromData", "MyT"]); tags.add("transformer")
                if r.random() < 0.5:
                    at["customClassName"] = r.choice(["NSArray", "NSDictionary", "[String]", "UIColor"]); tags.add("customclass")
            if t == "Binary" and r.random() < 0.3:
                at["allowsExternalBinaryDataStorage"] = "YES"; tags.add("external")
            if r.random() < 0.05:
                at["allowsCloudEncryption"] = "YES"; tags.add("cloudenc")
            if r.random() < 0.08:
                at["transient"] = "YES"; tags.add("transient")
            if r.random() < 0.12 and t not in ("Transformable",):
                at["indexed"] = "YES"; tags.add("indexed")
            if r.random() < 0.06 and t not in ("Transformable", "Binary"):
                at["spotlightIndexingEnabled"] = "YES"; tags.add("spotlight")
            if r.random() < 0.06:
                at["preserveAfterDeletion"] = "YES"; tags.add("preserve")
            if r.random() < 0.06:
                at["versionHashModifier"] = "vm" + str(r.randint(1, 3)); tags.add("vhm")
            if r.random() < 0.05:
                at["elementID"] = "old" + a["name"]; tags.add("elementID")
            if t in ("Integer 16", "Integer 32", "Integer 64") and r.random() < 0.12:
                at["minValueString"] = "0"; at["maxValueString"] = "100"; tags.add("minmax")
            if t == "Double" and r.random() < 0.08:
                at["minValueString"] = "0.5"; tags.add("minmax")
            if t == "String" and r.random() < 0.1:
                if r.random() < 0.5:
                    at["minValueString"] = "1"; at["maxValueString"] = "50"
                else:
                    at["regularExpressionString"] = "^[a-z]+$"
                tags.add("strvalid")
            if t == "Date" and r.random() < 0.1:
                at["minDateTimeInterval"] = "1000"; tags.add("datevalid")
            if t == "Date" and r.random() < 0.1:
                at["defaultDateTimeInterval"] = "12345"; at.pop("defaultValueString", None); tags.add("datedefault")
            if r.random() < 0.04:
                a["userInfo"] = [("k" + str(r.randint(1, 3)), "v")]; tags.add("attr_userinfo")
            e["attrs"].append(a)
    # relationships
    rel_id = 0
    for n in names:
        if r.random() < 0.55:
            for _ in range(r.choice([1, 1, 2])):
                d = r.choice(names)
                if d == n: tags.add("selfrel")
                rn = pname(n)
                at = {"optional": "YES"} if r.random() < 0.85 else {}
                to_many = r.random() < 0.5
                dr = r.choice(["Nullify", "Nullify", "Cascade", "Deny", "No Action"])
                at["deletionRule"] = dr
                if to_many:
                    at["toMany"] = "YES"
                    if r.random() < 0.2: at["ordered"] = "YES"; tags.add("ordered")
                    if r.random() < 0.15: at["maxCount"] = str(r.randint(2, 5)); tags.add("maxcount")
                    if r.random() < 0.1: at["minCount"] = "1"; tags.add("mincount")
                else:
                    at["maxCount"] = "1"
                    if r.random() < 0.08: at["minCount"] = "1"; tags.add("mincount")
                if r.random() < 0.05: at["transient"] = "YES"; tags.add("transient_rel")
                if r.random() < 0.05: at["versionHashModifier"] = "rv"; tags.add("vhm_rel")
                rel = {"name": rn, "dest": d, "attrs": at, "inv": None}
                ents[n]["rels"].append(rel)
                if d in ents[n]["children"] or ents[d]["children"]: tags.add("dest_has_children")
                if to_many: tags.add("tomany")
                # inverse
                if r.random() < 0.7 and "transient" not in at and not (d == n and r.random() < 0.3):
                    iname = pname(d)
                    iat = {"optional": "YES"}
                    if r.random() < 0.5: iat["toMany"] = "YES"
                    else: iat["maxCount"] = "1"
                    iat["deletionRule"] = r.choice(["Nullify", "Nullify", "Cascade", "Deny"])
                    irel = {"name": iname, "dest": n, "attrs": iat, "inv": rn}
                    rel["inv"] = iname
                    ents[d]["rels"].append(irel)
                    tags.add("inverse")
                    if rel["attrs"].get("toMany") and iat.get("toMany"): tags.add("manymany")
                else:
                    tags.add("noinverse")
    # xml
    body = []
    lang = r.choice(["Swift", "Swift", "Swift", "Objective-C"]); 
    cgs = {}
    for n in names:
        e = ents[n]
        at = ['name=%s' % q(n)]
        mode = r.random()
        if mode < 0.8: at.append('representedClassName=%s' % q(n))
        elif mode < 0.9: at.append('representedClassName=%s' % q("NSManagedObject")); tags.add("rep_nsmo")
        else: tags.add("no_repclass")
        if e["parent"]: at.append('parentEntity=%s' % q(e["parent"]))
        if e["abstract"]: at.append('isAbstract="YES"')
        if r.random() < 0.9: at.append('syncable="YES"')
        cg = r.choice([None, None, "class", "category", "none"])
        if cg: at.append('codeGenerationType=%s' % q(cg)); tags.add("cg_" + cg)
        if r.random() < 0.06: at.append('versionHashModifier="em"'); tags.add("vhm_ent")
        if r.random() < 0.05: at.append('elementID=%s' % q("Old" + n)); tags.add("elementID_ent")
        inner = []
        for a in e["attrs"]:
            ats = f'name={q(a["name"])} attributeType={q(a["type"])} ' + " ".join(f"{k}={q(v)}" for k, v in a["attrs"].items())
            if a.get("userInfo"):
                inner.append(f'<attribute {ats}><userInfo>' + "".join(f"<entry key={q(k)} value={q(v)}/>" for k, v in a["userInfo"]) + '</userInfo></attribute>')
            else: inner.append(f'<attribute {ats}/>')
        for rl in e["rels"]:
            ats = f'name={q(rl["name"])} ' + " ".join(f"{k}={q(v)}" for k, v in rl["attrs"].items()) + f' destinationEntity={q(rl["dest"])}'
            if rl["inv"]: ats += f' inverseName={q(rl["inv"])} inverseEntity={q(rl["dest"])}'
            inner.append(f'<relationship {ats}/>')
        # indexes/constraints
        stored = [a["name"] for a in e["attrs"] if "transient" not in a["attrs"] and a["type"] not in ("Transformable",)]
        if len(stored) >= 1 and r.random() < 0.2:
            cols = r.sample(stored, min(len(stored), r.choice([1, 2])))
            inner.append(f'<fetchIndex name={q("idx_" + n)}>' + "".join(f'<fetchIndexElement property={q(c)} type="Binary" order={q(r.choice(["ascending", "descending"]))}/>' for c in cols) + '</fetchIndex>'); tags.add("fetchindex")
        if len(stored) >= 1 and r.random() < 0.2:
            cols = r.sample(stored, min(len(stored), r.choice([1, 2])))
            inner.append('<uniquenessConstraints>' + "<uniquenessConstraint>" + "".join(f'<constraint value={q(c)}/>' for c in cols) + "</uniquenessConstraint></uniquenessConstraints>"); tags.add("unique")
        if r.random() < 0.08:
            inner.append('<userInfo><entry key="ek" value="ev"/></userInfo>'); tags.add("ent_userinfo")
        body.append(f'<entity {" ".join(at)}>' + "\n".join(inner) + '</entity>' if inner else f'<entity {" ".join(at)}/>')
    # fetch requests
    for n in names:
        sa = [a for a in ents[n]["attrs"] if a["type"] in ("Integer 32", "String", "Double", "Boolean") and "transient" not in a["attrs"]]
        if sa and r.random() < 0.25:
            a = r.choice(sa)
            pred = {"Integer 32": f'{a["name"]} > 3', "String": f'{a["name"]} BEGINSWITH "a"', "Double": f'{a["name"]} < 2.5', "Boolean": f'{a["name"]} == YES'}[a["type"]]
            body.append(f'<fetchRequest name="fr_{n}" entity={q(n)} predicateString={q(pred)}/>'); tags.add("fetchrequest")
    if r.random() < 0.25 and nent >= 2:
        tags.add("config")
        for i in range(r.choice([1, 2])):
            mem = r.sample(names, r.randint(1, nent))
            body.append(f'<configuration name="Cfg{i}">' + "".join(f'<memberEntity name={q(m)}/>' for m in mem) + '</configuration>')
    if r.random() < 0.08:
        body.append('<userInfo><entry key="mk" value="mv"/></userInfo>'); tags.add("model_userinfo")
    if r.random() < 0.5:
        body.append('<elements>' + "".join(f'<element name={q(n)} positionX="{r.randint(-100, 300)}" positionY="{r.randint(-100, 300)}" width="128" height="{r.randint(50, 200)}"/>' for n in names) + '</elements>'); tags.add("elements")
    hdr = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<model type="com.apple.IDECoreDataModeler.DataModel" documentVersion="1.0" '
           'lastSavedToolsVersion="22522" systemVersion="23A344" minimumToolsVersion="Automatic" sourceLanguage=%s userDefinedModelVersionIdentifier=%s>\n' % (q(lang), q(r.choice(["", "", "v1"]))))
    if lang != "Swift": tags.add("objc")
    return hdr + "\n".join(body) + "\n</model>\n", tags
