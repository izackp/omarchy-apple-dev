"""momc --action generate (and --dry-run) against Apple's momc 24902 (Xcode 26.6).

tests/momc/codegen/<case>/ holds one run of Apple's momc: in/ is the model it read, case.json the
flags (--sdkroot names the SDK by a {SDK*} token), the exit status, stdout and stderr, apple/ the files
it wrote. Every file must come out byte for byte the same. Apple writes "Created by <full name> on
<date>." in each header; the name is set with $MOMC_FULL_NAME and the date is ignored.

The cases are probes of the code generator (class, category and manual codegen, Swift and Objective-C,
class names and modules, scalar types by tools version, transformable classes, to-many accessors,
Swift versions, deployment targets, read errors) and random models; the real models are the PhotoDay
apps' with every entity set to generate. See audit/cg*.py in the repository for how they were made.
"""
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / "tools/momc"
CASES = Path(__file__).resolve().parent / "momc" / "codegen"
SDKS = {"SDKI": "/Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS26.5.sdk",
        "SDKM": "/Applications/Xcode.app/Contents/Developer/Platforms/MacOSX.platform/Developer/SDKs/MacOSX26.5.sdk",
        "SDKW": "/Applications/Xcode.app/Contents/Developer/Platforms/WatchOS.platform/Developer/SDKs/WatchOS26.5.sdk",
        "SDKX": "/Applications/Xcode.app/Contents/Developer/Platforms/XROS.platform/Developer/SDKs/XROS26.5.sdk",
        "SDKT": "/Applications/Xcode.app/Contents/Developer/Platforms/AppleTVOS.platform/Developer/SDKs/AppleTVOS26.5.sdk"}
DATE = re.compile(r"(Created by .* on )\d+/\d+/\d+\.")


def norm(data):
    return DATE.sub(r"\1DATE.", data.decode("utf-8")) if isinstance(data, bytes) else data


class CodegenGoldens(unittest.TestCase):
    def test_cases(self):
        cases = sorted(p for p in CASES.iterdir() if (p / "case.json").is_file())
        self.assertGreater(len(cases), 100)
        for case in cases:
            with self.subTest(case=case.name), tempfile.TemporaryDirectory() as tmp:
                meta = json.loads((case / "case.json").read_text())
                src = case / "in" / meta["model"]
                out = Path(tmp) / "out"
                out.mkdir()
                args = [a.format(**SDKS) if "{" in a else a for a in meta["args"]]
                cmd = [sys.executable, str(TOOL)] + args
                if meta["mode"] == "dry":
                    cmd += ["--dry-run"]
                if meta["mode"] in ("dry", "generate"):
                    cmd += ["--action", "generate"]
                env = dict(os.environ, MOMC_FULL_NAME="Isaac Paul")
                done = subprocess.run(cmd + [str(src), str(out)], capture_output=True, text=True, env=env)
                if meta["rc"] == 134:
                    # deliberate difference: Apple crashes, momc refuses with one clear error and writes nothing
                    lines = done.stderr.splitlines()
                    self.assertEqual(done.returncode, 1, done.stderr)
                    self.assertEqual(len(lines), 1, done.stderr)
                    self.assertIn(": error: ", lines[0])
                    self.assertIn(" Fix: ", lines[0])
                    for word in ("Terminating app", "libc++abi", "First throw"):
                        self.assertNotIn(word, done.stderr)
                    self.assertEqual(list(out.iterdir()), [])
                    continue
                self.assertEqual(done.returncode, meta["rc"], done.stderr)
                self.assertEqual(done.stdout.replace(str(out), "OUT"), meta["stdout"])
                got = done.stderr.replace(str(src.parent) + "/", "SRC/")
                self.assertEqual(got, meta["stderr"])
                want = case / "apple"
                made = {p.name for p in out.iterdir()}
                golden = {p.name for p in want.iterdir()} if want.is_dir() else set()
                self.assertEqual(made, golden)
                for name in golden:
                    self.assertEqual(norm((out / name).read_bytes()), norm((want / name).read_bytes()), name)

    def test_xcode_27_keeps_its_swift_text(self):
        """A 27 SDK writes nonisolated members and no Identifiable extension; Objective-C is the same."""
        src = CASES / "cg1_sw" / "in" / "sw.xcdatamodeld"
        with tempfile.TemporaryDirectory() as tmp:
            sdk = SDKS["SDKI"].replace("26.5", "27.0")
            subprocess.run([sys.executable, str(TOOL), "--sdkroot", sdk, "--iphoneos-deployment-target", "17.0", "--module", "M",
                            "--swift-version", "5", "--action", "generate", str(src), tmp], check=True, capture_output=True)
            text = (Path(tmp) / "Kid+CoreDataProperties.swift").read_text()
            self.assertIn("@NSManaged nonisolated public var s: String?", text)
            self.assertNotIn("Identifiable", text)
            self.assertNotIn("Identifiable", (Path(tmp) / "Base+CoreDataProperties.swift").read_text())


if __name__ == "__main__":
    unittest.main()
