"""Legacy `.xcdatamodel` packages for tools/momc.

Xcode 3 and 4 saved a model as a directory with two binary plists, `elements` and `layout`, and no
`contents` XML. `elements` is an NSKeyedArchiver archive of Xcode's own model objects (XDPMModel,
XDPMEntity, XDPMAttribute, XDPMRelationship on top of a UML object graph, with the Core Data settings
kept as "stereotype" key/value pairs: XD_PSK_* for an entity, XD_PPSK_* for any property, XD_PAttK_*
for an attribute, XD_PRK_* for a relationship); `layout` is only the diagram and is ignored.

`legacy_root(dir)` decodes `elements` into the element tree momc's XML reader would build from the
`contents` of the same model, so one code path compiles both. The model is treated as saved by an
old Xcode (lastSavedToolsVersion 2), which is what Apple's momc does with one: the implicit index of
an indexed property is named after the property and has no entity, and an unset `syncable` is NO.
"""
import plistlib
import xml.etree.ElementTree as ET
from decimal import Decimal
from pathlib import Path

FAKE_PTR = "0x600000000000"     # the object address Apple prints; it differs on every run
DELETE_RULE_NAMES = {0: "No Action", 1: "Nullify", 2: "Cascade", 3: "Deny"}


class LegacyError(Exception):
    pass


class LegacyReadError(LegacyError):
    """Apple's momc cannot read the archive; `kind` says which of its messages (see momc, legacy_model_root):
    cocoa (NSKeyedUnarchiver's own error), format ("failed to read ... : <text>"), reading ("Error reading
    ... : <text>") or abort (an uncaught exception, exit 134)."""

    def __init__(self, kind, text):
        super().__init__(text)
        self.kind, self.text = kind, text


class LegacyUnsupported(LegacyError):
    """A model this tool cannot compile into what Apple's momc writes; the message names the feature."""


class _Archive:
    def __init__(self, data):
        who = "*** -[NSKeyedUnarchiver _initForReadingFromData:error:throwLegacyExceptions:]: "
        if not data:
            raise LegacyReadError("cocoa", who + "data is empty; did you forget to send -finishEncoding to the "
                                                 "NSKeyedArchiver?")
        try:
            d = plistlib.loads(data)
            if d["$archiver"] != "NSKeyedArchiver":
                raise ValueError("archiver")
            self.objs = d["$objects"]
            top = d["$top"]
        except Exception:
            raise LegacyReadError("cocoa", who + "incomprehensible archive (" +
                                  ", ".join("0x%02x" % b for b in data[:8]) + ")") from None
        if not isinstance(top, dict) or "root" not in top:
            raise LegacyReadError("format", "couldn't decode root")
        self.root = top["root"]
        self.memo = {}

    def get(self, u):
        """The object a UID names: a decoded dict/list/scalar, or a `Obj` for a model object."""
        if not isinstance(u, plistlib.UID):
            return u
        i = u.data
        if i in self.memo:
            return self.memo[i]
        o = self.objs[i]
        if isinstance(o, str) and o == "$null":
            r = None
        elif isinstance(o, dict) and "$class" in o:
            cname = self.objs[o["$class"].data]["$classname"]
            if cname in ("NSMutableDictionary", "NSDictionary"):
                r = {}
                self.memo[i] = r
                for k, v in zip(o["NS.keys"], o["NS.objects"]):
                    r[self.get(k)] = self.get(v)
            elif cname in ("NSMutableArray", "NSArray", "NSMutableSet", "NSSet"):
                r = []
                self.memo[i] = r
                r.extend(self.get(x) for x in o["NS.objects"])
            else:
                r = Obj(self, i, cname, o)
                self.memo[i] = r
        else:
            r = o
        self.memo[i] = r
        return r


class Obj:
    def __init__(self, ar, index, cname, raw):
        self.ar, self.index, self.cname, self.raw = ar, index, cname, raw

    def __getitem__(self, k):
        return self.ar.get(self.raw[k]) if k in self.raw else None

    def get(self, k, default=None):
        v = self[k]
        return default if v is None else v

    @property
    def name(self):
        return self.get("_name")

    def bucket(self, kind):
        return self.get(f"XDBucketFor{kind}storage")

    def stereotype(self):
        """{key: value} over every stereotype of the element (XD_PStereotype, XD_PPropStereotype, ...)."""
        out = {}
        for st in (self.bucket("Stereotypes") or {}).values():
            for k, prop in (st.bucket("OwnedAttributes") or {}).items():
                out[k] = prop.get("_default")
        return out


