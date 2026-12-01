"""CLI oracle runner: shell command cases run identically against Apple's momc (Mac) and tools/momc.

A case is {"name", "cmd", "vp" (optional: model path relative to the case dir, for MOMC_VERSION_PATH)}.
cmd uses $MOMC and $SDK; it runs in a fresh copy of the staged inputs (<scratch>/in/ copied to the case dir).
Compared: exit code, stdout, stderr (paths normalised), and the file tree with sha256 of every file.
"""
import os, re, shutil, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOOL = ROOT / "tools/momc"
SCRATCH = Path("/tmp/claude-1000/-home-izackp-WorkProjects-photoday-mobile/f7b98d4d-7a92-4086-bef2-dd4302bf8d73/scratchpad/momc-cli")
MAC = "isaacpaul@192.168.10.141"
MBASE = "/Users/isaacpaul/pd-compare/momc-cli"
SDK = "/Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS26.5.sdk"

TREE = ('find . -type f -print0 | LC_ALL=C sort -z | xargs -0 %s > ../../%s.tree 2>/dev/null; '
        'find . -type d | LC_ALL=C sort >> ../../%s.tree')


def sh(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


def script(cases, tag, base, momc, sha, vpenv):
    lines = ["#!/bin/bash", f"cd '{base}/{tag}'", "rm -rf run out; mkdir -p run out"]
    for c in cases:
        n = c["name"]
        env = f"export MOMC_VERSION_PATH='{MBASE}/{tag}/run/{n}/{c['vp']}' && " if vpenv and c.get("vp") else ""
        lines += [f"mkdir -p 'run/{n}'; cp -R in/. 'run/{n}/'",
                  f"( cd 'run/{n}' && export MOMC='{momc}' SDK='{SDK}' && {env}{c['cmd']} ) "
                  f"> 'out/{n}.stdout' 2> 'out/{n}.stderr'; echo $? > 'out/{n}.rc'",
                  f"( cd 'run/{n}' && " + (TREE % (sha, f"out/{n}", f"out/{n}")) + " )"]
    return "\n".join(lines) + "\n"


def run(cases, tag, stage_fn):
    d = SCRATCH / tag
    shutil.rmtree(d, ignore_errors=True)
    (d / "in").mkdir(parents=True)
    stage_fn(d / "in")
    (d / "mac.sh").write_text(script(cases, tag, MBASE, "xcrun momc", "shasum -a 256", False))
    (d / "lin.sh").write_text(script(cases, tag, str(SCRATCH), f"{sys.executable} {TOOL}", "sha256sum", True))
    r = sh(["ssh", MAC, f"mkdir -p {MBASE}/{tag}"]); assert r.returncode == 0, r.stderr
    r = sh(["rsync", "-a", "--delete", "--exclude", "run", "--exclude", "out", "--exclude", "lin.sh", f"{d}/", f"{MAC}:{MBASE}/{tag}/"])
    assert r.returncode == 0, r.stderr
    sh(["ssh", MAC, f"bash {MBASE}/{tag}/mac.sh"], timeout=3000)
    shutil.rmtree(d / "apple", ignore_errors=True)
    r = sh(["rsync", "-a", "--delete", f"{MAC}:{MBASE}/{tag}/out/", f"{d}/apple/"]); assert r.returncode == 0, r.stderr
    sh(["bash", str(d / "lin.sh")], timeout=3000)
    shutil.rmtree(d / "lin", ignore_errors=True)
    shutil.move(str(d / "out"), str(d / "lin"))
    return compare(cases, tag)


def lin_only(cases, tag, stage_fn=None):
    """Re-run only the Linux side against Apple's stored outputs of an earlier run()."""
    d = SCRATCH / tag
    for sub in ("out", "lin"):
        shutil.rmtree(d / sub, ignore_errors=True)
    (d / "lin.sh").write_text(script(cases, tag, str(SCRATCH), f"{sys.executable} {TOOL}", "sha256sum", True))
    sh(["bash", str(d / "lin.sh")], timeout=3000)
    shutil.move(str(d / "out"), str(d / "lin"))
    return compare(cases, tag)


def compare(cases, tag):
    d = SCRATCH / tag
    res = {}
    for c in cases:
        n = c["name"]; diffs = []
        for ext in ("rc", "stdout", "stderr", "tree"):
            def rd(side):
                p = d / side / f"{n}.{ext}"
                t = p.read_text(errors="replace") if p.exists() else "<missing>"
                return t.replace(f"{MBASE}/{tag}", "BASE").replace(f"{SCRATCH}/{tag}", "BASE").replace("  ./", "  ")
            a, l = rd("apple"), rd("lin")
            if ext == "tree":
                a, l = norm_tree(a), norm_tree(l)
            a, l = re.sub(r"0x[0-9a-f]{9,12}", "PTR", a), re.sub(r"0x[0-9a-f]{9,12}", "PTR", l)
            if a != l and ext == "tree":
                sa, sl = set(a.splitlines()), set(l.splitlines())
                diffs.append(f"tree: apple-only={sorted(sa - sl)[:6]} linux-only={sorted(sl - sa)[:6]}")
            elif a != l:
                diffs.append(f"{ext}: apple={a[:700]!r}\n      linux={l[:700]!r}")
        res[n] = diffs
    return res


def norm_tree(t):
    out = []
    for ln in t.splitlines():
        out.append(ln)
    return "\n".join(out) + "\n"


def report(res, verbose=True):
    bad = {k: v for k, v in res.items() if v}
    print(f"{len(res)-len(bad)}/{len(res)} identical")
    for k, v in bad.items():
        print("DIFF", k)
        if verbose:
            for x in v: print("   ", x)
