import sys; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
import shutil
from pathlib import Path
import clirun
from probelib import model, make, bare

BODY = '''<entity name="Person" representedClassName="Person" syncable="YES" codeGenerationType="class">
  <attribute name="name" attributeType="String" defaultValueString="x"/>
  <relationship name="pets" optional="YES" toMany="YES" deletionRule="No Action" destinationEntity="Pet"/>
  <relationship name="best" optional="YES" maxCount="1" deletionRule="Nullify" destinationEntity="Person" inverseName="fans" inverseEntity="Person"/>
  <relationship name="fans" optional="YES" toMany="YES" deletionRule="Cascade" destinationEntity="Person" inverseName="best" inverseEntity="Person"/>
</entity>
<entity name="Pet" representedClassName="Pet" syncable="YES"><attribute name="kind" optional="YES" attributeType="String"/></entity>'''
BODY2 = BODY.replace('deletionRule="No Action"', 'deletionRule="Nullify"')
BIG = '<entity name="Big" representedClassName="Big" syncable="YES">' + "".join(
    f'<attribute name="a{i:03d}" optional="YES" attributeType="String"/>' for i in range(101)) + '</entity>'
R, R2, RB = model(BODY), model(BODY2), model(BIG)


def stage(d):
    make("R", {"A": R}, d=d / "_"); 
    for nm, vs, cur in [("R", {"A": R}, None), ("RM", {"A": R, "B": R2}, "A"), ("RN", {"A": R, "B": R2}, False),
                        ("RN1", {"A": R}, False), ("R sp ace", {"A b": R}, None), ("Réu", {"Ä": R}, None),
                        ("Big", {"A": RB}, None), ("RW", {"A": R2, "B": R}, "B")]:
        make(nm, vs, current=cur, d=d / "_")
        shutil.move(str(d / "_" / nm / f"{nm}.xcdatamodeld"), str(d / f"{nm}.xcdatamodeld"))
    bare("Rbare", R, d=d / "_"); shutil.move(str(d / "_/Rbare/Rbare.xcdatamodel"), str(d / "Rbare.xcdatamodel"))
    shutil.rmtree(d / "_")
    (d / "outdir").mkdir()
    (d / "afile").write_text("x")
    (d / "sub dir").mkdir()


T = "--sdkroot $SDK --iphoneos-deployment-target 16.6 --module M"
C = []
def c(n, cmd, vp=None): C.append({"name": n, "cmd": cmd.replace("{T}", T), "vp": vp})

W = ["--no-warnings", "--no-inverse-relationship-warnings", "--no-delete-rule-warnings", "--no-max-property-count-warnings", "--print-diagnostic-categories"]
for m, vp in [("R", "R.xcdatamodeld"), ("RM", "RM.xcdatamodeld"), ("RN", "RN.xcdatamodeld"), ("RN1", "RN1.xcdatamodeld"), ("RW", "RW.xcdatamodeld"), ("Big", "Big.xcdatamodeld")]:
    c(f"plain_{m}", f"$MOMC {{T}} {m}.xcdatamodeld outdir", vp)
    for w in W:
        c(f"{w[2:12]}{w[-6:]}_{m}", f"$MOMC {{T}} {w} {m}.xcdatamodeld outdir", vp)
    c(f"noinv+nodel_{m}", f"$MOMC {{T}} --no-inverse-relationship-warnings --no-delete-rule-warnings {m}.xcdatamodeld outdir", vp)
    c(f"dump_{m}", f"$MOMC {{T}} --dump-models {m}.xcdatamodeld outdir 2>&1 >/dev/null | sed -E 's/^[0-9-]+ [0-9:.]+ momc\\[[0-9:]+\\]/TS/' ; true", vp)
