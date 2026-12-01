import sys
from pathlib import Path
S = Path("/tmp/claude-1000/-home-izackp-WorkProjects-photoday-mobile/f7b98d4d-7a92-4086-bef2-dd4302bf8d73/scratchpad/momc-audit")
tag, name = sys.argv[1:3]
pats = sys.argv[3:] or ["*"]
d = S / tag / "apple" / name
print("rc", (S/tag/"apple"/f"{name}.rc").read_text().strip(), "stdout", repr((S/tag/"apple"/f"{name}.stdout").read_text()[:300]), "stderr", repr((S/tag/"apple"/f"{name}.stderr").read_text()[:600]))
for p in pats:
    for f in sorted(d.glob(p)):
        print("=====", f.name)
        t = f.read_text().splitlines()
        i = 0
        while i < len(t) and (t[i].startswith("//")): i += 1
        print("\n".join(t[i:]).replace("\t", "<TAB>"))
