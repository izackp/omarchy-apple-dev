"""Diagnostics probes (momc-diag): bisect r7026 (SQL layout crash)."""
import sys, re; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
from probelib import *
import harness
SRC = open("/tmp/claude-1000/-home-izackp-WorkProjects-photoday-mobile/f7b98d4d-7a92-4086-bef2-dd4302bf8d73/scratchpad/momc-audit/dgrnd/in/r7026/r7026.xcdatamodeld/A.xcdatamodel/contents").read()
def drop(pat):
    out = re.sub(pat, "", SRC); assert out != SRC, pat; return out
P = {
 "orig": SRC,
 "no_date": drop(r'<relationship name="date" [^>]*/>'),
 "no_psi": drop(r'<relationship name="psi" [^>]*/>\n'),
 "no_omega_tau": drop(r'<relationship name="omega" [^>]*/>').replace('<relationship name="tau" optional="YES" deletionRule="Nullify" maxCount="1" destinationEntity="Log" inverseName="omega" inverseEntity="Log"/>', ''),
 "no_tau": SRC.replace('<relationship name="tau" optional="YES" deletionRule="Nullify" maxCount="1" destinationEntity="Log" inverseName="omega" inverseEntity="Log"/>', ''),
 "no_attrs": drop(r'<attribute [^>]*/>\n?'),
 "no_attr_epsilon": drop(r'<attribute name="epsilon" [^>]*/>'),
 "no_abstract_account": SRC.replace('parentEntity="Log" isAbstract="YES"', 'parentEntity="Log"'),
 "no_abstract_album": SRC.replace('isAbstract="YES" syncable="YES" codeGenerationType="category"', 'syncable="YES"'),
}
cases = [case(k, make(k, {"A": model(re.search(r"<entity.*</entity>", v, re.S).group(0))})) for k, v in P.items()]
if __name__ == "__main__":
    res = harness.run(cases, sys.argv[1] if len(sys.argv) > 1 else "dg13"); report(res, verbose=False)
