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
tools/momc. tools/omo_decode.py reads them and writes the three string/blob pools, which
OmoPools checks against Apple's files (golden/omo).
"""
import importlib.machinery
import importlib.util
import json
import os
import plistlib
import re
import shutil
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


# Apple's momc orders the versions of a model by the absolute path of the source, so the files it wrote
# can only be reproduced with the path it was given (MOMC_VERSION_PATH).
APPLE_PATHS = {"M": "/Users/isaacpaul/pd-compare/momd/cm_M/M.xcdatamodeld"}


def compile_model(name, out, sdk=SDK, order=None):
    src = HERE / "src" / f"{name}.xcdatamodeld"
    cmd = [sys.executable, str(TOOL), f"--sdkroot={sdk}", "--iphoneos-deployment-target", "16.6",
           "--module", "Probe"]
    if order is not None:
        order_file = Path(str(out) + ".order.json")
        order_file.write_text(json.dumps(order))
        cmd += ["--omo-order", str(order_file)]
    env = dict(os.environ)
    if name in APPLE_PATHS:
        env["MOMC_VERSION_PATH"] = APPLE_PATHS[name]
    return subprocess.run(cmd + [str(src), str(out)], capture_output=True, text=True, check=True, env=env)


class Golden(unittest.TestCase):
    def check(self, name, by_value=()):
        with tempfile.TemporaryDirectory() as tmp:
            golden = HERE / "golden" / f"{name}.momd"
            # an .omo orders two arrays by object address (nondeterministic in Apple's momc): pass
            # the golden's order in so the files can be compared
            omos = sorted(golden.glob("*.omo"))
            done = compile_model(name, tmp, order=load_omo().read_orders(omos[0].read_bytes()) if omos else None)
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
            self.assertEqual(lines, expected)

    def test_q(self):
        self.check("Q")

    def test_f(self):
        self.check("F")

    def test_p2(self):
        self.check("P2")

    def test_three_versions(self):
        self.check("M")


class Versions(unittest.TestCase):
    """The order of a model's versions. Apple's momc lists the .xcdatamodeld (in APFS order), stores each
    version in an NSMutableDictionary under the absolute path of its .xcdatamodel, and walks allKeys: that
    order is the order of the checksum notes on stderr and of the keys of VersionInfo.plist. Whether the two
    copies of a version name are one object depends on the name (a tagged pointer or not). V (19 versions),
    Capture QR-Dev (5) and M (3) are Apple's files; versions.json lists 129 two- and three-version probes
    with the SHA-256 prefix of Apple's VersionInfo.plist and the order of its notes."""

    def run_momc(self, src, path, tmp):
        out = Path(tmp) / "out"
        out.mkdir()
        done = subprocess.run([sys.executable, str(TOOL), "--sdkroot=" + SDK, "--iphoneos-deployment-target", "16.6",
                               "--module", "Probe", str(src), str(out)], capture_output=True, text=True,
                              check=True, env=dict(os.environ, MOMC_VERSION_PATH=path))
        return done, out

    def test_oracles_byte_for_byte(self):
        for name, src, path in (("V", "V", "/Users/isaacpaul/pd-compare/momd/cm_V/V.xcdatamodeld"),
                                ("CaptureQR", "CaptureQR", "/Users/isaacpaul/pd-compare/momd/cm_cap_qr/Capture.xcdatamodeld")):
            with tempfile.TemporaryDirectory() as tmp:
                done, out = self.run_momc(HERE / "src" / f"{src}.xcdatamodeld", path, tmp)
                made = next(out.iterdir())
                self.assertEqual((made / "VersionInfo.plist").read_bytes(),
                                 (HERE / "golden" / "versions" / f"{name}.plist").read_bytes(), name)
                want = (HERE / "golden" / "versions" / f"{name}.stderr").read_text().replace("@SRC@", path)
                got = done.stderr.replace(str(HERE / "src" / f"{src}.xcdatamodeld"), path)
                self.assertEqual(got, want, name)

    def test_probe_versions(self):
        import hashlib
        from xml.sax.saxutils import escape
        header = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<model type="com.apple.IDECoreDataModeler.DataModel" '
                  'documentVersion="1.0" lastSavedToolsVersion="22522" systemVersion="23A344" minimumToolsVersion="Automatic" '
                  'sourceLanguage="Swift" userDefinedModelVersionIdentifier="">\n')
        for e in json.loads((HERE / "golden" / "versions.json").read_text()):
            with tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp) / "m.xcdatamodeld"
                for k, v in enumerate(e["versions"]):
                    (root / f"{v}.xcdatamodel").mkdir(parents=True)
                    attrs = '        <attribute name="a" optional="YES" attributeType="String"/>\n'
                    if k:
                        attrs += f'        <attribute name="b{k}" optional="YES" attributeType="String"/>\n'
                    (root / f"{v}.xcdatamodel" / "contents").write_text(
                        header + '    <entity name="E" representedClassName="E" syncable="YES" codeGenerationType="class">\n'
                        + attrs + "    </entity>\n</model>\n")
                (root / ".xccurrentversion").write_text(
                    '<?xml version="1.0" encoding="UTF-8"?>\n<plist version="1.0"><dict><key>_XCCurrentVersionName</key>'
                    f"<string>{escape(e['current'])}.xcdatamodel</string></dict></plist>\n")
                done, out = self.run_momc(root, e["path"], tmp)
                plist = (out / "m.momd" / "VersionInfo.plist").read_bytes()
                self.assertEqual(hashlib.sha256(plist).hexdigest()[:16], e["sha"], e["name"])
                notes = [ln.split(".xcdatamodel: note")[0] for ln in done.stderr.splitlines()]
                self.assertEqual(notes, e["notes"], e["name"])

    def test_apfs_listing_order(self):
        m = load_tool()
        # listing of one directory on the Mac that ran Apple's momc (ls -f)
        self.assertEqual(m.apfs_directory_order(["B.xcdatamodel", "A.xcdatamodel"]), ["A.xcdatamodel", "B.xcdatamodel"])
        self.assertEqual(m.apfs_directory_order(["abc.xcdatamodel", "ab.xcdatamodel"]),
                         ["abc.xcdatamodel", "ab.xcdatamodel"])


