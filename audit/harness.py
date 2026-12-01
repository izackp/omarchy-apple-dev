#!/usr/bin/env python3
"""Audit harness: compile models with Apple's momc (on the Mac) and tools/momc, compare outputs.

A case is a dict: name, model (local path of an .xcdatamodeld/.xcdatamodel), args (list, may use
{SDKI} {SDKM} {SDKW} {SDKX} {SDKT}), mode ('compile' | 'generate' | 'dry').
Layout: <scratch>/<tag>/in/<name>/<model>, lin/<name>/, apple/<name>/ (fetched from the Mac).
"""
import json, os, re, shutil, subprocess, sys, importlib.util, importlib.machinery
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOOL = ROOT / "tools/momc"
SCRATCH = Path("/tmp/claude-1000/-home-izackp-WorkProjects-photoday-mobile/f7b98d4d-7a92-4086-bef2-dd4302bf8d73/scratchpad/momc-audit")
MAC = "isaacpaul@192.168.10.141"
MBASE = "/Users/isaacpaul/pd-compare/momc-audit"
MBASE_NEW = "/Users/isaacpaul/pd-compare/omo-probe/audit"   # tags starting with x live here (own probes)


def mbase(tag):
    return MBASE_NEW if tag.startswith("x") else MBASE

SDKS = {"SDKI": "/Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS26.5.sdk",
        "SDKM": "/Applications/Xcode.app/Contents/Developer/Platforms/MacOSX.platform/Developer/SDKs/MacOSX26.5.sdk",
        "SDKW": "/Applications/Xcode.app/Contents/Developer/Platforms/WatchOS.platform/Developer/SDKs/WatchOS26.5.sdk",
        "SDKX": "/Applications/Xcode.app/Contents/Developer/Platforms/XROS.platform/Developer/SDKs/XROS26.5.sdk",
        "SDKT": "/Applications/Xcode.app/Contents/Developer/Platforms/AppleTVOS.platform/Developer/SDKs/AppleTVOS26.5.sdk"}
DEFAULT_ARGS = ["--sdkroot", "{SDKI}", "--iphoneos-deployment-target", "16.6", "--module", "M"]


