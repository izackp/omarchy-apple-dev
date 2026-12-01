import sys, difflib
from pathlib import Path
S = Path("/tmp/claude-1000/-home-izackp-WorkProjects-photoday-mobile/f7b98d4d-7a92-4086-bef2-dd4302bf8d73/scratchpad/momc-audit")
tag, name = sys.argv[1:3]
a, l = S/tag/"apple"/name, S/tag/"lin"/name
for f in sorted(set(p.name for p in a.glob("*")) | set(p.name for p in l.glob("*"))):
    fa, fl = a/f, l/f
    if not fa.exists() or not fl.exists():
        print("ONLY", "apple" if fa.exists() else "linux", f); continue
    if fa.read_bytes() != fl.read_bytes():
        print("=== DIFF", f)
        for line in difflib.unified_diff(fa.read_text().splitlines(True), fl.read_text().splitlines(True), "apple", "linux", n=1): print(repr(line) if line.strip() in ("", "+", "-") else line, end="" if not line.strip() in ("", "+", "-") else "\n")
