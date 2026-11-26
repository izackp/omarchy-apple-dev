"""tools/momc against Apple's momc (Xcode 26.6, momc 24902).

tests/momc/golden holds what Apple's momc wrote for the models in tests/momc/src, compiled with
    xcrun momc --sdkroot .../iPhoneOS26.5.sdk --iphoneos-deployment-target 16.6 --module Probe

Q, F and P2 are single-version models between them covering the attribute types, defaults,
relationships, inheritance, uniqueness constraints, fetch indexes, configurations, fetch
requests and the property options a model editor writes. Every .mom and VersionInfo.plist
must come out byte for byte the same, and so must the diagnostics on stderr. M has three
versions: its .mom files are identical, its VersionInfo.plist is compared by value, because
which version names CoreFoundation writes once and which twice is not something this tool can
tell (see the comment in tools/momc, version_info_plist).

The .omo files Apple writes next to the current version are not produced, see the docstring of
tools/momc.
"""
import importlib.machinery
import importlib.util
import plistlib
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / "tools/momc"
HERE = Path(__file__).resolve().parent / "momc"
SDK = "/Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS26.5.sdk"


def load_tool():
    loader = importlib.machinery.SourceFileLoader("momc_tool", str(TOOL))
    spec = importlib.util.spec_from_loader("momc_tool", loader)
    mod = importlib.util.module_from_spec(spec)
    loader.exec_module(mod)
    return mod


def compile_model(name, out, sdk=SDK):
    src = HERE / "src" / f"{name}.xcdatamodeld"
    return subprocess.run(
        [sys.executable, str(TOOL), f"--sdkroot={sdk}", "--iphoneos-deployment-target", "16.6",
         "--module", "Probe", str(src), str(out)],
        capture_output=True, text=True, check=True)


class Golden(unittest.TestCase):
    def check(self, name, by_value=()):
        with tempfile.TemporaryDirectory() as tmp:
            done = compile_model(name, tmp)
            golden = HERE / "golden" / f"{name}.momd"
            made = Path(tmp) / f"{name}.momd"
            self.assertEqual(sorted(p.name for p in made.iterdir()),
                             sorted(p.name for p in golden.iterdir()))
            for want in sorted(golden.iterdir()):
                got = (made / want.name).read_bytes()
                if want.name in by_value:
                    self.assertEqual(plistlib.loads(got), plistlib.loads(want.read_bytes()), want.name)
                else:
                    self.assertEqual(got, want.read_bytes(), f"{name}/{want.name}")
            lines = [ln.replace(str(HERE / "src"), "SRC") for ln in done.stderr.splitlines()]
            expected = (HERE / "golden" / f"{name}.stderr").read_text().splitlines()
            self.assertEqual(sorted(lines), sorted(expected))

    def test_q(self):
        self.check("Q")

    def test_f(self):
        self.check("F")

    def test_p2(self):
        self.check("P2")

    def test_three_versions(self):
        self.check("M", by_value=("VersionInfo.plist",))


class Units(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.m = load_tool()

    def test_cf_string_hash(self):
        # values -[NSString hash] returns on macOS 15
        for text, value in [("a", 1062), ("Gallery", 3687826519955627607),
                            ("NSEntityName", 9667198172872875179),
                            ("NotificationSessionInfo", 13914392696570470766)]:
            self.assertEqual(self.m.cf_string_hash(text), value, text)

    def test_dictionary_order_follows_foundation(self):
        names = sorted(["Crop", "Gallery", "GalleryGrade", "GalleryPeriod", "GalleryTeacher",
                        "LocalImage", "NotificationSessionInfo", "Student", "User"])
        # NSMutableDictionary after nine inserts, as NSDictionary.allKeys lists them
        self.assertEqual(self.m.ns_mutable_order(names),
                         ["GalleryPeriod", "Gallery", "LocalImage", "GalleryGrade", "Student",
                          "Crop", "User", "GalleryTeacher", "NotificationSessionInfo"])
        # an NSDictionary built from those in one go
        self.assertEqual(self.m.ns_immutable_order(names),
                         ["GalleryPeriod", "LocalImage", "NotificationSessionInfo", "GalleryGrade",
                          "Student", "Crop", "User", "GalleryTeacher", "Gallery"])

    def test_checksum_is_sha256_of_sorted_entity_hashes(self):
        import base64
        import hashlib
        name, models, cur = self.m.load_input(str(HERE / "src" / "Q.xcdatamodeld"))
        hashes = self.m.plist_hashes(models[0])
        digest = hashlib.sha256(b"".join(hashes[k] for k in sorted(hashes))).digest()
        self.assertEqual(self.m.model_checksum(models[0]), base64.b64encode(digest).decode())

    def test_xcode_27_stamp_follows_the_sdk(self):
        with tempfile.TemporaryDirectory() as tmp:
            compile_model("Q", tmp, SDK.replace("26.5", "27.0"))
            arch = plistlib.loads((Path(tmp) / "Q.momd/Q.mom").read_bytes())
            root = arch["$objects"][arch["$top"]["root"].data]
            self.assertEqual((root["CDMCompilerToolVersion"], root["CDMCompilerXcodeVersion"]),
                             (25249.0, 270000))


if __name__ == "__main__":
    unittest.main()
