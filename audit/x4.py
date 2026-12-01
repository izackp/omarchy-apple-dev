from xp import *
import shutil
from pathlib import Path
CUR='<?xml version="1.0" encoding="UTF-8"?>\n<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">\n<plist version="1.0">\n<dict>\n\t<key>_XCCurrentVersionName</key>\n\t<string>%s.xcdatamodel</string>\n</dict>\n</plist>\n'
cases=[]
def d(name, files, cur=None):
    root=harness.SCRATCH/"probes"/name/f"{name}.xcdatamodeld"
    if root.exists(): shutil.rmtree(root)
    root.mkdir(parents=True)
    for rel,txt in files.items():
        p=root/rel; p.parent.mkdir(parents=True,exist_ok=True)
        if txt is None: p.mkdir(exist_ok=True)
        else: p.write_text(txt)
    if cur: (root/".xccurrentversion").write_text(CUR%cur)
    cases.append(case(name,root))
good=model(ent(at("a")))
d("nover", {})
d("nover_cur", {}, cur="A")
d("nocontents", {"A.xcdatamodel": None}, cur="A")
d("nocontents2", {"A.xcdatamodel": None, "B.xcdatamodel/contents": good}, cur="B")
d("emptycontents", {"A.xcdatamodel/contents": ""}, cur="A")
d("curmissing", {"A.xcdatamodel/contents": good}, cur="Z")
d("cur_noext", {"A.xcdatamodel/contents": good, ".xccurrentversion": None})
d("extra_files", {"A.xcdatamodel/contents": good, "notes.txt": "x", "B.bak/contents": good}, cur="A")
d("dot_ver", {"A.xcdatamodel/contents": good, "B.xcdatamodel/contents": good}, cur="B")
bare("bare_nocontents_dir", good)
shutil.rmtree(harness.SCRATCH/"probes"/"bare_empty", ignore_errors=True)
(harness.SCRATCH/"probes"/"bare_empty"/"bare_empty.xcdatamodel").mkdir(parents=True)
cases.append(case("bare_empty", harness.SCRATCH/"probes"/"bare_empty"/"bare_empty.xcdatamodel"))
cases.append(case("bare_ok", bare("bare_ok", good)))
res=harness.run(cases,"xe4"); report(res)
