#!/usr/bin/python3
"""Reader and partial writer for the Core Data ".omo" ("momv2") file Apple's momc writes.

What is understood is written up in FINDINGS.md (entry 71). In short, the file is a 64-byte
constant magic, a table of (offset, count) words, then seven sections in this order:

    U16   UTF-16 string pool (entity names, string defaults, transformer names)
    ASC   ASCII string pool  (entity/property/class names, "_ent" "_pk" "_opt")
    BLOB  blob pool          (the version-identifier archive, then 32-byte version hashes)
    S4    per-entity table, not decoded
    PROP  property records   (decoded in part, see prop_records)
    ENT   entity records     (layout is a template, only partly decoded)
    TAIL  per-entity name-index lists, not decoded

The three pools are fully understood: `build_*` reproduce Apple's bytes from the pool contents
(tests/test_momc.py checks this on Apple's files). S4, PROP, ENT and TAIL are not generated, so
tools/momc does not write an .omo.

    omo_decode.py FILE.omo        print the header table, the pools and the record sizes
"""
import struct
import sys

MAGIC = b"momv2$srsraori55717101jhus-[6910aathnnhi86786714[-;uadmiraenv143"
FILL = b"\xef\xbe\xad\xde" * 2       # 0xdeadbeef written little-endian, twice, ends every pool
ENT_MARK = 0xdaedfeeb                # frames each entity record, written big-endian
SECTIONS = ("ENT", "PROP", "S4", "BLOB", "U16", "ASC", "TAIL")
# header words (big-endian u32 from offset 0x40): index -> meaning
HEADER = {0: "TAIL offset + 12", 1: "ENT offset", 2: "entities", 3: "PROP offset",
          4: "attributes + relationships", 5: "attributes", 7: "relationships", 10: "S4 offset",
          11: "S4 count (1 + 3 per entity + ...)", 12: "BLOB offset", 13: "BLOB count",
          14: "U16 offset", 15: "U16 count", 16: "ASC offset", 17: "ASC count", 18: "TAIL offset"}


def align(x, n):
    return (x + n - 1) & ~(n - 1)


def u32(d, o):
    return struct.unpack_from(">I", d, o)[0]


def header(d):
    assert d[:0x40] == MAGIC, "not a momv2 file"
    return struct.unpack(">27I", d[0x40:0x40 + 108])


def section_bounds(d):
    w = header(d)
    start = {"ENT": w[1], "PROP": w[3], "S4": w[10], "BLOB": w[12], "U16": w[14], "ASC": w[16],
             "TAIL": w[18]}
    order = sorted(start.items(), key=lambda kv: kv[1])
    out = {}
    for i, (name, off) in enumerate(order):
        out[name] = (off, order[i + 1][1] if i + 1 < len(order) else len(d))
    return out


# ---- the three pools -------------------------------------------------------------------------
# Every pool starts at an offset that is not aligned: the previous pool ends with FILL straight
# after its last byte. The count sits at the next 4-aligned address.

def parse_u16(d):
    a, _ = section_bounds(d)["U16"]
    n, p, items = u32(d, a), a + 4, []
    for i in range(n):
        ln = u32(d, p)
        items.append(d[p + 8:p + 8 + ln].decode("utf-16-le"))
        p += 8 + ln
        if i < n - 1:
            p = align(p, 4)
    return items


def build_u16(items, off):
    """items[0] must be ''. Record: len, 0, UTF-16LE bytes padded to 4 (the last one is not)."""
    out = bytearray(struct.pack(">I", len(items)))
    for i, s in enumerate(items):
        b = s.encode("utf-16-le")
        out += struct.pack(">II", len(b), 0) + b
        if i < len(items) - 1:
            out += b"\0" * (align(len(out), 4) - len(out))
    return bytes(out) + FILL


def parse_asc(d):
    a, _ = section_bounds(d)["ASC"]
    p = align(a, 4)
    n = u32(d, p)
    q = align(p + 4, 8) + 12
    items = []
    for _ in range(n):
        ln = u32(d, q)
        items.append(d[q + 12:q + 12 + ln].decode(errors="replace"))     # Apple writes non-ASCII names as garbage
        q += 12 + align(ln + 1, 8) + 12
    return items


def build_asc(items, off):
    """items[0] must be ''. Record: len, 0, 0, the string and NULs up to a multiple of 8, 12
    zero bytes; the last record has one NUL and no trailer. The string itself is 8-aligned."""
    out = bytearray(b"\0" * (align(off, 4) - off))
    out += struct.pack(">I", len(items))
    out += b"\0" * (align(off + len(out), 8) - (off + len(out)))
    out += b"\0" * 12
    for i, s in enumerate(items):
        b = s.encode()
        out += struct.pack(">III", len(b), 0, 0)
        if i == len(items) - 1:
            out += b + b"\0"
        else:
            out += b + b"\0" * (align(len(b) + 1, 8) - len(b)) + b"\0" * 12
    return bytes(out) + FILL


