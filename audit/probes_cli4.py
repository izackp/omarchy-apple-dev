import sys; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
import shutil, os
from pathlib import Path
import clirun
import probes_cli
from probelib import model, make, bare

MODB = '''<entity name="P" representedClassName=".P" syncable="YES"><attribute name="t" optional="YES" attributeType="Transformable" valueTransformerName="NSSecureUnarchiveFromData" customClassName=".Foo"/></entity>'''
SINK = '''<entity name="S" representedClassName="S" syncable="YES" codeGenerationType="class">
 <attribute name="a" optional="YES" attributeType="String" indexed="YES"/>
 <attribute name="u" optional="YES" attributeType="UUID"/>
 <attribute name="r" optional="YES" attributeType="URI"/>
 <attribute name="d" optional="YES" attributeType="Decimal"/>
 <attribute name="x" optional="YES" attributeType="Binary" allowsExternalBinaryDataStorage="YES"/>
 <attribute name="e" optional="YES" attributeType="Binary" allowsCloudEncryption="YES"/>
 <attribute name="dv" optional="YES" derived="YES" derivationExpression="a" attributeType="String"/>
 <attribute name="c" optional="YES" attributeType="Composite" composite="CA"/>
 <attribute name="pd" optional="YES" attributeType="String" preserveAfterDeletion="YES"/>
 <attribute name="si" optional="YES" attributeType="String" spotlightIndexingEnabled="YES"/>
 <attribute name="tt" optional="YES" attributeType="Transformable" valueTransformerName="NSSecureUnarchiveFromData" customClassName="NSArray"/>
 <fetchIndex name="byA"><fetchIndexElement property="a" type="Binary" order="ascending"/></fetchIndex>
 <uniquenessConstraints><uniquenessConstraint><constraint value="a"/></uniquenessConstraint></uniquenessConstraints>
</entity><composite name="CA"><attribute name="x" optional="YES" attributeType="String"/></composite>'''
GEN = lambda n: f'<entity name="Only{n}" representedClassName="Only{n}" syncable="YES" codeGenerationType="class"><attribute name="k" optional="YES" attributeType="String"/></entity>'

def stage(d):
    probes_cli.stage(d)
    for nm, vs, cur in [("Mod", {"A": model(MODB)}, None), ("Sink", {"A": model(SINK)}, None),
                        ("G2", {"A": model(GEN("A")), "B": model(GEN("B"))}, False),
                        ("G2c", {"A": model(GEN("A")), "B": model(GEN("B"))}, "A"),
                        ("G2q", {"A": model(GEN("A")), "B": model(GEN("B"))}, "Q"),
                        ("G1", {"A": model(GEN("A"))}, False),
                        ("BadC", {"A": "<model"}, None)]:
        make(nm, vs, current=cur, d=d / "_")
        shutil.move(str(d / "_" / nm / f"{nm}.xcdatamodeld"), str(d / f"{nm}.xcdatamodeld"))
    shutil.rmtree(d / "_", ignore_errors=True)
    shutil.copytree(d / "R.xcdatamodeld", d / "NoRead.xcdatamodeld")

C = []
T = "--sdkroot $SDK --iphoneos-deployment-target 16.6 --module M"
SDKS = "--sdkroot $SDK"
def c(n, cmd, vp=None): C.append({"name": n, "cmd": cmd.replace("{T}", T), "vp": vp})
MQ = "Mod.xcdatamodeld"
c("mod_ref", f"$MOMC {SDKS} --module M {MQ} outdir; strings -a outdir/Mod.momd/A.mom | grep -c 'M.P'; strings -a outdir/Mod.momd/A.mom | grep -o '[A-Za-z]*\\.Foo\\|[A-Za-z]*\\.P' | head -3")
for nm, opt in [("eq", "--module=M"), ("single", "-module M"), ("single_eq", "-module=M"), ("abbr", "--mod M"), ("none", ""),
                ("empty", "--module ''"), ("two", "--module A --module B"), ("upper", "--MODULE M"), ("triple", "---module M"),
                ("flaglike", "--module --no-warnings"), ("last", "--module")]:
    c(f"mod_{nm}", f"$MOMC {SDKS} {opt} {MQ} outdir; strings -a outdir/Mod.momd/A.mom | grep -o '[A-Za-z]*\\.Foo\\|[A-Za-z]*\\.P' | sort -u | head -3")
