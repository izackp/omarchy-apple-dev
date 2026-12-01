"""Diagnostics probes (momc-diag): bisect r2152 (model cannot be optimized)."""
import sys, re; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
from probelib import *
import harness
SRC = open("/tmp/claude-1000/-home-izackp-WorkProjects-photoday-mobile/f7b98d4d-7a92-4086-bef2-dd4302bf8d73/scratchpad/momc-audit/rnd1/in/r2152/r2152.xcdatamodeld/A.xcdatamodel/contents").read()
def drop(pat, text=SRC):
    out = re.sub(pat, "", text)
    assert out != text, pat
    return out
P = {
 "orig": SRC,
 "no_Node_r": drop(r'<relationship name="r" [^>]*/>\n'),
 "no_Node_owner": drop(r'<relationship name="owner" [^>]*/>\n<relationship name="upsilon" [^>]*/>\n'),
 "no_Photo_name6": drop(r'<relationship name="name6" [^>]*/>\n<relationship name="psi9" [^>]*/>\n'),
 "no_Photo_delta6": drop(r'<relationship name="delta6" [^>]*/>\n<relationship name="x" [^>]*/>'),
 "no_index": drop(r'<fetchIndex.*?</fetchIndex>'),
 "no_hm_delta6": drop(r' versionHashModifier="rv"'),
 "no_hm_node": drop(r' versionHashModifier="em"'),
 "no_attrs": drop(r'<attribute [^>]*/>\n'),
 "no_codegen": drop(r' codeGenerationType="none"'),
 "no_parent": SRC.replace(' parentEntity="Node"', ""),
 "toone_only": drop(r'<relationship name="name6" [^>]*/>\n<relationship name="psi9" [^>]*/>\n').replace('<relationship name="r" optional="YES" deletionRule="No Action" toMany="YES" destinationEntity="Node"/>\n', ""),
}
cases = [case(k, make(k, {"A": model(re.search(r"<entity.*</entity>", v, re.S).group(0))})) for k, v in P.items()]
if __name__ == "__main__":
    res = harness.run(cases, sys.argv[1] if len(sys.argv) > 1 else "dg7"); report(res, verbose=False)
