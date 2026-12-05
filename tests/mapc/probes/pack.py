#!/usr/bin/env python3
"""The probes' xcmapping.xml files without the models embedded in them.

Each xcmapping.xml carries its source and destination model whole, as XDPMModel archives of about
25 KB. Xcode writes the archive anew for every mapping model, so the bytes differ from probe to
probe, although the model does not. A probe keeps "@<model>" in place of each archive, and
xdpm/<model>.b64 holds one archive of that model. mapc reads only what the archive describes,
so any archive of the model compiles the same.

    pack.py <probe dir> <source model> <destination model>   (regenerate.sh runs it)
"""
import gzip
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
_MODEL_DATA = re.compile(r'(<attribute name="(source|destination)modeldata" type="binary">)([^<]*)(<)')


def pack(probe_dir, src, dst):
    path = Path(probe_dir) / "xcmapping.xml.gz"
    text = gzip.decompress(path.read_bytes()).decode()

    def one(m):
        model = src if m.group(2) == "source" else dst
        if m.group(3).startswith("@"):
            return m.group(0)                       # packed already
        store = HERE / "xdpm" / f"{model}.b64"
        if not store.exists():
            store.parent.mkdir(exist_ok=True)
            store.write_text(m.group(3) + "\n")
        return f"{m.group(1)}@{model}{m.group(4)}"
    path.write_bytes(gzip.compress(_MODEL_DATA.sub(one, text).encode(), 9, mtime=0))


def unpack(xml_gz_bytes):
    """the xcmapping.xml of a probe, with its models' archives put back"""
    text = gzip.decompress(xml_gz_bytes).decode()
    return re.sub(r'(type="binary">)@(\w+)<',
                  lambda m: m.group(1) + (HERE / "xdpm" / f"{m.group(2)}.b64").read_text().strip() + "<", text)


if __name__ == "__main__":
    pack(*sys.argv[1:4])
