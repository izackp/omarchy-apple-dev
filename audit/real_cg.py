import sys, json, re, shutil
sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
import harness
from probelib import case
cases = json.load(open("/tmp/claude-1000/real_cases_cg.json"))
out = harness.SCRATCH / "realcgsrc"
shutil.rmtree(out, ignore_errors=True)
def variant(src, dst, cg, lang):
    shutil.copytree(src, dst, symlinks=True)
    import os
    for r, ds, fs in os.walk(dst):
        os.chmod(r, 0o755)
        for f in fs: os.chmod(os.path.join(r, f), 0o644)
    for c in list(dst.rglob("contents")):
        t = c.read_text(errors="replace")
        if cg:
            t = re.sub(r'\s+codeGenerationType="[^"]*"', "", t)
            def f(m):
                return m.group(0)[:-1] + (f' codeGenerationType="{cg(m)}">' if not m.group(0).endswith("/>") else f' codeGenerationType="{cg(m)}"/>')
            t = re.sub(r"<entity [^>]*>", lambda m: m.group(0).replace("<entity ", "<entity codeGenerationType=\"%s\" " % cg(m), 1), t)
        if lang:
            t = re.sub(r'sourceLanguage="[^"]*"', f'sourceLanguage="{lang}"', t)
        c.write_text(t)
res_cases = []
from pathlib import Path
import itertools
for c in cases:
    src = Path(c["model"])
    for vn, cg, lang in [("orig", None, None), ("cls_sw", lambda m: "class", "Swift"), ("cls_oc", lambda m: "class", "Objective-C"),
                          ("mix_sw", lambda m: "category" if hash(m.group(0)) % 3 == 0 else "class", "Swift"),
                          ("mix_oc", lambda m: "category" if hash(m.group(0)) % 3 == 0 else "class", "Objective-C")]:
        name = f"{c['name']}__{vn}"
        d = out / name / src.name
        d.parent.mkdir(parents=True)
        variant(src, d, cg, lang)
        res_cases.append(case(name, d, mode="generate", args=harness.DEFAULT_ARGS + ["--swift-version", "5"]))
import probelib
tag = sys.argv[1]
res = harness.run(res_cases, tag)
probelib.report(res, verbose=False)
