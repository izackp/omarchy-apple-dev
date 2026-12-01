import sys, re
from pathlib import Path
S = Path("/tmp/claude-1000/-home-izackp-WorkProjects-photoday-mobile/f7b98d4d-7a92-4086-bef2-dd4302bf8d73/scratchpad/momc-cli")
tag = sys.argv[1]
def summ(side, n):
    out = []
    for ext in ("rc", "stdout", "stderr"):
        p = S / tag / side / f"{n}.{ext}"
        t = p.read_text(errors="replace") if p.exists() else "<missing>"
        t = t.replace("/Users/isaacpaul/pd-compare/momc-cli/%s/run/" % tag, "@/").replace("%s/%s/run/" % (S, tag), "@/")
        if ext == "rc": out.append("rc=" + t.strip()); continue
        t = t.replace("--sdkroot=<path>", "USAGE").split("[--appletvos")[0] if t.startswith("usage") else t
        t = re.sub(r"UserInfo=\{.*?\}\)", "UI)", t, flags=re.S)
        lines = [l[:110] for l in t.splitlines()]
        out.append(f"{ext}[{len(lines)}]: " + " | ".join(lines[:int(sys.argv[2]) if sys.argv[2].isdigit() else 6]))
    return "\n   ".join(out)
names = sys.argv[3:] if sys.argv[2].isdigit() else sys.argv[2:]
for n in names:
    print(f"=== {n}\n A: {summ('apple', n)}\n L: {summ('lin', n)}")
