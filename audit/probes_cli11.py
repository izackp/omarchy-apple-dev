"""--dump-models on real models and the repo's probe models: Apple's dump vs the source text."""
import sys, json, hashlib, shutil, os; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
from pathlib import Path
import clirun
ROOT = Path("/home/izackp/WorkProjects/omarchy-apple-dev-omo")
P = Path.home() / "WorkProjects/photoday-mobile"
real = [P/"CaptureiOS/Capture/Resources/Capture.xcdatamodeld", P/"CaptureProiOS/Capture/Resources/Capture.xcdatamodeld",
        P/"CaptureQRiOS/Capture/Resources/Capture.xcdatamodeld", P/"DashboardiOS/StudioApp/Resources/StudioApp.xcdatamodeld",
        P/"DashboardiOS/Frameworks/PhotoDay-Shared/Frameworks/RestKit/Resources/RestKitCoreData.xcdatamodeld",
        P/"DashboardiOS/Frameworks/PhotoDay-Shared/Frameworks/RestKit/Examples/RKSearchExample/RKSearchExample/RKSearchExampleModel.xcdatamodeld",
        P/"Packages/sentry-cocoa/Samples/iOS-Swift/iOS-Swift/SentryData.xcdatamodeld",
        P/"Packages/sentry-cocoa/Tests/SentryTests/Integrations/Performance/CoreData/TestModel.xcdatamodeld"]
srcs = [(f"real{i}_" + p.stem, p) for i, p in enumerate(real) if p.exists()]
srcs += [(p.stem, p) for p in sorted((ROOT / "tests/momc/src").glob("*.xcdatamodeld"))]
def stage(d):
    for n, p in srcs:
        shutil.copytree(p, d / f"{n.replace(' ', '_')}.xcdatamodeld", symlinks=True)
    (d / "outdir").mkdir()
C = [{"name": n.replace(" ", "_"), "cmd": f"$MOMC --sdkroot $SDK --iphoneos-deployment-target 16.6 --module M --dump-models {n.replace(' ', '_')}.xcdatamodeld outdir 2>&1 >/dev/null | sed -E 's/^[0-9-]+ [0-9:.]+ momc\\[[0-9:]+\\]/TS/'", "vp": f"{n.replace(' ', '_')}.xcdatamodeld"} for n, _ in srcs]
if __name__ == "__main__":
    only = sys.argv[1:]
    cases = [x for x in C if not only or any(o in x["name"] for o in only)]
    fn = clirun.lin_only if os.environ.get("LINONLY") else (lambda cc, tg, st: clirun.run(cc, tg, st))
    clirun.report(fn(cases, "p11", stage), verbose=bool(only))