def _yes(v):
    if isinstance(v, str):
        return v.upper() == "YES"
    return bool(v)


SYNCABLE = "com.apple.syncservices.Syncable"
EXCLUDE = "com.apple.syncservices.ExcludeFromDataChangeAlert"
RESOLUTION = "com.apple.syncservices.AutomaticResolutionPolicy"
RESOLUTION_DEFAULTS = {"PreferredClientType": "app", "PreferredRecord": "Truth"}


def _decimal_text(n):
    """An NSNumber as Apple's momc writes it into a user info string: its NSDecimal digits, one before
    the point, then E and the exponent (10 is 1E1, 12345 is 1.2345E4, 0.5 is 5E-1, -0.0 is -0E0)."""
    if isinstance(n, float):
        if n != n:
            return "NaN"
        if n in (float("inf"), float("-inf")):
            return "+\u221e" if n > 0 else "-\u221e"
        d = Decimal(repr(n))
    else:
        d = Decimal(int(n))
    sign, digits, exp = d.as_tuple()
    digits = "".join(map(str, digits)).lstrip("0")
    e10 = len(digits) - 1 + exp
    digits = digits.rstrip("0")
    if not digits:
        return ("-" if sign else "") + "0E0"
    return f"{'-' if sign else ''}{digits[0]}{'.' + digits[1:] if digits[1:] else ''}E{e10}"


def _plist_string(s):
    """A string the way an old-style property list prints it: bare when plain, else quoted and escaped."""
    if s and all(c.isascii() and (c.isalnum() or c in "_$+/:.-") for c in s):
        return s
    out = []
    for c in s:
        if c == '"':
            out.append('\\"')
        elif c == "\\":
            out.append("\\\\")
        elif c == "\n":
            out.append("\\n")
        elif c == "\t":
            out.append("\\t")
        elif ord(c) > 126 or ord(c) < 32:
            out.append("\\U%04x" % ord(c))
        else:
            out.append(c)
    return '"' + "".join(out) + '"'


def _describe(v, level=0):
    """Foundation's old-style property list text of a collection (4 spaces per level, a nested
    collection indented once more than its key), as -description prints it."""
    pad = "    " * level
    if isinstance(v, dict):
        if not v:
            return "{\n" + pad + "}"
        body = "".join("    " * (level + 1) + f"{_plist_string(str(k))} = "
                       + ("    " * (level + 1) if isinstance(x, (dict, list)) else "")
                       + _describe(x, level + 1) + ";\n"
                       for k, x in sorted(v.items(), key=lambda kv: str(kv[0])))
        return "{\n" + body + pad + "}"
    if isinstance(v, list):
        if not v:
            return "(\n" + pad + ")"
        body = ",\n".join("    " * (level + 1) + _describe(x, level + 1) for x in v)
        return "(\n" + body + "\n" + pad + ")"
    if isinstance(v, bool):
        return str(int(v))
    if isinstance(v, (int, float)):
        return repr(v) if isinstance(v, float) else str(v)
    return _plist_string(str(v))


def _flat(v):
    """A user info value as Core Data keeps it, a string: an array is its elements joined by a space, a
    dictionary its old-style property list text, a number its decimal; newlines become spaces."""
    if isinstance(v, list):
        parts = [_describe(x).replace("{\n    ", "{ ").replace(";\n    ", "; ").replace(";\n}", "; }")
                 if isinstance(x, dict) else _flat(x) for x in v]
        s = " ".join(x for x in parts if x)
    elif isinstance(v, dict):
        s = _describe(v)
    elif isinstance(v, (bool, int, float)):
        s = _decimal_text(v)
    else:
        s = str(v)
    return s.replace("\n", " ")