def sh(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


def expand(args):
    return [a.format(**SDKS) if "{" in a else a for a in args]


def q(s):
    return "'" + str(s).replace("'", "'\\''") + "'"


def stage(cases, tag):
    d = SCRATCH / tag
    if d.exists():
        shutil.rmtree(d)
    for c in cases:
        dst = d / "in" / c["name"] / Path(c["model"]).name
        dst.parent.mkdir(parents=True, exist_ok=True)
        if Path(c["model"]).is_dir():
            shutil.copytree(c["model"], dst, symlinks=True)
        else:
            shutil.copy(c["model"], dst)
    return d


def mac_script(cases, tag):
    lines = ["#!/bin/bash", f"cd {q(mbase(tag) + '/' + tag)}", "rm -rf apple; mkdir -p apple"]
    for c in cases:
        n = c["name"]
        args = " ".join(q(a) for a in expand(c.get("args", DEFAULT_ARGS)))
        src = f"{mbase(tag)}/{tag}/in/{n}/{Path(c['model']).name}"
        out = f"apple/{n}"
        lines.append(f"mkdir -p {q(out)}")
        mode = c.get("mode", "compile")
        if mode == "compile":
            cmd = f"xcrun momc {args} {q(src)} {q(out)}"
        elif mode == "generate":
            cmd = f"xcrun momc {args} --action generate {q(src)} {q(out)}"
        else:
            cmd = f"xcrun momc {args} --dry-run --action generate {q(src)} {q(out)}"
        lines.append(f"{cmd} > {q(out + '.stdout')} 2> {q(out + '.stderr')}; echo $? > {q(out + '.rc')}")
    return "\n".join(lines) + "\n"


def run_apple(cases, tag):
    d = SCRATCH / tag
    (d / "run.sh").write_text(mac_script(cases, tag))
    r = sh(["ssh", MAC, f"mkdir -p {mbase(tag)}/{tag}"]); assert r.returncode == 0, r.stderr
    r = sh(["rsync", "-a", "--delete", "--exclude", "lin", "--exclude", "apple", f"{d}/", f"{MAC}:{mbase(tag)}/{tag}/"])
    assert r.returncode == 0, r.stderr
    r = sh(["ssh", MAC, f"bash {mbase(tag)}/{tag}/run.sh"], timeout=3000)
    r = sh(["rsync", "-a", "--delete", f"{MAC}:{mbase(tag)}/{tag}/apple", f"{d}/"])
    assert r.returncode == 0, r.stderr
    return d / "apple"


def load_omo():
    loader = importlib.machinery.SourceFileLoader("omo_decode", str(ROOT / "tools/omo_decode.py"))
    spec = importlib.util.spec_from_loader("omo_decode", loader)
    m = importlib.util.module_from_spec(spec); loader.exec_module(m); return m


def run_linux(cases, tag):
    from concurrent.futures import ThreadPoolExecutor
    d = SCRATCH / tag
    shutil.rmtree(d / "lin", ignore_errors=True)
    (d / "lin").mkdir(parents=True)
    od = load_omo()

    def one(c):
        n = c["name"]
        out = d / "lin" / n
        out.mkdir(parents=True)
        mname = Path(c["model"]).name
        args = expand(c.get("args", DEFAULT_ARGS))
        mode = c.get("mode", "compile")
        env = dict(os.environ)
        env["MOMC_VERSION_PATH"] = f"{mbase(tag)}/{tag}/in/{n}/{mname}"
        # omo order from Apple's output
        for omo in sorted((d / "apple" / n).rglob("*.omo")):
            try:
                orders = od.read_orders(omo.read_bytes())
                (d / "lin" / f"{n}.order.json").write_text(json.dumps(orders))
                args = args + ["--omo-order", str(d / "lin" / f"{n}.order.json")]
            except Exception as e:
                (d / "lin" / f"{n}.orderfail").write_text(repr(e))
            break
        src = d / "in" / n / mname
        extra = {"compile": [], "generate": ["--action", "generate"], "dry": ["--dry-run", "--action", "generate"]}[mode]
        try:
            r = sh([sys.executable, str(TOOL)] + args + extra + [str(src), str(out)], env=env, timeout=20)
        except subprocess.TimeoutExpired:
            r = subprocess.CompletedProcess([], 124, "", "TIMEOUT (hang)")
        norm = lambda s: s.replace(str(d) + "/in/", f"{mbase(tag)}/{tag}/in/").replace(str(d) + "/lin/", f"{mbase(tag)}/{tag}/apple/")
        (d / "lin" / f"{n}.stdout").write_text(norm(r.stdout))
        (d / "lin" / f"{n}.stderr").write_text(norm(r.stderr))
        (d / "lin" / f"{n}.rc").write_text(f"{r.returncode}\n")

    with ThreadPoolExecutor(8) as ex:
        list(ex.map(one, cases))
    return d / "lin"


def apple_subentity_orders(momd):
    """{version: {entity: [subentity names in Apple's archive order]}} read from the .mom files of a .momd."""
    import plistlib
    out = {}
    for mom in momd.glob("*.mom"):
        try:
            objs = plistlib.loads(mom.read_bytes())["$objects"]
        except Exception:
            continue
        res = lambda o: objs[o.data] if isinstance(o, plistlib.UID) else o
        per = {}
        for o in objs:
            if isinstance(o, dict) and "NSEntityName" in o and "NSSubentities" in o:
                keys = [res(k) for k in res(o["NSSubentities"]).get("NS.keys", [])]
                if len(keys) > 1:
                    per[res(o["NSEntityName"])] = keys
        out[mom.stem] = per
    return out


def files(root):
    return {str(p.relative_to(root)): p for p in sorted(root.rglob("*")) if p.is_file()}


def compare(cases, tag):
    """returns {name: [difference strings]} ; empty list = identical"""
    d = SCRATCH / tag
    res = {}
    for c in cases:
        n = c["name"]; diffs = []
        for ext in ("rc", "stdout", "stderr"):
            a = (d / "apple" / f"{n}.{ext}").read_text(errors="replace") if (d / "apple" / f"{n}.{ext}").exists() else "<missing>"
            l = (d / "lin" / f"{n}.{ext}").read_text(errors="replace")
            if ext == "stderr":                       # Apple's stack trace holds addresses; momc prints none
                a = re.sub(r"\*\*\* First throw call stack:\n\(\n(?:\t.*\n)*\)\n", "", a)
            if ext == "stderr":                       # object addresses differ on every run
                a, l = re.sub(r"0x[0-9a-f]{9,}", "0xPTR", a), re.sub(r"0x[0-9a-f]{9,}", "0xPTR", l)
            if ext == "stdout":
                a = a.replace(f"{mbase(tag)}/{tag}/apple/", "OUT/"); l = l.replace(f"{mbase(tag)}/{tag}/apple/", "OUT/")
            if a != l:
                diffs.append(f"{ext}: apple={a[:300]!r} linux={l[:300]!r}")
        fa, fl = files(d / "apple" / n), files(d / "lin" / n)
        if set(fa) != set(fl):
            diffs.append(f"files: apple-only={sorted(set(fa)-set(fl))} linux-only={sorted(set(fl)-set(fa))}")
        for k in sorted(set(fa) & set(fl)):
            if fa[k].read_bytes() != fl[k].read_bytes():
                diffs.append(f"bytes differ: {k} (apple {fa[k].stat().st_size}, linux {fl[k].stat().st_size})")
        res[n] = diffs
    return res


def run(cases, tag):
    stage(cases, tag)
    run_apple(cases, tag)
    run_linux(cases, tag)
    return compare(cases, tag)


if __name__ == "__main__":
    cases = json.load(open(sys.argv[2])); tag = sys.argv[1]
    for n, d in run(cases, tag).items():
        print(n, "OK" if not d else "DIFF")
        for x in d: print("   ", x)
