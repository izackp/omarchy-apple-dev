"""Export cached codegen audit cases (Apple's files + our inputs) to tests/momc/codegen: python3 cg_goldens.py"""
import json, re, shutil, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import harness, relin

OUT = harness.ROOT / "tests/momc/codegen"
PICK = {
    "cg1": ["sw", "oc"], "cg1d": ["sw", "oc"],
    "cg2": ["m1", "My Model", "Café", "12", "A1B2", "model_2"],
    "cg3": ["clsdiff_s", "clsdiff_o", "nocls_s", "nocls_o", "nsmo2_s", "mods_s", "mods_o", "keywords_s", "relcap_o", "emptyent_s", "emptyent_o",
            "parent_none_o", "parent_cat_o", "parent_mod_o", "parent_nsmo_s", "child_cat_o", "entnames_s", "selfrel_s", "selfrel_o", "nogen_s", "onlynone_s"],
    "cg3d": ["mods_s", "nogen_o", "onlynone_s"],
    "cg4": ["types_s", "types_o", "cust_s", "cust_o", "xform_s", "flags_o", "flags_s"],
    "cg5": ["catrel_s", "catrel_o", "id_attr_s", "idcat_s", "order_s", "composite_s", "composite_o", "fetched_o", "noparentcls_o", "abstract_s"],
    "cg9": ["lang2", "lang4", "lang_none", "excl_o", "excl2_o"],
    "cg10": ["x6252_None", "x22522_None", "x6252_m4.3", "x6252_Swift", "x11116_garbage"],
    "cg11": ["v3_sw", "vgarb_sw", "vgarb_oc", "iosold_sw", "bare_sw", "mac_sw", "watch_sw", "nomod_oc", "v_none_oc", "v7_sw"],
    "cg12": ["sv0", "sv2", "sv5", "sv22", "sv16"],
    "cg14": ["t0", "t4", "t10", "t19", "t25", "t30", "tt1"],
    "cg15": ["none", "xros_only", "ios16_mac10", "ios12_ios16", "ios16_ios12", "sdk_only"],
    "cg16": ["chain_o", "chainmod_o", "chaincat_o", "chainnocls_o", "tcust_o", "sib_o"],
    "cg17": ["undef_s", "notype_o", "noname_s", "derivbad_s", "emptycg_s", "badcg_o", "dupattr_s", "reserved_s", "mincount_o", "uniq_s", "composite17_s", "manyprops_o"],
    "cg18": ["fp_two_s", "inv_half_o", "cfg_bad_s", "objid_s", "fr_noent_s", "fr_badpred_o", "idx_bad_s", "default_bad_o"],
    "cg19": ["empty_contents", "noversions", "nocontents", "two_nocur", "cur_missing", "cur_other", "badext", "bare", "bare_dry", "twoversions_cg", "noversions_cur"],
    "cg19b": ["nc_ab", "nc_zy"],
    "cg20": ["uni_nfc_s", "uni_nfc_o", "uni_cjk_s", "uni_mod_o"],
    "cg20d": ["uni_nfc_s"], "cg21": ["x0", "x4", "x13", "x20", "x25", "x29"],
}
RANDOM = {"cgr1": [f"{k}{s}" for s in (101, 103, 107, 112, 118, 121, 130, 142, 150, 157) for k in "gd"], "cgr2": [f"{k}{s}" for s in (203, 211, 222, 239, 248, 260, 271, 285) for k in "gd"]}
REAL = {"realcg": ["03_lin_RestKitCoreData__orig", "11_mac0a6e47bc_Tmpl__orig", "13_mac13f3cde9_PhotoDay__cls_oc", "17_mac65f4ef0c_Capture__mix_sw", "21_macc71b4aec_Blinq__cls_sw", "23_mace3ad5190_SightHound__cls_oc",
                  "18_mac91a97eb9_uwithus__cls_sw", "16_mac50d5f830_StudioApp__mix_oc", "00_lin_Capture__cls_sw", "01_lin_Capture__cls_oc", "02_lin_StudioApp__cls_sw", "04_lin_RKTwitterCoreData__cls_oc", "05_lin_RKSearchExampleModel__cls_sw",
                  "00_lin_Capture__orig", "02_lin_StudioApp__orig"]}


def main():
    shutil.rmtree(OUT, ignore_errors=True)
    OUT.mkdir(parents=True)
    n = 0
    for pick in (PICK, RANDOM, REAL):
        for tag, names in pick.items():
            cs = {c["name"]: c for c in relin.cases_of(tag)}
            for name in names:
                c = cs.get(name)
                if c is None:
                    print("missing", tag, name); continue
                label = f"{tag}_{name}".replace(" ", "_")
                d = OUT / label
                src = Path(c["model"])
                shutil.copytree(src, d / "in" / src.name, symlinks=True) if src.is_dir() else None
                ap = harness.SCRATCH / tag / "apple"
                mb = f"{harness.mbase(tag)}/{tag}"
                stdout = (ap / f"{name}.stdout").read_text().replace(f"{mb}/apple/{name}", "OUT")
                stderr = (ap / f"{name}.stderr").read_text().replace(f"{mb}/in/{name}/", "SRC/")
                (d / "case.json").write_text(json.dumps({"args": c["args"], "mode": c["mode"], "rc": int((ap / f"{name}.rc").read_text()),
                                                        "stdout": stdout, "stderr": stderr, "model": src.name}, indent=1))
                if (ap / name).is_dir():
                    shutil.copytree(ap / name, d / "apple")
                n += 1
    print(n, "cases")


main()
