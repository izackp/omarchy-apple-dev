#!/usr/bin/python3
"""Writer for the Core Data ".omo" ("momv2") file Apple's momc writes next to a versioned model's
current .mom. The layout is in FINDINGS.md entry 71; the rules below follow the disassembly of
CoreData's `-[NSManagedObjectModel _optimizedEncoding:]` (and the writers it calls) and were
checked byte for byte against Apple's files.

`build_omo(model, ctx)` returns the file bytes, or raises Unsupported when the model uses
something whose layout has not been matched against an Apple file. tools/momc writes the .omo only
when it does not raise.
"""
import hashlib
import os
import re
import math
import struct

import omo_decode as O

align = O.align
MARK = 0xdaedfeeb
FILL = O.FILL
CONFIG_NAME = "PF_DEFAULT_CONFIGURATION_NAME"


class Unsupported(Exception):
    pass


# ---- the "Leopard" CFDictionary bucket order (the SQL entity's property list) ------------------
_M = 0xffffffff


def _string_hash(s):
    u = s.encode("utf-16-le")
    c = [u[i] | (u[i + 1] << 8) for i in range(0, len(u), 2)]
    n = len(c)
    if n >= 0x61:
        mid = n // 2 - 16
        c = c[:32] + c[mid:mid + 32] + c[n - 32:]
    h = n & _M
    i = 0
    m4 = 96 if n >= 0x61 else (n & ~3)
    while i < m4:
        h = (h * 0x04060401 + c[i] * 0x01030301 + c[i + 1] * 0x00010201 + (c[i + 2] + (c[i + 2] << 8)) + c[i + 3]) & _M
        i += 4
    if n < 0x61:
        while i < n:
            h = (h * 257 + c[i]) & _M
            i += 1
    return (h + ((h << (n & 31)) & _M)) & _M


def _mix(h):
    w8 = (h - 1) & _M
    w9 = ((0x4b616e65 - h) & _M) ^ ((w8 << 8) & _M)
    w10 = (((2 - h) & _M) - w9) & _M
    w10 ^= w9 >> 13
    w8 = (w8 - w9 - w10) & _M
    w8 ^= w10 >> 12
    w9 = (w9 - w10 - w8) & _M
    w9 ^= (w8 << 16) & _M
    w10 = (w10 - w8 - w9) & _M
    w10 ^= w9 >> 5
    w8 = (w8 - w9 - w10) & _M
    w8 ^= w10 >> 3
    w9 = (w9 - w10 - w8) & _M
    w9 ^= (w8 << 10) & _M
    w8 = (w10 - w8 - w9) & _M
    w8 ^= w9 >> 15
    return w8