def _user_info_entries(parent, info, level, order=list):
    """The `<userInfo>` of an element, by Apple's reading of a legacy archive: the sync services keys
    that hold their default are not kept (Syncable YES, ExcludeFromDataChangeAlert NO, and on a property
    an AutomaticResolutionPolicy of client `app` and record `Truth`); anything but "YES" in Syncable is NO."""
    if not isinstance(info, dict) or not info:
        return
    items = []
    for k in order(list(info)):         # the decoded dictionary is walked in its own (hash table) order
        v = info[k]
        if v is None:
            continue
        if k in (SYNCABLE, EXCLUDE) and not isinstance(v, str):
            raise LegacyUnsupported(f"the user info value of {k} is not a string (Apple's momc aborts on it)")
        if k == SYNCABLE:
            if v == "YES":
                continue
            v = "NO"
        elif k == EXCLUDE:
            if v != "YES":
                continue
            v = "YES"
        elif k == RESOLUTION and level == "property":
            if not isinstance(v, dict):
                raise LegacyUnsupported("AutomaticResolutionPolicy on a property is not a dictionary (Apple's momc "
                                        "aborts on it)")
            v = {a: b for a, b in v.items() if a in RESOLUTION_DEFAULTS and b != RESOLUTION_DEFAULTS[a]}
            if not v:
                continue
            items.append((k, v))
            continue
        items.append((k, _flat(v)))
    items.sort(key=lambda kv: kv[0] == SYNCABLE)      # Apple sets Syncable after the others
    if not items:
        return
    ui = ET.SubElement(parent, "userInfo")
    for k, v in items:
        ET.SubElement(ui, "entry", key=k, value=v)     # a dictionary value stays one (see momc, user_info)


def _fetch_request(root, fr):
    """A model-level fetch request (XDPMFetchRequest: name, entity, predicateString)."""
    x = ET.SubElement(root, "fetchRequest", name=fr.get("_name") or "")
    if isinstance(fr["_entity"], Obj):
        x.set("entity", fr["_entity"].name)
    if fr.get("_predicateString") is not None:
        x.set("predicateString", str(fr["_predicateString"]))


