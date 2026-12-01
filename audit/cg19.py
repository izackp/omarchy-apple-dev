import sys, shutil; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
from cgprobe import *
import harness
from pathlib import Path
E = model('<entity name="E" representedClassName="E" syncable="YES" codeGenerationType="class"><attribute name="a" optional="YES" attributeType="String"/></entity>')
base = harness.SCRATCH / "cgsrc" / "cg19"
shutil.rmtree(base, ignore_errors=True)
cases = []
def mk(name, versions, cur=True, ext=".xcdatamodeld"):
    root = base / name / (name + ext)
    root.mkdir(parents=True)
    for v, text in versions.items():
        d = root / f"{v}.xcdatamodel"; d.mkdir()
        if text is not None: (d / "contents").write_bytes(text if isinstance(text, bytes) else text.encode())
    if cur is True and versions:
        (root / ".xccurrentversion").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">\n<plist version="1.0">\n<dict>\n\t<key>_XCCurrentVersionName</key>\n\t<string>%s.xcdatamodel</string>\n</dict>\n</plist>\n' % list(versions)[-1])
    elif isinstance(cur, str):
        (root / ".xccurrentversion").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<plist version="1.0">\n<dict>\n\t<key>_XCCurrentVersionName</key>\n\t<string>%s</string>\n</dict>\n</plist>\n' % cur)
    cases.append(case(name, root, mode="generate", args=harness.DEFAULT_ARGS + ["--swift-version", "5"]))
mk("empty_contents", {"A": b""})
mk("garbage", {"A": "hello"})
mk("trunc", {"A": E[:200]})
mk("nocontents", {"A": None})
mk("noversions", {}, cur=True)
mk("noversions_cur", {}, cur="A.xcdatamodel")
mk("nocurfile", {"A": E}, cur=False)
mk("two_nocur", {"A": E, "B": E}, cur=False)
mk("cur_missing", {"A": E}, cur="Zed.xcdatamodel")
mk("cur_other", {"A": E, "B": E.replace('name="E"', 'name="F"').replace('"E"', '"F"')}, cur="A.xcdatamodel")
mk("encoding", {"A": E.replace('UTF-8', 'FOO-1')})
mk("badext", {"A": E}, ext=".foo")
mk("notmodel", {"A": '<?xml version="1.0"?><plist/>'})
mk("badroot", {"A": '<?xml version="1.0" encoding="UTF-8"?><model type="x" documentVersion="1.0"></model>'})
mk("twoversions_cg", {"A": E, "B": E.replace('codeGenerationType="class"', 'codeGenerationType="category"')}, cur="B.xcdatamodel")
# bare .xcdatamodel
d = base / "bare" / "bare.xcdatamodel"; d.mkdir(parents=True); (d / "contents").write_text(E)
cases.append(case("bare", d, mode="generate", args=harness.DEFAULT_ARGS + ["--swift-version", "5"]))
cases.append(case("bare_dry", d, mode="dry", args=harness.DEFAULT_ARGS + ["--swift-version", "5"]))
res = harness.run(cases, "cg19"); report(res, False)
