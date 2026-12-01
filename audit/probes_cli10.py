import sys; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
import clirun, os
from probes_cli import stage
C = []
def c(n, cmd, vp=None): C.append({"name": n, "cmd": cmd, "vp": vp})
c("sdk_space_dir", "$MOMC --sdkroot R.xcdatamodeld --module M R.xcdatamodeld outdir; echo rc=$?")
c("sdk_eq_dir", "$MOMC --sdkroot=R.xcdatamodeld --module M R.xcdatamodeld outdir; echo rc=$?")
c("sdk_space_dir_first", "$MOMC --sdkroot R.xcdatamodeld R.xcdatamodeld outdir; echo rc=$?")
c("sdk_space_file", "$MOMC --sdkroot afile --module M R.xcdatamodeld outdir; echo rc=$?")
c("sdk_space_emptydir", "mkdir emptysdk; $MOMC --sdkroot emptysdk --module M R.xcdatamodeld outdir; echo rc=$?")
c("sdk_space_nonexist", "$MOMC --sdkroot /nonexistent --module M R.xcdatamodeld outdir; echo rc=$?")
c("sdk_space_missing_abs", "$MOMC --sdkroot $SDK/nope --module M R.xcdatamodeld outdir; echo rc=$?")
c("sdk_space_trailing", "$MOMC --sdkroot $SDK/ --module M R.xcdatamodeld outdir; echo rc=$?")
c("sdk_eq_real", "$MOMC --sdkroot=$SDK --module M R.xcdatamodeld outdir; echo rc=$?")
c("sdk_space_other_target", "$MOMC --sdkroot R.xcdatamodeld --module M --iphoneos-deployment-target 12.0 R.xcdatamodeld outdir; echo rc=$?")
c("gen_eq_dt", "$MOMC --sdkroot $SDK --iphoneos-deployment-target=16.6 --action generate --swift-version 5 R.xcdatamodeld outdir; cat outdir/R+CoreDataModel.swift | wc -l; ls outdir | wc -l")
c("gen_sp_dt", "$MOMC --sdkroot $SDK --iphoneos-deployment-target 16.6 --action generate --swift-version 5 R.xcdatamodeld outdir; cat outdir/R+CoreDataModel.swift | wc -l; ls outdir | wc -l")
c("gen_eq_sv", "$MOMC --sdkroot $SDK --action generate --swift-version=3 R.xcdatamodeld outdir; ls outdir | wc -l")
c("gen_eq_mod", "$MOMC --sdkroot $SDK --action generate --swift-version 5 --module=M R.xcdatamodeld outdir; ls outdir | wc -l")
if __name__ == "__main__":
    fn = clirun.lin_only if os.environ.get("LINONLY") else (lambda cc, tg, st: clirun.run(cc, tg, st))
    clirun.report(fn(C, "p10", stage), verbose=False)