class OmoWriter(unittest.TestCase):
    """tools/momc writes <current version>.omo for models whose layout was matched against Apple's
    file (tools/omo_write.py); Apple's own files are the goldens."""

    CASES = [  # (source, current version, golden, --module)
        ("RKSearch", "RKSearchExampleModel", "RKSearch.omo", "Probe"),
        ("CaptureQR", "CapV3", "CaptureQR-CapV3.omo", "Capture_QR_Dev"),
        ("probe-p6", "p6", "probe-p6.omo", "Probe"),       # two entities, one attribute each
        ("probe-l10", "l10", "probe-l10.omo", "Probe"),    # ordered to-many with a to-one inverse
        ("probe-l12", "l12", "probe-l12.omo", "Probe"),    # attributes and a to-one pair
        ("probe-sc1", "sc1", "probe-sc1.omo", "Probe"),    # scalar default
        ("probe-sc6", "sc6", "probe-sc6.omo", "Probe"),    # string default
        ("probe-d6", "d6", "probe-d6.omo", "Probe"),       # five and three attributes
        ("probe-dd03", "dd03", "probe-dd03.omo", "M"),     # Decimal default -0
        ("probe-dd05", "dd05", "probe-dd05.omo", "M"),     # Decimal default 00
        ("probe-dd13", "dd13", "probe-dd13.omo", "M"),     # Decimal default .5
    ]

    # Subentity models: Apple's file orders two arrays by object address (a different order on
    # each run), so the order is read out of the golden and passed in with --omo-order.
    ORDERED = [
        ("StudioApp", "StudioApp", "StudioApp.omo", "Dashboard"),   # three levels, external binary data
        ("probe-h1", "h1", "probe-h1.omo", "Probe"),                # one subentity
        ("probe-h2", "h2", "probe-h2.omo", "Probe"),                # a chain of three
        ("probe-h3", "h3", "probe-h3.omo", "Probe"),                # abstract parent, two children
        ("probe-h4", "h4", "probe-h4.omo", "Probe"),                # relationship to an entity with a subentity
        ("probe-h5", "h5", "probe-h5.omo", "Probe"),                # relationship declared by a subentity
        ("probe-h6", "h6", "probe-h6.omo", "Probe"),                # two levels, two branches
        ("probe-h7", "h7", "probe-h7.omo", "Probe"),                # parent sorted after its children
        ("probe-h8", "h8", "probe-h8.omo", "Probe"),                # abstract entity alone
        ("probe-h9", "h9", "probe-h9.omo", "Probe"),                # unidirectional to-many
        ("F", "F", "F.omo", "Probe"),                               # fetch requests, configurations, indexes, constraints,
                                                                    # Decimal/UUID/URI/Transformable, external data, a subentity
        ("Q", "Q", "Q.omo", "Probe"),                               # four hierarchies, constraints, modifiers, transient
        ("P2", "P2", "P2.omo", "Probe"),                            # 59 entities: userInfo, cloud encryption, transient relationship ...
    ] + [(f"probe-{n}", n, f"probe-{n}.omo", "Probe") for n in (
        "a_dec2", "a_tf3", "a_cloud", "a_pres", "a_spot", "a_vhm", "a_tr2", "a_ui", "e_vhm", "e_ui2", "r_ui",
        "x2", "x3", "x7", "u4", "u5", "ux", "f3", "f9", "fa", "c5", "c6",
        "m1", "m2", "m3", "m4", "m5", "m6", "m8", "m9", "m10", "m11", "m12", "dt3", "dt10",
        # indexed attributes, validation, custom classes, predicates
        "i1", "i2", "i3", "i4", "i5", "i6", "i7", "v1", "v2", "v3", "v4", "v5", "v6", "v7", "v9", "v10", "v12",
        "w1", "w2", "w3", "w4", "w5", "w6", "w7", "w8", "w11", "w12", "w13", "cc1", "cc2", "cc4", "cc7",
        "y1", "y2", "y3", "y4", "y5", "y6", "y11", "y12", "y13", "y17", "y18", "y25",
        # derived attributes and fetched properties
        "e1", "e2", "e3", "e5", "e6", "e7", "e9", "e10", "e12", "f1", "f2", "f3", "f4", "f6",
        "g1", "g2", "g3", "g4", "g5")]

    def compile(self, src, tmp, module, order=None):
        cmd = [sys.executable, str(TOOL), "--sdkroot=" + SDK, "--iphoneos-deployment-target", "16.6",
               "--module", module]
        if order is not None:
            order_file = Path(tmp) / "order.json"
            order_file.write_text(json.dumps(order))
            cmd += ["--omo-order", str(order_file)]
        out = Path(tmp) / "out"
        out.mkdir()
        subprocess.run(cmd + [str(HERE / "src" / f"{src}.xcdatamodeld"), str(out)],
                       capture_output=True, text=True, check=True)
        return out

    def test_byte_for_byte(self):
        for src, cur, golden, module in self.CASES:
            with tempfile.TemporaryDirectory() as tmp:
                out = self.compile(src, tmp, module)
                got = (out / f"{src}.momd" / f"{cur}.omo").read_bytes()
                self.assertEqual(got, (HERE / "golden" / "omo" / golden).read_bytes(), src)

    def test_byte_for_byte_with_apples_address_order(self):
        omo = load_omo()
        for src, cur, golden, module in self.ORDERED:
            want = (HERE / "golden" / "omo" / golden).read_bytes()
            with tempfile.TemporaryDirectory() as tmp:
                out = self.compile(src, tmp, module, omo.read_orders(want))
                self.assertEqual((out / f"{src}.momd" / f"{cur}.omo").read_bytes(), want, src)

    def test_default_order_is_deterministic_and_complete(self):
        # without an order the arrays are sorted by name; the file differs from Apple's only there
        omo = load_omo()
        want = (HERE / "golden" / "omo" / "StudioApp.omo").read_bytes()
        runs = []
        for _ in range(2):
            with tempfile.TemporaryDirectory() as tmp:
                out = self.compile("StudioApp", tmp, "Dashboard")
                runs.append((out / "StudioApp.momd" / "StudioApp.omo").read_bytes())
        self.assertEqual(runs[0], runs[1])
        self.assertEqual(len(runs[0]), len(want))
        self.assertEqual(omo.read_orders(runs[0])["flattened"]["OrderBase"],
                         ["Order", "OrderBase", "OrderLite", "OrderReport"])
        self.assertEqual(omo.read_orders(runs[0])["flattened"]["OrderLite"], ["Order", "OrderLite"])

    def test_composite_attribute_gets_no_omo(self):
        # Core Data cannot optimize a composite attribute: the .mom is written, the .omo is not, and
        # momc says so on stderr (without a newline, as Apple's does)
        for n in ("co1", "co2"):
            with tempfile.TemporaryDirectory() as tmp:
                out = Path(tmp) / "out"
                out.mkdir()
                done = subprocess.run([sys.executable, str(TOOL), "--sdkroot=" + SDK, "--iphoneos-deployment-target",
                                       "16.6", "--module", "Probe", str(HERE / "src" / f"probe-{n}.xcdatamodeld"),
                                       str(out)], capture_output=True, text=True, check=True)
                self.assertEqual(done.stderr, (HERE / "golden" / "mom" / f"probe-{n}.stderr").read_text(), n)
                self.assertEqual(sorted(p.name for p in (out / f"probe-{n}.momd").iterdir()),
                                 sorted([f"{n}.mom", "VersionInfo.plist"]))


