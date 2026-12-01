import sys
from pathlib import Path
S = Path("/tmp/claude-1000/-home-izackp-WorkProjects-photoday-mobile/f7b98d4d-7a92-4086-bef2-dd4302bf8d73/scratchpad/momc-cli")
tag = sys.argv[1]
for n in sys.argv[2:]:
    for side in ("apple", "lin"):
        print(f"=== {n} [{side}]")
        import os
        for ext in ("rc", "stdout", "stderr") + (("tree",) if os.environ.get("TREE") else ()):
            p = S / tag / side / f"{n}.{ext}"
            t = p.read_text(errors="replace") if p.exists() else "<missing>"
            t = t.replace("/Users/isaacpaul/pd-compare/momc-cli/%s/run/" % tag, "@/").replace("%s/%s/run/" % (S, tag), "@/")
            if ext == "tree": t = "\n".join(l.split("  ")[-1] for l in t.splitlines() if "out" in l.split("  ")[-1] or ".mom" in l)
            print(f"--{ext}: {t.rstrip()[:1200]}")
