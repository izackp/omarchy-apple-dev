import hashlib, json, os, sys
from pathlib import Path
S = Path("/tmp/claude-1000/-home-izackp-WorkProjects-photoday-mobile/f7b98d4d-7a92-4086-bef2-dd4302bf8d73/scratchpad/momc-audit/real")
P = Path.home() / "WorkProjects/photoday-mobile"
lin = [P/"CaptureiOS/Capture/Resources/Capture.xcdatamodeld", P/"CaptureProiOS/Capture/Resources/Capture.xcdatamodeld",
       P/"CaptureQRiOS/Capture/Resources/Capture.xcdatamodeld", P/"DashboardiOS/StudioApp/Resources/StudioApp.xcdatamodeld",
       P/"DashboardiOS/Frameworks/PhotoDay-Shared/Frameworks/RestKit/Resources/RestKitCoreData.xcdatamodeld",
       P/"DashboardiOS/Frameworks/PhotoDay-Shared/Frameworks/RestKit/Examples/RKTwitterCoreData/Resources/RKTwitterCoreData.xcdatamodel",
       P/"DashboardiOS/Frameworks/PhotoDay-Shared/Frameworks/RestKit/Examples/RKSearchExample/RKSearchExample/RKSearchExampleModel.xcdatamodeld",
       P/"Packages/CaptureAPI/.build/checkouts/GRDB.swift/Tests/Performance/GRDBPerformance/PerformanceModel.xcdatamodeld",
       P/"Packages/sentry-cocoa/Samples/iOS-Swift/iOS-Swift/SentryData.xcdatamodeld",
       P/"Packages/sentry-cocoa/Tests/SentryTests/Integrations/Performance/CoreData/TestModel.xcdatamodeld"]
cands = [("lin", p) for p in lin] + [("mac"+d.name, next(d.iterdir())) for d in sorted((S/"mac").iterdir())]
def h(p):
    m = hashlib.sha1()
    for f in sorted(Path(p).rglob("*")) if Path(p).is_dir() else [Path(p)]:
        if f.is_file(): m.update(f.read_bytes())
    return m.hexdigest()
seen, cases = set(), []
for tag, p in cands:
    k = h(p)
    if k in seen: continue
    seen.add(k)
    name = f"{len(cases):02d}_{tag}_{p.stem}".replace(" ", "_")
    cases.append({"name": name, "model": str(p)})
json.dump(cases, open(sys.argv[1], "w"), indent=1)
print(len(cases))