class MomProbes(unittest.TestCase):
    """The .mom of probe models against Apple's: indexed attributes (the implicit by<Name>Index fetch index),
    validation (minValue, maxValue, regular expression, length, date range), a custom class on any attribute,
    the predicate forms of a fetch request (BEGINSWITH, LIKE, IN, BETWEEN, nil, TRUEPREDICATE, [cd] options),
    and a version modifier next to a renaming identifier."""

    NAMES = ("e1", "e2", "e3", "e5", "e6", "e7", "e9", "e10", "e12", "f1", "f2", "f3", "f4", "f6", "g1", "g2",
             "g3", "g4", "g5", "co1", "co2", "i1", "i2", "i3", "i4", "i5", "i6", "i7", "v1", "v2", "v3", "v4", "v5", "v6", "v7", "v9", "v10", "v12",
             "w1", "w2", "w3", "w4", "w5", "w6", "w7", "w8", "w11", "w12", "w13", "cc1", "cc2", "cc4", "cc7",
             "y1", "y2", "y3", "y4", "y5", "y6", "y11", "y12", "y13", "y17", "y18", "y25", "m1", "dfp00",
             "n3Z", "fa", "c6", "x4", "a_dec3", "dd00", "dd01", "dd02", "dd03", "dd04", "dd05", "dd06", "dd07",
             "dd08", "dd09", "dd10", "dd11", "dd12", "dd13")

    def test_mom_byte_for_byte(self):
        for n in self.NAMES:
            with tempfile.TemporaryDirectory() as tmp:
                out = Path(tmp) / "out"
                out.mkdir()
                subprocess.run([sys.executable, str(TOOL), "--sdkroot=" + SDK, "--iphoneos-deployment-target", "16.6",
                                "--module", "Probe", str(HERE / "src" / f"probe-{n}.xcdatamodeld"), str(out)],
                               capture_output=True, text=True, check=True)
                self.assertEqual((out / f"probe-{n}.momd" / f"{n}.mom").read_bytes(),
                                 (HERE / "golden" / "mom" / f"probe-{n}.mom").read_bytes(), n)

    def test_unparsable_predicate_fails_like_cdtool(self):
        for n in ("y20", "y21", "y22", "e11", "dz"):
            with tempfile.TemporaryDirectory() as tmp:
                out = Path(tmp) / "out"
                out.mkdir()
                src = HERE / "src" / f"probe-{n}.xcdatamodeld"
                done = subprocess.run([sys.executable, str(TOOL), "--sdkroot=" + SDK, "--iphoneos-deployment-target",
                                       "16.6", "--module", "Probe", str(src), str(out)],
                                      capture_output=True, text=True)
                self.assertEqual(done.returncode, 1)
                want = (HERE / "golden" / "mom" / f"probe-{n}.err").read_text().replace("@SRC@", str(HERE / "src"))
                self.assertEqual(done.stderr, want, n)
                self.assertEqual(list((out / f"probe-{n}.momd").iterdir()), [])

    COMPOSITES = ("k5", "k6", "k7", "k8", "k9", "k10", "k11", "k12")

    def test_composite_attributes_with_elements(self):
        """<composite name=..> elements and composite="Name" on an attribute (iOS 17 and later). Apple writes the
        .mom and VersionInfo.plist but no .omo (Core Data cannot optimize a composite attribute)."""
        for n in self.COMPOSITES:
            with tempfile.TemporaryDirectory() as tmp:
                out = Path(tmp) / "out"
                out.mkdir()
                done = subprocess.run([sys.executable, str(TOOL), "--sdkroot=" + SDK, "--iphoneos-deployment-target",
                                       "17.0", "--module", "M", str(HERE / "src" / f"probe-{n}.xcdatamodeld"), str(out)],
                                      capture_output=True, text=True, check=True)
                momd = out / f"probe-{n}.momd"
                self.assertEqual((momd / f"{n}.mom").read_bytes(),
                                 (HERE / "golden" / "mom" / f"probe-{n}.mom").read_bytes(), n)
                self.assertEqual((momd / "VersionInfo.plist").read_bytes(),
                                 (HERE / "golden" / "mom" / f"probe-{n}.plist").read_bytes(), n)
                self.assertEqual(done.stderr, (HERE / "golden" / "mom" / f"probe-{n}.stderr").read_text(), n)
                self.assertEqual(sorted(p.name for p in momd.iterdir()), ["VersionInfo.plist", f"{n}.mom"], n)

    def test_composite_attributes_need_ios_17(self):
        for n in ("k1", "k4"):
            with tempfile.TemporaryDirectory() as tmp:
                out = Path(tmp) / "out"
                out.mkdir()
                src = HERE / "src" / f"probe-{n}.xcdatamodeld"
                done = subprocess.run([sys.executable, str(TOOL), "--sdkroot=" + SDK, "--iphoneos-deployment-target",
                                       "16.6", "--module", "M", str(src), str(out)], capture_output=True, text=True)
                self.assertEqual(done.returncode, 1)
                want = (HERE / "golden" / "mom" / f"probe-{n}.err").read_text().replace("@SRC@", str(HERE / "src"))
                self.assertEqual(done.stderr, want, n)