c("dump_bare", "$MOMC {T} --dump-models Rbare.xcdatamodel outdir 2>&1 >/dev/null | sed -E 's/^[0-9-]+ [0-9:.]+ momc\\[[0-9:]+\\]/TS/' ; true")
c("bare", "$MOMC {T} Rbare.xcdatamodel outdir")
c("bare_nowarn", "$MOMC {T} --no-warnings Rbare.xcdatamodel outdir")
c("space", "$MOMC {T} 'R sp ace.xcdatamodeld' 'sub dir'", "R sp ace.xcdatamodeld")
c("space_outdir", "$MOMC {T} R.xcdatamodeld 'sub dir'", "R.xcdatamodeld")
c("unicode", "$MOMC {T} Réu.xcdatamodeld outdir", "Réu.xcdatamodeld")
c("rel_dot", "$MOMC {T} ./R.xcdatamodeld ./outdir/", "R.xcdatamodeld")
c("rel_dotdot", "cd outdir && $MOMC {T} ../R.xcdatamodeld ../outdir", "R.xcdatamodeld")
c("abs_path", "$MOMC {T} \"$PWD/R.xcdatamodeld\" \"$PWD/outdir\"", "R.xcdatamodeld")
c("trailing_slash_src", "$MOMC {T} R.xcdatamodeld/ outdir", "R.xcdatamodeld")
c("trailing_slash_dst", "$MOMC {T} R.xcdatamodeld outdir/", "R.xcdatamodeld")
c("dst_missing", "$MOMC {T} R.xcdatamodeld nodir", "R.xcdatamodeld")
c("dst_missing_deep", "$MOMC {T} R.xcdatamodeld a/b/c", "R.xcdatamodeld")
c("dst_file", "$MOMC {T} R.xcdatamodeld afile", "R.xcdatamodeld")
c("dst_missing_bare", "$MOMC {T} Rbare.xcdatamodel nodir")
c("src_missing", "$MOMC {T} Nope.xcdatamodeld outdir")
c("src_missing_dmodel", "$MOMC {T} Nope.xcdatamodel outdir")
c("src_wrongext", "$MOMC {T} afile outdir")
c("src_dir_noext", "$MOMC {T} outdir sub\\ dir")
c("src_ext_other", "mkdir X.foo; $MOMC {T} X.foo outdir")
c("src_upper_ext", "cp -R R.xcdatamodeld U.XCDATAMODELD; $MOMC {T} U.XCDATAMODELD outdir")
c("src_symlink", "ln -s R.xcdatamodeld L.xcdatamodeld; $MOMC {T} L.xcdatamodeld outdir", "R.xcdatamodeld")
c("src_inner", "$MOMC {T} R.xcdatamodeld/A.xcdatamodel outdir")
c("no_args", "$MOMC")
c("one_arg", "$MOMC {T} R.xcdatamodeld")
c("three_args", "$MOMC {T} R.xcdatamodeld outdir extra")
c("only_flags", "$MOMC {T}")
c("help", "$MOMC --help")
c("help1", "$MOMC -help")
c("h", "$MOMC -h")
c("version", "$MOMC --version")
c("version1", "$MOMC -version")
c("unk_flag", "$MOMC {T} --bogus R.xcdatamodeld outdir", "R.xcdatamodeld")
c("unk_flag_val", "$MOMC {T} --bogus=1 R.xcdatamodeld outdir", "R.xcdatamodeld")
c("unk_short", "$MOMC {T} -x R.xcdatamodeld outdir", "R.xcdatamodeld")
c("dashdash", "$MOMC {T} -- R.xcdatamodeld outdir", "R.xcdatamodeld")
c("eq_sdkroot", "$MOMC --sdkroot=$SDK --iphoneos-deployment-target=16.6 --module=M R.xcdatamodeld outdir", "R.xcdatamodeld")
c("missing_val_sdk", "$MOMC R.xcdatamodeld outdir --sdkroot")
c("missing_val_module", "$MOMC R.xcdatamodeld outdir --module")
c("missing_val_dt", "$MOMC R.xcdatamodeld outdir --iphoneos-deployment-target")
c("missing_val_action", "$MOMC R.xcdatamodeld outdir --action")
c("opts_after", "$MOMC R.xcdatamodeld outdir {T}", "R.xcdatamodeld")
c("opts_between", "$MOMC R.xcdatamodeld {T} outdir", "R.xcdatamodeld")
c("action_bogus", "$MOMC {T} --action bogus R.xcdatamodeld outdir")
c("action_compile", "$MOMC {T} --action compile R.xcdatamodeld outdir", "R.xcdatamodeld")
c("dt_bogus", "$MOMC --sdkroot $SDK --iphoneos-deployment-target abc R.xcdatamodeld outdir", "R.xcdatamodeld")
c("dt_empty", "$MOMC --sdkroot $SDK --iphoneos-deployment-target '' R.xcdatamodeld outdir", "R.xcdatamodeld")
c("sdk_bogus", "$MOMC --sdkroot /nonexistent --iphoneos-deployment-target 16.6 --module M R.xcdatamodeld outdir", "R.xcdatamodeld")
c("module_empty", "$MOMC --sdkroot $SDK --iphoneos-deployment-target 16.6 --module '' R.xcdatamodeld outdir", "R.xcdatamodeld")
c("two_modules", "$MOMC --sdkroot $SDK --iphoneos-deployment-target 16.6 --module A --module B R.xcdatamodeld outdir", "R.xcdatamodeld")
c("two_dt", "$MOMC --sdkroot $SDK --iphoneos-deployment-target 16.6 --iphoneos-deployment-target 12.0 --module M R.xcdatamodeld outdir", "R.xcdatamodeld")
c("two_plat_dt", "$MOMC --sdkroot $SDK --iphoneos-deployment-target 16.6 --macosx-deployment-target 12.0 --module M R.xcdatamodeld outdir", "R.xcdatamodeld")
c("rerun_existing", "$MOMC {T} R.xcdatamodeld outdir; $MOMC {T} R.xcdatamodeld outdir", "R.xcdatamodeld")
c("rerun_stale", "mkdir -p outdir/R.momd; echo x > outdir/R.momd/stale; $MOMC {T} R.xcdatamodeld outdir", "R.xcdatamodeld")
c("dst_readonly", "mkdir ro; chmod 555 ro; $MOMC {T} R.xcdatamodeld ro", "R.xcdatamodeld")
c("dst_momd_file", "echo x > outdir/R.momd; $MOMC {T} R.xcdatamodeld outdir", "R.xcdatamodeld")

if __name__ == "__main__":
    only = sys.argv[1:]
    cases = [x for x in C if not only or any(o in x["name"] for o in only)]
    import os
    fn = clirun.lin_only if os.environ.get("LINONLY") else (lambda c, tg, st: clirun.run(c, tg, st))
    clirun.report(fn(cases, "p1", stage), verbose=not "p1" == "p3")
