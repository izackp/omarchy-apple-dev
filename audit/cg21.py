import sys; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
from cgprobe import *
from xml.sax.saxutils import quoteattr as q
exprs = ["1", "s1.length", "lowercase:(s1)", "", " ", "a b", "foo(", "(", "1+", "a.b.c", "@count", "$x", "'str'", "x == 1", "nil", "TRUE", "{1,2}", "a[0]", "uppercase:(x)", "nonsense(", "1 + 1", "s1", "-1", "a.@count", "FUNCTION(a, 'x')", "()", "a b c", "1.5", "NULL", "SELF", "bar:(s1)", "foo()", "now()", "a == b", "a ? b : c", "x ** 2", "%@", "\\", "'unterminated", "9999999999999999999999"]
M = {}
for i, e in enumerate(exprs):
    M[f"x{i}"] = f'<entity name="E" representedClassName="E" syncable="YES" codeGenerationType="class"><attribute name="s1" optional="YES" attributeType="String"/><attribute name="d" optional="YES" attributeType="String" derived="YES" derivationExpression={q(e)}/></entity>'
res = run(M, "cg21", verbose=False)
import harness
for i, e in enumerate(exprs):
    print(repr(e), (harness.SCRATCH / "cg21/apple" / f"x{i}.rc").read_text().strip())