class AuditGoldens(unittest.TestCase):
    """Probes from the audit (golden/audit/<case>/in, and what Apple's momc wrote in apple/): old tools
    versions and feature gates, legacy compound indexes, partial indexes, fetch request options, the
    spotlight expression, same-named relationships of sibling entities, self-inverse relationships."""

    def test_cases(self):
        import re
        cases = sorted((HERE / "golden" / "audit").iterdir())
        self.assertTrue(cases)
        for case in cases:
            with self.subTest(case=case.name), tempfile.TemporaryDirectory() as tmp:
                src = next((case / "in").iterdir())
                golden = next((case / "apple").glob("*.momd"))
                deploy = (case / "apple" / "deploy")
                cmd = [sys.executable, str(TOOL), f"--sdkroot={SDK}", "--iphoneos-deployment-target",
                       deploy.read_text() if deploy.exists() else "16.6", "--module", "M"]
                omos = sorted(golden.glob("*.omo"))
                if omos:
                    order = Path(tmp) / "order.json"
                    order.write_text(json.dumps(load_omo().read_orders(omos[0].read_bytes())))
                    cmd += ["--omo-order", str(order)]
                out = Path(tmp) / "out"
                out.mkdir()
                done = subprocess.run(cmd + [str(src), str(out)], capture_output=True, text=True)
                norm = lambda t: re.sub(r"\S*\.xcdatamodeld/", "", t)
                self.assertEqual(done.returncode, int((case / "apple" / "apple.rc").read_text()), case.name)
                # ours-no-omo: Apple's .omo holds non-ASCII names cut off (a Mac load of it gives entities named
                # "P" or "EF", a failing store or a crash), so momc leaves the .omo out and says so (deliberate)
                no_omo = (case / "apple" / "ours-no-omo").exists()
                stderr = norm(done.stderr)
                if no_omo:
                    stderr = "".join(ln for ln in stderr.splitlines(True) if "no optimized model" not in ln)
                self.assertEqual(stderr, norm((case / "apple" / "apple.stderr").read_text()), case.name)
                made = out / golden.name
                expected = [p for p in golden.iterdir() if not (no_omo and p.suffix == ".omo")]
                self.assertEqual(sorted(p.name for p in made.iterdir()), sorted(p.name for p in expected))
                for want in expected:
                    self.assertEqual((made / want.name).read_bytes(), want.read_bytes(), f"{case.name}/{want.name}")


class Predicates(unittest.TestCase):
    """The NSPredicate format grammar, against Apple's momc. golden/predicates.json lists fetch request
    predicate strings (a model of one entity E with String a and b, Integer 32 n, Date d, Boolean f and a
    to-many kids / to-one up relationship to itself) with what Apple did: the first 16 hex digits of the
    SHA-256 of the .mom it wrote, or the failure reason cdtool printed. Covers ANY/ALL/SOME/NONE, the
    [cdnl] options, IN and BETWEEN, {aggregates}, SUBQUERY, FUNCTION, CAST, the named functions, arithmetic
    and bit operators, key paths with @operators and [index], $variables, string escapes and number forms.
    `unsupported` are strings Apple accepts that tools/momc refuses on purpose (deliberate differences):
    Apple silently writes something lossy, wrong or dependent on the build machine for them (a date string in
    a CAST that Foundation reads in the host time zone or turns into nil; a negative literal below Int64 or a
    CAST to a number that overflows Int64, which Apple wraps or rounds; negative zero; exponent-only numbers)."""

    CONTENTS = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
                '<model type="com.apple.IDECoreDataModeler.DataModel" documentVersion="1.0" lastSavedToolsVersion="22522" '
                'systemVersion="23A344" minimumToolsVersion="Automatic" sourceLanguage="Swift" userDefinedModelVersionIdentifier="">\n'
                '    <entity name="E" representedClassName="E" syncable="YES" codeGenerationType="class">\n'
                '        <attribute name="a" optional="YES" attributeType="String"/>\n'
                '        <attribute name="b" optional="YES" attributeType="String"/>\n'
                '        <attribute name="n" optional="YES" attributeType="Integer 32"/>\n'
                '        <attribute name="d" optional="YES" attributeType="Date" usesScalarValueType="NO"/>\n'
                '        <attribute name="f" optional="YES" attributeType="Boolean" usesScalarValueType="NO"/>\n'
                '        <relationship name="kids" toMany="YES" deletionRule="Nullify" destinationEntity="E" inverseName="up" inverseEntity="E"/>\n'
                '        <relationship name="up" optional="YES" maxCount="1" deletionRule="Nullify" destinationEntity="E" inverseName="kids" inverseEntity="E"/>\n'
                '    </entity>\n'
                '    <fetchRequest name="q" entity="E" predicateString="%s"/>\n'
                '</model>\n')
    OPTS = {"action": "compile", "module": "M", "swift_version": "", "dry_run": False, "no_warnings": False,
            "sdkroot": "", "deployment_target": "16.6"}

    @classmethod
    def setUpClass(cls):
        cls.m = load_tool()
        cls.corpus = json.loads((HERE / "golden" / "predicates.json").read_text())
        cls.tmp = tempfile.TemporaryDirectory()

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def build(self, pred):
        from xml.sax.saxutils import escape
        root = Path(self.tmp.name) / "p.xcdatamodeld"
        (root / "p.xcdatamodel").mkdir(parents=True, exist_ok=True)
        (root / "p.xcdatamodel" / "contents").write_text(
            self.CONTENTS % escape(pred, {'"': "&quot;", "\n": "&#10;", "\t": "&#9;", "\r": "&#13;"}))
        (root / ".xccurrentversion").write_text(
            '<?xml version="1.0" encoding="UTF-8"?>\n<plist version="1.0"><dict><key>_XCCurrentVersionName</key>'
            "<string>p.xcdatamodel</string></dict></plist>\n")
        name, models, cur = self.m.load_input(str(root))
        return self.m.build_mom_data(models[0], self.OPTS)

    def test_predicates_match_apple(self):
        import hashlib
        for pred, want in self.corpus["entries"]:
            try:
                got = {"sha": hashlib.sha256(self.build(pred)).hexdigest()[:16]}
            except self.m.PredicateError as err:
                got = {"reason": err.reason}
            self.assertEqual(got, want, pred)

    def test_unsupported_predicates_are_refused(self):
        for pred in self.corpus["unsupported"]:
            with self.assertRaises(self.m.PredicateUnsupported, msg=pred) as ctx:
                self.build(pred)
            err = ctx.exception
            self.assertEqual(err.predicate, pred)        # the message names the predicate,
            self.assertTrue(err.reason and err.fix, pred)  # says why, and says how to fix it

    def test_refusal_message(self):
        """What a user sees: the predicate, the reason and the fix, and no model written."""
        cases = {"CAST('Jan 1 2001', 'NSDate') == d": ("time zone", "ISO string with an explicit offset"),
                 "n > -9223372036854775809": ("below Int64", "fits in Int64"),
                 "CAST('12345678901234567890', 'NSNumber') == n": ("overflows Int64", "fits in Int64")}
        for pred, (why, fix) in cases.items():
            with tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp) / "p.xcdatamodeld"
                (root / "p.xcdatamodel").mkdir(parents=True)
                from xml.sax.saxutils import escape
                (root / "p.xcdatamodel" / "contents").write_text(self.CONTENTS % escape(pred, {'"': "&quot;"}))
                (root / ".xccurrentversion").write_text(
                    '<?xml version="1.0" encoding="UTF-8"?>\n<plist version="1.0"><dict><key>_XCCurrentVersionName</key>'
                    "<string>p.xcdatamodel</string></dict></plist>\n")
                out = Path(tmp) / "out"
                out.mkdir()
                done = subprocess.run([sys.executable, str(TOOL), "--sdkroot=" + SDK, "--iphoneos-deployment-target",
                                       "16.6", "--module", "M", str(root), str(out)], capture_output=True, text=True)
                self.assertEqual(done.returncode, 1)
                self.assertIn(f'the predicate "{pred}" is valid for Apple\'s momc, but momc refuses it', done.stderr)
                self.assertIn(why, done.stderr)
                self.assertIn("Fix: ", done.stderr)
                self.assertIn(fix, done.stderr)
                self.assertEqual(list((out / "p.momd").iterdir()), [])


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


