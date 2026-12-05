"""tools/mapc against Apple's mapc (Xcode 26.6).

tests/mapc/golden holds what Apple's mapc wrote, `xcrun mapc <in> <out>.cdm`, for:
  * the mapping models in tests/mapc/src (the PhotoDay Capture app's: entities renamed, a source key
    path and mapping chosen in the editor, stored value expressions, migration policy classes,
    entities copied, transformed and given new properties);
  * probes edited from MigrateV1toV2 by `make_probe` below (Apple's mapc compiled the same edits):
    an Add mapping (no source entity), a relationship mapping saved without an expression, a
    mapping order that is not the file's, a policy class name without a module, and a Remove
    mapping whose attribute mappings name properties the destination does not have (an error);
  * tests/mapc/probes: 90 mapping models between the models in tests/mapc/models, written by
    Xcode's own mapping model classes on a Mac (probes/regenerate.sh), each with Apple's output.
Every .cdm must come out byte for byte the same, and so must the diagnostics.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / "tools/mapc"
HERE = Path(__file__).resolve().parent / "mapc"
sys.path.insert(0, str(HERE / "probes"))
import pack as probe_pack  # noqa: E402


def _edit_object(text, oid, fn):
    pat = re.compile(r'(<object type="[A-Z]+" id="%s">)(.*?)(</object>)' % oid, re.S)
    return pat.sub(lambda m: m.group(1) + fn(m.group(2)) + m.group(3), text, count=1)


def make_probe(name, text):
    """The xcmapping.xml of probe `name`, edited from MigrateV1toV2's."""
    crop = re.search(r'<object type="XDDEVENTITYMAPPING" id="(z\d+)">(?:(?!</object>).)*?'
                     r'name="sourcename" type="string">Crop<', text, re.S).group(1)
    if name == "p_dotpolicy":
        return text.replace(">Capture.StudentMigrationV1V2<", ">.StudentMigrationV1V2<")
    if name == "p_noauto":
        rel = re.search(r'<object type="XDDEVRELATIONSHIPMAPPING" id="(z\d+)">(?:(?!</object>).)*?'
                        r'name="name" type="string">galleryAsLocal<', text, re.S).group(1)
        return _edit_object(text, rel, lambda b: b.replace('name="autogenerateexpression" type="bool">1<',
                                                           'name="autogenerateexpression" type="bool">0<'))
    if name == "p_add":
        return _edit_object(text, crop, lambda b: re.sub(
            r'\s*<attribute name="sourcename" type="string">Crop</attribute>', "", b))
    if name == "p_remove":
        return _edit_object(text, crop, lambda b: re.sub(
            r'\s*<attribute name="destinationname" type="string">Crop</attribute>', "", b))
    if name == "p_order":
        return _edit_object(text, crop, lambda b: re.sub(
            r'name="mappingnumber" type="int16">\d+<', 'name="mappingnumber" type="int16">9<', b))
    raise KeyError(name)


def run_mapc(src, out, cwd):
    return subprocess.run([sys.executable, str(TOOL), src, out], cwd=cwd, capture_output=True, text=True)


class Models(unittest.TestCase):
    def test_capture_models(self):
        names = sorted(p.name[:-len(".xcmappingmodel")] for p in (HERE / "src").iterdir())
        self.assertEqual(len(names), 3)
        with tempfile.TemporaryDirectory() as tmp:
            for n in names:
                with self.subTest(model=n):
                    out = Path(tmp) / f"{n}.cdm"
                    r = run_mapc(str(HERE / "src" / f"{n}.xcmappingmodel"), str(out), tmp)
                    self.assertEqual((r.returncode, r.stdout, r.stderr), (0, "", ""))
                    self.assertEqual(out.read_bytes(), (HERE / "golden" / f"{n}.cdm").read_bytes())


class Probes(unittest.TestCase):
    def test_probes(self):
        base = (HERE / "src/MigrateV1toV2.xcmappingmodel/xcmapping.xml").read_text()
        golden = HERE / "golden/probes"
        with tempfile.TemporaryDirectory() as tmp:
            for name in ("p_add", "p_noauto", "p_order", "p_dotpolicy", "p_remove"):
                with self.subTest(probe=name):
                    d = Path(tmp) / f"{name}.xcmappingmodel"
                    d.mkdir()
                    (d / "xcmapping.xml").write_text(make_probe(name, base))
                    out = Path(tmp) / "OUT.cdm"
                    if out.exists():
                        out.unlink()
                    r = run_mapc(f"{name}.xcmappingmodel", "OUT.cdm", tmp)
                    want_err = golden / f"{name}.stderr"
                    want_out = golden / f"{name}.stdout"
                    self.assertEqual(r.stderr, want_err.read_text() if want_err.exists() else "")
                    self.assertEqual(r.stdout, want_out.read_text() if want_out.exists() else "")
                    cdm = golden / f"{name}.cdm"
                    if cdm.exists():
                        self.assertEqual(r.returncode, 0)
                        self.assertEqual(out.read_bytes(), cdm.read_bytes())
                    else:
                        self.assertEqual(r.returncode, 1)
                        self.assertFalse(out.exists())

    def test_apple_probes(self):
        """tests/mapc/probes: mapping models Xcode's own classes wrote (probes/regenerate.sh), with
        what Apple's mapc made of each: the .cdm (when it wrote one), stdout, stderr, exit code."""
        probes = HERE / "probes"
        names = sorted(p.name for p in probes.iterdir() if (p / "xcmapping.xml.gz").exists())
        self.assertEqual(len(names), 90)
        for name in names:
            d = probes / name
            with self.subTest(probe=name), tempfile.TemporaryDirectory() as tmp:
                src = Path(tmp) / f"{name}.xcmappingmodel"
                src.mkdir()
                (src / "xcmapping.xml").write_text(probe_pack.unpack((d / "xcmapping.xml.gz").read_bytes()))
                r = run_mapc(src.name, f"{name}.cdm", tmp)
                self.assertEqual((r.returncode, r.stdout, r.stderr),
                                 (int((d / "apple.rc").read_text()), (d / "apple.stdout").read_text(),
                                  (d / "apple.stderr").read_text()))
                out = Path(tmp) / f"{name}.cdm"
                if (d / "apple.cdm").exists():
                    self.assertEqual(out.read_bytes(), (d / "apple.cdm").read_bytes())
                else:
                    self.assertFalse(out.exists())

    def test_no_warnings_flag(self):
        base = (HERE / "src/MigrateV1toV2.xcmappingmodel/xcmapping.xml").read_text()
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp) / "p_noauto.xcmappingmodel"
            d.mkdir()
            (d / "xcmapping.xml").write_text(make_probe("p_noauto", base))
            r = subprocess.run([sys.executable, str(TOOL), "--mapc-no-warnings", "--module", "Foo",
                                "--sdkroot", "/x", "--iphoneos-deployment-target", "16.6",
                                str(d), str(Path(tmp) / "o.cdm")], capture_output=True, text=True)
            self.assertEqual((r.returncode, r.stdout, r.stderr), (0, "", ""))
            self.assertEqual((Path(tmp) / "o.cdm").read_bytes(), (HERE / "golden/probes/p_noauto.cdm").read_bytes())


if __name__ == "__main__":
    unittest.main()