for nm, opt in [("single", "-no-warnings"), ("triple", "---no-warnings"), ("eq1", "--no-warnings=1"), ("upper", "--NO-WARNINGS"),
                ("short_noinv", "-no-inverse-relationship-warnings"), ("short_nodel", "-no-delete-rule-warnings"),
                ("short_dump", "-dump-models"), ("short_dry", "-dry-run"), ("short_action", "-action generate"),
                ("short_sv", "-swift-version 5 -action generate"), ("short_dt", "-iphoneos-deployment-target 12.0"),
                ("short_sdk", "-sdkroot $SDK"), ("dry_short", "-dry-run -action generate")]:
    c(f"flag_{nm}", f"$MOMC {opt} R.xcdatamodeld outdir 2>&1 | sed -E 's/^[0-9-]+ [0-9:.]+ momc\\[[0-9:]+\\]/TS/' | cut -c1-150 | head -4", "R.xcdatamodeld")
# action validation
c("act_bogus_ok", "$MOMC {T} --action bogus R.xcdatamodeld outdir")
c("act_bogus_src_missing", "$MOMC {T} --action bogus Nope.xcdatamodeld outdir")
c("act_bogus_dst_missing", "$MOMC {T} --action bogus R.xcdatamodeld nodir")
c("act_bogus_ext", "$MOMC {T} --action bogus afile outdir")
c("act_upper", "$MOMC {T} --action Generate --swift-version 5 R.xcdatamodeld outdir")
c("act_empty", "$MOMC {T} --action '' R.xcdatamodeld outdir")
c("act_eq", "$MOMC {T} --action=generate --swift-version=5 R.xcdatamodeld outdir")
c("act_twice", "$MOMC {T} --action generate --action compile R.xcdatamodeld outdir", "R.xcdatamodeld")
# orderings
c("o_srcmissing_dstmissing", "$MOMC {T} Nope.xcdatamodeld nodir")
c("o_ext_dstmissing", "$MOMC {T} afile nodir")
c("o_badcontents_dstmissing", "$MOMC {T} BadC.xcdatamodeld nodir")
c("o_badcontents", "$MOMC {T} BadC.xcdatamodeld outdir; ls outdir")
c("o_badcontents_bare", "mkdir BadB.xcdatamodel; echo '<model' > BadB.xcdatamodel/contents; $MOMC {T} BadB.xcdatamodel outdir; ls outdir")
c("o_badcontents_bare_dstmissing", "mkdir BadB.xcdatamodel; echo '<model' > BadB.xcdatamodel/contents; $MOMC {T} BadB.xcdatamodel nodir")
c("o_bare_missing_dstmissing", "$MOMC {T} Nope.xcdatamodel nodir")
c("o_dstfile_srcmissing", "$MOMC {T} Nope.xcdatamodeld afile; ls")
# permissions
c("p_src_noperm", "cp -R R.xcdatamodeld Pm.xcdatamodeld; chmod 000 Pm.xcdatamodeld; $MOMC {T} Pm.xcdatamodeld outdir; chmod 755 Pm.xcdatamodeld")
c("p_contents_noperm", "cp -R R.xcdatamodeld Pc.xcdatamodeld; chmod 000 Pc.xcdatamodeld/A.xcdatamodel/contents; $MOMC {T} Pc.xcdatamodeld outdir; chmod 644 Pc.xcdatamodeld/A.xcdatamodel/contents")
c("p_bare_noperm", "cp -R Rbare.xcdatamodel Pb.xcdatamodel; chmod 000 Pb.xcdatamodel/contents; $MOMC {T} Pb.xcdatamodel outdir; chmod 644 Pb.xcdatamodel/contents")
c("p_dst_noexec", "mkdir nx; chmod 666 nx; $MOMC {T} R.xcdatamodeld nx; chmod 755 nx", "R.xcdatamodeld")
# unicode/space in errors
c("u_dst_missing", "$MOMC {T} Réu.xcdatamodeld 'nö dir/é'")
c("u_dst_missing_sp", "$MOMC {T} R.xcdatamodeld 'no dir/x y'")
c("u_src_missing", "$MOMC {T} 'Nö pe.xcdatamodeld' outdir")
c("u_bare_dst_missing", "cp -R Rbare.xcdatamodel 'Bé.xcdatamodel'; $MOMC {T} 'Bé.xcdatamodel' 'nö dir'")
c("u_dstfile", "$MOMC {T} R.xcdatamodeld afile")
c("u_bare_out", "cp -R Rbare.xcdatamodel 'Bé.xcdatamodel'; $MOMC {T} 'Bé.xcdatamodel' outdir")
c("u_dst_unicode_dir", "mkdir 'ü dir'; $MOMC {T} R.xcdatamodeld 'ü dir'", "R.xcdatamodeld")
# deployment targets on the sink model
SK = "Sink.xcdatamodeld"
for plat, sdk, vs in [("iphoneos", "SDKI", ["8.0", "11.0", "13.0", "15.0", "16.0", "17.0", "18.0", "26.0"]),
                      ("macosx", "SDKM", ["10.12", "10.15", "12.0", "13.0", "14.0", "26.0"]),
                      ("watchos", "SDKW", ["8.0", "9.0", "10.0"]), ("xros", "SDKX", ["1.0", "2.0"]),
                      ("appletvos", "SDKT", ["15.0", "16.0", "17.0"]), ("driverkit", "SDKM", ["21.0", "23.0"])]:
    for v in vs:
        c(f"dt_{plat}_{v}", f"$MOMC {SDKS} --{plat}-deployment-target {v} --module M {SK} outdir", SK)