def load_omo():
    loader = importlib.machinery.SourceFileLoader("omo_decode", str(ROOT / "tools/omo_decode.py"))
    spec = importlib.util.spec_from_loader("omo_decode", loader)
    mod = importlib.util.module_from_spec(spec)
    loader.exec_module(mod)
    return mod


class OmoPools(unittest.TestCase):
    """What of Apple's .omo ("momv2") is reproduced: the header magic, the UTF-16 and ASCII
    string pools and the blob pool, byte for byte from their contents. The S4, PROP, ENT and
    TAIL sections are not generated (FINDINGS.md entry 71), so no whole .omo is compared."""

    @classmethod
    def setUpClass(cls):
        cls.o = load_omo()
        cls.files = sorted((HERE / "golden" / "omo").glob("*.omo"))

    def test_pools_rebuild_byte_for_byte(self):
        self.assertTrue(self.files)
        for f in self.files:
            d = f.read_bytes()
            bounds = self.o.section_bounds(d)
            for name, parse, build in (("U16", self.o.parse_u16, self.o.build_u16),
                                       ("ASC", self.o.parse_asc, self.o.build_asc),
                                       ("BLOB", self.o.parse_blob, self.o.build_blob)):
                a, b = bounds[name]
                self.assertEqual(build(parse(d), a), d[a:b], f"{f.name} {name}")

    def test_header_counts_match_the_records(self):
        for f in self.files:
            d = f.read_bytes()
            w = self.o.header(d)
            self.assertEqual(len(self.o.ent_records(d)), w[2], f.name)
            self.assertEqual(len(self.o.prop_records(d)), w[4], f.name)
            self.assertEqual(w[5] + w[6] + w[7] + w[9], w[4], f.name)
            self.assertEqual(w[13], len(self.o.parse_blob(d)) + 1, f.name)
            self.assertEqual(w[17], len(self.o.parse_asc(d)), f.name)
            self.assertEqual(w[15], len(self.o.parse_u16(d)), f.name)

    def test_blob_hashes_are_the_entity_and_attribute_version_hashes(self):
        # RKSearch: one entity with five string attributes. Blob 1 is the archive of the
        # model's version identifier, then the entity hash, then each attribute's digest.
        m = load_tool()
        d = (HERE / "golden" / "omo" / "RKSearch.omo").read_bytes()
        blobs = self.o.parse_blob(d)
        name, models, cur = m.load_input(str(HERE / "src" / "RKSearch.xcdatamodeld"))
        ent = models[0].entities[0]
        want = [m.entity_version_hash(models[0], ent)] + [m._attr_digest(a) for a in ent.attrs]
        self.assertEqual(blobs[1:], want)
        arch = plistlib.loads(blobs[0])
        self.assertEqual(arch["$objects"], ["$null", ""])


