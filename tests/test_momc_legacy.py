"""tools/momc against Apple's momc 24902 for legacy `.xcdatamodel` packages and non-ASCII names.

tests/momc/legacy/src/<tag> holds each model (the legacy ones are `elements` archives: RKTwitterCoreData and
CocoaLumberjack's Log are real, the rest were built from the same layout), tests/momc/legacy/golden/<tag> what
Apple wrote (out/), its stderr (the source path as SRC) and exit code. Every file, the stderr and the exit
code must match. A multi-version model is ordered by the path Apple saw (MOMC_VERSION_PATH); the arrays of an
.omo that Apple orders by address come from its file (--omo-order).

Not covered here, deliberate differences (see audit/FINDINGS.md, ## legacy): Apple crashes or aborts on some
models and momc refuses them; it writes garbage for non-ASCII names in the .omo's ASCII pool.
"""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent / "momc" / "legacy"
TOOL = Path(__file__).resolve().parents[1] / "tools" / "momc"
sys.path.insert(0, str(TOOL.parent))
APPLE_DIR = "/Users/isaacpaul/pd-compare/momc-legacy/in"


class LegacyAndUnicode(unittest.TestCase):
    def run_tag(self, tag):
        src = HERE / "src" / tag
        model = next(src.iterdir())
        golden = HERE / "golden" / tag
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "out"
            out.mkdir()
            cmd = [sys.executable, str(TOOL), "--sdkroot=x", "--iphoneos-deployment-target", "16.6",
                   "--module", "M"]
            omos = list((golden / "out").rglob("*.omo")) if (golden / "out").is_dir() else []
            if omos:
                import omo_decode
                order = Path(tmp) / "order.json"
                order.write_text(json.dumps(omo_decode.read_orders(omos[0].read_bytes())))
                cmd += ["--omo-order", str(order)]
            env = dict(os.environ)
            if model.suffix == ".xcdatamodeld":
                env["MOMC_VERSION_PATH"] = f"{APPLE_DIR}/{tag}/{model.name}"
            done = subprocess.run(cmd + [str(model), str(out)], capture_output=True, text=True, env=env)
            self.assertEqual(done.returncode, int((golden / "rc").read_text()), tag)
            self.assertEqual(done.stderr.replace(str(HERE / "src"), "SRC"), (golden / "stderr").read_text(), tag)
            want = sorted(p.relative_to(golden / "out") for p in (golden / "out").rglob("*") if p.is_file()) \
                if (golden / "out").is_dir() else []
            got = sorted(p.relative_to(out) for p in out.rglob("*") if p.is_file())
            self.assertEqual(got, want, tag)
            for rel in want:
                self.assertEqual((out / rel).read_bytes(), (golden / "out" / rel).read_bytes(), f"{tag}/{rel}")

    def test_models(self):
        for tag in sorted(p.name for p in (HERE / "golden").iterdir()):
            with self.subTest(tag):
                self.run_tag(tag)

    def run_momc(self, model):
        with tempfile.TemporaryDirectory() as tmp:
            return subprocess.run([sys.executable, str(TOOL), "--sdkroot=x", "--iphoneos-deployment-target", "16.6",
                                   str(model), tmp], capture_output=True, text=True)

    def test_refusals(self):
        # Apple crashes or aborts on these; momc exits 1 with a message that says what to change
        for tag, words in (("k1", "non-ASCII and follows the ASCII name"), ("g1", "non-ASCII and follows")):
            done = self.run_momc(next((HERE / "refuse" / tag).iterdir()))
            self.assertEqual(done.returncode, 1, tag)
            self.assertIn(words, done.stderr)
            self.assertIn("Fix:", done.stderr)


if __name__ == "__main__":
    unittest.main()
