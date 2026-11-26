#!/usr/bin/env python3
"""Writes the synthetic app icon PNGs of tests/actool/fixture (run once; the output is committed).

60x60@2x (120 px) has a soft alpha edge, 76x76@2x (152 px) is opaque, so the two CgBI flag values are covered.
"""
import os, struct, zlib

def png(path, size, alpha_edge):
    rows = []
    for y in range(size):
        row = bytearray([0])
        for x in range(size):
            d = min(x, y, size - 1 - x, size - 1 - y)
            a = 255 if not alpha_edge or d >= 8 else 40 + d * 27
            row += bytes([(x * 255) // size, (y * 255) // size, (x * y) % 256, a])
        rows.append(bytes(row))
    def chunk(t, b):
        return struct.pack(">I", len(b)) + t + b + struct.pack(">I", zlib.crc32(t + b) & 0xFFFFFFFF)
    data = (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", size, size, 8, 6, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(b"".join(rows), 9)) + chunk(b"IEND", b""))
    with open(path, "wb") as f:
        f.write(data)

d = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fixture/Assets.xcassets/AppIcon.appiconset")
png(os.path.join(d, "icon-60@2x.png"), 120, True)
png(os.path.join(d, "icon-76@2x.png"), 152, False)
png(os.path.join(d, "icon-60@3x.png"), 180, False)