class Diagnostics(unittest.TestCase):
    """stderr, exit status and written files for models Apple's momc 24902 (Xcode 26.6) rejects or warns
    about; every expectation was taken from Apple's output (audit/probes11.py .. probes15.py)."""
    HDR = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<model type="com.apple.IDECoreDataModeler.'
           'DataModel" documentVersion="1.0" lastSavedToolsVersion="22522" systemVersion="23A344" '
           'minimumToolsVersion="Automatic" sourceLanguage="Swift">\n')
    A = '<attribute name="a" optional="YES" attributeType="String"/>'

    def run_model(self, body, target="16.6", flags=()):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "M.xcdatamodeld"
            (root / "A.xcdatamodel").mkdir(parents=True)
            (root / "A.xcdatamodel/contents").write_text(self.HDR + body + "\n</model>\n")
            (root / ".xccurrentversion").write_text(
                '<?xml version="1.0" encoding="UTF-8"?><plist version="1.0"><dict><key>_XCCurrentVersionName</key>'
                '<string>A.xcdatamodel</string></dict></plist>')
            out = Path(tmp) / "out"
            out.mkdir()
            r = subprocess.run([sys.executable, str(TOOL), f"--sdkroot={SDK}", "--iphoneos-deployment-target",
                                target, "--module", "M", *flags, str(root), str(out)], capture_output=True, text=True)
            lines = [l.split("xcdatamodel:", 1)[-1] for l in r.stderr.splitlines() if "version checksum" not in l]
            return r.returncode, lines, sorted(p.name for p in out.rglob("*") if p.is_file())

    def ent(self, body, name="E", extra=""):
        return f'<entity name="{name}" representedClassName="{name}" syncable="YES" {extra}>{body}</entity>'

    def rel(self, extra="", name="r", dest="F", rule="Nullify"):
        return (f'<relationship name="{name}" optional="YES" maxCount="1" deletionRule="{rule}" '
                f'destinationEntity="{dest}" {extra}/>')

    @property
    def F(self):
        return self.ent(self.A, name="F")

    def test_relationship_count_warnings_in_order(self):
        body = self.ent('<relationship name="r" optional="YES" minCount="3" maxCount="5" deletionRule="No Action" '
                        'destinationEntity="F"/>') + self.F
        rc, lines, _ = self.run_model(body)
        self.assertEqual(rc, 0)
        self.assertEqual(lines, [
            "E.r: warning: E.r relationship is to-one, but has a maximum count greater than one [2]",
            "E.r: warning: E.r relationship is to-one, but has a minimum count greater than one [2]",
            "E.r: warning: Setting the No Action Delete Rule on E.r may result in relationships to deleted objects [7]",
            "E.r: warning: E.r should have an inverse [2]"])

    def test_to_many_with_maximum_of_one(self):
        body = self.ent('<relationship name="r" optional="YES" toMany="YES" minCount="2" maxCount="1" '
                        'deletionRule="Nullify" destinationEntity="F"/>') + self.F
        lines = self.run_model(body)[1]
        self.assertEqual(lines[:2], [
            "E.r: warning: E.r relationship is to-many, but has a maximum count of one [2]",
            "E.r: warning: E.r minimum count is greater than maximum count [2]"])

    def test_inverse_is_looked_up_on_the_named_entity_only(self):
        body = (self.ent(self.rel('inverseName="s" inverseEntity="C"', dest="C"), name="E")
                + self.ent(self.rel('inverseName="r" inverseEntity="E"', name="s", dest="E"), name="P")
                + self.ent(self.A, name="C", extra='parentEntity="P"'))
        rc, lines, _ = self.run_model(body)
        self.assertEqual(rc, 0)
        self.assertEqual(lines, [
            "E.r: warning: E.r should have an inverse [2]",
            "P.s: warning: The inverse relationship for P.s does not reciprocate an inverse relationship [2]"])

    def test_suppression_flags(self):
        body = self.ent(self.rel(rule="No Action")) + self.F
        self.assertEqual(len(self.run_model(body)[1]), 2)
        no_inverse = self.run_model(body, flags=["--no-inverse-relationship-warnings"])[1]
        self.assertEqual(len(no_inverse), 1)
        self.assertIn("No Action", no_inverse[0])
        self.assertEqual(self.run_model(body, flags=["--no-delete-rule-warnings"])[1],
                         ["E.r: warning: E.r should have an inverse [2]"])
        self.assertEqual(self.run_model(body, flags=["--no-warnings"])[1], [])

    def test_max_property_count_flag(self):
        body = self.ent("".join(f'<attribute name="p{i}" optional="YES" attributeType="String"/>' for i in range(101)))
        self.assertEqual(self.run_model(body)[1], [
            "E: warning: E has more than 100 properties; consider a more shallow entity hierarchy or "
            "denormalized properties [1]"])
        self.assertEqual(self.run_model(body, flags=["--no-max-property-count-warnings"])[1], [])

    def test_string_bound_wording_and_integer_bounds(self):
        body = self.ent('<attribute name="s" optional="YES" attributeType="String" minValueString="2.5" '
                        'maxValueString="1.5" defaultValueString="ab"/>'
                        '<attribute name="i" optional="YES" attributeType="Integer 32" minValueString="1.9" '
                        'maxValueString="1.1" defaultValueString="1"/>')
        rc, lines, _ = self.run_model(body)
        self.assertEqual(rc, 0)
        self.assertEqual(lines, [
            "E.s: warning: E.s has default string length longer than maximum length [2]",
            "E.s: warning: E.s has minimum length longer than maximum length [2]"])

    def test_composite_errors_follow_the_entities(self):
        comp = ('<composite name="A"><attribute name="x" optional="YES" attributeType="Binary" '
                'allowsExternalBinaryDataStorage="YES"/><attribute name="y" optional="YES"/></composite>'
                '<composite name="R"><attribute name="r" optional="YES" attributeType="Composite" composite="R"/>'
                '</composite>')
        body = self.ent(self.rel(dest="Nope")) + comp
        rc, lines, files = self.run_model(body, target="17.0")
        self.assertEqual((rc, files), (1, []))
        self.assertEqual(lines, [
            "E.r: error: E.r must have a destination entity [2]",
            "E.r: warning: E.r should have an inverse [2]",
            "A.x: error: A.x is using external storage, which is unsupported within a Composite Type. [9]",
            "A.y: error: A.y must have a defined type [2]",
            "A.y: error: A.y has undefined type, which is unsupported within a Composite Type. [9]",
            "R: error: A composite type must not be recursive. [9]",
            "R.r: error: References composite type ‘R’ recursively. [9]"])

    def test_derived_key_paths(self):
        def derived(expr):
            return self.ent(self.A + self.rel('inverseName="p" inverseEntity="F"', name="kid")
                            + f'<attribute name="d" optional="YES" attributeType="String" derived="YES" '
                              f'derivationExpression="{expr}"/>') + self.ent(
                self.A + self.rel('inverseName="kid" inverseEntity="E"', name="p", dest="E"), name="F")
        for expr in ("a", "kid.a", "kid", "kid.a.@sum", "kid.@count", "uppercase:(a)"):
            self.assertEqual(self.run_model(derived(expr))[0], 0, expr)
        missing = "does not refer to a modeled property"
        for expr, why in (("zz", missing), ("a.b", missing), ("kid.zz", missing), ("@count", missing),
                          ("d", "references a derived attribute")):
            rc, lines, files = self.run_model(derived(expr))
            self.assertEqual((rc, files), (1, []), expr)
            self.assertEqual(lines[0], f"E.d: error: E.d key path “{expr}” {why} [2]")
        self.assertEqual(self.run_model(derived(""))[1][0], "E.d: error: E.d must have a derivation expression [2]")

    def test_aborts_with_no_message(self):
        half = self.ent(self.rel('inverseName="s"')) + self.F
        # deliberate difference: Apple aborts (rc 134), momc refuses with a clear error and writes nothing
        self.assertEqual(self.run_model(half), (1, [
            "E.r: error: E.r has inverseName but no inverseEntity (Apple's momc crashes). Fix: set both "
            "inverseName and inverseEntity, or neither. [0]"], []))
        weird = self.ent(self.A, extra='codeGenerationType="weird"')
        self.assertEqual(self.run_model(weird), (1, [
            "E: error: codeGenerationType=\"weird\" of E is not known (Apple's momc crashes). Fix: use class, "
            "category or none. [0]"], []))

    def test_many_to_many_without_reciprocal_fails_in_cdtool(self):
        body = (self.ent('<relationship name="r" optional="YES" toMany="YES" deletionRule="Nullify" '
                         'destinationEntity="F" inverseName="s" inverseEntity="F"/>')
                + self.ent(self.A + '<relationship name="s" optional="YES" toMany="YES" deletionRule="Nullify" '
                                    'destinationEntity="E"/>', name="F"))
        # deliberate difference: Apple's cdtool crashes after writing the .mom; momc refuses, writes nothing
        self.assertEqual(self.run_model(body), (1, [
            "E.r: error: E.r is a to-many relationship whose inverse is a to-many relationship that does not name "
            "it back (Apple's cdtool crashes). Fix: make the two inverses of each other, or drop one inverse. [0]"], []))

    def test_index_errors_follow_their_entity_not_the_model(self):
        bad = '<fetchIndex name="i"><fetchIndexElement property="zz" type="Binary" order="ascending"/></fetchIndex>'
        body = (self.ent(self.A + bad, name="B")
                + self.ent(self.A + self.rel(dest="B"), name="A"))
        rc, lines, _ = self.run_model(body)
        self.assertEqual(rc, 1)
        self.assertEqual(lines, [
            "B|i[0]: error: A fetch index element must specify either a property or an expression. [3]",
            "B|i[0]: error: Expression requires a concrete result type. [3]",
            "A.r: warning: A.r should have an inverse [2]"])

    def test_abstract_warning_comes_before_the_properties(self):
        body = self.ent(self.A + self.rel(dest="E"), extra='isAbstract="YES"')
        self.assertEqual(self.run_model(body)[1], [
            "E: warning: abstract entity E has no children [1]",
            "E.r: warning: E.r should have an inverse [2]"])

    def test_sql_layout_failure_writes_no_omo(self):
        # a to-many without inverse to P, and a to-one on P's subentity: Core Data cannot lay it out
        body = (self.ent(self.rel(dest="P").replace('maxCount="1"', 'toMany="YES"'), name="P")
                + self.ent(self.rel(dest="C", name="x"), name="C", extra='parentEntity="P"'))
        rc, lines, files = self.run_model(body)
        self.assertEqual((rc, files), (0, ["A.mom", "VersionInfo.plist"]))
        self.assertTrue(lines[0].startswith("CoreData: annotation: Unable to generate optimized model (sql model "
                                            "generation failed"), lines[0])
        self.assertIn("name x, isOptional 1, isTransient 0, entity C, renamingIdentifier x", "\n".join(lines))

    def test_derived_variable_key_path_fails_in_cdtool(self):
        body = self.ent(self.A + '<attribute name="d" optional="YES" attributeType="String" derived="YES" '
                                 'derivationExpression="$a"/>')
        # deliberate difference: Apple's cdtool crashes after writing the .mom; momc refuses, writes nothing
        self.assertEqual(self.run_model(body), (1, [
            'E.d: error: the derivation expression "$a" of E.d uses a variable (Apple\'s cdtool crashes). '
            'Fix: use a key path of the entity. [0]'], []))

    def test_composite_declared_twice_adds_its_elements(self):
        body = (self.ent('<attribute name="c" optional="YES" attributeType="Composite" composite="A"/>')
                + '<composite name="A"><attribute name="x" optional="YES" attributeType="String"/></composite>'
                + '<composite name="A"><attribute name="y" optional="YES" attributeType="String"/></composite>')
        rc, lines, files = self.run_model(body, target="17.0")
        self.assertEqual((rc, lines), (0, []))
        self.assertIn("A.mom", files)

    def test_object_id_is_not_an_attribute_type_in_xml(self):
        body = self.ent('<attribute name="o" optional="YES" attributeType="Object ID"/>')
        self.assertEqual(self.run_model(body)[:2], (1, ["E.o: error: E.o must have a defined type [2]"]))

    def test_core_data_uniqueness_error_for_inherited_constraints(self):
        # Apple (Core Data, while it builds the .omo): rc 0 and these lines, for each entity by name
        pair = ('<relationship name="r" optional="YES" toMany="YES" deletionRule="Nullify" destinationEntity="B" '
                'inverseName="s" inverseEntity="B"/>')
        back = ('<relationship name="s" maxCount="1" deletionRule="Nullify" destinationEntity="C" '
                'inverseName="r" inverseEntity="C"/>')
        body = (self.ent(self.A + '<uniquenessConstraints><uniquenessConstraint><constraint value="a"/>'
                         '</uniquenessConstraint></uniquenessConstraints>', name="P")
                + self.ent(pair, name="C", extra='parentEntity="P"') + self.ent(back, name="B"))
        rc, lines, files = self.run_model(body)
        self.assertEqual(rc, 0)
        self.assertEqual(lines[:5], [
            "CoreData: error: Cannot use uniqueness constraints { (", "        (", "        a", "    )", ") } on entity 'C' "
            "due to relationship 'r' having a mandatory to-one inverse relationship 's' and not using a cascade "
            "delete rule on 'r'"])
        self.assertIn("A.omo", files)

    def test_insecure_transformer_warning_for_the_only_version(self):
        body = self.ent('<attribute name="t" optional="YES" attributeType="Transformable"/>')
        self.assertEqual(len(self.run_model(body)[1]), 1)

    def test_spotlight_external_record_file(self):
        body = self.ent('<attribute name="a" optional="YES" attributeType="String" storedInTruthFile="YES"/>')
        self.assertEqual(self.run_model(body)[1], [
            "E.a: warning: E.a is set to be stored using a Spotlight external record file, which is deprecated. "
            "Use Core Spotlight integration instead. [5]"])


