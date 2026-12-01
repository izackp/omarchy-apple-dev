"""Stage only the diff hunks of tools/momc that match every given marker substring, then commit: cgcommit.py "subject" marker..."""
import subprocess, sys, re
subj, markers = sys.argv[1], sys.argv[2:]
d = subprocess.run(["git", "diff", "-U1", "tools/momc"], capture_output=True, text=True).stdout
head, *hunks = re.split(r"(?m)^(?=@@ )", d)
keep = [h for h in hunks if any(m in h for m in markers)]
if not keep: sys.exit("no hunk")
open("/tmp/claude-1000/cg.patch", "w").write(head + "".join(keep))
subprocess.run(["git", "apply", "--cached", "--recount", "/tmp/claude-1000/cg.patch"], check=True)
subprocess.run(["git", "commit", "-m", subj], check=True)
