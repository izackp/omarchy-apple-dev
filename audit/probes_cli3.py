import sys; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
import clirun
from probes_cli import stage
C = []
T = "--sdkroot $SDK --iphoneos-deployment-target 16.6 --module M"
def c(n, cmd, vp=None): C.append({"name": n, "cmd": cmd.replace("{T}", T), "vp": vp})
c("perm_after_extra", "$MOMC {T} extra --no-warnings R.xcdatamodeld outdir", "R.xcdatamodeld")
c("perm_before_T", "$MOMC extra --no-warnings {T} R.xcdatamodeld outdir", "R.xcdatamodeld")
c("amb_no", "$MOMC {T} --no- R.xcdatamodeld outdir", "R.xcdatamodeld")
c("amb_no_w", "$MOMC {T} --no-w R.xcdatamodeld outdir", "R.xcdatamodeld")
c("amb_no_i", "$MOMC {T} --no-i R.xcdatamodeld outdir", "R.xcdatamodeld")
c("amb_a", "$MOMC {T} --a R.xcdatamodeld outdir", "R.xcdatamodeld")
c("amb_a_gen", "$MOMC {T} --ac generate R.xcdatamodeld outdir", "R.xcdatamodeld")
c("amb_s", "$MOMC {T} --s R.xcdatamodeld outdir", "R.xcdatamodeld")
c("abbr_sdk", "$MOMC --sd $SDK --iphoneos-deployment-target 16.6 --module M R.xcdatamodeld outdir", "R.xcdatamodeld")
c("abbr_iphone", "$MOMC --sdkroot $SDK --iphoneos 12.0 --module M R.xcdatamodeld outdir", "R.xcdatamodeld")
c("abbr_dry", "$MOMC {T} --dr R.xcdatamodeld outdir", "R.xcdatamodeld")
c("abbr_dump", "$MOMC {T} --du R.xcdatamodeld outdir 2>&1 | sed -E 's/^[0-9-]+ [0-9:.]+ momc\\[[0-9:]+\\]/TS/' | head -c 300", "R.xcdatamodeld")
c("short_m", "$MOMC --sdkroot $SDK --iphoneos-deployment-target 16.6 -m M R.xcdatamodeld outdir", "R.xcdatamodeld")
c("short_w", "$MOMC {T} -w R.xcdatamodeld outdir", "R.xcdatamodeld")
c("short_dash_nowarn2", "$MOMC {T} -n R.xcdatamodeld outdir", "R.xcdatamodeld")
c("help_args", "$MOMC --help R.xcdatamodeld outdir", "R.xcdatamodeld")
c("h_args", "$MOMC -h R.xcdatamodeld outdir", "R.xcdatamodeld")
c("version_args", "$MOMC --version R.xcdatamodeld outdir", "R.xcdatamodeld")
c("dashdash_then_flag", "$MOMC {T} -- --no-warnings R.xcdatamodeld outdir", "R.xcdatamodeld")
c("module_last_front", "$MOMC --sdkroot $SDK --iphoneos-deployment-target 16.6 --module R.xcdatamodeld outdir", "R.xcdatamodeld")
c("sdk_last_front", "$MOMC --sdkroot R.xcdatamodeld outdir", "R.xcdatamodeld")
c("dt_last_front", "$MOMC --iphoneos-deployment-target R.xcdatamodeld outdir", "R.xcdatamodeld")
c("action_last_front", "$MOMC --action R.xcdatamodeld outdir", "R.xcdatamodeld")
c("module_eq_empty", "$MOMC --sdkroot $SDK --iphoneos-deployment-target 16.6 --module= R.xcdatamodeld outdir", "R.xcdatamodeld")
c("nowarn_eq_empty", "$MOMC {T} --no-warnings= R.xcdatamodeld outdir", "R.xcdatamodeld")
c("flag_val_next_is_flag", "$MOMC --module --no-warnings --sdkroot $SDK --iphoneos-deployment-target 16.6 R.xcdatamodeld outdir", "R.xcdatamodeld")
c("src_dst_flagish", "$MOMC {T} R.xcdatamodeld -- outdir", "R.xcdatamodeld")
c("dst_dash", "$MOMC {T} R.xcdatamodeld -", "R.xcdatamodeld")
c("src_dash", "$MOMC {T} - outdir")
c("all_flags_front", "$MOMC --no-warnings --no-inverse-relationship-warnings --no-delete-rule-warnings --no-max-property-count-warnings --print-diagnostic-categories --dump-models --dry-run R.xcdatamodeld outdir 2>&1 | sed -E 's/^[0-9-]+ [0-9:.]+ momc\\[[0-9:]+\\]/TS/' | head -c 500", "R.xcdatamodeld")
c("dry_compile_files", "$MOMC {T} --dry-run R.xcdatamodeld outdir; ls -R outdir", "R.xcdatamodeld")
c("sv_alone", "$MOMC --swift-version R.xcdatamodeld outdir", "R.xcdatamodeld")
for dt in ["abc", "", "16", "16.6.1", "1e3", "0", "-1", "99999999999999999999", "16.", ".5", "v16"]:
    nm = "dtv_" + (dt or "empty").replace(".", "p").replace("-", "m")
    c(nm, f"$MOMC --sdkroot $SDK --iphoneos-deployment-target '{dt}' --module M R.xcdatamodeld outdir; cmp -s /dev/null /dev/null; xxd outdir/R.momd/A.mom | head -3", "R.xcdatamodeld")
if __name__ == "__main__":
    only = sys.argv[1:]
    cases = [x for x in C if not only or any(o in x["name"] for o in only)]
    import os
    fn = clirun.lin_only if os.environ.get("LINONLY") else (lambda c, tg, st: clirun.run(c, tg, st))
    clirun.report(fn(cases, "p3", stage), )