def parse_blob(d):
    a, _ = section_bounds(d)["BLOB"]
    p = align(a, 4)
    n = u32(d, p)
    q = align(p + 4, 8) + 40
    items = []
    for _ in range(n - 1):
        ln = u32(d, q)
        items.append(d[q + 8:q + 8 + ln])
        q += 8 + align(ln, 8) + 16
    return items


def build_blob(items, off):
    """items: the blobs after the empty first one (index 1 is the first of them). Record: len,
    0, bytes padded to 8, 16 zero bytes (none after the last)."""
    out = bytearray(b"\0" * (align(off, 4) - off))
    out += struct.pack(">I", len(items) + 1)
    out += b"\0" * (align(off + len(out), 8) - (off + len(out)))
    out += b"\0" * 40
    for i, b in enumerate(items):
        out += struct.pack(">II", len(b), 0) + b
        if i < len(items) - 1:
            out += b"\0" * (align(len(b), 8) - len(b)) + b"\0" * 16
    return bytes(out) + FILL


# ---- records ---------------------------------------------------------------------------------

def prop_records(d):
    """PROP: [attributes][0][relationships][0][0] then records. A record is its own byte size
    followed by words: size, kind (2 attribute, 4 relationship), flags (4 = optional), 0,
    BLOB index of the property's version hash, entity ordinal, ASC index of the name, ..., the
    NSAttributeType (700 = string) and the ASC index of the value class near the end."""
    a, b = section_bounds(d)["PROP"]
    p = a + 20
    out = []
    while u32(d, p) != 0xdeadbeef and u32(d, p) != 0xefbeadde and p < b:
        n = u32(d, p)
        out.append(struct.unpack(">%dI" % (n // 4), d[p:p + n]))
        p += n
    return out


def ent_records(d):
    """ENT: [count] then per entity [marker][size][...][marker]; size/4 + 1 words in all. The
    record grows by 16 bytes per property of the entity."""
    a, _ = section_bounds(d)["ENT"]
    n, p, out = u32(d, a), a + 4, []
    for _ in range(n):
        ln = u32(d, p + 4)
        out.append(struct.unpack(">%dI" % (ln // 4 + 1), d[p:p + ln + 4]))
        p += ln + 4
    return out


def read_orders(d):
    """The orders Core Data takes from address-hashed sets, read out of an Apple-written file:
    {"flattened": {entity: [entity and its descendants]}, "configuration": [entities]}. Apple's
    momc is not deterministic for these (the sets hash entity addresses), so a byte-for-byte test
    passes them to tools/omo_write.py through `--omo-order`."""
    asc = parse_asc(d)
    a, b = section_bounds(d)["ENT"]
    ws = [u32(d, o) for o in range(a, b - 3, 4)]
    n, i, recs = ws[0], 1, []
    for _ in range(n):
        ln = ws[i + 1] // 4 + 1
        recs.append(ws[i:i + ln])
        i += ln
    names = [asc[r[5]] for r in recs]
    flat = {}
    for k, (nm, w) in enumerate(zip(names, recs)):
        for c in range(min(n, (len(w) - 6) // 2), 0, -1):
            if (w[-(5 + 2 * c)] == c and w[-(6 + 2 * c)] == 0
                    and all(w[-(4 + 2 * c) + 2 * j] == 0 for j in range(c))):
                els = [w[-(3 + 2 * c) + 2 * j] for j in range(c)]
                if max(els) < n and k in els and len(set(els)) == c:
                    flat[nm] = [names[x] for x in els]
                    break
    a, b = section_bounds(d)["TAIL"]
    tw = [u32(d, o) for o in range(a + 12, b - 3, 4)]
    # tail: 7, E, templates, configs, config name, then the config's PFEncodedArray (16 zero bytes,
    # BE32 0, BE32 count, BE64 entries); find it by its count word
    cfg = None
    for k in range(4, 12):
        if tw[k] == n and all(tw[k + 1 + 2 * j] in range(n) for j in range(n)) if k + 1 + 2 * n <= len(tw) else False:
            ent = [tw[k + 2 + 2 * j] for j in range(n)]
            if sorted(ent) == list(range(n)):
                cfg = [names[x] for x in ent]
                break
    return {"flattened": flat, "configuration": cfg}


def main(path):
    d = open(path, "rb").read()
    w = header(d)
    for i, v in enumerate(w[:19]):
        print(f"w{i:<2} {v:>8} {HEADER.get(i, '')}")
    for name, (a, b) in sorted(section_bounds(d).items(), key=lambda kv: kv[1]):
        print(f"{name:5} {a:#07x}..{b:#07x} {b - a:6} bytes")
    print("U16", parse_u16(d))
    print("ASC", parse_asc(d))
    print("BLOB", [len(b) for b in parse_blob(d)])
    print("PROP records", len(prop_records(d)), "ENT records", len(ent_records(d)))


if __name__ == "__main__":
    main(sys.argv[1])
