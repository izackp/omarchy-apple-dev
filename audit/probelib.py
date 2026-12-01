"""Helpers to build probe models on disk for harness.run()."""
import json, shutil
from pathlib import Path
from harness import SCRATCH

HDR = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<model type="com.apple.IDECoreDataModeler.DataModel" '
       'documentVersion="1.0" lastSavedToolsVersion="{lst}" systemVersion="23A344" minimumToolsVersion="{mtv}" '
       'sourceLanguage="{lang}" {extra}>\n')


def model(body, lst="22522", mtv="Automatic", lang="Swift", extra="", raw_header=None):
    h = raw_header or HDR.format(lst=lst, mtv=mtv, lang=lang, extra=extra)
    return h + body + "\n</model>\n"


def make(name, versions, current=None, d=None):
    """versions: {versionname: contents-text}; writes name.xcdatamodeld; returns its path"""
    root = (d or SCRATCH / "probes") / name / f"{name}.xcdatamodeld"
    if root.exists(): shutil.rmtree(root)
    root.mkdir(parents=True)
    for v, text in versions.items():
        (root / f"{v}.xcdatamodel").mkdir()
        (root / f"{v}.xcdatamodel" / "contents").write_text(text)
    if current is not False:
        cur = current or list(versions)[-1]
        (root / ".xccurrentversion").write_text(
            '<?xml version="1.0" encoding="UTF-8"?>\n<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" '
            '"http://www.apple.com/DTDs/PropertyList-1.0.dtd">\n<plist version="1.0">\n<dict>\n\t<key>_XCCurrentVersionName</key>\n'
            f'\t<string>{cur}.xcdatamodel</string>\n</dict>\n</plist>\n')
    return root


def bare(name, text, d=None):
    root = (d or SCRATCH / "probes") / name / f"{name}.xcdatamodel"
    if root.exists(): shutil.rmtree(root)
    root.mkdir(parents=True)
    (root / "contents").write_text(text)
    return root


def case(name, path, **kw):
    c = {"name": name, "model": str(path)}; c.update(kw); return c


def report(res, verbose=True):
    bad = {k: v for k, v in res.items() if v}
    print(f"{len(res)-len(bad)}/{len(res)} identical")
    for k, v in bad.items():
        print("DIFF", k)
        if verbose:
            for x in v: print("   ", x[:420])
