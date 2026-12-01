"""Own probe helpers: from xp import *; run_probes(tag, {name: contents-or-(contents, kwargs)})"""
import sys, json; sys.path.insert(0, __file__.rsplit("/", 1)[0])
from probelib import *
import harness
def ent(body="", name="E", extra="", syncable=True): return f'<entity name="{name}" representedClassName="{name}" {"syncable=\"YES\" " if syncable else ""}{extra}>{body}</entity>'
at = lambda n, t="String", ex="", opt="YES": f'<attribute name="{n}" optional="{opt}" attributeType="{t}" {ex}/>'
rel = lambda n, dest="E", ex="": f'<relationship name="{n}" optional="YES" maxCount="1" deletionRule="Nullify" destinationEntity="{dest}" {ex}/>'
def run_probes(tag, P, verbose=True, **kw):
    cases = []
    for k, v in P.items():
        if isinstance(v, tuple): text, extra = v
        else: text, extra = v, {}
        if k.startswith("BARE_"): cases.append(case(k, bare(k, text), **extra))
        else: cases.append(case(k, make(k, {"A": text}), **extra))
    res = harness.run(cases, tag); report(res, verbose)
    return res