c("dt_none", f"$MOMC {SDKS} --module M {SK} outdir", SK)
c("dt_16_mac_pair", f"$MOMC {SDKS} --iphoneos-deployment-target 16.0 --macosx-deployment-target 14.0 --module M {SK} outdir", SK)
c("dt_mac_pair_ios", f"$MOMC {SDKS} --macosx-deployment-target 14.0 --iphoneos-deployment-target 16.0 --module M {SK} outdir", SK)
c("dt_eq", f"$MOMC {SDKS} --iphoneos-deployment-target=16.0 --module M {SK} outdir", SK)
c("dt_single", f"$MOMC {SDKS} -iphoneos-deployment-target 16.0 --module M {SK} outdir", SK)
# generate with versions / current
for nm in ["G2", "G2c", "G2q", "G1"]:
    c(f"g_{nm}", f"$MOMC {{T}} --action generate --swift-version 5 {nm}.xcdatamodeld outdir; ls outdir")
    c(f"gd_{nm}", f"$MOMC {{T}} --dry-run --action generate --swift-version 5 {nm}.xcdatamodeld outdir")
    c(f"gc_{nm}", f"$MOMC {{T}} {nm}.xcdatamodeld outdir", f"{nm}.xcdatamodeld")
c("g_nosdk_swift", "$MOMC --action generate --swift-version 5 R.xcdatamodeld outdir; ls outdir")
c("g_ext", "$MOMC {T} --action generate --swift-version 5 afile outdir")
c("g_noext_dst", "$MOMC {T} --action generate --swift-version 5 R.xcdatamodeld afile")
c("g_bare_dstmissing", "$MOMC {T} --action generate --swift-version 5 Rbare.xcdatamodel nodir; ls")
c("g_badcontents", "$MOMC {T} --action generate --swift-version 5 BadC.xcdatamodeld outdir")
c("g_ro", "mkdir ro; chmod 555 ro; $MOMC {T} --action generate --swift-version 5 R.xcdatamodeld ro")
c("g_dump", "$MOMC {T} --dump-models --action generate --swift-version 5 R.xcdatamodeld outdir 2>&1 | cut -c1-100 | head -3")
c("g_srcdir_noext", "$MOMC {T} --action generate --swift-version 5 outdir sub\\ dir")
c("g_nowarn", "$MOMC {T} --no-warnings --action generate --swift-version 5 RM.xcdatamodeld outdir")
c("g_dry_noop", "$MOMC {T} --dry-run --action generate --swift-version 5 Rbare.xcdatamodel outdir; ls outdir")
c("g_dry_nowarn", "$MOMC {T} --dry-run --no-warnings --action generate --swift-version 5 RM.xcdatamodeld outdir")
c("print_cat", "$MOMC {T} --print-diagnostic-categories R.xcdatamodeld outdir; echo rc=$?", "R.xcdatamodeld")
c("print_cat_only", "$MOMC --print-diagnostic-categories x y; echo rc=$?")
c("version_only", "$MOMC --version x y; echo rc=$?")
if __name__ == "__main__":
    only = sys.argv[1:]
    cases = [x for x in C if not only or any(o in x["name"] for o in only)]
    fn = clirun.lin_only if os.environ.get("LINONLY") else (lambda c, tg, st: clirun.run(c, tg, st))
    clirun.report(fn(cases, "p4", stage))
