"""Codegen probes: python3 cgprobe.py TAG MODE(generate|dry) [--lang Swift|ObjC] ... ; models defined in cgmodels.py (dict name -> xml body or full)."""
import sys, json
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from probelib import *
import harness

def run(models, tag, args=None, mode="generate", lang=None, verbose=True):
    """models: {name: (body, kw)} or {name: body}; args: extra args list (default DEFAULT_ARGS + swift 5)."""
    cases = []
    for n, b in models.items():
        kw = {}
        if isinstance(b, tuple): b, kw = b
        if lang: kw = dict(kw, lang=lang)
        cases.append(case(n, make(n, {"A": model(b, **kw)}, d=harness.SCRATCH / "cgsrc" / tag),
                          mode=mode, args=args if args is not None else harness.DEFAULT_ARGS + ["--swift-version", "5"]))
    res = harness.run(cases, tag)
    report(res, verbose)
    return res
