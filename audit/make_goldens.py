"""Copy chosen audit probes (inputs and Apple's outputs) into tests/momc/golden/audit for AuditGoldens."""
import shutil, sys, glob
from pathlib import Path
S = Path("/tmp/claude-1000/-home-izackp-WorkProjects-photoday-mobile/f7b98d4d-7a92-4086-bef2-dd4302bf8d73/scratchpad/momc-audit")
DST = Path(__file__).resolve().parents[1] / "tests/momc/golden/audit"
PICK = {
 "xe13": ["a1", "a2", "a8"], "xe14": ["q1", "q3", "q6"], "xe15": ["lst11050", "nosync_old", "mtvXcode_10.3"],
 "xe16": ["o1_compound", "o2_desc", "o3_two_single", "o5_two_ind"], "xe17": ["lst0", "mtv_macos", "mtv_ios"], "xe18": ["lst11116", "lst11117"],
 "xe19": ["c1_two", "c4_mixed", "c5_old", "c8_dup_name_explicit"], "xe21": ["f_uri", "f_unique", "f_spotexpr", "f_preserve"],
 "xe20": ["u1", "u4", "u5", "u10"], "xe22": ["n_m2_m3", "n_x_big", "n_2_m3", "n_m1_x"], "dg1": ["truth", "truth_spot", "fetched_unknown_ent"],
 "dg3": ["d_transient"], "dg2": ["c_derived", "c_empty"],
 "xe26": ["e1_two_in_one", "e2_two_indexes", "e3_two_entities", "e4_mix", "e5_three"], "xe27": ["e7_rev_entities", "e8_func"],
 "xe28": ["f_110", "f_111", "f_011", "f_101"], "xe25": ["p0a", "p3b"], "xe24": ["mix2", "mix4"], "dg5": ["ui_two", "fi_expr_type"],
 "rndf2": ["r6088"], "xe31": ["k1_grand", "k2_sibling", "k3_several", "k4_root", "k5_abstract_parent", "k6_below_failing", "k7_constraint_on_child", "k8_two_trees", "k9_great"],
 "pr6": ["spotlight", "partialIdx", "fr_all"], "pr1": ["self_inv_new"],
}
for tag, names in PICK.items():
    for n in names:
        d = DST / f"{tag}_{n}"
        shutil.rmtree(d, ignore_errors=True)
        (d / "apple").mkdir(parents=True)
        src = next((S / tag / "in" / n).iterdir())
        shutil.copytree(src, d / "in" / src.name)
        for p in (S / tag / "apple" / n).iterdir():
            if p.is_dir():
                shutil.copytree(p, d / "apple" / p.name)
        if tag == "xe20":       # Apple's .omo holds the names cut off; momc writes none (see FINDINGS legacy)
            (d / "apple" / "ours-no-omo").write_text("")
        if tag == "dg2":
            (d / "apple" / "deploy").write_text("17.0")
        for ext in ("rc", "stderr"):
            shutil.copy(S / tag / "apple" / f"{n}.{ext}", d / "apple" / f"apple.{ext}")
print(len(list(DST.iterdir())), "cases")