from tests.test_momc_codegen import CodegenGoldens  # noqa: E402,F401  (momc --action generate, see that file)


class CommandLine(unittest.TestCase):
    """Command-line behaviour as Apple's momc 24902 shows it (audit/probes_cli*.py)."""
    HDR = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<model type="com.apple.IDECoreDataModeler.DataModel" '
           'documentVersion="1.0" lastSavedToolsVersion="22522" systemVersion="23A344" minimumToolsVersion="Automatic" '
           'sourceLanguage="Swift">\n')
    BODY = ('<entity name="P" representedClassName="P" syncable="YES"><relationship name="r" optional="YES" toMany="YES" '
            'deletionRule="No Action" destinationEntity="P"/><attribute name="d" optional="YES" derived="YES" '
            'derivationExpression="n" attributeType="String"/><attribute name="n" optional="YES" attributeType="String"/>'
            '</entity>')

    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.tmp)
        for name, cur in (("M1", True), ("M2", False)):
            d = Path(self.tmp) / f"{name}.xcdatamodeld"
            for v in ("A", "B"):
                (d / f"{v}.xcdatamodel").mkdir(parents=True)
                (d / f"{v}.xcdatamodel/contents").write_text(self.HDR + self.BODY + "\n</model>\n")
            if cur:
                (d / ".xccurrentversion").write_bytes(plistlib.dumps({"_XCCurrentVersionName": "A.xcdatamodel"}))
        (Path(self.tmp) / "out").mkdir()

    def run_momc(self, *args):
        return subprocess.run([sys.executable, str(TOOL), *args], capture_output=True, text=True, cwd=self.tmp)

    def test_fewer_than_two_arguments_print_the_usage(self):
        for args in ((), ("x",), ("--help",)):
            r = self.run_momc(*args)
            self.assertEqual((r.returncode, r.stdout), (1, ""))
            self.assertTrue(r.stderr.startswith("usage: momc --sdkroot=<path>"))

    def test_last_two_arguments_are_source_and_destination(self):
        r = self.run_momc("--module", "M2.xcdatamodeld", "out")
        self.assertEqual(r.returncode, 0)                       # --module has no value inside the scanned part
        r = self.run_momc("M1.xcdatamodeld", "--no-warnings", "out")
        self.assertEqual(r.returncode, 1)
        self.assertIn("--no-warnings:: error: Unrecognized model path extension [0]", r.stderr)

    def test_options_by_exact_name_with_any_leading_dashes(self):
        for flag, quiet in (("--no-warnings", True), ("-no-warnings", True), ("---no-warnings", True),
                            ("--no-warnings=1", False), ("--NO-WARNINGS", False), ("--no-warn", False)):
            r = self.run_momc(flag, "M1.xcdatamodeld", "out")
            self.assertEqual("warning:" not in r.stderr, quiet, flag)

    def test_suppression_flags(self):
        r = self.run_momc("--no-delete-rule-warnings", "--no-inverse-relationship-warnings", "M1.xcdatamodeld", "out")
        self.assertNotIn("warning:", r.stderr)

    def test_unknown_action(self):
        r = self.run_momc("--action", "bogus", "M1.xcdatamodeld", "out")
        self.assertEqual((r.returncode, r.stderr), (1, "error: action no recognized: bogus\n"))

    def test_errors_for_source_and_destination(self):
        r = self.run_momc("nofile", "out")
        self.assertIn("nofile:: error: Unrecognized model path extension [0]", r.stderr)
        r = self.run_momc("Nope.xcdatamodeld", "out")
        self.assertIn('error: Cannot read bundle contents (Error Domain=NSCocoaErrorDomain Code=260 "The folder '
                      '\u201cNope.xcdatamodeld\u201d doesn\u2019t exist."', r.stderr)
        self.assertTrue((Path(self.tmp) / "out/Nope.momd").is_dir())
        r = self.run_momc("M1.xcdatamodeld", "nodir")
        self.assertIn('Could not create bundle folder at', r.stderr)
        self.assertIn('Code=4 "The file \u201cM1.momd\u201d doesn\u2019t exist."', r.stderr)

    def test_missing_current_version_warning(self):
        r = self.run_momc("M2.xcdatamodeld", "out")
        self.assertTrue(r.stderr.rstrip().endswith("M2.xcdatamodeld:: warning: Missing current version declaration [0]"))
        r = self.run_momc("--no-warnings", "M2.xcdatamodeld", "out")
        self.assertNotIn("Missing current", r.stderr)
        r = self.run_momc("M1.xcdatamodeld", "out")
        self.assertNotIn("Missing current", r.stderr)

    def test_warnings_of_every_version_are_listed(self):
        r = self.run_momc("M1.xcdatamodeld", "out")
        self.assertEqual(r.stderr.count("does not have an inverse"), 2)

    def test_stale_momd_is_emptied(self):
        stale = Path(self.tmp) / "out/M1.momd/stale"
        stale.parent.mkdir()
        stale.write_text("x")
        self.run_momc("M1.xcdatamodeld", "out")
        self.assertFalse(stale.exists())

    def test_deployment_target_gates(self):
        args = ("--sdkroot", "x", "--module", "M")
        r = self.run_momc(*args, "--iphoneos-deployment-target", "12.0", "M1.xcdatamodeld", "out")
        self.assertIn("P.d: error: Derived Attributes feature requires iOS deployment target 13.0 or later [4]", r.stderr)
        r = self.run_momc(*args, "--iphoneos-deployment-target", "13", "M1.xcdatamodeld", "out")     # 13 < 13.0
        self.assertIn("requires iOS deployment target 13.0", r.stderr)
        r = self.run_momc(*args, "--iphoneos-deployment-target", "13.0", "M1.xcdatamodeld", "out")
        self.assertEqual(r.returncode, 0)
        r = self.run_momc(*args, "--iphoneos-deployment-target=12.0", "M1.xcdatamodeld", "out")    # `=` is ignored
        self.assertEqual(r.returncode, 0)
        r = self.run_momc(*args, "--macosx-deployment-target", "10.14", "--iphoneos-deployment-target", "12.0",
                          "M1.xcdatamodeld", "out")
        self.assertLess(r.stderr.index("macOS deployment target 10.15"), r.stderr.index("iOS deployment target 13.0"))

    def test_dump_models_matches_apple(self):
        """Apple's model XML for each version (NSLog prefix aside), models of tests/momc/src."""
        for xml in sorted((HERE / "dump").glob("*.xml")):
            out = Path(self.tmp) / "dumpout"
            out.mkdir(exist_ok=True)
            r = subprocess.run([sys.executable, str(TOOL), "--sdkroot", "x", "--module", "M", "--dump-models",
                                str(HERE / "src" / f"{xml.stem}.xcdatamodeld"), str(out)],
                               capture_output=True, text=True, env=dict(os.environ, MOMC_VERSION_PATH="/Users/isaacpaul/pd-compare/momc-cli/p11/run/"
                                         f"{xml.stem}/{xml.stem}.xcdatamodeld"))
            blocks = re.findall(r"^\d{4}-\d\d-\d\d \d\d:\d\d:\d\d\.\d{3} momc\[\d+:\d+\] (<model.*?\n</model>)\n",
                                r.stderr, flags=re.S | re.M)
            self.assertEqual("\n".join(blocks) + "\n", xml.read_text(), xml.stem)

    def test_sdkroot_without_a_value_is_an_error(self):
        r = self.run_momc("--sdkroot", "M1.xcdatamodeld", "out")        # Apple aborts here (NSRangeException)
        self.assertEqual((r.returncode, r.stderr), (1, "error: --sdkroot needs a value\n"))


if __name__ == "__main__":
    unittest.main()