class LeopardDict:
    def __init__(self):
        self.cap, self.count, self.thr, self.keys = 0, 0, 3, []

    def _find(self, key, keys, cap):
        i = _mix(_string_hash(key)) & (cap - 1)
        while keys[i] is not None and keys[i] != key:
            i = (i + 1) % cap
        return i

    def set(self, key):
        if self.cap == 0 or self.count == self.thr:
            self.thr = 3 << (self.count // 3).bit_length()
            self.cap = 4 << ((self.thr - 1) // 3).bit_length()
            old, self.keys = self.keys, [None] * self.cap
            for k in old:
                if k is not None:
                    self.keys[self._find(k, self.keys, self.cap)] = k
        i = self._find(key, self.keys, self.cap)
        if self.keys[i] is None:
            self.keys[i] = key
            self.count += 1

    def order(self):
        return [k for k in self.keys if k is not None]


# ---- S4: NSKnownKeysMappingStrategy1 "branch rows" ----------------------------------------------

def _cnbo(keys):
    n, length = len(keys), len(keys[0])
    pos = 0
    if n >= 2:
        best = 1
        for p in range(length):
            d = 1 + sum(keys[i][p] != keys[i - 1][p] for i in range(1, n))
            if d == n:
                pos = p
                break
            if d > best:
                best, pos = d, p
    groups = {}
    for k in keys:
        groups.setdefault(k[pos], []).append(k)
    return pos, [groups[c] for c in sorted(groups)]


def _make_row(rows, groups, idx, op, pos):
    first, last = groups[0][0], groups[-1][-1]
    if op == 0:
        lo, hi, opbits = len(first), len(last), 0
    else:
        lo, hi, opbits = first[pos], last[pos], 8
    hiw = hi if hi > 1 else 1
    row = [(pos << 13) | opbits | 1, 0, lo + 1, 0, hiw - 1, 0] + [0] * max(0, hiw - lo - 1)
    rows.append(row)

    def child(group):
        if len(group) == 1:
            return idx[group[0]]
        cpos, cgroups = _cnbo(group)
        ref = (-len(rows)) & 0xffff
        _make_row(rows, cgroups, idx, 1, cpos)
        return ref

    row[3] = child(groups[0]) & 0xffff
    if len(groups) == 1:
        row[5] = row[3]
        return
    row[5] = child(groups[-1]) & 0xffff
    for g in groups[1:-1]:
        ch = len(g[0]) if op == 0 else g[0][pos]
        row[6 + ch - (lo + 1)] = child(g) & 0xffff


def branch_table(keys):
    kb = [k.encode() for k in keys]
    if not kb:
        return []
    idx = {k: i for i, k in enumerate(kb)}
    by_len = {}
    for k in kb:
        by_len.setdefault(len(k), []).append(k)
    rows = []
    _make_row(rows, [by_len[n] for n in sorted(by_len)], idx, 0, 0)
    return rows


class W:
    """A byte buffer whose alignment is that of the absolute file offset."""

    def __init__(self, base):
        self.b = bytearray()
        self.base = base

    def at(self):
        return self.base + len(self.b)

    def pad(self, n):
        self.b += b"\0" * (-self.at() % n)

    def u32(self, *v):
        for x in v:
            self.b += struct.pack(">I", x & _M)

    def u64(self, v):
        self.pad(8)
        self.b += struct.pack(">Q", v)

    def raw(self, x):
        self.b += x


def write_strategy(w, keys, asc_index):
    rows = branch_table(keys)
    w.pad(8)
    w.raw(b"\0" * 40)
    w.pad(4)
    w.u32(len(keys))
    w.pad(4)
    w.u32(len(rows) + 1)
    w.raw(b"\0" * (8 * (len(rows) + 1)))
    for r in rows:
        w.pad(8)
        w.u32(r[0])
        w.pad(4)
        w.u32(r[1])
        w.pad(2)
        w.raw(struct.pack(">HHHH", r[2], r[3], r[4], r[5]))
        nc = r[4] - r[2] + 1
        if nc > 0:
            w.raw(struct.pack(">%dH" % nc, *r[6:6 + nc]))
    for k in keys:
        w.u64(asc_index[k])


def _enc_array(w, idxs):
    """PFEncodedArray: pad8, 16 zero bytes, BE32 0, BE32 count, count x BE64."""
    w.pad(8)
    w.raw(b"\0" * 16)
    w.u32(0, len(idxs))
    for i in idxs:
        w.u64(i)


# ---- the model's view ----------------------------------------------------------------------------

def _ident_archive(M, s):
    root = M.PDict([(M.PStr("$version"), M.PInt(100000)), (M.PStr("$archiver"), M.PStr("NSKeyedArchiver")),
                    (M.PStr("$top"), M.PDict([(M.PStr("root"), M.PUid(1))])),
                    (M.PStr("$objects"), M.PArr([M.PStr("$null"), M.PStr(s)]))])
    return M.cf_binary_plist(root)


def _value_class(M, a):
    """The attribute's value class name as Core Data reports it ('' when it has none)."""
    if a.custom_class:
        return a.custom_class
    if a.type == 1800:
        return ""
    return M.ATTR_CLASSES.get(a.type, "NSNumber")


def _prop_digest(M, p):
    """NSPropertyDescription's version hash: momc's digest with the transient bit (bit 1 of the first
    flag byte, next to optional), which momc leaves out because transient properties are not hashed
    into the entity."""
    h = hashlib.sha256()
    h.update(p.name.encode())
    h.update(bytes([(1 if p.optional else 0) | (2 if p.transient else 0) | (4 if getattr(p, "derived", False) else 0), 0]))
    if p.hash_modifier:
        h.update(p.hash_modifier.encode())
    return h.digest()


def _attr_digest(M, a):
    if a.derived:
        return M._attr_digest(a)
    h = hashlib.sha256()
    h.update(_prop_digest(M, a))
    h.update(a.type.to_bytes(4, "little"))
    if a.external:
        h.update(b"\x01")
    if a.preserve:
        h.update(b"\x01")
    return h.digest()


def _rel_digest(M, r, owner=None):
    h = hashlib.sha256()
    h.update(_prop_digest(M, r))
    h.update(r.dest.encode())
    if r.inverse_name and not M._self_inverse(r, owner):
        h.update(r.inverse_name.encode())
    h.update(r.max_count.to_bytes(4, "little", signed=True))
    h.update(r.min_count.to_bytes(4, "little", signed=True))
    if r.ordered:
        h.update(b"\x01\x00")
    return h.digest()


def _minmax(M, a):
    """(minimum, maximum) validation values as the BE64 words extraIvars holds (None when unset)."""
    if a.type == 800:
        return None, None

    def dbl(x):
        return struct.unpack(">Q", struct.pack(">d", float(x)))[0]

    def intv(x):
        return int(x) & 0xffffffffffffffff
    if a.type == 900:
        f = lambda t: None if t is None else dbl(math.floor(float(t) / 60) * 60)
        return f(a.min_date), f(a.max_date)
    if a.type == 400:                       # a Decimal bound is kept as its integer part
        conv = lambda t: dbl(int(float(t)))
    else:
        conv = dbl if a.type in (500, 600) else intv
    return (None if a.min_value is None else conv(a.min_value),
            None if a.max_value is None else conv(a.max_value))


def _warning_archive(M, code):
    root = M.PDict([(M.PStr("$version"), M.PInt(100000)), (M.PStr("$archiver"), M.PStr("NSKeyedArchiver")),
                    (M.PStr("$top"), M.PDict([(M.PStr("root"), M.PUid(1))])),
                    (M.PStr("$objects"), M.PArr([M.PStr("$null"), M.PInt(code)]))])
    return M.cf_binary_plist(root)


def _decimal_text(s):
    """-[NSDecimalNumber stringValue] of the default: plain digits, no exponent, no trailing zero fraction,
    no sign on zero, a leading 0 before a bare fraction."""
    import decimal
    if not re.match(r"\s*[-+]?(\d|\.\d)", s):
        return "NaN"
    d = decimal.Decimal(re.match(r"\s*([-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?)", s).group(1))
    if d == 0:
        return "0"
    return format(d.normalize(), "f")


def _userinfo_archive(M, info):
    """NSKeyedArchiver archive of an NSDictionary of strings (keys in NSDictionary's order)."""
    keys = M.ns_immutable_order(list(info))
    n = len(keys)
    name = M.PStr("NSDictionary")
    cls = M.PDict([(M.PStr("$classname"), name),
                   (M.PStr("$classes"), M.PArr([name, M.PStr("NSObject")]))])
    dct = M.PDict([(M.PStr("NS.keys"), M.PArr([M.PUid(2 + i) for i in range(n)])),
                   (M.PStr("NS.objects"), M.PArr([M.PUid(2 + n + i) for i in range(n)])),
                   (M.PStr("$class"), M.PUid(2 + 2 * n))])
    objs = [M.PStr("$null"), dct] + [M.PStr(k) for k in keys] + [M.PStr(info[k]) for k in keys] + [cls]
    root = M.PDict([(M.PStr("$version"), M.PInt(100000)), (M.PStr("$archiver"), M.PStr("NSKeyedArchiver")),
                    (M.PStr("$top"), M.PDict([(M.PStr("root"), M.PUid(1))])), (M.PStr("$objects"), M.PArr(objs))])
    return M.cf_binary_plist(root)


def _bucket(M, props):
    """Core Data's property array: persistent attributes, transient attributes, to-one, to-many
    unordered, to-many ordered (persistent, then transient); a stable bucket sort of `props`
    (each already ordered by hierarchy level and name)."""
    def cat(p):
        if isinstance(p, M.FetchedProp):
            return 20
        if isinstance(p, M.Attr):
            return 1 if p.transient else 0
        many = p.max_count != 1
        base = 5 if p.transient else 2
        return base + (0 if not many else (2 if p.ordered else 1))
    return sorted(props, key=cat)            # sorted() is stable


def _attr_order(names):
    return _bucket_order(names)


def _bucket_order(names):
    d = LeopardDict()
    for n in sorted(names):
        d.set(n)
    return d.order()


def _rel_bucket_order(rels):
    """The relationship names of an entity as its dictionary enumerates them: filled to-one first, then
    to-many, then ordered to-many (Core Data's property buckets), each by name."""
    d = LeopardDict()
    for n in sorted(rels, key=lambda n_: (0 if rels[n_].max_count == 1 else (2 if rels[n_].ordered else 1), n_)):
        d.set(n)
    return d.order()


def _to_one_columns(ents, by_name, ids):
    """The column of every to-one relationship: `_Z<NAME>`, with a count appended when an entity that
    shares the table (same root entity) already has a relationship of that name."""
    def root(n):
        while by_name[n].parent:
            n = by_name[n].parent
        return n
    seen, col = {}, {}
    for e in sorted(ents, key=lambda x: ids[x.name]):
        for r in sorted((r for r in e.rels if not r.transient and r.max_count == 1), key=lambda r: r.name):
            k = (root(e.name), r.name.upper())
            n = seen.get(k, 0)
            seen[k] = n + 1
            col[(e.name, r.name)] = "_Z" + r.name.upper() + (str(n) if n else "")
    return col


def _sql_columns(M, ents, by_name, children):
    """The per-entity SQL property tables (the TAIL lists) and the names that enter the ASCII pool, as
    -[NSSQLEntity _generateProperties] builds them (DISASM-NOTES, tools/disasm/sqlsim.py):
      A = Leopard table over the flattened attribute names in layout order (root level first, each level
          sorted; transient ones after the persistent ones, kept in A but given no column);
      R = Leopard table over the flattened relationships in layout order (per level sorted, then stable by
          to-many and ordered);
      the table: a root takes _ent, _pk, _opt and A's keys in bucket order; a subentity takes its
          superentity's table from before its foreign columns were added, then the keys of A it lacks;
          then its own relationships in R's bucket order (a to-one: _Z<NAME>, [_Z<id>_<NAME> when the
          destination has subentities], name; a to-many: name); then the foreign columns other entities'
          relationships add (sources in entity-id order, each in layout order), the entity's own and
          its ancestors'."""
    ids = {}

    def walk(n):
        ids[n] = len(ids) + 1
        for c in children[n]:
            walk(c)
    for r in sorted(e.name for e in ents if not e.parent):
        walk(r)
    col = _to_one_columns(ents, by_name, ids)

    def chain(n):
        out = []
        while n:
            out.insert(0, n)
            n = by_name[n].parent
        return out

    def layout_rels(n):
        allr = [r for lvl in chain(n) for r in sorted((r for r in by_name[lvl].rels if not r.transient),
                                                      key=lambda r: r.name)]
        allr.sort(key=lambda r: (r.max_count != 1, r.max_count != 1 and r.ordered))
        return allr

    def rel_order(n, layout=False):
        allr = layout_rels(n)
        mine = {r.name for r in by_name[n].rels if not r.transient}
        if layout:
            return [r.name for r in allr if r.name in mine]
        d = LeopardDict()
        for r in allr:
            d.set(r.name)
        return [k for k in d.order() if k in mine]

    own, extra = {}, {e.name: [] for e in ents}
    for e in ents:
        rels = {r.name: r for r in e.rels if not r.transient}
        keys = []
        for rn in rel_order(e.name):
            r = rels[rn]
            if r.max_count == 1:
                keys.append(col[(e.name, rn)])
                if children.get(r.dest):
                    keys.append("_Z%d_%s" % (ids[r.dest], rn.upper()))
            keys.append(rn)
        own[e.name] = keys
    for e in sorted(ents, key=lambda x: ids[x.name]):
        rels = {r.name: r for r in e.rels if not r.transient}
        for rn in rel_order(e.name, layout=True):
            r = rels[rn]
            if r.max_count == 1:
                continue
            inv = next((x for x in by_name[r.dest].rels if x.name == r.inverse_name), None) if r.inverse_name else None
            if inv is None:
                extra[r.dest] += ["_Z%d%s" % (ids[e.name], rn.upper()), "%d%s" % (ids[e.name], rn)]
                if r.ordered:
                    extra[r.dest].append("_Z_FOK_%d%s" % (ids[e.name], rn.upper()))
            elif inv.max_count == 1 and r.ordered:
                extra[r.dest].append("_Z_FOK_" + r.inverse_name.upper())

    def flat_bucket(n):
        a = LeopardDict()
        nocol = lambda x: x.transient or x.type == 2100        # a composite attribute has no column either
        for transient in (False, True):
            for lvl in chain(n):
                for k in sorted(x.name for x in by_name[lvl].attrs if nocol(x) == transient):
                    a.set(k)
        tn = {x.name for lvl in chain(n) for x in by_name[lvl].attrs if nocol(x)}
        return [k for k in a.order() if k not in tn]

    base, built = {}, {}

    def build(n):
        if n in built:
            return built[n]
        e = by_name[n]
        d = LeopardDict()
        if e.parent:
            build(e.parent)
            for k in base[e.parent]:
                d.set(k)
            for k in flat_bucket(n):
                if k not in d.keys:
                    d.set(k)
        else:
            for k in ["_ent", "_pk", "_opt"] + flat_bucket(n):
                d.set(k)
        for k in own[n]:
            d.set(k)
        base[n] = d.order()
        for a in chain(n):                      # the foreign columns of the root first
            for k in extra[a]:
                d.set(k)
        built[n] = d.order()
        return built[n]

    sql = {e.name: build(e.name) for e in ents}
    def own_rel_keys(n):
        out = []
        mine = {r.name for r in by_name[n].rels if not r.transient}
        for r in layout_rels(n):
            if r.name not in mine:
                continue
            if r.max_count == 1:
                out.append(col[(n, r.name)])
                if children.get(r.dest):
                    out.append("_Z%d_%s" % (ids[r.dest], r.name.upper()))
            out.append(r.name)
        return out

    seqs = {}

    def pool_seq(n):
        """the order the entity's SQL property dictionary takes its keys in: a root takes _ent, _pk, _opt,
        its attributes, its relationships (a to-one adds _Z<NAME> and its name) and the foreign columns
        pointing at it; a subentity continues from its superentity's sequence with what it adds."""
        if n not in seqs:
            e = by_name[n]
            own_attrs = [x.name for x in sorted(e.attrs, key=lambda x: x.name) if not x.transient and x.type != 2100]
            base_ = pool_seq(e.parent) if e.parent else ["_ent", "_pk", "_opt"]
            seqs[n] = list(base_) + own_attrs + own_rel_keys(n)
        return seqs[n]

    def pool_for(n):
        """the names that sequence adds to the ASCII pool, as an NSMutableDictionary enumerates them"""
        return M.ns_mutable_order(pool_seq(n) + [k for a in chain(n) for k in extra[a]])

    pool = {e.name: pool_for(e.name) for e in ents}
    return sql, extra, ids, col, pool


def build_omo(M, model, module, order=None, strict=True):
    """M is the tools/momc module (model classes, hashes, plist writer).

    `order` fixes what Apple's momc takes from object sets hashed by address, and so does not write
    the same way twice: {"flattened": {entity: [entity and its descendants]}, "configuration":
    [entity names]}. Without it both are sorted by name (deterministic; Core Data loads either)."""
    order = order or {}
    import copy
    model = copy.deepcopy(model)
    for e_ in model.entities:                 # the optimized model treats a derived attribute as persistent
        for a_ in e_.attrs:
            if a_.derived:
                a_.transient = False

    def bad(msg):
        if strict:
            raise Unsupported(msg)
    ents = sorted(model.entities, key=lambda e: e.name)
    ent_index = {e.name: i for i, e in enumerate(ents)}
    by_name = {e.name: e for e in ents}
    for e in ents:
        if e.unsupported_children:
            # fetched properties and composite attributes are not compiled by this tool; Apple writes no
            # .omo at all for a composite attribute ("can't optimize composite attribute")
            bad("entity %s: %s" % (e.name, ", ".join(e.unsupported_children)))
        for a in e.attrs:
            if a.type == 2100 and not a.derived:
                bad("composite attribute %s.%s (Core Data cannot optimize it)" % (e.name, a.name))
            if a.unsupported:
                bad("attribute %s.%s" % (e.name, a.name))
    frs = {f.name: f for f in model.fetch_requests}
    fr_order = M.ns_mutable_order(M.ns_mutable_order(sorted(f.name for f in model.fetch_requests)))
    for f in model.fetch_requests:
        if f.entity not in by_name:
            bad("fetch request %s: unknown entity" % f.name)
    cfg_names = [c[0] for c in model.configurations]
    cfg_order = M.ns_mutable_order(sorted(cfg_names) + [CONFIG_NAME]) if cfg_names else [CONFIG_NAME]
    children = {e.name: sorted(x.name for x in ents if x.parent == e.name) for e in ents}

    def chain(e):
        return (chain(by_name[e.parent]) if e.parent else []) + [e]

    def root(e):
        return chain(e)[0]

    # property tables: ancestors first, each level by name, then bucketed
    table, decl = {}, {}
    for e in ents:
        levels = []
        for lv in chain(e):
            lvp = sorted(lv.attrs, key=lambda a: a.name) + sorted(lv.rels, key=lambda r: r.name)
            levels += sorted(lvp, key=lambda p: p.name) + sorted(lv.fetched, key=lambda p: p.name)
            for p in list(lv.props) + list(lv.fetched):
                decl[(e.name, p.name)] = lv.name
        table[e.name] = _bucket(M, levels)
    attrs_of = {e.name: [p for p in table[e.name] if isinstance(p, M.Attr)] for e in ents}
    rels_of = {e.name: [p for p in table[e.name] if isinstance(p, M.Rel)] for e in ents}
    fetched_of = {e.name: [p for p in table[e.name] if isinstance(p, M.FetchedProp)] for e in ents}

    # PROP records: each property object once, in the entity that declares it, entity by entity
    own = {e.name: [p for p in table[e.name] if decl[(e.name, p.name)] == e.name] for e in ents}
    ordinal, emitted, expr_rank, prop_seq = {}, [], {}, []
    count_ = 0
    for e in ents:                    # an entity's expression properties come ahead of its own, in one numbering
        for ix_ in e.indexes:
            for i_, (x_, _t) in enumerate(ix_.exprs):
                if x_ is not None:
                    expr_rank[(e.name, id(ix_), i_)] = count_
                    count_ += 1
                    prop_seq.append(("expr", e, ix_, i_))
        for p in own[e.name]:
            ordinal[(e.name, p.name)] = count_
            count_ += 1
            emitted.append((e, p, (e.name, p.name)))
            prop_seq.append(("prop", e, p, (e.name, p.name)))
    fetched_index = {}
    for e_, p_, k_ in emitted:
        if isinstance(p_, M.FetchedProp):
            fetched_index[(e_.name, p_.name)] = len(fetched_index)
    nder = sum(1 for _, p, _ in emitted if isinstance(p, M.Attr) and p.derived)
    nattr = sum(1 for _, p, _ in emitted if isinstance(p, M.Attr)) - nder
    nfetched = sum(1 for _, p, _ in emitted if isinstance(p, M.FetchedProp))
    nrel = len(emitted) - nattr - nder - nfetched

    def ordn(e, p):
        return ordinal[(decl[(e.name, p.name)], p.name)]

    # SQL columns of each entity: the Leopard table (TAIL)
    sql, extra_cols, ent_ids, to_one_col, asc_pool = _sql_columns(M, ents, by_name, children)

    expr_blob = {}
    unique_failed = set()                     # entities whose constraint Core Data refuses to use, and their ancestors
    for e_, _line in M._uniqueness_runtime(model):
        x_ = e_
        while x_ is not None:
            unique_failed.add(x_.name)
            x_ = next((y_ for y_ in model.entities if y_.name == x_.parent), None)

    def ix_elements(e_, ix_):
        """an index's (property, ascending) elements, an expression element under the name Core Data gives it"""
        return [(ix_.expr_names.get(i_, pn_), asc__) for i_, (pn_, asc__) in enumerate(ix_.elements)]

    # pool walk (dedupe on first use)
    U16, ASC, BLOB = [""], [""], []
    ui, ai, bi = {"": 0}, {"": 0}, {}

    def u16(s):
        if s not in ui:
            ui[s] = len(U16)
            U16.append(s)
        return ui[s]

    stale = [b"PF_DEFAULT_CONFIGURATION_NAME\0"]       # the scratch buffer names are converted through

    def asc_text(s):
        """What Core Data stores for a name: a non-ASCII name is cut to its UTF-16 length in bytes, and a
        character cut in two is read from the bytes the scratch buffer still holds from the name before."""
        raw = s.encode()
        if not s.isascii():
            raw = raw[:len(s.encode("utf-16-le")) // 2]
            keep = len(raw)
            while keep:
                try:
                    raw[:keep].decode()
                    break
                except UnicodeDecodeError:
                    keep -= 1
            old = stale[0]
            raw = raw[:keep] + bytes(old[i] if i < len(old) else 0 for i in range(keep, len(raw)))
        stale[0] = raw + b"\0" + stale[0][len(raw) + 1:]
        return raw.decode()

    def asc(s):
        text = asc_text(s)
        if s not in ai:
            ai[s] = len(ASC)
            ASC.append(text)
        return ai[s]

    def blob(b):
        if b not in bi:
            BLOB.append(b)
            bi[b] = len(BLOB)          # slot 0 is the empty NSData
        return bi[b]

    for n_ in fr_order:
        asc(n_)
    for n_ in cfg_order:
        asc(n_)
    blob(_ident_archive(M, model.identifier))
    eslot, pslot, cls_idx, eui, pui, pval, pder, pfr, espot, ixpred = {}, {}, {}, {}, {}, {}, {}, {}, {}, {}
    for e in ents:
        asc(e.name)
        eslot[e.name] = blob(M.entity_version_hash(model, e))
        eui[e.name] = blob(_userinfo_archive(M, e.user_info)) if e.user_info else 0
        espot[e.name] = blob(M.archive_model(M.parse_derivation(e.spotlight_name))) if e.spotlight_name else 0
        cn = e.represented
        if cn == "NSManagedObject" or cn is None:
            cn = "NSManagedObject"
        elif cn.startswith(".") and module:
            cn = module + cn
        cls_idx[e.name] = 0 if e.represented in (None, "NSManagedObject") else asc(cn)
        asc(cn)
        if e.hash_modifier:
            u16(e.hash_modifier)
        u16(e.element_id or e.name)
        for ix in e.indexes:
            asc(ix.name)
            for el in ix_elements(e, ix):
                asc(el[0])
            for i_, (x_, _t) in enumerate(ix.exprs):
                if x_ is not None:
                    expr_blob[(e.name, id(ix), i_)] = blob(M.archive_model(M.parse_derivation(x_)))
            if ix.predicate:
                ixpred[(e.name, ix.name)] = blob(M.archive_model(M.parse_predicate(ix.predicate)))
        for p in own[e.name]:
            if p.hash_modifier:
                u16(p.hash_modifier)
            asc(p.name)
            if p.renaming != p.name:
                u16(p.renaming)
            if isinstance(p, M.Attr):
                pslot[(e.name, p.name)] = blob(_attr_digest(M, p))
                if p.derived:
                    pder[(e.name, p.name)] = blob(M.archive_model(M.parse_derivation(p.derivation)))
                pui[(e.name, p.name)] = blob(_userinfo_archive(M, p.user_info)) if p.user_info else 0
                if p.regex is not None and p.type == 700:
                    pval[(e.name, p.name)] = (blob(M.archive_model(M.regex_predicate(p.regex))),
                                              blob(_warning_archive(M, 1680)))
                if _value_class(M, p):
                    asc(_value_class(M, p))
                if p.transformer:
                    u16(p.transformer)
                if p.default is not None and p.default[0] == "string":
                    u16(p.default[1])
                if p.default is not None and p.default[0] == "decimal":
                    asc(_decimal_text(p.default[1]))
            elif isinstance(p, M.FetchedProp):
                h = hashlib.sha256()
                h.update(p.name.encode())
                h.update(bytes([7 if p.optional else 6, 0]))
                if p.hash_modifier:
                    h.update(p.hash_modifier.encode())
                pslot[(e.name, p.name)] = blob(h.digest())
            else:
                pslot[(e.name, p.name)] = blob(_rel_digest(M, p, e.name))
            pui[(e.name, p.name)] = blob(_userinfo_archive(M, p.user_info)) if p.user_info else 0
        for k in asc_pool[e.name]:
            asc(k)
    fr_blob = {}
    for n_ in fr_order:
        f = frs[n_]
        if f.predicate:
            try:
                fr_blob[n_] = blob(M.archive_model(M.parse_predicate(f.predicate)))
            except (SystemExit, ValueError):
                bad("fetch request %s: predicate not supported" % n_)
                fr_blob[n_] = 0
        else:
            fr_blob[n_] = 0
    for e in ents:
        for p in own[e.name]:
            if isinstance(p, M.FetchedProp):
                try:
                    pfr[(e.name, p.name)] = blob(M.archive_model(M.parse_predicate(p.predicate))) if p.predicate else 0
                except (SystemExit, ValueError):
                    bad("fetched property %s.%s: predicate not supported" % (e.name, p.name))
                    pfr[(e.name, p.name)] = 0
    for e in ents:
        for k in sql[e.name]:
            if k not in ai:
                bad("column key %s not in the ASCII pool" % k)

    blobs = BLOB
    # S4 strategies, and the index of each entity's tables among them
    strategies = [[e.name for e in ents]]
    if frs:
        strategies.append(list(fr_order))
    s4_props, s4_subs, s4_attrs, s4_rels = {}, {}, {}, {}
    for e in ents:
        s4_props[e.name] = len(strategies)
        strategies.append([p.name for p in table[e.name]])
        if children[e.name]:
            s4_subs[e.name] = len(strategies)
            strategies.append(children[e.name])
        s4_attrs[e.name] = len(strategies)
        strategies.append([p.name for p in attrs_of[e.name]])
        s4_rels[e.name] = len(strategies)
        strategies.append([p.name for p in rels_of[e.name]])

    out = bytearray(O.MAGIC)
    out += b"\0" * 108
    off = {}

    def put(name, data):
        off[name] = len(out)
        out.extend(data)

    put("U16", O.build_u16(U16, len(out)))
    put("ASC", O.build_asc(ASC, len(out)))
    put("BLOB", O.build_blob(blobs, len(out)))

    off["S4"] = len(out)
    w = W(off["S4"])
    w.pad(4)
    w.u32(len(strategies))
    for keys in strategies:
        write_strategy(w, keys, ai)
    w.raw(FILL)
    out += w.b

    # PROP
    off["PROP"] = len(out)
    w = W(off["PROP"])
    w.pad(4)
    expr_props = [(t[1], t[2], t[3]) for t in prop_seq if t[0] == "expr"]
    w.u32(nattr, nder, nrel, len(expr_props), nfetched)
    for kind_, e, p, key in prop_seq:
        if kind_ == "expr":                   # an index's expression property: a record of its own
            ix_, i_ = p, key
            start = len(w.b)
            pn_ = ix_elements(e, ix_)[i_][0]
            w.u32(0, 5, 5, 0, 0, 0xFFFFFFFF, ai[pn_], 0, 0, 0, 0xFFFFFFFF, M.ATTR_TYPES.get(ix_.exprs[i_][1], 0),
                  expr_blob[(e.name, id(ix_), i_)])
            w.b[start:start + 4] = struct.pack(">I", len(w.b) - start)
            continue
        de = by_name[key[0]]
        pos = [q.name for q in table[de.name]].index(p.name)
        start = len(w.b)
        w.u32(0)
        if isinstance(p, M.FetchedProp):
            w.u32(3, 4 if p.optional else 0, ui[p.hash_modifier] if p.hash_modifier else 0, pslot[(e.name, p.name)],
                  ent_index[de.name], ai[p.name], 0, 0, pui[(e.name, p.name)], pos,
                  len(fr_order) + fetched_index[(e.name, p.name)])
            w.b[start:start + 4] = struct.pack(">I", len(w.b) - start)
            continue
        isattr = isinstance(p, M.Attr)
        flags = ((4 if p.optional else 0) | (2 if p.transient else 0) | (0x100 if (not isattr and p.ordered) else 0)
                 | (0x800 if (isattr and p.external) else 0) | (0x8000 if (isattr and p.cloud_encryption) else 0)
                 | (0x1000 if (isattr and p.preserve) else 0) | (0x20 if (isattr and p.spotlight) else 0)
                 | (0x40 if (isattr and p.truth_file) else 0))
        mn, mx = _minmax(M, p) if isattr else (None, None)
        if mx is not None:
            flags |= 0x200
        if mn is not None:
            flags |= 0x400
        w.u32((6 if p.derived else 2) if isattr else 4, flags, ui[p.hash_modifier] if p.hash_modifier else 0, pslot[(e.name, p.name)],
              ent_index[de.name], ai[p.name])
        if (e.name, p.name) in pval:                 # validation predicates and their warning codes
            pb, wb = pval[(e.name, p.name)]
            w.u32(1)
            _enc_array(w, [pb])
            w.pad(8)
            w.raw(b"\0" * 16)
            w.u32(0, 1)
            w.u64(1)
            w.u64(wb)
        else:
            w.u32(0)
        renamed = p.renaming != p.name
        if renamed or mn is not None or mx is not None:
            w.u32(1, 1 if renamed else 0)
            if renamed:
                w.u32(ui[p.renaming])
            if (e.name, p.name) in pval and (mn is not None or mx is not None):
                w.u64(0)
            elif (mn is not None or mx is not None) and not renamed:
                w.u32(0)                        # a 4-byte field ahead of the aligned bounds
            w.u64(mn or 0)
            w.u64(mx or 0)
        else:
            w.u32(0)
        w.u32(pui[(e.name, p.name)], pos)   # userInfo, entity reference id
        if isattr:
            w.u32(ui[p.transformer] if p.transformer else 0, p.type, ai[_value_class(M, p)] if _value_class(M, p) else 0)
            d = p.default
            if d is None:
                w.u32(0)
            else:
                w.u32(1)
                t = p.type
                if t == 800:
                    w.u32(1 if d[1] else 0)
                elif t in (100, 200):
                    w.u32(d[1])
                elif t == 300:
                    w.u64(d[1] & 0xffffffffffffffff)
                elif t == 500:
                    w.u64(struct.unpack(">Q", struct.pack(">d", d[1]))[0])
                elif t == 600:
                    w.u32(struct.unpack(">I", struct.pack(">f", d[1]))[0])
                elif t == 700:
                    w.u32(ui[d[1]])
                elif t == 400:
                    w.u32(ai[_decimal_text(d[1])])
                elif t == 900:
                    w.u64(struct.unpack(">Q", struct.pack(">d", d[1]))[0])
                else:
                    bad("default of type %d" % t)
            w.u32((4 if p.external else 0) | (0x40 if p.cloud_encryption else 0) | (0x10 if p.preserve else 0)
                  | (1 if mx is not None else 0) | (2 if mn is not None else 0))   # attribute flags
            if p.derived:
                w.u32(pder[(e.name, p.name)], 0)        # derivation expression, filtering predicate
        else:
            w.u32(ent_index[p.dest])
            if p.inverse_name and (p.dest, p.inverse_name) in ordinal:
                w.u32(1, ordinal[(p.dest, p.inverse_name)])
            else:
                w.u32(0)
            w.u32(p.max_count, p.min_count, p.delete_rule)
        w.b[start:start + 4] = struct.pack(">I", len(w.b) - start)
    w.raw(FILL)
    out += w.b

    # Apple's order lists name entities as its ASCII pool spells them: a non-ASCII name is garbled there
    pool_name = {ASC[ai[e_.name]]: e_.name for e_ in ents}
    fix = lambda n_: pool_name.get(n_, n_) if n_ not in by_name else n_
    order = dict(order)
    order["flattened"] = {fix(k): [fix(x) for x in v] for k, v in order.get("flattened", {}).items()}
    if order.get("configuration"):
        order["configuration"] = [fix(x) for x in order["configuration"]]
    order["configurations"] = {k: [fix(x) for x in v] for k, v in order.get("configurations", {}).items()}

    # ENT
    def flattened(e):
        return [e.name] + [x for c in children[e.name] for x in flattened(by_name[c])]

    off["ENT"] = len(out)
    w = W(off["ENT"])
    w.pad(4)
    w.u32(len(ents))
    for i, e in enumerate(ents):
        tb = table[e.name]
        n = len(tb)
        Ap = len([p for p in tb if isinstance(p, M.Attr) and not p.transient])
        At = len([p for p in tb if isinstance(p, M.Attr) and p.transient])
        a = Ap + At
        rl = rels_of[e.name]

        def cnt(tr, many, ordered):
            return len([r for r in rl if r.transient == tr and (r.max_count != 1) == many
                        and (not many or r.ordered == ordered)])
        R1p, RUp, ROp = cnt(False, False, False), cnt(False, True, False), cnt(False, True, True)
        R1t, RUt, ROt = cnt(True, False, False), cnt(True, True, False), cnt(True, True, True)
        Rp, Rt = R1p + RUp + ROp, R1t + RUt + ROt
        rng = [(0, n), (0, a), (a, Rp + Rt), (0, Ap), (a, Rp), (Ap, At), (a, R1p), (a + R1p, RUp),
               (a + R1p + RUp, ROp), (a + R1p, RUp + ROp), (a + Rp, R1t), (a + Rp + R1t, RUt),
               (a + Rp + R1t + RUt, ROt), (a + Rp + R1t, RUt + ROt), (a + Rp + Rt, len(fetched_of[e.name])), (0, Ap),
               (Ap, 0), (n + len(fetched_of[e.name]), 0)]
        start = len(w.b)
        w.u32(MARK, 0, ui[e.hash_modifier] if e.hash_modifier else 0, eslot[e.name], cls_idx[e.name], ai[e.name])
        if e.parent:
            w.raw(b"\x01\0\0\0")             # presence flags are raw little-endian words
            w.u32(ent_index[e.parent])
        else:
            w.u32(0)
        w.u32(ent_index[root(e).name])
        if children[e.name]:
            w.raw(b"\x01\0\0\0")
            w.u32(s4_subs[e.name], len(children[e.name]))
            for c in children[e.name]:
                w.u64(ent_index[c])
        else:
            w.u32(0)
        w.u32(s4_props[e.name])
        w.pad(8)
        w.raw(b"\0" * (8 * n))
        for k, p in enumerate(tb):
            if decl[(e.name, p.name)] == e.name:
                w.u32(0, ordn(e, p))
            else:                               # an inherited property: a proxy block
                w.u32(1)
                w.pad(8)
                w.u32(ordn(e, p), k)
                w.raw(b"\0" * 28)
        for loc, ln in rng:
            w.u64(loc)
            w.u64(ln)
        ch = chain(e)
        has_desc_unique = any(by_name[n_].unique_tuples for n_ in flattened(e)[1:])
        flags = (12 | (0x1800 if any(x.unique_tuples for x in ch) else (0x1000 if has_desc_unique else 0)) | (1 if e.abstract else 0)
                 | (0x100 if any(a_.external for x in ch for a_ in x.attrs) else 0)
                 | (0x20 if any(a_.spotlight and not a_.transient for x in ch for a_ in x.attrs) else 0)
                 | (0x40 if any(a_.truth_file for x in ch for a_ in x.attrs) else 0)
                 | (0x2000 if e.name in unique_failed else 0))
        w.u32(flags, 0)
        w.pad(8)
        w.raw(b"\0" * 64)
        w.u64(ui[e.element_id or e.name])
        w.u64(espot[e.name])
        w.u64(len(e.indexes))
        for ix in e.indexes:
            w.u64(ai[ix.name])
            if (e.name, ix.name) in ixpred:      # a partial index predicate: a flag, then its blob
                w.u64(1)
                w.u64(ixpred[(e.name, ix.name)])
            else:
                w.u64(0)
            w.u64(len(ix.elements))
            for k_, (prop, asc_) in enumerate(ix_elements(e, ix)):
                w.u64(ai[prop])
                w.u64(0)
                w.u64(1 if asc_ else 0)
                if ix.exprs[k_][0] is not None:       # an expression element: its property's ordinal + 1, then a zero
                    w.u64(1)
                    w.u64(expr_rank[(e.name, id(ix), k_)])
                else:
                    w.u64(0)
        w.u64(len(e.unique_tuples))             # uniqueness constraints
        for tup in e.unique_tuples:
            _enc_array(w, [ai[x] for x in tup])
        flat = order.get("flattened", {}).get(e.name) or sorted(flattened(e))
        if sorted(flat) != sorted(flattened(e)):
            raise ValueError("omo order for %s lists the wrong entities" % e.name)
        w.u32(eui[e.name], len(flat))
        _enc_array(w, [ent_index[x] for x in flat])
        w.u32(i, s4_attrs[e.name], s4_rels[e.name], MARK)
        w.b[start + 4:start + 8] = struct.pack(">I", len(w.b) - start - 4)
    w.raw(FILL)
    out += w.b

    # TAIL
    E = len(ents)
    off["TAIL"] = len(out)
    w = W(off["TAIL"])
    all_frs = [(ent_index[frs[n_].entity], fr_blob[n_], 327 if frs[n_].distinct else 326, frs[n_].batch, frs[n_].limit)
               for n_ in fr_order]
    for e_, p_, k_ in emitted:
        if isinstance(p_, M.FetchedProp):
            all_frs.append((ent_index.get(p_.entity, 0xFFFFFFFF), pfr[(e_.name, p_.name)], 0x46, 0, 0))
    w.u32(len(all_frs))
    for ent_i, pred_i, fl_, batch_, limit_ in all_frs:     # fetch request templates, then fetched properties' requests
        w.u32(0xbeefcafe, 76, 0, 0, 0, 0, 0, 0, 1, ent_i, pred_i)
        w.u32(0, 0, 0, batch_, 0, limit_, 0, fl_, 0xbeefcafe)
    w.raw(FILL)
    flags_at = w.at()
    w.u32(15 if any(e.unique_tuples for e in ents) else 7, E, len(fr_order))
    for k in range(len(fr_order)):
        w.u64(k)
    w.u32(len(cfg_order))
    default_all = order.get("configuration") or [e.name for e in ents]
    if sorted(default_all) != [e.name for e in ents]:
        raise ValueError("omo order lists the wrong configuration entities")
    members = {c[0]: c[1] for c in model.configurations}
    for name in cfg_order:
        w.u32(ai[name])
        if name == CONFIG_NAME:
            lst = default_all
        else:
            lst = order.get("configurations", {}).get(name) or list(dict.fromkeys(members[name]))
            if sorted(lst) != sorted(set(members[name])):
                raise ValueError("omo order lists the wrong entities for configuration %s" % name)
        _enc_array(w, [ent_index[x] for x in lst])
    _enc_array(w, [1])
    for _ in ents:
        w.u64(0)
    for e in ents:
        _enc_array(w, [ai[k] for k in sql[e.name]])
    w.u64(0)
    out += w.b

    hdr = [0] * 23
    hdr[0] = flags_at
    hdr[1], hdr[2], hdr[3], hdr[4], hdr[5], hdr[6], hdr[7] = off["ENT"], E, off["PROP"], nattr + nder + nrel + nfetched + len(expr_props), nattr, nder, nrel
    hdr[8] = len(expr_props)
    hdr[9] = nfetched
    hdr[19], hdr[20] = len(all_frs), len(fr_order)
    hdr[21] = sum(len(e.indexes) for e in ents)
    hdr[22] = sum(len(ix.elements) for e in ents for ix in e.indexes)
    hdr[10], hdr[11], hdr[12], hdr[13] = off["S4"], len(strategies), off["BLOB"], len(blobs) + 1
    hdr[14], hdr[15], hdr[16], hdr[17], hdr[18] = off["U16"], len(U16), off["ASC"], len(ASC), off["TAIL"]
    out[0x40:0x40 + 108] = struct.pack(">23I", *hdr) + FILL * 2
    return bytes(out)
