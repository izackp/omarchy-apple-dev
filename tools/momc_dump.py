"""`momc --dump-models`: the model XML as Apple's model editor writes it back, from the element tree of a
version's `contents`. Same attribute order per element, sorted entities and properties, four-space indent
(model children flush left), the header of the tool that dumps (24902 / 24H232)."""
import re
import xml.etree.ElementTree as ET

HEADER = [("type", "com.apple.IDECoreDataModeler.DataModel"), ("documentVersion", "1.0"),
          ("lastSavedToolsVersion", "24902"), ("systemVersion", "24H232")]
ORDER = {
    "entity": "name representedClassName elementID isAbstract parentEntity versionHashModifier syncable codeGenerationType",
    "attribute": ("name optional transient attributeType allowsCloudEncryption allowsExternalBinaryDataStorage composite "
                  "defaultDateTimeInterval derived derivationExpression minDateTimeInterval maxDateTimeInterval "
                  "minValueString maxValueString defaultValueString preserveAfterDeletion regularExpressionString "
                  "spotlightIndexingEnabled syncable usesScalarValueType valueTransformerName customClassName "
                  "versionHashModifier elementID"),
    "relationship": ("name optional toMany minCount transient maxCount deletionRule ordered destinationEntity "
                     "inverseName inverseEntity elementID versionHashModifier"),
    "fetchRequest": "name entity predicateString",
    "fetchIndexElement": "property type order",
    "entry": "key value",
    "fetchedProperty": "name optional transient",
}
CHILD_ORDER = ["attribute", "relationship", "fetchedProperty", "fetchIndex", "uniquenessConstraints", "compoundIndexes",
               "userInfo"]
MODEL_ORDER = ["entity", "fetchRequest", "configuration", "composite", "userInfo"]
SORTED = {"attribute", "relationship", "fetchedProperty", "entity", "configuration", "fetchRequest", "composite"}
DEFAULT_NO = {"optional", "transient", "ordered", "toMany", "isAbstract", "indexed", "derived", "syncable_"}


def _esc(value):
    for a, b in (("&", "&amp;"), ("<", "&lt;"), (">", "&gt;"), ('"', "&quot;"), ("\n", "&#10;"), ("\r", "&#13;"),
                 ("\t", "&#9;")):
        value = value.replace(a, b)
    return '"' + value + '"'


def _attrs(tag, el):
    attrib = _normalise(tag, el)
    order = ORDER.get(tag, "").split()
    names = [a for a in order if a in attrib] + [a for a in attrib if a not in order]
    return "".join(f" {a}={_esc(attrib[a])}" for a in names
                   if not (a in DEFAULT_NO and attrib[a] == "NO"))


def _ordered(kids, rank):
    if rank:
        kids = sorted(kids, key=lambda k: rank.index(k.tag) if k.tag in rank else len(rank))   # stable
    keyed = []
    if kids and kids[0].tag in ("attribute",) and False:
        pass
    for tag in dict.fromkeys(k.tag for k in kids):
        group = [k for k in kids if k.tag == tag]
        if tag in SORTED:
            group.sort(key=lambda k: NAME_KEY[0](k.get("name") or ""))
        keyed.extend(group)
    return keyed


SCALAR_TYPES = {"Integer 16", "Integer 32", "Integer 64", "Float", "Double", "Boolean", "Date"}
INTERVALS = ("defaultDateTimeInterval", "minDateTimeInterval", "maxDateTimeInterval")


def _normalise(tag, el):
    """What the model editor does not keep of an attribute: a scalar flag on a type that has no scalar,
    the (unsupported) derivation filter, and date intervals below the minute."""
    a = dict(el.attrib)
    if tag == "attribute":
        a.pop("derivationFilter", None)
        a.pop("indexed", None)
        if a.get("attributeType") not in SCALAR_TYPES:
            a.pop("usesScalarValueType", None)
        for k in INTERVALS:
            if k in a:
                try:
                    a[k] = str(int(float(a[k]) // 60 * 60))
                except ValueError:
                    pass
    if tag in ("relationship", "fetchedProperty"):
        a.pop("indexed", None)
    if tag in ("attribute", "relationship", "fetchedProperty") and a.get("syncable") == SYNC_DEFAULT[0]:
        del a["syncable"]               # the default of the model's format is not written
    return a


def _index_element(ix):
    """A fetchIndex written from the model's own index (the implicit by<Name>Index of an indexed property
    included): `ix` is momc's Index."""
    fi = ET.Element("fetchIndex", {"name": ix.name})
    if ix.predicate:
        fi.set("partialIndexPredicate", ix.predicate)
    for (prop, asc), typ, (expr, etype) in zip(ix.elements, ix.types, ix.exprs):
        e = ET.SubElement(fi, "fetchIndexElement")
        if expr is not None:
            e.set("expression", expr)
            if etype:
                e.set("expressionType", etype)
        else:
            e.set("property", prop)
        e.set("type", "RTree" if typ == 1 else "Binary")
        e.set("order", "ascending" if asc else "descending")
    return fi


NAME_KEY = [str]      # how names sort; momc sets its localized standard compare
SYNC_DEFAULT = ["YES"]
INDEXES = {}        # entity name -> momc Index list, set by dump_xml


def _emit(el, depth, out, rank):
    kids = [k for k in el if k.tag != "elements"]
    if el.tag == "composite":
        kids = [k for k in kids if k.tag == "attribute"]
    if el.tag == "entity" and el.get("name") in INDEXES:
        kids = [k for k in kids if k.tag != "fetchIndex"] + [_index_element(ix) for ix in INDEXES[el.get("name")]]
    keyed = _ordered(kids, rank)
    pad = "    " * depth
    attrs = _attrs(el.tag, el)
    if not keyed:
        out.append(f"{pad}<{el.tag}{attrs}/>")
        return
    out.append(f"{pad}<{el.tag}{attrs}>")
    for k in keyed:
        _emit(k, depth + 1, out, CHILD_ORDER if el.tag == "entity" else None)
    out.append(f"{pad}</{el.tag}>")


def dump_xml(root, entities=None, name_key=None, old_sync=False):
    SYNC_DEFAULT[0] = "NO" if old_sync else "YES"
    NAME_KEY[0] = name_key or str
    INDEXES.clear()
    INDEXES.update({e.name: e.indexes for e in entities or ()})
    attrs = list(HEADER)
    attrs.append(("minimumToolsVersion", root.get("minimumToolsVersion") or "Automatic"))
    attrs.append(("sourceLanguage", root.get("sourceLanguage") or "Objective-C"))
    attrs.append(("userDefinedModelVersionIdentifier", root.get("userDefinedModelVersionIdentifier") or ""))
    lines = ["<model" + "".join(f" {k}={_esc(v)}" for k, v in attrs) + ">"]
    for k in _ordered([k for k in root if k.tag != "elements"], MODEL_ORDER):
        _emit(k, 0, lines, CHILD_ORDER if k.tag == "entity" else None)
    lines.append("</model>")
    return "\n".join(lines)