def legacy_root(dir_path, attr_type_names, error_cls=LegacyError, order=list):
    """The `<model>` element for the legacy package at `dir_path`. `attr_type_names` maps an
    NSAttributeType number to the name `contents` uses ("String", "Integer 32", ...)."""
    raw = (Path(dir_path) / "elements").read_bytes()
    ar = _Archive(raw)
    model = ar.get(ar.root)
    if isinstance(model, str):
        raise LegacyReadError("abort", "the root of the elements archive is a string, not a model; save the model "
                                       "again from Xcode")
    if not isinstance(model, Obj):
        raise error_cls("unknown model format")
    if model.cname != "XDPMModel":
        raise LegacyReadError("reading", f"-[{model.cname} initWithCoder:]: unrecognized selector sent to "
                                         f"instance {FAKE_PTR}")
    pkg = model["_xd_rootPackage"]
    entities = (pkg.bucket("Classes") or {}) if pkg is not None else {}
    root = ET.Element("model", lastSavedToolsVersion="2")
    ident = model.get("_modelVersionIdentifier")
    if ident:
        root.set("userDefinedModelVersionIdentifier", str(ident))
    # an element's name, whichever object (entity, relationship) the archive points at
    for ename, ent in entities.items():
        st = ent.stereotype()
        el = ET.SubElement(root, "entity", name=ename, syncable="YES")
        for fr in st.get("XD_PSK_fetchRequestsArray") or []:
            _fetch_request(root, fr)
        cls = st.get("XD_PSK_entityClassName")
        if cls:
            el.set("representedClassName", str(cls))
        if _yes(st.get("XD_PSK_isAbstract")) or _yes(ent.get("_isAbstract")):
            el.set("isAbstract", "YES")
        vhm = st.get("XD_PSK_versionHashModifier")
        if vhm:
            el.set("versionHashModifier", str(vhm))
        eid = st.get("XD_PSK_elementID")
        if eid:
            el.set("elementID", str(eid))
        for g in ent.bucket("Generalizations") or []:
            parent = g.get("_general") if isinstance(g, Obj) else None
            if parent is not None and parent.name:
                el.set("parentEntity", parent.name)
        props = ent.bucket("OwnedAttributes") or {}
        for pname, p in props.items():
            ps = p.stereotype()
            if p.cname == "XDPMAttribute":
                a = ET.SubElement(el, "attribute", name=pname, syncable="YES")
                t = ps.get("XD_PAttK_attributeType")
                if t in attr_type_names:
                    a.set("attributeType", attr_type_names[t])
                elif isinstance(t, int):
                    a.set("legacyAttributeType", str(t))
                a.set("optional", "YES" if _yes(ps.get("XD_PPSK_isOptional")) else "NO")
                if _yes(ps.get("XD_PPSK_isTransient")):
                    a.set("transient", "YES")
                if _yes(ps.get("XD_PPSK_isIndexed")):
                    a.set("indexed", "YES")
                if _yes(ps.get("XD_PPSK_isSpotlightIndexed")):
                    a.set("spotlightIndexingEnabled", "YES")
                if _yes(ps.get("XD_PAttK_allowsExternalBinaryDataStorage")):
                    a.set("allowsExternalBinaryDataStorage", "YES")
                for key, xml in (("XD_PAttK_defaultValueAsString", "defaultValueString"),
                                 ("XD_PAttK_minValueString", "minValueString"),
                                 ("XD_PAttK_maxValueString", "maxValueString"),
                                 ("XD_PAttK_regularExpressionString", "regularExpressionString"),
                                 ("XD_PAttK_valueTransformerName", "valueTransformerName")):
                    v = ps.get(key)
                    if v not in (None, ""):
                        a.set(xml, str(v))
            elif p.cname == "XDPMRelationship":
                a = ET.SubElement(el, "relationship", name=pname, syncable="YES")
                dest = ps.get("XD_PRK_destination")
                if isinstance(dest, Obj):
                    a.set("destinationEntity", dest.name)
                a.set("optional", "YES" if _yes(ps.get("XD_PPSK_isOptional")) else "NO")
                if _yes(ps.get("XD_PPSK_isTransient")):
                    a.set("transient", "YES")
                a.set("indexed", "YES")        # whatever the archive says: Apple's reader indexes every relationship
                if _yes(ps.get("XD_PRK_isToMany")):
                    a.set("toMany", "YES")
                if _yes(ps.get("XD_PRK_ordered")):
                    a.set("ordered", "YES")
                if ps.get("XD_PRK_minCount"):
                    a.set("minCount", str(ps["XD_PRK_minCount"]))
                a.set("maxCount", str(ps.get("XD_PRK_maxCount") or 0))     # unset is unlimited, even to-one
                a.set("deletionRule", DELETE_RULE_NAMES.get(ps.get("XD_PRK_deleteRule") or 0, "No Action"))
                inv = ps.get("XD_PRK_inverseRelationship")
                if isinstance(inv, Obj):
                    a.set("inverseName", inv.name)
                    owner = inv.get("_owner")
                    if isinstance(owner, Obj):
                        a.set("inverseEntity", owner.name)
            elif p.cname == "XDPMFetchedProperty":
                a = ET.SubElement(el, "fetchedProperty", name=pname, syncable="YES", optional="YES")
                fr = ps.get("XD_PFP_fetchRequestKey")
                if isinstance(fr, Obj):
                    x = ET.SubElement(a, "fetchRequest", name=fr.get("_name") or pname)
                    if isinstance(fr["_entity"], Obj):
                        x.set("entity", fr["_entity"].name)
                    if fr.get("_predicateString") is not None:
                        x.set("predicateString", str(fr["_predicateString"]))
            else:
                raise LegacyUnsupported(f"{ename}.{pname} is a {p.cname} (a fetched property, perhaps), which this "
                                        "tool cannot read from a legacy archive")
            vhm = ps.get("XD_PPSK_versionHashModifier")
            if vhm:
                a.set("versionHashModifier", str(vhm))
            eid = ps.get("XD_PPSK_elementID")
            if eid:
                a.set("elementID", str(eid))
            _user_info_entries(a, ps.get("XD_PPSK_userInfo"), "property", order)
        _user_info_entries(el, st.get("XD_PSK_userInfo"), "entity", order)
    cfgs = model.get("_configurationsByName") or {}
    for cname, cfg in cfgs.items():
        c = ET.SubElement(root, "configuration", name=cname)
        for m in cfg.get("_entities") or []:
            ET.SubElement(c, "memberEntity", name=m.name)
    return root
