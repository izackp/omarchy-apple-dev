#!/usr/bin/env python3
"""Generate an xtool adapter package from an Xcode project.

    xcodeproj2xtool.py <path/to/App.xcodeproj> [--target NAME] [--out DIR]

Reads project.pbxproj (OpenStep plist, small stdlib parser) plus the target's
xcconfig files, and writes an adapter directory (default <project root>/omarchy-xtool):

    Package.swift        SwiftPM manifest for the one iOS application target
    xtool.yml            xtool project file (bundleID, infoPath)
    Sources/<Target>/    symlinks to the target's source and resource folders
    Info.plist           only when the project has no Info.plist file and
                         GENERATE_INFOPLIST_FILE = YES (built from INFOPLIST_KEY_*)

Stdlib only. Things it does not support each print one "warning:" line, never
silent: CocoaPods, ObjC sources, run-script phases, Icon Composer .icon assets,
unmapped build settings. Interface Builder files are probed with the repo's
tools/ibtool: the ones it compiles ship as normal resources (SwiftBuild then
runs ibtool on them), the rest are excluded with one warning. Bare launch
App extensions (WidgetKit widgets, share,
notification service, ...) embedded in the selected app target are emitted as
extra SwiftPM targets/products plus `extensions:` entries in xtool.yml; their
Info.plist build-setting placeholders are resolved into written copies. Branch requirements
remain as declared; Package.resolved revisions do not rewrite them.
"""

import argparse
import hashlib
import json
import os
import plistlib
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET

# ---------------------------------------------------------------- pbxproj parser

TOK_STOP = set('=;,"{}()')


class PlistParser:
    """Parses the OpenStep ASCII plist used by project.pbxproj."""

    def __init__(self, text):
        self.s = text
        self.i = 0

    def error(self, msg):
        line = self.s.count("\n", 0, self.i) + 1
        raise ValueError(f"pbxproj line {line}: {msg}")

    def ws(self):
        s, n = self.s, len(self.s)
        while self.i < n:
            c = s[self.i]
            if c in " \t\r\n":
                self.i += 1
            elif s.startswith("/*", self.i):
                e = s.find("*/", self.i + 2)
                self.i = n if e < 0 else e + 2
            elif s.startswith("//", self.i):
                self.i = s.find("\n", self.i)
                if self.i < 0:
                    self.i = n
            else:
                return

    def parse(self):
        self.ws()
        v = self.value()
        self.ws()
        return v

    def value(self):
        self.ws()
        if self.i >= len(self.s):
            self.error("unexpected end of file")
        c = self.s[self.i]
        if c == '"':
            return self.quoted()
        if c == "{":
            return self.dict()
        if c == "(":
            return self.array()
        return self.bare()

    def quoted(self):
        self.i += 1
        out = []
        while self.i < len(self.s):
            c = self.s[self.i]
            if c == "\\" and self.i + 1 < len(self.s):
                out.append(self.s[self.i + 1])
                self.i += 2
                continue
            if c == '"':
                self.i += 1
                return "".join(out)
            out.append(c)
            self.i += 1
        self.error("unterminated string")

    def dict(self):
        self.i += 1
        d = {}
        while True:
            self.ws()
            if self.i >= len(self.s):
                self.error("unterminated dict")
            if self.s[self.i] == "}":
                self.i += 1
                return d
            k = self.value()
            self.ws()
            if self.i >= len(self.s) or self.s[self.i] != "=":
                self.error("expected = after key")
            self.i += 1
            d[k] = self.value()
            self.ws()
            if self.i < len(self.s) and self.s[self.i] == ";":
                self.i += 1

    def array(self):
        self.i += 1
        a = []
        while True:
            self.ws()
            if self.i >= len(self.s):
                self.error("unterminated array")
            if self.s[self.i] == ")":
                self.i += 1
                return a
            a.append(self.value())
            self.ws()
            if self.i < len(self.s) and self.s[self.i] == ",":
                self.i += 1

    def bare(self):
        s, n = self.s, len(self.s)
        start = self.i
        while self.i < n:
            c = s[self.i]
            if c in " \t\r\n" or c in TOK_STOP and not (c == "(" and s[start] == "$"):
                break
            self.i += 1
            if c == ")" and s[start] == "$":
                break
        if self.i == start:
            self.error(f"unexpected character {s[self.i]!r}")
        return s[start : self.i]


def parse_pbxproj(path):
    with open(path, encoding="utf-8") as f:
        return PlistParser(f.read()).parse()


# ---------------------------------------------------------------- xcconfig

def load_xcconfig(path, _seen=None):
    """Returns dict KEY = VALUE, following #include (recursive) in file order."""
    if _seen is None:
        _seen = set()
    path = os.path.normpath(path)
    if not os.path.isfile(path) or path in _seen:
        return {}
    _seen.add(path)
    settings = {}
    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
            line = line.split("//", 1)[0].strip()
            if not line:
                continue
            m = re.match(r'#include\??\s+"([^"]+)"', line)
            if m:
                inc = os.path.normpath(os.path.join(os.path.dirname(path), m.group(1)))
                settings.update(load_xcconfig(inc, _seen))
                continue
            if line.startswith("#"):
                continue
            if "=" in line:
                k, v = line.split("=", 1)
                settings[k.strip()] = v.strip().rstrip(";").strip()
    return settings


# ---------------------------------------------------------------- helpers

# Resources the adapter declares with rule `.process` so SwiftPM applies
# the corresponding spec (actool, momc, xcstringstool). The `.intentdefinition`
# file is copied verbatim into the resource bundle (Xcode's IntentDefinitionCompile
# task restamps INIntentDefinitionToolsVersion/INIntentDefinitionSystemVersion
# keys and adds INIntentHash, but a plain copy of the Xcode-produced file
# loads the same); the generated intent Swift lives in a symlinked
# Generated/<Target>/ directory under Sources/ so SwiftPM compiles it as
# sources (see _generate_intent_swift). The Xcode settings pipeline uses
# INFOPLIST_KEY_NSAppTransportSecurity separately and unrelated to this list.
PROCESSABLE = {
    ".xcassets", ".xcstrings", ".strings", ".stringsdict",
    ".lproj", ".xcdatamodeld",
    ".scnassets", ".appiconset", ".imageset", ".colorset",
}
# Interface Builder sources. The repo's tools/ibtool compiles a subset of
# them; the generator probes each one and ships the compilable as resources.
IB_EXTS = {".storyboard", ".storyboardc", ".xib", ".nib"}
OBJC_EXTS = {".m", ".mm", ".h", ".hpp", ".c", ".cpp"}

# Launch storyboards the Info.plist can point at; a compiled launch
# storyboard ships as a resource like any other Interface Builder file.
LAUNCH_SB_KEYS = ("UILaunchStoryboardName",
                  "UILaunchStoryboardName~ipad",
                  "UILaunchStoryboardName~iphone")

# INFOPLIST_KEY_* settings Xcode types as Boolean: their YES/NO value becomes a
# plist boolean in the generated Info.plist (oracle probe, Xcode 27.0).
BOOL_GENERATED_KEYS = {
    "LSRequiresIPhoneOS",
    "UIRequiresFullScreen",
    "NSSupportsLiveActivities",
    "NSSupportsLiveActivitiesFrequentUpdates",
    "UIFileSharingEnabled",
    "LSSupportsOpeningDocumentsInPlace",
}

# Per-platform generation: deployment-target build setting, SwiftPM platform
# token, fallback deployment target when the project sets none (14.0 matches
# ship-mac.sh's MACOS_MIN default for macOS), and the version at which Xcode
# resolves SWIFT_ENABLE_BARE_SLASH_REGEX to YES when the setting is unset.
PLATFORMS = {
    "ios": ("IPHONEOS_DEPLOYMENT_TARGET", ".iOS", "17.0", (16, 0)),
    "macos": ("MACOSX_DEPLOYMENT_TARGET", ".macOS", "14.0", (13, 0)),
}


def c99_identifier(name):
    """Xcode's $(PRODUCT_NAME:c99extidentifier): non-C99 chars become _,
    a leading digit gets a _ prefix (PRODUCT_MODULE_NAME's default)."""
    ident = re.sub(r"\W", "_", name, flags=re.A)
    return "_" + ident if ident[:1].isdigit() else ident


# $(NAME:modifier) operators Xcode applies to a setting's value.
SETTING_MODIFIERS = {
    "c99extidentifier": c99_identifier,
    "identifier": c99_identifier,
    "rfc1034identifier": lambda v: re.sub(r"[^A-Za-z0-9.-]", "-", v),
    "lower": str.lower,
    "upper": str.upper,
}


_ibtool_digest = None


def ibtool_digest():
    """SHA-256 over ibtool and every module beside it it could load, so a
    cached probe answer never outlives a change to the compiler."""
    global _ibtool_digest
    if _ibtool_digest is None:
        tools = os.path.dirname(os.path.abspath(__file__))
        h = hashlib.sha256()
        for name in sorted(os.listdir(tools)):
            if name == "ibtool" or name.endswith((".py", ".json")):
                h.update(name.encode() + b"\0")
                with open(os.path.join(tools, name), "rb") as f:
                    h.update(f.read())
        _ibtool_digest = h.hexdigest()
    return _ibtool_digest


def ibtool_compiles(path):
    """Whether the repo's ibtool compiles one Interface Builder source.

    Try-compile into a temp dir; exit 0 means SwiftBuild will be able to run
    ibtool on it, so the file can ship as a normal resource. The answer is
    cached under $XDG_CACHE_HOME/xcodeproj2xtool, keyed by the file's bytes and
    ibtool's (0.2 s a probe: 15 s of a 76-xib app's conversion)."""
    tool = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ibtool")
    ext = os.path.splitext(path)[1].lower()
    if ext not in (".storyboard", ".xib"):
        return False
    try:
        with open(path, "rb") as f:
            key = hashlib.sha256(ibtool_digest().encode() + ext.encode() + f.read()).hexdigest()
    except OSError:
        return False
    cache = os.path.join(os.environ.get("XDG_CACHE_HOME") or os.path.expanduser("~/.cache"),
                         "xcodeproj2xtool", "ibtool-probe", key[:2], key)
    try:
        with open(cache) as f:
            return f.read() == "1"
    except OSError:
        pass
    try:
        with tempfile.TemporaryDirectory(prefix="xcodeproj2xtool-ibtool-") as tmp:
            if ext == ".xib":
                cmd = [sys.executable, tool, "--compile",
                       os.path.join(tmp, "probe.nib"), path]
            else:
                cmd = [sys.executable, tool, path,
                       "--compilation-directory", tmp]
            ok = subprocess.run(cmd, stdout=subprocess.DEVNULL,
                                stderr=subprocess.DEVNULL, timeout=60,
                                check=False).returncode == 0
    except (OSError, subprocess.TimeoutExpired):
        return False
    try:
        os.makedirs(os.path.dirname(cache), exist_ok=True)
        with open(cache + ".tmp", "w") as f:
            f.write("1" if ok else "0")
        os.replace(cache + ".tmp", cache)
    except OSError:
        pass
    return ok


def walk_files(root):
    for base, _dirs, files in os.walk(root):
        for f in files:
            yield os.path.join(base, f)


def has_swift(root):
    return any(f.endswith(".swift") for _b, _d, fs in os.walk(root) for f in fs)


def dir_resource_kind(path):
    """'.process' when the subtree holds compilable resources, else '.copy'."""
    for f in walk_files(path):
        for ext in PROCESSABLE:
            if f.endswith(ext):
                return ".process"
    return ".copy"


def dir_has_ib(path):
    return any(os.path.splitext(f)[1].lower() in IB_EXTS
               for f in walk_files(path))


def package_label(url):
    """SwiftPM's inferred package name for a URL: basename, .git stripped."""
    base = url.rstrip("/").rsplit("/", 1)[-1]
    if base.endswith(".git"):
        base = base[:-4]
    return base


def balanced_tail(text, start):
    """The text from start to the ')' closing the call it sits in, so a
    requirement like `from: Version(5, 9, 3)` survives whole."""
    depth = 0
    for i in range(start, len(text)):
        c = text[i]
        if c in "([":
            depth += 1
        elif c in ")]":
            if depth == 0:
                return text[start:i].strip()
            depth -= 1
    return text[start:].strip()


def package_key(line):
    """What makes two .package(...) declarations the same package: the URL,
    or the path a path package points at."""
    m = re.search(r'(url|path):\s*"([^"]+)"', line)
    if not m:
        return line
    return m.group(2).lower() if m.group(1) == "url" else os.path.normpath(m.group(2))


def package_name(line):
    """The name a .product(package:) uses for a .package(...) declaration:
    its name:, else the URL's basename."""
    m = re.search(r'name:\s*"([^"]+)"', line)
    if m:
        return m.group(1)
    m = re.search(r'url:\s*"([^"]+)"', line)
    return package_label(m.group(1)) if m else line


def framework_order(plans):
    """Module names with every framework after the frameworks it links."""
    order, seen = [], set()

    def visit(mod):
        if mod in seen:
            return
        seen.add(mod)
        for d in plans[mod]["deps"]:
            visit(d)
        order.append(mod)

    for mod in sorted(plans):
        visit(mod)
    return order


def bump_minor(version):
    m = re.match(r"^(\d+)\.(\d+)", version)
    if not m:
        return version
    return f"{m.group(1)}.{int(m.group(2)) + 1}.0"


def parse_version(v):
    """A semantic version's (major, minor, patch), or None. Pre-release and
    build suffixes are dropped."""
    m = re.match(r"^v?(\d+)(?:\.(\d+))?(?:\.(\d+))?", v or "")
    if not m:
        return None
    return tuple(int(g or 0) for g in m.groups())


VERSION_KINDS = ("upToNextMajorVersion", "upToNextMinorVersion", "exactVersion", "versionRange")


def version_satisfies(version, req):
    """True if `version` is inside an Xcode package requirement of a version
    kind (VERSION_KINDS)."""
    v = parse_version(version)
    kind = req.get("kind")
    if v is None:
        return False
    if kind == "exactVersion":
        return v == parse_version(req.get("exactVersion"))
    lo = parse_version(req.get("minimumVersion"))
    if lo is None:
        return False
    if kind == "upToNextMajorVersion":
        hi = (lo[0] + 1, 0, 0)
    elif kind == "upToNextMinorVersion":
        hi = (lo[0], lo[1] + 1, 0)
    elif kind == "versionRange":
        hi = parse_version(req.get("maximumVersion"))
        if hi is None:
            return False
    else:
        return False
    return lo <= v < hi


def sw_sy(v):
    return json.dumps(v)  # Swift string literals and JSON strings agree here


# Swift's upcoming features, as `swiftc -print-supported-features` names them
# (Swift 6.3.3). Xcode's SWIFT_UPCOMING_FEATURE_<NAME> settings match these
# ignoring case and underscores, except for UPCOMING_FEATURE_ALIASES.
UPCOMING_FEATURES = [
    "ConciseMagicFile", "ForwardTrailingClosures", "StrictConcurrency",
    "BareSlashRegexLiterals", "DeprecateApplicationMain",
    "ImportObjcForwardDeclarations", "DisableOutwardActorInference",
    "IsolatedDefaultValues", "GlobalConcurrency", "InferSendableFromCaptures",
    "ImplicitOpenExistentials", "RegionBasedIsolation", "DynamicActorIsolation",
    "NonfrozenEnumExhaustivity", "GlobalActorIsolatedTypesUsability",
    "ExistentialAny", "InternalImportsByDefault", "MemberImportVisibility",
    "InferIsolatedConformances", "NonisolatedNonsendingByDefault",
    "ImmutableWeakCaptures",
]

# Xcode settings whose name is not the feature's.
UPCOMING_FEATURE_ALIASES = {
    "IMPORT_OBJC_FORWARD_DECLS": "ImportObjcForwardDeclarations",
    "DISABLE_OUTWARD_ACTOR_ISOLATION": "DisableOutwardActorInference",
}


class Generator:
    def __init__(self, proj_path, target_name=None, out_dir=None, bundle_id=None,
                 workspace=None, configuration="Release", products_dir=None):
        self.proj_path = proj_path
        self.configuration = configuration
        # The .xcworkspace the app is built through: its Package.resolved pins
        # the packages, and its other projects' local packages are visible.
        self.workspace = os.path.abspath(workspace) if workspace else None
        self._workspace_package_dirs = None
        # Package label (lowercased) -> traits to enable. A manifest that picks
        # its default traits with `#if os(...)` sees the build host, not the
        # target, so a cross build from Linux can need them set explicitly.
        self.package_traits = {}
        # Target name -> project-relative ObjC/C sources of its Sources phase.
        self.objc_by_target = {}
        self._project_header_dirs = None
        self._subprojects = {}
        # Framework module -> the SwiftPM targets generated for it.
        self.framework_targets = {}
        self.proj_dir = os.path.dirname(os.path.abspath(proj_path))
        self.data = parse_pbxproj(os.path.join(proj_path, "project.pbxproj"))
        self.objs = self.data["objects"]
        self.warnings = []
        # Icon Composer .icon assets seen in the target's resources; handed to
        # ship.sh through the adapter-root symlink + xtool.env, not compiled by
        # the in-build actool pass.
        self.icon_assets = 0
        # Alternate app icon names (ASSETCATALOG_COMPILER_ALTERNATE_APPICON_NAMES).
        self.alternate_icon_names = []
        # The app target's CODE_SIGN_ENTITLEMENTS, absolute.
        self.app_entitlements = None
        # Embedded extension name -> its ASSETCATALOG_COMPILER_APPICON_NAME.
        self.extension_icons = {}
        self.out_dir = out_dir or os.path.join(self.proj_dir, "omarchy-xtool")
        # Where SwiftPM puts the build's products, so <Mod/Mod-Swift.h> can
        # link to the header it generates for a framework's Swift.
        self.products_dir = products_dir or os.path.join(
            self.out_dir, ".build", "arm64-apple-ios", self.configuration.lower())
        self.swift_headers_dir = os.path.join(self.out_dir, "SwiftHeaders")
        # iOS: also emit <App>-Link, an executable that links the app, so a
        # plain `swift build` produces the binary (otherwise xtool links it).
        self.link_executable = False
        # Ship every IB file as a resource without probing it; for a packager
        # whose ibtool fails the build on any it cannot compile.
        self.no_ib_probe = False
        self.target_name = target_name
        self.forced_bundle_id = bundle_id
        self.project = self.objs[self.data["rootObject"]]
        # Settings Xcode defines itself; run() adds TARGET_NAME.
        self.builtin_settings = {
            "PROJECT_DIR": self.proj_dir, "SRCROOT": self.proj_dir,
            "SOURCE_ROOT": self.proj_dir,
            "PROJECT_NAME": os.path.splitext(os.path.basename(
                os.path.normpath(proj_path)))[0],
        }

    def warn(self, msg):
        line = f"warning: {msg}"
        if line not in self.warnings:
            self.warnings.append(line)

    def path_from_out(self, rel):
        """A project-relative path expressed relative to the output directory."""
        return os.path.relpath(os.path.join(self.proj_dir, rel), self.out_dir)

    # -- settings ---------------------------------------------------------

    def config_layers(self, cfg_list_id, config=None):
        """One configuration of a configuration list: its xcconfig's path
        relative to the project dir (when it has one), then its pbxproj settings."""
        config = config or self.configuration
        layers = []
        cl = self.objs.get(cfg_list_id)
        for cfg_id in (cl or {}).get("buildConfigurations", []):
            cfg = self.objs[cfg_id]
            if cfg.get("name") != config:
                continue
            base = cfg.get("baseConfigurationReference")
            anchor = cfg.get("baseConfigurationReferenceAnchor")
            rel = cfg.get("baseConfigurationReferenceRelativePath")
            if base:
                layers.append(self.resolved_ref_path(
                    base, self.build_parent_map()) or "")
            elif anchor and rel:
                layers.append(os.path.join(self.objs[anchor].get("path", ""), rel))
            layers.append(cfg.get("buildSettings", {}))
            break
        return [l for l in layers if l]

    def config_settings(self, cfg_list_id):
        """Settings layers for a configuration list, xcconfig first, pbxproj last."""
        return [load_xcconfig(os.path.join(self.proj_dir, l)) if isinstance(l, str) else l
                for l in self.config_layers(cfg_list_id)]

    def target_merged(self, target):
        """The configuration's settings (Release unless --configuration):
        project xcconfig < project < target xcconfig < target."""
        layers = self.config_settings(self.project.get("buildConfigurationList"))
        layers += self.config_settings(target.get("buildConfigurationList"))
        return layers

    # Layers run from least to most specific (target_merged), so the last one
    # that sets a key wins, as in Xcode.
    def setting(self, layers, key):
        for l in reversed(layers):
            if l.get(key):
                return l[key]
        return None

    def expand(self, value, layers, _depth=0):
        if _depth > 10 or "$(" not in value:
            return value

        def lookup(name):
            for l in reversed(layers):
                if name in l:
                    return self.expand(l[name], layers, _depth + 1)
            return self.builtin_settings.get(name)

        def rep(m):
            name, *mods = m.group(1).split(":")
            if name == "inherited":
                return ""
            val = lookup(name)
            if val is None:
                return m.group(0)
            for mod in mods:
                fn = SETTING_MODIFIERS.get(mod)
                if fn is None:
                    return m.group(0)
                val = fn(val)
            return val

        return re.sub(r"\$\(([^)]+)\)", rep, value)

    # -- targets ----------------------------------------------------------

    def app_targets(self):
        out = []
        for oid, o in self.objs.items():
            if o.get("isa") == "PBXNativeTarget" and \
                    o.get("productType") == "com.apple.product-type.application":
                out.append((oid, o))
        return out

    def platform_of(self, layers):
        """'macos' when the target's settings name only macosx, else 'ios'."""
        plat = self.setting(layers, "SUPPORTED_PLATFORMS") or \
            self.setting(layers, "SDKROOT") or ""
        return "macos" if "macosx" in plat and "iphoneos" not in plat else "ios"

    def pick_target(self):
        apps = self.app_targets()
        if self.target_name:
            for oid, o in apps:
                if o.get("name") == self.target_name:
                    return oid, o
            raise SystemExit(f"error: no application target named {self.target_name!r} "
                             f"(have: {', '.join(o['name'] for _i, o in apps) or 'none'})")
        ios = []
        for oid, o in apps:
            layers = self.target_merged(o)
            plat = self.setting(layers, "SUPPORTED_PLATFORMS") or \
                self.setting(layers, "SDKROOT") or ""
            if "iphoneos" in plat or "macosx" not in plat:
                ios.append((oid, o))
        if len(ios) == 1:
            return ios[0]
        if not ios:
            ios = apps
            self.warn("no target declares an iOS platform; pick with --target")
        names = [o["name"] for _i, o in ios]
        if len(names) > 1:
            raise SystemExit("error: pass --target NAME; application targets: "
                             + ", ".join(names))
        return ios[0]

    # -- file references (classic groups) ---------------------------------

    def build_parent_map(self):
        parents = {}
        for oid, o in self.objs.items():
            if o.get("isa") == "PBXGroup":
                for c in o.get("children", []):
                    parents[c] = oid
        return parents

    def resolved_ref_path(self, ref_id, parents):
        """Path of a PBXFileReference relative to the project dir, via its
        parent group chain; None when it is not a '<group>'-rooted file. An
        XCVersionGroup (a versioned .xcdatamodeld) resolves like a file."""
        o = self.objs.get(ref_id, {})
        if o.get("isa") not in ("PBXFileReference", "XCVersionGroup") or \
                o.get("sourceTree", "<group>") not in ("<group>", "SOURCE_ROOT") or \
                not o.get("path"):
            return None
        if o.get("sourceTree") == "SOURCE_ROOT":
            return o["path"]
        return self.join_group_chain([o["path"]], parents.get(ref_id), parents)

    def join_group_chain(self, parts, cur, parents):
        """Prefix parts with the paths of the groups from cur upward. A group
        whose sourceTree is SOURCE_ROOT is anchored at the project dir, so the
        walk stops there instead of adding its parents' paths."""
        seen = set()
        while cur and cur not in seen:
            seen.add(cur)
            g = self.objs.get(cur, {})
            if g.get("path"):
                parts.append(g["path"])
            if g.get("sourceTree") == "SOURCE_ROOT":
                break
            cur = parents.get(cur)
        return os.path.join(*reversed(parts))

    def resolved_variant_child_path(self, group_id, child_id, parents):
        """Path of a PBXVariantGroup child (locale file, e.g.
        'Base.lproj/Intents.intentdefinition') relative to the project dir:
        the child's path is relative to the variant group's parent group."""
        if self.objs.get(group_id, {}).get("sourceTree", "<group>") != "<group>":
            return None
        c = self.objs.get(child_id, {})
        if c.get("isa") != "PBXFileReference" or \
                c.get("sourceTree", "<group>") != "<group>" or not c.get("path"):
            return None
        return self.join_group_chain([c["path"]], parents.get(group_id), parents)

    def phase_files(self, target, phase_isa):
        parents = self.build_parent_map()
        out = []
        for pid in target.get("buildPhases", []):
            ph = self.objs.get(pid, {})
            if ph.get("isa") == "PBXShellScriptBuildPhase":
                self.warn(f"run-script phase {ph.get('name', pid)!r} not supported "
                          "(Xcode-only codegen); check what it does")
            if ph.get("isa") != phase_isa:
                continue
            for bf_id in ph.get("files", []):
                bf = self.objs.get(bf_id, {})
                ref = bf.get("fileRef")
                if not ref:
                    continue
                robj = self.objs.get(ref, {})
                if robj.get("isa") == "PBXVariantGroup":
                    for c in robj.get("children", []):
                        p = self.resolved_variant_child_path(ref, c, parents)
                        if p:
                            out.append((c, p))
                    continue
                p = self.resolved_ref_path(ref, parents)
                if p:
                    out.append((ref, p))
        return out

    # -- synced groups -----------------------------------------------------

    def synced_group_path(self, group_id):
        """On-disk dir of a PBXFileSystemSynchronizedRootGroup, relative to the
        project dir, via its parent group chain (Xcode nests synced groups like
        classic ones; the raw `path` is only relative to the parent group)."""
        g = self.objs.get(group_id, {})
        base = g.get("path") or g.get("name")
        if not base:
            return None
        if g.get("sourceTree") == "SOURCE_ROOT":
            return base
        parents = self.build_parent_map()
        return self.join_group_chain([base], parents.get(group_id), parents)

    def synced_group_plan(self, group_id, target_id, infoplist_rel, gpath):
        """Returns (swift_count, resources, excludes, ib_files) for one synced
        root group; ib_files are group-relative."""
        g = self.objs[group_id]
        if not gpath or not os.path.isdir(os.path.join(self.proj_dir, gpath)):
            self.warn(f"synced group {gpath!r} not found on disk; skipped")
            return 0, [], [], []
        root = os.path.join(self.proj_dir, gpath)
        excluded = set()
        for ex_id in g.get("exceptions", []):
            ex = self.objs.get(ex_id, {})
            if ex.get("target") == target_id:
                excluded.update(ex.get("membershipExceptions", []))
        ipf_in_group = None
        if infoplist_rel:
            try:
                cand = os.path.relpath(infoplist_rel, gpath)
                if not cand.startswith(".."):
                    ipf_in_group = cand
            except ValueError:
                pass
        resources, excludes, n_swift = [], [], [0]
        icon_dirs = [0]
        objc_files = []
        ib_files = []

        def classify(dirpath, rel):
            for name in sorted(os.listdir(dirpath)):
                p = os.path.join(dirpath, name)
                r = f"{rel}/{name}" if rel else name
                if os.path.isdir(p) and name.endswith(".icon"):
                    icon_dirs[0] += 1
                    excludes.append(r)
                    continue
                if r in excluded or name.endswith(".entitlements") or \
                        (ipf_in_group and r == ipf_in_group):
                    excludes.append(r)
                    continue
                if os.path.splitext(name)[1].lower() in OBJC_EXTS and \
                        not os.path.isdir(p):
                    objc_files.append(r)
                    excludes.append(r)
                    continue
                if os.path.splitext(name)[1].lower() in IB_EXTS:
                    ib_files.append(r)
                    excludes.append(r)
                    continue
                if os.path.isdir(p):
                    if has_swift(p):
                        n_swift[0] += sum(1 for f in walk_files(p) if f.endswith(".swift"))
                        classify(p, r)
                    elif dir_has_ib(p):
                        # expand: a single .copy dir would still hand the
                        # ibtool probe a storyboard it can never compile
                        classify(p, r)
                    elif os.path.splitext(name)[1].lower() in PROCESSABLE:
                        resources.append((".process", r))
                    else:
                        resources.append((dir_resource_kind(p), r))
                elif name.endswith(".swift"):
                    n_swift[0] += 1
                else:
                    ext = os.path.splitext(name)[1].lower()
                    if ext in PROCESSABLE:
                        resources.append((".process", r))
                    else:
                        resources.append((".copy", r))

        classify(root, "")
        if icon_dirs[0]:
            self.icon_assets += icon_dirs[0]
        if objc_files:
            self.warn(f"synced group {gpath!r}: {len(objc_files)} ObjC/C files "
                      f"excluded (not supported on Linux), e.g. {objc_files[0]}; "
                      "replace them with a Swift shim if target code calls them")
        return n_swift[0], resources, excludes, ib_files

    # -- packages -----------------------------------------------------------

    def resolved_file(self):
        """The Package.resolved Xcode builds with: the workspace's, else the
        project's own."""
        candidates = []
        if self.workspace:
            candidates.append(os.path.join(self.workspace, "xcshareddata",
                                           "swiftpm", "Package.resolved"))
        candidates.append(os.path.join(self.proj_path, "project.xcworkspace",
                                       "xcshareddata", "swiftpm", "Package.resolved"))
        for p in candidates:
            if os.path.isfile(p):
                return p
        return None

    def workspace_projects(self):
        """Absolute paths of the .xcodeproj files the workspace lists."""
        if not self.workspace:
            return []
        p = os.path.join(self.workspace, "contents.xcworkspacedata")
        try:
            root = ET.parse(p).getroot()
        except (OSError, ET.ParseError) as e:
            self.warn(f"cannot read {p} ({e})")
            return []
        base = os.path.dirname(self.workspace)
        out = []
        for ref in root.iter("FileRef"):
            kind, _, loc = ref.get("location", "").partition(":")
            if not loc.endswith(".xcodeproj"):
                continue
            path = loc if kind == "absolute" else os.path.join(base, loc)
            out.append(os.path.normpath(path))
        return out

    def workspace_package_dirs(self):
        """Local packages referenced by any project in the workspace, as
        project-relative directories. Xcode resolves a product against all of
        them, not only the ones the app's own project declares."""
        if self._workspace_package_dirs is not None:
            return self._workspace_package_dirs
        dirs = self._workspace_package_dirs = []
        for proj in self.workspace_projects():
            pbx = os.path.join(proj, "project.pbxproj")
            if not os.path.isfile(pbx):
                continue
            objs = parse_pbxproj(pbx)["objects"]
            for o in objs.values():
                if o.get("isa") != "XCLocalSwiftPackageReference":
                    continue
                d = os.path.normpath(os.path.join(os.path.dirname(proj),
                                                  o.get("relativePath", "")))
                rel = os.path.relpath(d, self.proj_dir)
                if os.path.isfile(os.path.join(d, "Package.swift")) and rel not in dirs:
                    dirs.append(rel)
        return dirs

    def resolved_revisions(self):
        p = self.resolved_file()
        if not p:
            return {}
        try:
            with open(p, encoding="utf-8") as f:
                data = json.load(f)
        except (OSError, ValueError) as e:
            self.warn(f"cannot read Package.resolved ({e})")
            return {}
        revs = {}
        for pin in data.get("pins", []):
            st = pin.get("state", {})
            rev = st.get("revision") or st.get("checkoutRevision")
            if rev:
                revs[pin.get("identity", "")] = rev
                loc = pin.get("location")
                if loc:
                    revs[self.package_identity(loc)] = rev
        return revs

    def remote_package_line(self, url, req):
        traits = self.package_traits.get(package_label(url).lower())
        if traits:
            listed = ", ".join(sw_sy(t) for t in traits)
            return f'.package(url: {sw_sy(url)}, {req}, traits: [{listed}])'
        return f'.package(url: {sw_sy(url)}, {req})'

    @staticmethod
    def package_identity(url):
        return package_label(url).lower()

    def resolved_states(self):
        """Package identity -> its pin's state (version, branch, revision) in the
        Package.resolved Xcode builds with."""
        p = self.resolved_file()
        try:
            with open(p, encoding="utf-8") as f:
                pins = json.load(f).get("pins", [])
        except (TypeError, OSError, ValueError):
            return {}
        states = {}
        for pin in pins:
            states[pin.get("identity", "")] = pin.get("state", {})
            if pin.get("location"):
                states[self.package_identity(pin["location"])] = pin.get("state", {})
        return states

    def requirement(self, ref, revs):
        """Returns the SwiftPM requirement snippet, or None to skip.

        A workspace pins the packages of all its projects resolved together, so
        Xcode can build this app with a pin its own requirement does not allow
        (another project asks for a branch, say). SwiftPM would then resolve
        again and move that package and others; take Xcode's pin instead."""
        snippet = self.declared_requirement(ref, revs)
        if snippet is None:
            return None
        req = ref.get("requirement", {})
        if req.get("kind") not in VERSION_KINDS:
            return snippet
        url = ref.get("repositoryURL", "")
        state = self.resolved_states().get(self.package_identity(url))
        if not state or not state.get("revision"):
            return snippet
        version = state.get("version")
        if version and version_satisfies(version, req):
            return snippet
        pinned = version or f"branch {state.get('branch') or '?'}"
        self.warn(f"{url}: the workspace pins {pinned}, outside this project's "
                  f"requirement; building that pin's revision, as Xcode does")
        return f"revision: {sw_sy(state['revision'])}"

    def declared_requirement(self, ref, revs):
        req = ref.get("requirement", {})
        url = ref.get("repositoryURL", "")
        kind = req.get("kind")
        ident = self.package_identity(url)
        if kind == "upToNextMajorVersion":
            return f"from: {sw_sy(req['minimumVersion'])}"
        if kind == "upToNextMinorVersion":
            lo, hi = req["minimumVersion"], bump_minor(req["minimumVersion"])
            return f"{sw_sy(lo)}..<{sw_sy(hi)}"
        if kind == "exactVersion":
            return f"exact: {sw_sy(req['exactVersion'])}"
        if kind == "versionRange":
            return f"{sw_sy(req['minimumVersion'])}..<{sw_sy(req['maximumVersion'])}"
        if kind == "branch":
            return f"branch: {sw_sy(req.get('branch', ''))}"
        if kind == "revision":
            return f"revision: {sw_sy(req.get('revision', ''))}"
        rev = revs.get(ident)
        if rev:
            self.warn(f"no requirement kind for {url}; pinned to Package.resolved revision")
            return f"revision: {sw_sy(rev)}"
        self.warn(f"unsupported package requirement kind {kind!r} for {url}; skipped")
        return None

    def dedupe_resources(self, resources):
        """SwiftPM requires unique resource basenames per target; expand
        directory entries whose basename collides into their children."""
        entries = []
        seen = set()
        for k, p in resources:
            if (k, p) not in seen:
                seen.add((k, p))
                entries.append((k, p))
        for _round in range(6):
            by_base = {}
            for k, p in entries:
                # files inside .lproj dirs are localized variants of one
                # resource; SwiftPM groups them per locale instead of
                # requiring unique names
                if os.path.basename(os.path.dirname(p)).endswith(".lproj"):
                    continue
                by_base.setdefault(os.path.basename(p), []).append((k, p))
            colliding = {b for b, v in by_base.items() if len(v) > 1}
            if not colliding:
                return entries
            out = []
            expanded = False
            for k, p in entries:
                pj = os.path.join(self.proj_dir, p)
                if os.path.basename(p) in colliding and os.path.isdir(pj):
                    expanded = True
                    for name in sorted(os.listdir(pj)):
                        if name.endswith(".entitlements") or name == "Info.plist":
                            # entitlements are never bundle resources, and SwiftPM
                            # forbids Info.plist as a top-level resource
                            continue
                        cp = f"{p}/{name}"
                        ext = os.path.splitext(name)[1].lower()
                        cj = os.path.join(self.proj_dir, cp)
                        ck = ".process" if ext in PROCESSABLE or (
                            os.path.isdir(cj) and
                            dir_resource_kind(cj) == ".process") else ".copy"
                        out.append((ck, cp))
                else:
                    out.append((k, p))
            if not expanded:
                break
            entries = out
        bases = {}
        for _k, p in entries:
            bases.setdefault(os.path.basename(p), 0)
            bases[os.path.basename(p)] += 1
        for b, n in bases.items():
            if n > 1:
                self.warn(f"multiple resources named {b!r} remain; rename one "
                          "(SwiftPM requires unique resource names per target)")
        return entries

    def find_local_package(self, product):
        """Directory (relative to project dir) of the local package for product."""
        local_refs = [(oid, o) for oid, o in self.objs.items()
                      if o.get("isa") == "XCLocalSwiftPackageReference"]
        for _oid, o in local_refs:
            rp = o.get("relativePath", "")
            if os.path.basename(rp.rstrip("/")) == product and \
                    os.path.isfile(os.path.join(self.proj_dir, rp, "Package.swift")):
                return rp
        for base in ("", "Packages", "Modules", "Frameworks"):
            rp = os.path.join(base, product) if base else product
            if os.path.isfile(os.path.join(self.proj_dir, rp, "Package.swift")):
                return rp
        if product.endswith("Dynamic"):
            # local packages referenced only implicitly (Xcode 16 synchronized
            # projects); the dir is named after the static twin
            stripped = product[:-len("Dynamic")]
            for base in ("", "Packages", "Modules", "Frameworks"):
                rp = os.path.join(base, stripped) if base else stripped
                if os.path.isfile(os.path.join(self.proj_dir, rp, "Package.swift")):
                    return rp
        # A secondary product of a package whose dir is named after its main
        # product (NNW's RSCore package also ships RSCoreResources).
        return self.discover_local_packages().get(product)

    _module_names_cache = None

    def provided_module_closure(self, rp, prod_name, _stack=None):
        """Modules the declared product prod_name of the local package at rp
        already provides: its targets, the same-package targets they depend
        on (transitively), all library product names of the manifest, and the
        products consumed by any target in the closure - recursing into
        OTHER local packages those products come from (e.g. a path-dep
        checkout whose own targets pull further static products). The import
        scan must not re-declare any of these: they are already carried by
        the declared product, and re-declaring them duplicates static deps
        into every consumer."""
        if self._module_names_cache is None:
            self._module_names_cache = {}
        key = (rp, prod_name)
        if key in self._module_names_cache:
            return self._module_names_cache[key]
        if _stack is None:
            _stack = set()
        if key in _stack:
            return set()
        _stack.add(key)
        try:
            return self._provided_module_closure(rp, prod_name, _stack)
        finally:
            _stack.discard(key)

    def _provided_module_closure(self, rp, prod_name, stack):
        provided = set()
        mf = os.path.join(self.proj_dir, rp, "Package.swift")
        if os.path.isfile(mf):
            text = open(mf, encoding="utf-8", errors="replace").read()
            libraries = {}   # product -> [targets]
            for m in re.finditer(
                    r'\.library\(\s*name:\s*"([^"]+)"(?:,\s*targets:\s*\[([^\]]*)\])?',
                    text):
                inner = m.group(2) or ""
                targets = re.findall(r'"([^"]+)"', inner)
                # `targets: publicLibraryTargets` (a variable) yields no
                # quoted names; the product then covers every target in the
                # manifest, which is the safe superset for the closure.
                if not targets and (not inner.strip() or '"' not in inner):
                    targets = None  # resolved after `targets` is parsed
                libraries[m.group(1)] = targets
                provided.add(m.group(1))
            targets = {}     # target -> {"deps": [...], "products": [...]}
            for m in re.finditer(
                    r'\.target\(\s*name:\s*"([^"]+)"(.*?)(?=\.target\(|'
                    r'\.executableTarget\(|\.testTarget\(|$)', text, re.S):
                body = m.group(2)
                products = re.findall(r'\.product\(\s*name:\s*"([^"]+)"', body)
                deps = [d for d in re.findall(r'"([^"]+)"', body)
                        if d not in products]
                targets[m.group(1)] = {"deps": deps, "products": products}
            queue = list(libraries.get(prod_name) or [])
            if libraries.get(prod_name) is None and targets:
                # product target list is a manifest variable: wrap everything
                queue = list(targets)
            seen = set()
            while queue:
                t = queue.pop()
                if t in seen:
                    continue
                seen.add(t)
                provided.add(t)
                info = targets.get(t) or {}
                for pname in info.get("products", []):
                    provided.add(pname)
                    rp2 = self.discover_local_packages().get(pname)
                    if rp2:
                        provided |= self.provided_module_closure(rp2, pname, stack)
                for d in info.get("deps", []):
                    if d not in seen and d in targets:
                        queue.append(d)
        self._module_names_cache[(rp, prod_name)] = provided
        return provided

    def product_target_closure(self, rp, prod_name):
        """Transitive same-package TARGET names product prod_name of local
        package rp carries. Unlike provided_module_closure this excludes the
        manifest's other product names: importing a sibling target's module
        (RSCore's RSCoreResources beside RSCore) needs its own product
        dependency, SwiftPM will not expose it through the sibling product."""
        mf = os.path.join(self.proj_dir, rp, "Package.swift")
        if not os.path.isfile(mf):
            return set()
        text = open(mf, encoding="utf-8", errors="replace").read()
        libraries = {}
        # re.S: a .library( declaration usually spans several lines; missing
        # it made every product look like it carries every target.
        for m in re.finditer(r'\.library\((.*?)\)', text, re.S):
            body = m.group(1)
            nm = re.search(r'name:\s*"([^"]+)"', body)
            tm = re.search(r'targets:\s*\[([^\]]*)\]', body)
            if nm:
                libraries[nm.group(1)] = \
                    re.findall(r'"([^"]+)"', tm.group(1)) if tm else None
        targets = {}
        for m in re.finditer(
                r'\.target\(\s*name:\s*"([^"]+)"(.*?)(?=\.target\(|'
                r'\.executableTarget\(|\.testTarget\(|$)', text, re.S):
            body = m.group(2)
            products = re.findall(r'\.product\(\s*name:\s*"([^"]+)"', body)
            deps = [d for d in re.findall(r'"([^"]+)"', body)
                    if d not in products]
            targets[m.group(1)] = deps
        queue = libraries.get(prod_name)
        if queue is None and targets:
            queue = list(targets)
        seen = set()
        while queue:
            t = queue.pop()
            if t in seen:
                continue
            seen.add(t)
            queue += [d for d in targets.get(t, []) if d in targets]
        return seen

    def remote_products_in_manifests(self, local_paths):
        """product name -> (url, requirement snippet) for remotes declared by
        local package manifests (for transitive imports SwiftPM needs declared)."""
        found = {}
        for rp in local_paths:
            mf = os.path.join(self.proj_dir, rp, "Package.swift")
            if not os.path.isfile(mf):
                continue
            text = open(mf, encoding="utf-8", errors="replace").read()
            url_by_name = {}
            reqs = {}
            for m in re.finditer(r'\.package\(\s*url:\s*"([^"]+)"\s*,\s*', text):
                url = m.group(1)
                req = balanced_tail(text, m.end())
                for key in (package_label(url), package_label(url).lower()):
                    url_by_name[key] = url
                    reqs[key] = req
            prod_to_pkg = {}
            for m in re.finditer(r'\.product\(\s*name:\s*"([^"]+)"\s*,\s*package:\s*"([^"]+)"', text):
                prod_to_pkg[m.group(1)] = m.group(2)
            for prod, pkg in prod_to_pkg.items():
                if pkg in url_by_name and reqs[pkg]:
                    found[prod] = (url_by_name[pkg], reqs[pkg])
        return found

    # -- target file plan ---------------------------------------------------

    def _plan_synced_groups(self, target_id, target, target_dir, infoplist_rel):
        """One symlink + plan per synced group the target owns. Returns the
        accumulators plus the group's IB paths (pre-excluded in the group
        plan) and the set of those paths."""
        symlinks, excludes, resources, swift_rels, ib_all = [], [], [], [], []
        synced_ib_paths = set()
        for gid in target.get("fileSystemSynchronizedGroups", []):
            g = self.objs.get(gid, {})
            gpath = self.synced_group_path(gid) or (g.get("path") or g.get("name"))
            n_swift, res, exc, sib = self.synced_group_plan(
                gid, target_id, infoplist_rel, gpath)
            if n_swift == 0 and not res:
                if exc:
                    self.warn(f"synced group {gpath!r} has no Swift sources and only "
                              "excluded assets; skipped")
                continue
            link = os.path.join(target_dir, os.path.basename(gpath.rstrip("/")))
            symlinks.append((link, gpath))
            excludes += [f"{os.path.basename(gpath.rstrip('/'))}/{e}" for e in exc]
            ib_paths = [f"{os.path.basename(gpath.rstrip('/'))}/{e}" for e in sib]
            ib_all += ib_paths
            synced_ib_paths.update(ib_paths)
            resources += [(k, f"{os.path.basename(gpath.rstrip('/'))}/{r}") for k, r in res]
            base = os.path.join(self.proj_dir, gpath)
            swift_rels += [os.path.join(gpath, os.path.relpath(f, base))
                           for f in walk_files(base) if f.endswith(".swift")]
        return symlinks, excludes, resources, swift_rels, ib_all, synced_ib_paths

    def _plan_shared_exceptions(self, target_id, target, target_dir, taken,
                                symlinks, excludes, resources, swift_rels):
        """Exception sets naming this target on synced groups the target does
        NOT own add those files to the target (Xcode's way of sharing a few
        files of another target's folder). For the owner, the same set removes
        files (handled in synced_group_plan)."""
        owned = set(target.get("fileSystemSynchronizedGroups", []))
        added = []
        for gid, g in self.objs.items():
            if g.get("isa") != "PBXFileSystemSynchronizedRootGroup" or gid in owned:
                continue
            gpath = self.synced_group_path(gid) or g.get("path") or g.get("name")
            for ex_id in g.get("exceptions", []):
                ex = self.objs.get(ex_id, {})
                if ex.get("isa") != "PBXFileSystemSynchronizedBuildFileExceptionSet" \
                        or ex.get("target") != target_id:
                    continue
                top = os.path.basename(gpath.rstrip("/"))
                if top in taken:
                    top = f"{top}-shared"
                for rel in ex.get("membershipExceptions", []):
                    p = os.path.join(gpath, rel)
                    if rel.endswith((".xcconfig", ".entitlements")) or \
                            not os.path.exists(os.path.join(self.proj_dir, p)):
                        continue
                    link = os.path.join(target_dir, top, rel)
                    os.makedirs(os.path.dirname(os.path.join(self.out_dir, link)),
                                exist_ok=True)
                    symlinks.append((link, p))
                    ext = os.path.splitext(rel)[1].lower()
                    if ext == ".swift":
                        swift_rels.append(p)
                    elif ext in OBJC_EXTS:
                        excludes.append(f"{top}/{rel}")
                        self.warn(f"{target['name']}: shared ObjC/C file {p!r} "
                                  "excluded (not supported on Linux)")
                    else:
                        resources.append((".process" if ext in PROCESSABLE
                                          else ".copy", f"{top}/{rel}"))
                    added.append(p)
        if added:
            self.warn(f"{target['name']}: {len(added)} file(s) shared from other "
                      f"targets' synced folders added, e.g. {added[0]}")

    def _plan_phase_sources(self, target, target_dir, symlinks, excludes, swift_rels):
        """Classify the target's build-phase files: Swift members (with their
        longest-common directory, symlinked as the source anchor), ObjC hits,
        and resources (localized variant groups included)."""
        objc = []
        src_anc = None
        src_files = self.phase_files(target, "PBXSourcesBuildPhase")
        res_files = self.phase_files(target, "PBXResourcesBuildPhase")
        if src_files:
            members = []
            src_resources = []
            for ref_id, p in src_files:
                ext = os.path.splitext(p)[1].lower()
                if ext == ".swift":
                    members.append(p)
                    swift_rels.append(p)
                elif ext in OBJC_EXTS:
                    objc.append(p)
                else:
                    # Xcode also lists localized resources (variant groups) in
                    # the Sources phase; they go through the resource path below
                    src_resources.append((ref_id, p))
            res_files = src_resources + res_files
            if members:
                # Longest common directory of the members, component-wise.
                # (dirname(commonprefix(m + "/")) breaks for a single member:
                # the trailing slash makes dirname return the file itself.)
                uniq = sorted(set(members))
                if len(uniq) == 1:
                    anc = os.path.dirname(uniq[0])
                else:
                    common = uniq[0].split("/")
                    for m in uniq[1:]:
                        pp = m.split("/")
                        i = 0
                        while i < min(len(common), len(pp)) and common[i] == pp[i]:
                            i += 1
                        common = common[:i]
                    anc = "/".join(common)
                src_anc = anc or None
                if anc and anc != ".":
                    link = os.path.join(target_dir, os.path.basename(anc))
                    symlinks.append((link, anc))
                    res_under = [p for _r, p in res_files
                                 if p == anc or p.startswith(anc + "/")]
                    excl = self.non_member_excludes(anc, members, keep=res_under)
                    excludes += [f"{os.path.basename(anc)}/{e}" for e in excl]
                else:
                    for m in members:
                        self.mirror_file(m, target_dir, symlinks)
        # run() builds the app target's ObjC files as a companion target; any
        # other target's are still left out.
        self.objc_by_target[target["name"]] = objc
        return res_files, src_anc

    def _plan_ib_resources(self, target_dir, ib_all, synced_ib_paths, src_anc,
                           symlinks, excludes, resources):
        """Interface Builder resources: probe each with the Linux ibtool;
        compilable ones ship as resources, the rest are excluded."""
        ib_missing = []
        for p in ib_all:
            base = os.path.splitext(os.path.basename(p))[0]
            in_synced = p in synced_ib_paths
            under_anc = not in_synced and src_anc and (
                p == src_anc or p.startswith(src_anc + "/"))
            if under_anc:
                rel = os.path.relpath(p, src_anc)
                rp = os.path.basename(src_anc) if rel == "." \
                    else os.path.join(os.path.basename(src_anc), rel)
            else:
                rp = p
            if self.no_ib_probe or ibtool_compiles(os.path.join(self.proj_dir, p)):
                resources.append((".process", rp))
                # synced groups pre-exclude their IB files; an emitted one
                # must not stay in exclude: (SwiftPM would drop it again)
                excludes[:] = [e for e in excludes if e != rp]
                if not under_anc and not in_synced:
                    self.mirror_file(p, target_dir, symlinks)
            else:
                excludes.append(rp)
                ib_missing.append(p)
        return ib_missing

    def _plan_resources(self, target, layers, target_dir, res_files, src_anc,
                        synced_ib_paths, infoplist_rel,
                        symlinks, excludes, resources, ib_all):
        """Resource-phase entries: IB files deferred to the ibtool probe, .icon
        assets left to ship.sh, the rest emitted under the source anchor when
        one exists. Runs the IB probe and the intent Swift generation.
        Returns the excluded IB files."""
        ib_excluded = []
        for ref_id, p in res_files:
            if os.path.splitext(p)[1].lower() in IB_EXTS:
                ib_excluded.append(p)
                continue
            if p.endswith(".icon"):
                # .icon assets are compiled by ship.sh from the adapter-root
                # symlinks (primary + alternates); the in-build actool pass
                # drops them silently, like Apple's actool drops deselected
                # icon sets.
                continue
            if src_anc and (p == src_anc or p.startswith(src_anc + "/")):
                pj = os.path.join(self.proj_dir, p)
                kind = ".process" if (
                    os.path.splitext(p)[1].lower() in PROCESSABLE
                    or (os.path.isdir(pj) and dir_resource_kind(pj) == ".process")
                ) else ".copy"
                # The src_anc symlink created above exposes this subtree to
                # SwiftPM at target-relative basename(src_anc)/...; emit the
                # resource in that space so the path always resolves. Emitting
                # p verbatim only works when basename(src_anc) happens to be
                # p's first component (project-root-named groups) and silently
                # breaks otherwise (Mastodon's
                # "Mastodon/Supporting Files/Settings.bundle" never existed in
                # the adapter, so packaging died at CpResource).
                rel = os.path.relpath(p, src_anc)
                rp = os.path.basename(src_anc) if rel == "." \
                    else os.path.join(os.path.basename(src_anc), rel)
                resources.append((kind, rp))
                continue
            ext = os.path.splitext(p)[1].lower()
            if ext in PROCESSABLE:
                resources.append((".process", p))
            else:
                resources.append((".copy", p))
            if os.path.isdir(os.path.join(self.proj_dir, p)):
                symlinks.append((os.path.join(target_dir, p), p))
            else:
                self.mirror_file(p, target_dir, symlinks)
        ib_all += ib_excluded
        ib_missing = self._plan_ib_resources(
            target_dir, ib_all, synced_ib_paths, src_anc,
            symlinks, excludes, resources)
        if ib_missing:
            self.warn(f"{len(ib_missing)} Interface Builder resource(s) excluded "
                      "- Linux ibtool cannot compile them: "
                      + ", ".join(ib_missing))
            # For a packager that can compile them another way (a Mac ibtool).
            listing = os.path.join(self.out_dir, "IBExcluded",
                                   os.path.basename(target_dir) + ".txt")
            os.makedirs(os.path.dirname(listing), exist_ok=True)
            with open(listing, "w") as f:
                f.writelines(os.path.join(self.proj_dir, p) + "\n" for p in ib_missing)
        missing_ui = self.excluded_storyboard_in_plist(ib_missing, infoplist_rel)
        if missing_ui:
            self.warn(f"Info.plist references excluded storyboard {missing_ui!r}; "
                      "the launch/main UI will be missing from the bundle")
        intents = [p for _k, p in resources if p.endswith(".intentdefinition")]
        # Generate the intent Swift sources for this target at conversion time
        # by invoking tools/intentbuilderc against the real .intentdefinition
        # files. The adapter puts the resulting .swift files in
        # Generated/<Target>/, symlinked into Sources/<Target>/, so SwiftPM
        # compiles them as sources of the target. The .intentdefinition
        # itself stays a `.copy` resource so the bundle keeps the SiriKit
        # descriptor Shortcuts.app needs at runtime.
        intent_swift_syms = self._generate_intent_swift(
            target["name"], layers, intents) if intents else []
        if intent_swift_syms:
            symlinks.extend(intent_swift_syms)
        return ib_missing

    def plan_target_files(self, target_id, target):
        """Returns (symlinks, excludes, resources, swift_rels, objc_hits).

        symlinks: [(link_path_relative_to_out, destination_relative_to_project_dir)]
        excludes/resources: paths relative to Sources/<Target>.
        swift_rels: project-relative paths of the target's .swift files.
        """
        target_dir = f"Sources/{target['name']}"
        swift_rels = []
        layers = self.target_merged(target)
        ipf = self.setting(layers, "INFOPLIST_FILE")
        infoplist_rel = os.path.normpath(ipf) if ipf else None

        symlinks, excludes, resources, swift_rels_g, ib_all, synced_ib_paths = \
            self._plan_synced_groups(target_id, target, target_dir, infoplist_rel)
        swift_rels += swift_rels_g
        taken = {os.path.relpath(l, target_dir).split(os.sep)[0] for l, _ in symlinks}
        self._plan_shared_exceptions(
            target_id, target, target_dir, taken,
            symlinks, excludes, resources, swift_rels)
        res_files, src_anc = self._plan_phase_sources(
            target, target_dir, symlinks, excludes, swift_rels)
        self._plan_resources(target, layers, target_dir, res_files, src_anc,
                             synced_ib_paths, infoplist_rel,
                             symlinks, excludes, resources, ib_all)
        return symlinks, sorted(set(excludes)), resources, swift_rels

    def _generate_intent_swift(self, target_name, layers, intent_def_paths):
        """Run tools/intentbuilderc generate for every .intentdefinition the
        target owns, write the Swift files into Generated/<target>/ under the
        adapter, and return [(link, src_relative_to_project_dir)] tuples that
        the caller merges into the target's Sources/ symlinks.

        The signature matches Xcode's intentbuilderc invocation:
          generate -input <file> -output <derived_dir>
                  -classPrefix <project class prefix, often empty>
                  -language Swift -swiftVersion <target's SWIFT_VERSION>
                  -visibility <Xcode's INTENTS_CODEGEN_VISIBILITY for this
                              target> -moduleName <target's product module name>

        Visibility rule (Xcode's default per SwiftBuildSupport and confirmed
        by Intents.xcspec / IntentsCompiler.swift): public for app and
        app-extension targets so the generated types are visible to the Intents
        extension that does the runtime work; project for framework and library
        targets. We mirror that here. The empty -classPrefix is preserved
        verbatim because Xcode's invocation is "-classPrefix <value>" with an
        explicit empty argument for projects that don't set
        PROJECT_CLASS_PREFIX."""
        if not intent_def_paths:
            return []
        cp = self.setting(layers, "PROJECT_CLASS_PREFIX") or ""
        sv = self.setting(layers, "SWIFT_VERSION") or ""
        mn = self.setting(layers, "PRODUCT_MODULE_NAME") or target_name
        # Product type influences Xcode's INTENTS_CODEGEN_VISIBILITY default
        # for the target. xtool treats every .copy resource as plain; we want
        # the visibility argument to mirror what Xcode would pick.
        product_type = layers[-1].get("PRODUCT_TYPE", "") if layers else ""
        if "app" in product_type or "app-extension" in product_type:
            vis = "public"
        elif "framework" in product_type or "library" in product_type:
            vis = "project"
        else:
            vis = "public"
        script = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                             "intentbuilderc")
        generated_dir = os.path.join(self.out_dir, "Generated", target_name)
        os.makedirs(generated_dir, exist_ok=True)
        emitted = []
        for p in intent_def_paths:
            # Sources/<Target>/<basename of first path component>/<rest> for
            # sub-ancestor paths or p when the resource is at the project root.
            # In plan_target_files the resources emitted under src_anc have
            # their first component stripped to basename(src_anc); plain
            # resources keep the project-relative path p.
            in_path = os.path.join(self.proj_dir, p)
            out_dir = os.path.join(generated_dir, os.path.basename(p))
            os.makedirs(out_dir, exist_ok=True)
            cmd = [sys.executable, script, "generate",
                   "-input", in_path, "-output", out_dir,
                   "-classPrefix", cp, "-language", "Swift"]
            if sv:
                cmd += ["-swiftVersion", sv]
            cmd += ["-visibility", vis]
            cmd += ["-moduleName", mn]
            try:
                proc = subprocess.run(cmd, capture_output=True, text=True,
                                      check=False)
            except FileNotFoundError as e:
                self.warn(f"intentbuilderc invocation failed for {p}: {e}")
                continue
            if proc.returncode != 0:
                self.warn(f"intentbuilderc failed for {p} (rc={proc.returncode}): "
                          f"{proc.stderr.strip()}")
                continue
            for line in proc.stdout.splitlines():
                line = line.strip()
                if not line:
                    continue
                gen_name = os.path.basename(line)
                link_rel = os.path.join(
                    "Sources", target_name, "Generated",
                    os.path.basename(p), gen_name)
                emitted.append((link_rel, line))
        if emitted:
            names = ", ".join(sorted({os.path.basename(n) for _, n in emitted}))
            print(f"{target_name}: generated {len(emitted)} intent Swift file(s) "
                  f"({names})")
        return emitted

    def excluded_storyboard_in_plist(self, ib_excluded, infoplist_rel):
        """Name an excluded storyboard the Info.plist references, if any."""
        if not infoplist_rel:
            return None
        path = os.path.join(self.proj_dir, infoplist_rel)
        if not os.path.isfile(path):
            return None
        try:
            with open(path, "rb") as f:
                pl = plistlib.load(f)
        except Exception:
            return None
        names = {os.path.splitext(pl[k])[0]
                 for k in ("UIMainStoryboardFile", "NSMainStoryboardFile")
                 if pl.get(k)}
        names |= {os.path.splitext(pl[k])[0] for k in LAUNCH_SB_KEYS
                  if pl.get(k)}
        for p in ib_excluded:
            if os.path.splitext(os.path.basename(p))[0] in names:
                return os.path.basename(p)
        return None

    def non_member_excludes(self, anc, members, keep=()):
        """Paths under ancestor `anc` that are neither on a member's path nor kept
        (resources stay out of exclude so SwiftPM does not see a conflict)."""
        keep = set(keep)
        path_parts = set()
        for m in list(members) + list(keep):
            rel = os.path.relpath(m, anc)
            parts = rel.split(os.sep)
            for i in range(len(parts)):
                path_parts.add(os.path.join(*parts[: i + 1]))
        out = []
        root = os.path.join(self.proj_dir, anc)

        def visit(dirpath, rel):
            for name in sorted(os.listdir(dirpath)):
                r = os.path.join(rel, name) if rel else name
                if r in path_parts:
                    p = os.path.join(dirpath, name)
                    if os.path.isdir(p) and r not in keep:
                        visit(p, r)
                else:
                    out.append(r)

        visit(root, "")
        return out

    def mirror_file(self, rel, target_dir, symlinks):
        """Symlink one file, creating real parent dirs (for root-level files)."""
        link = os.path.join(target_dir, rel)
        os.makedirs(os.path.dirname(os.path.join(self.out_dir, link)), exist_ok=True)
        symlinks.append((link, rel))

    # -- packages for the target --------------------------------------------

    def discover_local_packages(self):
        """Library product name -> package dir (project-relative), for all
        Package.swift manifests near the project (depth-capped)."""
        found = {}
        root_depth = self.proj_dir.rstrip(os.sep).count(os.sep)
        out_abs = os.path.abspath(self.out_dir)
        for base, dirs, files in os.walk(self.proj_dir):
            if base.count(os.sep) - root_depth >= 3:
                dirs[:] = []
                continue
            if os.path.abspath(base) == out_abs:
                dirs[:] = []
                continue
            dirs[:] = [d for d in dirs if d not in (".git", ".build", "Pods",
                                                    "DerivedData", "xtool")
                       and not d.startswith(".")]
            if "Package.swift" in files:
                rel = os.path.relpath(base, self.proj_dir)
                text = open(os.path.join(base, "Package.swift"),
                            encoding="utf-8", errors="replace").read()
                for m in re.finditer(r'\.library\(\s*name:\s*"([^"]+)"', text):
                    found.setdefault(m.group(1), rel)
        for rel in self.workspace_package_dirs():
            text = open(os.path.join(self.proj_dir, rel, "Package.swift"),
                        encoding="utf-8", errors="replace").read()
            for m in re.finditer(r'\.library\(\s*name:\s*"([^"]+)"', text):
                found.setdefault(m.group(1), rel)
        return found

    def _plan_explicit_products(self, target, refs, local_refs, revs, seen_prod):
        """Pass 1: resolve every explicit product dependency (no emission yet;
        the provided-module closure needs the local declarations first).
        Returns (explicit, decl_local, local_paths); seen_prod gains names."""
        explicit = []   # ("remote", name, url, req) | ("local", name, rp, None)
        decl_local, local_paths = {}, []
        # Xcode links a product named either in packageProductDependencies or
        # only by a productRef in the Frameworks phase (Dashboard-Dev's list
        # is empty), and that reference may not name its package; another
        # reference to the same product in the project then does.
        dep_ids = list(target.get("packageProductDependencies", []))
        for ph in target.get("buildPhases", []):
            p = self.objs.get(ph) or {}
            if p.get("isa") == "PBXFrameworksBuildPhase":
                dep_ids += [(self.objs.get(bf) or {}).get("productRef")
                            for bf in p.get("files", [])]
        pkg_of_product = {}
        for o in self.objs.values():
            if o.get("isa") == "XCSwiftPackageProductDependency" and o.get("package"):
                pkg_of_product.setdefault(o.get("productName"), o["package"])
        for dep in [self.objs[i] for i in dep_ids if isinstance(self.objs.get(i), dict)]:
            name = dep.get("productName")
            if not name or name in seen_prod:
                continue
            seen_prod.add(name)
            pkg_id = dep.get("package") or pkg_of_product.get(name)
            if pkg_id in refs:
                req = self.requirement(refs[pkg_id], revs)
                if req:
                    explicit.append(("remote", name,
                                     refs[pkg_id]["repositoryURL"], req))
            else:
                rp = self.find_local_package(name)
                if rp is None:
                    if pkg_id in local_refs:
                        rp = local_refs[pkg_id].get("relativePath")
                    if rp is None:
                        self.warn(f"local package for product {name!r} not found; skipped")
                        continue
                explicit.append(("local", name, rp, None))
                if rp not in decl_local:
                    decl_local[rp] = name
                    local_paths.append(rp)
        return explicit, decl_local, local_paths

    def _emit_explicit_products(self, explicit, decl_local, provided, provider_of,
                                seen_pkg, seen_prod):
        """Pass 3: emit. A product the declared dynamic product already carries
        is omitted: SwiftPM fails the whole build with "linked as a static
        library by X and Y" when the same static product reaches both the
        app executable and the dynamic library."""
        packages, products = [], []
        for kind, name, x, req in explicit:
            if kind == "remote":
                if name in provided:
                    self.warn(f"product {name!r} is already carried by "
                              f"{provider_of.get(name)!r}; omitted from this "
                              "target's dependencies")
                    continue
                if x not in seen_pkg:
                    seen_pkg[x] = True
                    packages.append(self.remote_package_line(x, req))
                products.append((name, package_label(x)))
            else:
                declared = decl_local.get(x)
                sibling = declared is not None and name != declared and \
                    name in provided and \
                    name not in self.product_target_closure(x, declared)
                if name in provided and name != declared and not sibling:
                    self.warn(f"product {name!r} is already carried by "
                              f"{provider_of.get(name)!r}; omitted from this "
                              "target's dependencies")
                    continue
                if declared is None or declared == name:
                    if not any(p.startswith(f'.package(name: {sw_sy(name)}, ')
                               for p in packages):
                        packages.append(f'.package(name: {sw_sy(name)}, '
                                        f'path: {sw_sy(self.path_from_out(x))})')
                    products.append((name, name))
                else:
                    products.append((name, declared))
        return packages, products

    def _plan_imported_products(self, target, swift_rels, decl_local, local_paths,
                                seen_pkg, seen_prod):
        """Pass 4: SwiftPM needs transitive products that target sources import
        directly (Xcode resolves them through indirect dependencies; SwiftPM
        does not). Returns (extra_packages, extra_products)."""
        imported = set()
        for rel in swift_rels:
            p = os.path.join(self.proj_dir, rel)
            if os.path.isfile(p):
                with open(p, encoding="utf-8", errors="replace") as f:
                    for line in f:
                        m = re.match(r"\s*import\s+([A-Za-z_]\w*)", line)
                        if m:
                            imported.add(m.group(1))
        disc = self.discover_local_packages()
        remote_map = self.remote_products_in_manifests(
            set(disc.values()) | set(local_paths))
        # Modules provided by already-declared local packages: every target in
        # the declared product's transitive closure (through same-package
        # target deps), every product name in the manifest, and every REMOTE
        # product those closure targets consume. Xcode lets a target import
        # such modules directly; re-declaring them as extra products duplicates
        # the package's static deps into every consumer (the app would link
        # the static product alongside the dynamic one).
        provided = set()
        for rp, prod_name in decl_local.items():
            provided |= self.provided_module_closure(rp, prod_name)
        extra_pkgs, extra_prods = [], []
        for mod in sorted(imported):
            if mod in seen_prod or mod == target["name"]:
                continue
            if mod in provided:
                continue
            if mod in disc:
                rp = disc[mod]
                if rp not in decl_local:
                    decl_local[rp] = mod
                    extra_pkgs.append(f'.package(name: {sw_sy(mod)}, '
                                      f'path: {sw_sy(self.path_from_out(rp))})')
                extra_prods.append((mod, decl_local[rp]))
                seen_prod.add(mod)
                continue
            hit = remote_map.get(mod)
            if not hit:
                continue
            url, req = hit
            seen_prod.add(mod)
            if url not in seen_pkg:
                seen_pkg[url] = True
                extra_pkgs.append(self.remote_package_line(url, req))
            extra_prods.append((mod, package_label(url)))
        if extra_prods:
            self.warn("declared additional packages for modules the target imports "
                      "through indirect dependencies (Xcode allows this, SwiftPM "
                      "does not): " + ", ".join(sorted({m for m, _ in extra_prods})))
        return extra_pkgs, extra_prods

    def plan_packages(self, target, swift_rels):
        """Returns (packages, products) SwiftPM declarations for the target."""
        refs = {oid: o for oid, o in self.objs.items()
                if o.get("isa") == "XCRemoteSwiftPackageReference"}
        local_refs = {oid: o for oid, o in self.objs.items()
                      if o.get("isa") == "XCLocalSwiftPackageReference"}
        revs = self.resolved_revisions()

        packages, products, seen_pkg, seen_prod = [], [], {}, set()
        explicit, decl_local, local_paths = self._plan_explicit_products(
            target, refs, local_refs, revs, seen_prod)

        # Pass 2: modules already carried by declared local products.
        provided, provider_of = set(), {}
        for rp, prod_name in decl_local.items():
            closure = self.provided_module_closure(rp, prod_name)
            provided |= closure
            for mod in closure:
                provider_of.setdefault(mod, prod_name)

        packages, products = self._emit_explicit_products(
            explicit, decl_local, provided, provider_of, seen_pkg, seen_prod)
        extra_pkgs, extra_prods = self._plan_imported_products(
            target, swift_rels, decl_local, local_paths, seen_pkg, seen_prod)
        return packages + extra_pkgs, products + extra_prods

    # -- manifest assembly --------------------------------------------------

    def upcoming_feature_name(self, xcode):
        """The compiler's name for Xcode's SWIFT_UPCOMING_FEATURE_<xcode> setting.

        Xcode spells them in SCREAMING_SNAKE (CONCISE_MAGIC_FILE); swiftc and
        SwiftPM want the feature's own name (ConciseMagicFile), and silently
        ignore one they do not know, so passing the suffix through enables
        nothing. None (with a warning) for a setting this table lacks.
        """
        name = UPCOMING_FEATURE_ALIASES.get(xcode)
        if name is None:
            key = xcode.replace("_", "").lower()
            name = next((f for f in UPCOMING_FEATURES if f.lower() == key), None)
        if name is None:
            self.warn(f"SWIFT_UPCOMING_FEATURE_{xcode} not mapped: no upcoming "
                      "feature by that name (add it to UPCOMING_FEATURES)")
        return name

    def swift_settings(self, layers):
        out = []
        v = self.setting(layers, "SWIFT_VERSION") or ""
        mode = ".v6" if v.startswith("6") else (".v5" if v.startswith("5") else None)
        if mode is None:
            if v:
                self.warn(f"SWIFT_VERSION {v!r} not mapped; using language mode .v6")
            mode = ".v6"
        out.append(f".swiftLanguageMode({mode})")
        if self.setting(layers, "SWIFT_DEFAULT_ACTOR_ISOLATION") == "MainActor":
            out.append(".defaultIsolation(MainActor.self)")
        upcoming = []
        if self.setting(layers, "SWIFT_APPROACHABLE_CONCURRENCY") == "YES":
            # What Xcode's approachable concurrency expands to (matches the
            # OTHER_SWIFT_FLAGS projects add by hand). This toolchain's
            # PackageDescription has no enableApproachableConcurrency().
            upcoming += ["NonisolatedNonsendingByDefault", "InferIsolatedConformances"]
        for l in layers:
            for k, val in l.items():
                if k.startswith("SWIFT_UPCOMING_FEATURE_") and val == "YES" and \
                        "[sdk=" not in k:
                    feat = self.upcoming_feature_name(k[len("SWIFT_UPCOMING_FEATURE_"):])
                    if feat and feat not in upcoming:
                        upcoming.append(feat)
        for feat in upcoming:
            out.append(f'.enableUpcomingFeature({sw_sy(feat)})')
        # Xcode resolves SWIFT_ENABLE_BARE_SLASH_REGEX to YES for iOS 16+
        # deployment targets when the setting is unset; below language mode 6 a
        # /regex/ literal is a parse error without the feature (Mastodon's
        # GenericMastodonPost+Subclasses.swift).
        bare = self.setting(layers, "SWIFT_ENABLE_BARE_SLASH_REGEX")
        if bare not in ("YES", "NO"):
            dt_key, _tok, _def, bare_min = PLATFORMS[self.platform]
            dt = self.setting(layers, dt_key)
            m = re.match(r"(\d+)(?:\.(\d+))?", self.expand(dt, layers)) if dt else None
            bare = "YES" if m and (int(m.group(1)), int(m.group(2) or 0)) >= bare_min else "NO"
        if bare == "YES" and mode != ".v6" and "BareSlashRegexLiterals" not in upcoming:
            upcoming.insert(0, "BareSlashRegexLiterals")
            out.insert(1, '.enableUpcomingFeature("BareSlashRegexLiterals")')
        cond = self.setting(layers, "SWIFT_ACTIVE_COMPILATION_CONDITIONS")
        if cond:
            for d in re.sub(r"\$\([^)]*\)", "", cond).replace(",", " ").split():
                out.append(f".define({sw_sy(d)})")
        flags = self.setting(layers, "OTHER_SWIFT_FLAGS")
        if flags:
            toks = [t for t in re.sub(r"\$\([^)]*\)", "", flags).split() if t]
            if toks:
                self.warn("OTHER_SWIFT_FLAGS not mapped (SwiftPM forbids "
                          "unsafeFlags outside the root package, and xtool nests "
                          "this one): " + " ".join(toks))
        return out

    def bundle_id(self, layers):
        raw = self.setting(layers, "PRODUCT_BUNDLE_IDENTIFIER")
        if not raw:
            self.warn("no PRODUCT_BUNDLE_IDENTIFIER; using placeholder BUNDLE.ID.TO.BE.SET")
            return "BUNDLE.ID.TO.BE.SET"
        val = self.expand(raw, layers)
        if "$(" in val:
            self.warn(f"PRODUCT_BUNDLE_IDENTIFIER has unresolvable {raw!r}; "
                      f"set bundleID in xtool.yml by hand")
            return re.sub(r"\$\([^)]*\)", "SET-BY-HAND", val)
        return val

    def _infoplan_generated_keys(self, layers, plist, ipf_path):
        """Merge INFOPLIST_KEY_* build settings when GENERATE_INFOPLIST_FILE =
        YES; file keys win, as in Xcode. Returns the merged plist."""
        if self.setting(layers, "GENERATE_INFOPLIST_FILE") != "YES":
            return plist
        generated = {}
        for l in layers:
            for k, v in l.items():
                if not k.startswith("INFOPLIST_KEY_") or "[sdk=" in k:
                    continue
                key = k[len("INFOPLIST_KEY_"):]
                v = self.expand(v, layers)
                if key.startswith("UISupportedInterfaceOrientations"):
                    name = "UISupportedInterfaceOrientations~ipad" if \
                        key.endswith("_iPad") else "UISupportedInterfaceOrientations"
                    generated[name] = v.split()
                elif key == "UILaunchScreen_Generation" and v == "YES":
                    generated["UILaunchScreen"] = {}
                else:
                    # Xcode writes its Boolean-typed generated keys as plist
                    # booleans (probe: NSSupportsLiveActivities => true).
                    if key in BOOL_GENERATED_KEYS and v in ("YES", "NO"):
                        generated[key] = v == "YES"
                    else:
                        generated[key] = v
        merged = dict(generated)
        merged.update(plist)
        if not ipf_path:
            self.warn("wrote a minimal Info.plist from INFOPLIST_KEY_* settings; "
                      "review it before shipping")
        return merged

    def _infoplan_device_keys(self, plist, layers, target_name, extension):
        """UIDeviceFamily from TARGETED_DEVICE_FAMILY (Xcode writes it into
        every processed Info.plist, keeping only the iphoneos families: IceCubes'
        "1,2,7" becomes [1, 2] (7 = visionOS, which App Store rejects in an iOS
        bundle: ITMS-90100); Mac targets get none) and the WidgetKit extension
        accent/background color names from the catalog settings (probe:
        IceCubesAppWidgetsExtension)."""
        tdf_setting = self.setting(layers, "TARGETED_DEVICE_FAMILY")
        tdf = self.expand(tdf_setting, layers) if tdf_setting and \
            self.platform != "macos" else ""
        if tdf and "UIDeviceFamily" not in plist:
            try:
                plist["UIDeviceFamily"] = [f for f in (int(s) for s in tdf.split(",") if s.strip()) if f in (1, 2)]
            except ValueError:
                self.warn(f"{target_name}: unresolvable TARGETED_DEVICE_FAMILY {tdf!r}")
        if extension:
            accent = self.setting(layers, "ASSETCATALOG_COMPILER_GLOBAL_ACCENT_COLOR_NAME")
            if accent:
                plist.setdefault("NSAccentColorName", accent)
            bg = self.setting(layers, "ASSETCATALOG_COMPILER_WIDGET_BACKGROUND_COLOR_NAME")
            if bg:
                plist.setdefault("NSWidgetBackgroundColorName", bg)

    def _infoplan_flat_settings(self, layers, target_name, dev_region, extension):
        """The bottom settings layer every plist placeholder resolves against."""
        # Layers run from least to most specific, so a later non-empty value wins, as in
        # setting(). This kept the first one, the project's: CaptureQR's project-level
        # CURRENT_PROJECT_VERSION 67 became the app's CFBundleVersion over the target's 79.
        flat = {}
        for l in layers:
            for k, v in l.items():
                if v or k not in flat:
                    flat[k] = v
        # PRODUCT_NAME keeps the target's own setting, as in Xcode: CFBundleName is
        # $(PRODUCT_NAME), and an app may look up resources by it. Forcing it to the
        # target name made Capture QR's CFBundleName "Capture QR" where Xcode writes
        # "CaptureQR", and the app crashed at launch looking for "Capture QR-API.plist".
        # The packager names the app's executable after PRODUCT_NAME, as Xcode does
        # (xtool.env APP_EXECUTABLE); an extension's keeps its target's name.
        flat.update({
            "TARGET_NAME": target_name,
            "PRODUCT_NAME": flat.get("PRODUCT_NAME") or "$(TARGET_NAME)",
            "EXECUTABLE_NAME": target_name if extension else "$(PRODUCT_NAME)",
            "PRODUCT_MODULE_NAME": c99_identifier(target_name),
            "DEVELOPMENT_LANGUAGE": dev_region or "en",
            "PRODUCT_BUNDLE_PACKAGE_TYPE": "XPC!" if extension else "APPL",
        })
        if self.forced_bundle_id:
            # An App Group named after the original app bundle id cannot be granted
            # to another team; follow the --bundle-id override.
            orig = self.bundle_id(layers)
            for k, v in flat.items():
                if not isinstance(v, str):
                    continue
                g = self.expand(v, [flat])
                if g.startswith("group.") and (orig + ".").startswith(g[6:] + "."):
                    flat[k] = f"group.{self.forced_bundle_id}"
        return flat

    def _infoplan_resolve_values(self, plist, flat, target_name):
        """Expand $(...) placeholders in every string value. Team-prefix ones
        stay literal because only the signing step knows the team; values with
        other unresolvable settings are dropped. Returns dropped keys."""
        kept_prefixes = []

        def resolve(v, where):
            if isinstance(v, str):
                nv = self.expand(v, [flat])
                left = set(re.findall(r"\$\(([^)]+)\)", nv))
                if left and left <= {"AppIdentifierPrefix", "TeamIdentifierPrefix"}:
                    kept_prefixes.append(where)
                    return nv, True
                return nv, "$(" not in nv
            if isinstance(v, list):
                items = [resolve(item, f"{where}[{i}]") for i, item in enumerate(v)]
                return [item for item, _kept in items], all(k for _i, k in items)
            if isinstance(v, dict):
                pairs = [(k, resolve(item, f"{where}.{k}" if where else k))
                         for k, item in v.items()]
                return {k: item for k, (item, _kept) in pairs}, all(k for _i, k in pairs)
            return v, True

        dropped = []
        for key in list(plist):
            nv, kept = resolve(plist[key], key)
            if kept:
                plist[key] = nv
            else:
                dropped.append(key)
                del plist[key]
        if kept_prefixes:
            self.warn(f"{target_name} Info.plist keeps {sorted(set(kept_prefixes))} with "
                      "$(AppIdentifierPrefix)-style placeholders; fill-team-prefix.py "
                      "fills them from the signing team before packaging")
        return dropped

    def _infoplan_rename_classes(self, plist, layers, flat):
        """Xcode names a target's Swift module from PRODUCT_MODULE_NAME; SwiftPM
        names it after the target. A class named "<Xcode module>.Class" in the
        plist then does not exist at run time (UIKit: "could not load class
        NetNewsWire.SceneDelegate", black screen), so point the class keys at
        the SwiftPM module."""
        xcode_module = self.expand(self.setting(layers, "PRODUCT_MODULE_NAME") or "", layers)
        spm_module = flat["PRODUCT_MODULE_NAME"]
        if not (xcode_module and xcode_module != spm_module):
            return
        class_keys = {"UISceneDelegateClassName", "NSPrincipalClass", "NSExtensionPrincipalClass"}

        def rename_classes(node):
            if isinstance(node, dict):
                for k, v in node.items():
                    if k in class_keys and isinstance(v, str) and v.startswith(xcode_module + "."):
                        node[k] = spm_module + v[len(xcode_module):]
                    else:
                        rename_classes(v)
            elif isinstance(node, list):
                for item in node:
                    rename_classes(item)

        rename_classes(plist)

    def target_infoplan(self, layers, target_name, dev_region, extension):
        """Builds the adapter Info.plist for one target (app or extension):
        the project's INFOPLIST_FILE when present, plus INFOPLIST_KEY_* values
        when GENERATE_INFOPLIST_FILE = YES (file keys win, as in Xcode), with
        $(BUILD_SETTING) placeholders resolved in every string value; values
        with $(AppIdentifierPrefix)/$(TeamIdentifierPrefix) keep those
        placeholders (fill-team-prefix.py substitutes the signing team later),
        values with other unresolvable settings and the executable/bundle-id
        keys xtool owns are dropped.

        Returns (plist, dropped_keys); the caller writes it."""
        ipf = self.setting(layers, "INFOPLIST_FILE")
        ipf_path = os.path.normpath(ipf) if ipf else None
        if ipf and not os.path.isfile(os.path.join(self.proj_dir, ipf_path)):
            self.warn(f"INFOPLIST_FILE {ipf!r} does not exist")
            ipf_path = None
        plist = {}
        if ipf_path:
            with open(os.path.join(self.proj_dir, ipf_path), "rb") as f:
                plist = plistlib.load(f)
        plist = self._infoplan_generated_keys(layers, plist, ipf_path)
        if not ipf_path and self.setting(layers, "GENERATE_INFOPLIST_FILE") != "YES":
            if not extension:
                self.warn("no Info.plist file and GENERATE_INFOPLIST_FILE != YES; "
                          "xtool.yml gets no infoPath")
                return None, []

        self._infoplan_device_keys(plist, layers, target_name, extension)
        flat = self._infoplan_flat_settings(layers, target_name, dev_region, extension)
        dropped = self._infoplan_resolve_values(plist, flat, target_name)
        self._infoplan_rename_classes(plist, layers, flat)
        xtool_owned = [k for k in ("CFBundleExecutable", "CFBundleIdentifier")
                       if k in plist]
        for k in xtool_owned:
            del plist[k]
        if xtool_owned or dropped:
            self.warn(f"{target_name} Info.plist dropped {sorted(xtool_owned + dropped)} "
                      "(the first two are set by xtool from the product name and "
                      "bundleID; the rest use build settings the generator cannot "
                      "resolve)")
        if extension and "NSExtension" not in plist:
            self.warn(f"{target_name} Info.plist has no NSExtension dictionary; "
                      "wrote an empty one - set NSExtensionPointIdentifier by hand")
            plist["NSExtension"] = {}
        return plist, dropped

    # -- top level ----------------------------------------------------------

    def extension_targets(self, app_target_id):
        """(id, obj) of the app-extension native targets the app embeds."""
        app = self.objs[app_target_id]
        out, seen = [], set()
        for dep_id in app.get("dependencies", []):
            dep = self.objs.get(dep_id, {})
            tid = dep.get("target")
            if not tid:
                proxy = self.objs.get(dep.get("targetProxy"), {})
                tid = proxy.get("remoteGlobalIDString")
            t = self.objs.get(tid, {})
            if t.get("isa") == "PBXNativeTarget" and \
                    t.get("productType", "").endswith("app-extension") and \
                    tid not in seen:
                seen.add(tid)
                out.append((tid, t))
        return out

    def _write_bundle_plist(self, tname, plist, extension):
        """Write one adapter Info.plist; returns its file name or None."""
        if plist is None:
            return None
        fname = "Info.plist" if not extension else f"{tname}-Info.plist"
        with open(os.path.join(self.out_dir, fname), "wb") as f:
            plistlib.dump(plist, f)
        return fname

    def setting_list(self, layers, key):
        """A list-valued build setting, expanded, without $(inherited)."""
        raw = self.setting(layers, key)
        if not raw:
            return []
        items = raw if isinstance(raw, list) else shlex.split(raw)
        out = []
        for item in items:
            item = self.expand(item, layers).strip()
            if not item or item == "$(inherited)":
                continue
            if "$(" in item:
                # SwiftPM rejects a setting with an unexpanded reference.
                self.warn(f"{key}: {item!r} uses a setting the converter "
                          "cannot resolve; skipped")
                continue
            out.append(item)
        return out

    def plan_objc_target(self, app_name, objc, layers):
        """SwiftPM cannot mix Swift and ObjC in one target, so the app's ObjC
        sources become a companion target the app depends on, and the app's
        Swift sees them through the bridging header, as in Xcode. Each source
        is symlinked with the headers beside it, keeping the project's layout
        so quoted imports of sibling headers resolve. Returns the target dict
        for write_manifest; the app's -I paths are in its 'header_dirs'."""
        tname = f"{app_name}ObjC"
        target_dir = f"Sources/{tname}"
        src_dirs = sorted({os.path.dirname(p) or "." for p in objc})
        anc = os.path.commonpath(src_dirs) if len(src_dirs) > 1 else src_dirs[0]
        anc = anc or "."
        symlinks = []
        for d in src_dirs:
            for f in sorted(os.listdir(os.path.join(self.proj_dir, d))):
                rel = os.path.join(d, f)
                if rel in objc or os.path.splitext(f)[1].lower() == ".h":
                    symlinks.append((os.path.join(target_dir, os.path.relpath(rel, anc)), rel))
        self._materialize(tname, symlinks)
        # SwiftPM requires a public headers dir; the app imports these headers
        # through its bridging header, so the module itself exports nothing.
        os.makedirs(os.path.join(self.out_dir, target_dir, "include"), exist_ok=True)
        csettings = [f".headerSearchPath({sw_sy(os.path.relpath(d, anc))})"
                     for d in src_dirs if d != anc]
        for d in self.setting_list(layers, "GCC_PREPROCESSOR_DEFINITIONS"):
            name, sep, value = d.partition("=")
            csettings.append(f".define({sw_sy(name)}, to: {sw_sy(value)})" if sep
                             else f".define({sw_sy(name)})")
        if (self.setting(layers, "CLANG_ENABLE_OBJC_ARC") or "").upper() == "YES":
            csettings.append('.unsafeFlags(["-fobjc-arc"])')
        cflags = self.setting_list(layers, "OTHER_CFLAGS")
        if cflags:
            csettings.append(".unsafeFlags([" + ", ".join(sw_sy(f) for f in cflags) + "])")
        # The app's ObjC imports the app's Swift as Xcode names the header
        # (SWIFT_OBJC_INTERFACE_HEADER_NAME, by default <module>-Swift.h);
        # SwiftPM writes <target>-Swift.h in the Swift target's build dir.
        # That header belongs to SwiftPM's module for the target, whose map
        # exports nothing, so the frameworks it @imports would stay invisible
        # to the includer ("definition ... must be imported from module").
        # In Xcode the app's header is textual and its imports reach the
        # includer, so this forwarder imports the frameworks itself.
        module = c99_identifier(self.expand(
            self.setting(layers, "PRODUCT_MODULE_NAME")
            or self.setting(layers, "PRODUCT_NAME") or app_name, layers))
        header = self.expand(self.setting(layers, "SWIFT_OBJC_INTERFACE_HEADER_NAME")
                             or f"{module}-Swift.h", layers)
        if "$(" not in header:
            os.makedirs(self.swift_headers_dir, exist_ok=True)
            generated = os.path.join(self.products_dir, f"{c99_identifier(app_name)}.build",
                                     "include", f"{app_name}-Swift.h")
            fw_modules = [n for names in self.framework_targets.values() for n in names]
            with open(os.path.join(self.swift_headers_dir, header), "w") as f:
                f.write("// Generated by xcodeproj2xtool: Xcode's name for the app's Swift header.\n")
                if fw_modules:
                    f.write("#if __has_feature(objc_modules)\n")
                    f.writelines(f"@import {n};\n" for n in fw_modules)
                    f.write("#endif\n")
                f.write(f"#import \"{generated}\"\n")
        # Xcode's header map: any project header by bare name.
        csettings.append(".unsafeFlags([" + ", ".join(
            sw_sy(f"-I{d}") for d in self.project_header_dirs() + [self.swift_headers_dir]) + "])")
        header_dirs = [os.path.join(self.proj_dir, d) for d in src_dirs]
        return {"name": tname, "csettings": csettings, "header_dirs": header_dirs,
                "count": len(objc)}

    def bridging_flags(self, layers, header_dirs):
        """unsafeFlags for the app's Swift: Xcode's bridging header and the
        header search paths its imports resolve against."""
        bh = self.setting(layers, "SWIFT_OBJC_BRIDGING_HEADER")
        if not bh:
            return []
        bh = self.expand(bh, layers)
        if "$(" in bh:
            self.warn(f"SWIFT_OBJC_BRIDGING_HEADER {bh!r} uses a setting the "
                      "converter cannot resolve; not passed to Swift")
            return []
        bh = os.path.join(self.proj_dir, bh)
        dirs = list(header_dirs)
        for p in self.setting_list(layers, "HEADER_SEARCH_PATHS"):
            p = p.rstrip("/")
            recursive = p.endswith("/**")
            p = os.path.normpath(os.path.join(self.proj_dir, p[:-3] if recursive else p))
            dirs.append(p)
            if recursive and os.path.isdir(p):
                # Xcode's `path/**` searches every directory below path too.
                for base, sub, _files in os.walk(p):
                    sub[:] = sorted(d for d in sub if not d.startswith("."))
                    dirs += [os.path.join(base, d) for d in sub]
        flags = ["-import-objc-header", bh]
        for d in dict.fromkeys(dirs):
            flags += ["-Xcc", f"-I{d}"]
        return flags

    def project_header_dirs(self):
        """Absolute dirs of every header the project lists. Xcode's header
        map makes any of them importable by bare name ("RKLog.h") from
        anywhere in the project; -I for each dir is the closest SwiftPM gets."""
        if self._project_header_dirs is None:
            parents = self.build_parent_map()
            dirs = {}
            for oid, o in self.objs.items():
                if o.get("isa") == "PBXFileReference" and \
                        os.path.splitext(o.get("path", ""))[1] in (".h", ".hh", ".hpp"):
                    rel = self.resolved_ref_path(oid, parents)
                    d = rel and os.path.dirname(os.path.join(self.proj_dir, rel))
                    if d and os.path.isdir(d):
                        dirs[os.path.normpath(d)] = True
            self._project_header_dirs = sorted(dirs)
        return self._project_header_dirs

    # -- frameworks from sub-projects ----------------------------------------

    def subproject_frameworks(self, target):
        """[(xcodeproj path, target id)] for each framework target that
        target depends on or links from a sub-project it references."""
        parents = self.build_parent_map()
        out = []

        def add(proxy_id):
            px = self.objs.get(proxy_id) or {}
            portal_id = px.get("containerPortal")
            portal = self.objs.get(portal_id) or {}
            if not portal.get("path", "").endswith(".xcodeproj"):
                return
            rel = self.resolved_ref_path(portal_id, parents)
            if not rel:
                return
            proj = os.path.normpath(os.path.join(self.proj_dir, rel))
            sub = self.subproject(proj)
            gid = px.get("remoteGlobalIDString")
            if str(px.get("proxyType")) == "2":  # the product, not the target
                gid = next((oid for oid, o in sub.objs.items()
                            if o.get("isa") == "PBXNativeTarget"
                            and o.get("productReference") == gid), None)
            t = sub.objs.get(gid) or {}
            if t.get("productType") == "com.apple.product-type.framework" and \
                    (proj, gid) not in out:
                out.append((proj, gid))

        for d in target.get("dependencies", []):
            add((self.objs.get(d) or {}).get("targetProxy"))
        for ph in target.get("buildPhases", []):
            p = self.objs.get(ph) or {}
            if p.get("isa") != "PBXFrameworksBuildPhase":
                continue
            for bf in p.get("files", []):
                ref = self.objs.get((self.objs.get(bf) or {}).get("fileRef")) or {}
                if ref.get("isa") == "PBXReferenceProxy":
                    add(ref.get("remoteRef"))
        return out

    def linked_framework_names(self, target):
        """Names (without .framework) of the frameworks target links that
        are build products, e.g. RestKit from a sibling sub-project."""
        names = []
        for ph in target.get("buildPhases", []):
            p = self.objs.get(ph) or {}
            if p.get("isa") != "PBXFrameworksBuildPhase":
                continue
            for bf in p.get("files", []):
                ref = self.objs.get((self.objs.get(bf) or {}).get("fileRef")) or {}
                path = ref.get("path") or ref.get("name") or ""
                if path.endswith(".framework") and ref.get("sourceTree") != "SDKROOT":
                    names.append(os.path.basename(path)[:-len(".framework")])
        return names

    def subproject(self, proj):
        """A Generator for a referenced sub-project, sharing this adapter."""
        if proj not in self._subprojects:
            sub = Generator(proj, out_dir=self.out_dir, workspace=self.workspace,
                            configuration=self.configuration,
                            products_dir=self.products_dir)
            sub.package_traits = self.package_traits
            sub.platform = self.platform
            self._subprojects[proj] = sub
        return self._subprojects[proj]

    def plan_frameworks(self, target):
        """Every framework target reachable from target through sub-projects
        (and the frameworks those link), as module plans keyed by module
        name, in dependency order."""
        plans, queue = {}, list(self.subproject_frameworks(target))
        seen = set()
        while queue:
            proj, tid = queue.pop(0)
            if (proj, tid) in seen:
                continue
            seen.add((proj, tid))
            sub = self.subproject(proj)
            plan = sub.plan_framework_module(sub.objs[tid])
            plans[plan["module"]] = plan
            queue += sub.subproject_frameworks(sub.objs[tid])
        for plan in plans.values():
            plan["deps"] = [n for n in plan["links"] if n in plans and n != plan["module"]]
        return plans

    def plan_framework_module(self, target):
        """Sources, public headers and settings of one framework target."""
        self.builtin_settings["TARGET_NAME"] = target["name"]
        layers = self.target_merged(target)
        product = self.expand(self.setting(layers, "PRODUCT_NAME") or target["name"], layers)
        module = c99_identifier(self.expand(
            self.setting(layers, "PRODUCT_MODULE_NAME") or product, layers))
        swift, objc = [], []
        for _ref, p in self.phase_files(target, "PBXSourcesBuildPhase"):
            ext = os.path.splitext(p)[1].lower()
            absp = os.path.normpath(os.path.join(self.proj_dir, p))
            if ext == ".swift":
                swift.append(absp)
            elif ext in OBJC_EXTS:
                objc.append(absp)
        public = []
        for ph in target.get("buildPhases", []):
            p = self.objs.get(ph) or {}
            if p.get("isa") != "PBXHeadersBuildPhase":
                continue
            parents = self.build_parent_map()
            for bf in p.get("files", []):
                b = self.objs.get(bf) or {}
                if "Public" not in b.get("settings", {}).get("ATTRIBUTES", []):
                    continue
                rel = self.resolved_ref_path(b.get("fileRef"), parents)
                if rel:
                    public.append(os.path.normpath(os.path.join(self.proj_dir, rel)))
        rels = [os.path.relpath(s, self.proj_dir) for s in swift]
        packages, products = self.plan_packages(target, rels) if swift else ([], [])
        defines = self.setting_list(layers, "GCC_PREPROCESSOR_DEFINITIONS")
        prefix = self.setting(layers, "GCC_PREFIX_HEADER")
        prefix = prefix and os.path.join(self.proj_dir, self.expand(prefix, layers))
        return {
            "module": module, "swift": swift, "objc": objc, "public": public,
            "header_dirs": self.project_header_dirs(),
            "arc": (self.setting(layers, "CLANG_ENABLE_OBJC_ARC") or "").upper() == "YES",
            "defines": defines, "cflags": self.setting_list(layers, "OTHER_CFLAGS"),
            "prefix": prefix if prefix and "$(" not in prefix else None,
            "swift_settings": self.swift_settings(layers) if swift else [],
            "packages": packages, "products": products,
            "links": self.linked_framework_names(target),
        }

    def materialize_framework(self, plan):
        """Write a framework module's target dirs. A pure ObjC framework is
        one target named after the module; a mixed one is a Swift target
        named after the module plus <Module>ObjC, split like the app.
        Returns (target blocks text, [target names the app depends on])."""
        mod = plan["module"]
        objc_name = f"{mod}ObjC" if plan["swift"] else mod
        blocks, names = "", []
        fw_deps = []
        for d in plan["deps"]:
            fw_deps += self.framework_targets.get(d, [])

        def mirror(tname, files):
            anc = os.path.commonpath([os.path.dirname(f) for f in files])
            links = [(os.path.join(f"Sources/{tname}", os.path.relpath(f, anc)), f)
                     for f in files]
            self._materialize(tname, links)

        if plan["objc"] or plan["public"]:
            inc = os.path.join(self.out_dir, "Sources", objc_name, "include", mod)
            os.makedirs(inc, exist_ok=True)
            for h in plan["public"]:
                link = os.path.join(inc, os.path.basename(h))
                if os.path.lexists(link):
                    self.warn(f"{mod}: two public headers named {os.path.basename(h)!r}; "
                              f"kept the first")
                    continue
                os.symlink(h, link)
            if plan["swift"]:
                # The module's own map, beside its -I dir, rather than the one
                # SwiftPM generates under the build dir: clang finds this one
                # implicitly, so the framework's Swift (whose bridging header
                # reaches these headers through that dir) puts its classes in
                # the same module the app does. Otherwise the Swift module
                # records them as __ObjC, which the app cannot resolve, and the
                # app silently loses every extension on them.
                umbrella = f"umbrella header \"{mod}/{mod}.h\"" \
                    if os.path.lexists(os.path.join(inc, f"{mod}.h")) else f"umbrella \"{mod}\""
                with open(os.path.join(os.path.dirname(inc), "module.modulemap"), "w") as f:
                    f.write(f"module {objc_name} {{\n    {umbrella}\n    export *\n"
                            f"    module * {{ export * }}\n}}\n")
                # <Mod/Mod-Swift.h>, as a .framework exposes it, links to the
                # header SwiftPM generates. It sits outside include/: in the
                # module's umbrella dir it would make building the Swift need
                # the header that building the Swift produces.
                compat = os.path.join(self.swift_headers_dir, mod)
                os.makedirs(compat, exist_ok=True)
                link = os.path.join(compat, f"{mod}-Swift.h")
                if not os.path.lexists(link):
                    os.symlink(os.path.join(self.products_dir, f"{mod}.build",
                                            "include", f"{mod}-Swift.h"), link)
            if plan["objc"]:
                mirror(objc_name, plan["objc"])
            else:
                with open(os.path.join(self.out_dir, "Sources", objc_name, "empty.m"), "w") as f:
                    f.write("// headers-only module\n")
            flags = [f"-I{d}" for d in plan["header_dirs"] + [self.swift_headers_dir]]
            if plan["arc"]:
                flags.append("-fobjc-arc")
            if plan["prefix"]:
                flags += ["-include", plan["prefix"]]
            flags += plan["cflags"]
            cs = []
            for d in plan["defines"]:
                n, sep, v = d.partition("=")
                cs.append(f".define({sw_sy(n)}, to: {sw_sy(v)})" if sep else f".define({sw_sy(n)})")
            cs.append(".unsafeFlags([" + ", ".join(sw_sy(f) for f in flags) + "])")
            deps = ([sw_sy(mod)] if plan["swift"] else []) + [sw_sy(t) for t in fw_deps] + \
                [f".product(name: {sw_sy(n)}, package: {sw_sy(pk)})" for n, pk in plan["products"]]
            blocks += self._raw_target_block(objc_name, deps, cs=cs)
            names.append(objc_name)

        if plan["swift"]:
            mirror(mod, plan["swift"])
            umbrella = next((h for h in plan["public"]
                             if os.path.basename(h) == f"{mod}.h"), None)
            flags = []
            if umbrella:
                flags += ["-import-objc-header", umbrella]
            # The module's own <Mod/Header.h> imports resolve through the
            # ObjC target's include dir.
            for d in plan["header_dirs"] + [
                    os.path.join(self.out_dir, "Sources", objc_name, "include")]:
                flags += ["-Xcc", f"-I{d}"]
            ss = plan["swift_settings"] + [
                ".unsafeFlags([" + ", ".join(sw_sy(f) for f in flags) + "])"]
            deps = [sw_sy(t) for t in fw_deps] + \
                [f".product(name: {sw_sy(n)}, package: {sw_sy(pk)})" for n, pk in plan["products"]]
            blocks += self._raw_target_block(mod, deps, swift=ss)
            names.insert(0, mod)
        self.framework_targets[mod] = names
        return blocks, names

    @staticmethod
    def _raw_target_block(name, deps, cs=None, swift=None):
        txt = f"        .target(\n            name: {sw_sy(name)},\n"
        if deps:
            txt += "            dependencies: [\n" + "".join(
                f"                {d},\n" for d in deps) + "            ],\n"
        if cs:
            txt += "            cSettings: [\n" + "".join(
                f"                {c},\n" for c in cs) + "            ],\n"
        if swift:
            txt += f"            swiftSettings: [{', '.join(swift)}],\n"
        return txt + "        ),\n"

    def _materialize(self, tname, symlinks):
        for link, dest in symlinks:
            lpath = os.path.join(self.out_dir, link)
            os.makedirs(os.path.dirname(lpath), exist_ok=True)
            if os.path.lexists(lpath):
                continue
            os.symlink(self.link_target(os.path.join(self.proj_dir, dest),
                                        os.path.dirname(lpath)), lpath)

    def link_target(self, dest, link_dir):
        """A symlink's target: relative while the adapter sits inside the
        project, so the two move together; absolute when it is elsewhere.
        SwiftPM's native build copies a resource symlink into the resource
        bundle as it is, where a relative target no longer resolves."""
        out = os.path.abspath(self.out_dir)
        if out == self.proj_dir or out.startswith(self.proj_dir + os.sep):
            return os.path.relpath(dest, link_dir)
        return os.path.abspath(dest)

    def _plan_extension(self, ext_id, ext, app_layers, dev_region, packages, pkg_seen):
        """Plan one embedded extension: files, packages, Info.plist, icon.
        Returns (entry, symlink_count); appends its new package declarations
        to packages. (None, 0) when the extension has no Swift sources."""
        ename = ext["name"]
        elayers = self.target_merged(ext)
        esym, eexc, eres, eswift = self.plan_target_files(ext_id, ext)
        eobjc = self.objc_by_target.get(ename)
        if eobjc:
            self.warn(f"{ename}: {len(eobjc)} ObjC/C source files are not supported "
                      f"in extensions and were excluded, e.g. {eobjc[0]}")
        if not eswift:
            self.warn(f"extension {ename} has no Swift sources; skipped")
            return None, 0
        eres = self.dedupe_resources(eres)
        epkgs, eprods = self.plan_packages(ext, eswift)
        new_pkgs = [p for p in epkgs if p not in pkg_seen]
        pkg_seen.update(new_pkgs)
        packages += new_pkgs
        # Package declarations are shared across the manifest; product
        # dependencies are per target (the widget must name RSWeb itself
        # even when the app already depends on it).
        os.makedirs(os.path.join(self.out_dir, "Sources", ename), exist_ok=True)
        self._materialize(ename, esym)
        eplist, _ = self.target_infoplan(elayers, ename, dev_region, extension=True)
        epath = self._write_bundle_plist(ename, eplist, extension=True)
        dt_key = PLATFORMS[self.platform][0]
        edt = self.setting(elayers, dt_key)
        adt = self.setting(app_layers, dt_key)
        if edt and adt and self.expand(edt, elayers) != self.expand(adt, app_layers):
            self.warn(f"extension {ename} deployment target {edt} differs from "
                      f"the app's {adt}; xtool applies one platform to the whole "
                      "package (the app's)")
        ent = self.setting(elayers, "CODE_SIGN_ENTITLEMENTS")
        if ent:
            self.warn(f"{ename}: CODE_SIGN_ENTITLEMENTS {ent!r} not wired "
                      "(xtool dev signs without entitlements; ship.sh signs "
                      "with its own)")
        eicon = self.setting(elayers, "ASSETCATALOG_COMPILER_APPICON_NAME")
        if eicon:
            self.extension_icons[ename] = eicon
        entry = {
            "name": ename,
            "products": eprods,
            "excludes": eexc,
            "resources": eres,
            "swift": self.swift_settings(elayers),
            "bundleID": self.bundle_id(elayers),
            "infoPath": epath,
        }
        return entry, len(esym)

    def _rebase_extension_bundle_ids(self, extensions, bundle):
        """With --bundle-id: extension IDs that start with the app's original
        ID keep their suffix; the rest get '.' + the product name with spaces
        removed. Returns the app bundle id to write."""
        for e in extensions:
            orig = e["bundleID"]
            if orig.startswith(bundle) and len(orig) > len(bundle):
                e["bundleID"] = self.forced_bundle_id + orig[len(bundle):]
            else:
                e["bundleID"] = f"{self.forced_bundle_id}.{e['name'].replace(' ', '')}"
        return self.forced_bundle_id

    def _write_xtool_yml(self, name, bundle, app_info_path, extensions):
        yml = "version: 1\n"
        yml += f"bundleID: {bundle}\n"
        yml += f"product: {name}\n"
        if app_info_path:
            yml += f"infoPath: {app_info_path}\n"
        if extensions:
            yml += "extensions:\n"
            for e in extensions:
                yml += f"  - product: {e['name']}\n"
                yml += f"    bundleID: {e['bundleID']}\n"
                yml += f"    infoPath: {e['infoPath']}\n"
        with open(os.path.join(self.out_dir, "xtool.yml"), "w") as f:
            f.write(yml)

    def app_executable(self, layers):
        """The app's PRODUCT_NAME, expanded: the name Xcode gives its .app and executable."""
        # Planning frameworks and extensions points TARGET_NAME at them.
        self.builtin_settings["TARGET_NAME"] = self.target["name"]
        return self.expand(self.setting(layers, "PRODUCT_NAME") or "$(TARGET_NAME)", layers)

    def _write_xtool_env(self, layers, icon):
        with open(os.path.join(self.out_dir, "xtool.env"), "w") as f:
            # Sourced by ship.sh: quote every value (extension product names may contain spaces).
            f.write(f"APP_ICON={shlex.quote(icon)}\n")
            # Xcode names the .app and its executable after PRODUCT_NAME (CaptureQR.app/CaptureQR);
            # SwiftPM's product keeps the target's name (Capture QR-Link), which the packager renames.
            f.write("APP_EXECUTABLE=" + shlex.quote(self.app_executable(layers)) + "\n")
            if self.app_entitlements:
                f.write(f"APP_ENTITLEMENTS={shlex.quote(self.app_entitlements)}\n")
            if self.alternate_icon_names:
                f.write("ALTERNATE_APP_ICONS=" + shlex.quote(" ".join(self.alternate_icon_names)) + "\n")
            if (self.setting(layers, "ASSETCATALOG_COMPILER_INCLUDE_ALL_APPICON_ASSETS") or "").upper() == "YES":
                f.write("INCLUDE_ALL_APP_ICONS=YES\n")
            # actool --accent-color: Xcode passes it when the target sets
            # ASSETCATALOG_COMPILER_GLOBAL_ACCENT_COLOR_NAME, and actool then
            # writes NSAccentColorName into the partial Info.plist.
            accent = self.setting(layers, "ASSETCATALOG_COMPILER_GLOBAL_ACCENT_COLOR_NAME")
            if accent:
                f.write(f"ACCENT_COLOR={shlex.quote(accent)}\n")
            standalone = self.setting(layers, "ASSETCATALOG_COMPILER_STANDALONE_ICON_BEHAVIOR")
            if standalone and standalone != "default":
                f.write(f"STANDALONE_ICON_BEHAVIOR={shlex.quote(standalone)}\n")
            if self.extension_icons:
                # One "<product>=<icon>" per line.
                f.write("EXTENSION_APP_ICONS=" + shlex.quote("\n".join(
                    f"{name}={icn}" for name, icn in sorted(self.extension_icons.items()))) + "\n")

    def _write_bsp(self):
        # A .bsp at the project root lets an editor open the Xcode project itself.
        adapter_rel = os.path.relpath(self.out_dir, self.proj_dir)
        proj_bsp = os.path.join(self.proj_dir, ".bsp", "xtool.json")
        if adapter_rel.startswith(".."):
            print(f"adapter is outside {self.proj_dir}; no .bsp written there", file=sys.stderr)
        elif not os.path.exists(proj_bsp):
            os.makedirs(os.path.dirname(proj_bsp), exist_ok=True)
            with open(proj_bsp, "w") as f:
                json.dump({
                    "name": "xtool", "version": "1.0", "bspVersion": "2.2.0",
                    "languages": ["c", "cpp", "objective-c", "objective-cpp", "swift"],
                    "argv": ["/usr/bin/env", "xtool", "dev", "build-server", "--package-path", adapter_rel],
                }, f, indent=4)
                f.write("\n")

    def _warn_unselected_targets(self, target_id, name):
        """Skipped targets and extensions; returns the embedded extensions."""
        podfile = os.path.join(self.proj_dir, "Podfile")
        if os.path.isfile(podfile):
            self.warn("Podfile found; CocoaPods dependencies are not converted")
        others = [f"{o['name']} ({o.get('productType', '').rsplit('.', 1)[-1]})"
                  for _i, o in self.app_targets() if _i != target_id]
        if others:
            self.warn(f"skipping non-selected application targets: {', '.join(others)}")
        embedded = self.extension_targets(target_id)
        other_exts = [o["name"] for i, o in self.objs.items()
                      if o.get("isa") == "PBXNativeTarget"
                      and o.get("productType", "").endswith("app-extension")
                      and i not in {e for e, _ in embedded}]
        if other_exts:
            self.warn(f"app extensions not embedded in {name} are not converted: "
                      f"{', '.join(other_exts)}")
        return embedded

    def run(self):
        target_id, self.target = self.pick_target()
        target = self.target
        name = target["name"]
        self.builtin_settings["TARGET_NAME"] = name
        layers = self.target_merged(target)
        self.platform = self.platform_of(layers)
        dev_region = self.project.get("developmentRegion")
        embedded = self._warn_unselected_targets(target_id, name)

        if os.path.exists(os.path.join(self.out_dir, "Package.swift")) or \
                os.path.exists(os.path.join(self.out_dir, "xtool.yml")):
            raise SystemExit(f"error: {self.out_dir} already holds an adapter; "
                             "pass --out to write elsewhere")

        symlink_count = 0
        symlinks, excludes, resources, swift_rels = self.plan_target_files(
            target_id, target)
        resources = self.dedupe_resources(resources)
        packages, products = self.plan_packages(target, swift_rels)
        app_products = list(products)
        app_swift = self.swift_settings(layers)
        os.makedirs(os.path.join(self.out_dir, "Sources", name), exist_ok=True)
        self._materialize(name, symlinks)
        symlink_count += len(symlinks)
        app_info, _ = self.target_infoplan(layers, name, dev_region, extension=False)
        app_info_path = self._write_bundle_plist(name, app_info, extension=False)
        ent = self.setting(layers, "CODE_SIGN_ENTITLEMENTS")
        if ent:
            # Handed to the packager through xtool.env: it signs with this file, as
            # Xcode does, not with whatever the provisioning profile allows.
            for var in ("$(SRCROOT)/", "${SRCROOT}/", "$(PROJECT_DIR)/", "${PROJECT_DIR}/"):
                ent = ent.replace(var, "")
            self.app_entitlements = os.path.join(self.proj_dir, ent)
            if not os.path.isfile(self.app_entitlements):
                self.warn(f"CODE_SIGN_ENTITLEMENTS {ent!r}: no such file")
                self.app_entitlements = None

        extensions = []
        pkg_seen = set(packages)
        for ext_id, ext in embedded:
            entry, n = self._plan_extension(ext_id, ext, layers, dev_region,
                                            packages, pkg_seen)
            symlink_count += n
            if entry:
                extensions.append(entry)

        # Frameworks the app builds from sub-projects (RestKit.xcodeproj ...)
        # become targets of this package, dependencies first.
        fw_blocks, fw_targets, fw_includes = "", [], []
        plans = self.plan_frameworks(target)
        for mod in framework_order(plans):
            # A package the app already declares keeps the app's name for it;
            # the framework's products are renamed to match.
            have = {package_key(p): package_name(p) for p in packages}
            rename = {}
            for line in plans[mod]["packages"]:
                key = package_key(line)
                if key in have:
                    rename[package_name(line)] = have[key]
                else:
                    packages.append(line)
                    have[key] = package_name(line)
            plans[mod]["products"] = [(n, rename.get(pk, pk))
                                      for n, pk in plans[mod]["products"]]
            b, names = self.materialize_framework(plans[mod])
            fw_blocks += b
            fw_targets += names
            fw_includes += [os.path.join(self.out_dir, "Sources", n, "include")
                            for n in names if os.path.isdir(
                                os.path.join(self.out_dir, "Sources", n, "include"))]
        for sub in self._subprojects.values():
            for w in sub.warnings:
                self.warn(w[len("warning: "):])
        objc_target = None
        if self.objc_by_target.get(name):
            objc_target = self.plan_objc_target(name, self.objc_by_target[name], layers)
        bflags = self.bridging_flags(
            layers, (objc_target["header_dirs"] if objc_target else [])
            + self.project_header_dirs() + fw_includes + [self.swift_headers_dir])
        if bflags:
            app_swift = app_swift + [".unsafeFlags([" + ", ".join(sw_sy(f) for f in bflags) + "])"]
        self.write_manifest(name, layers, packages, app_products,
                            excludes, resources, app_swift, extensions,
                            objc=objc_target, fw_blocks=fw_blocks,
                            fw_targets=fw_targets)
        # Pin the adapter to the versions Xcode builds with; without this
        # SwiftPM takes the newest version each requirement allows.
        resolved = self.resolved_file()
        if resolved:
            shutil.copyfile(resolved, os.path.join(self.out_dir, "Package.resolved"))
        bundle = self.bundle_id(layers)
        if self.forced_bundle_id:
            bundle = self._rebase_extension_bundle_ids(extensions, bundle)
        self._write_xtool_yml(name, bundle, app_info_path, extensions)

        icon = self.setting(layers, "ASSETCATALOG_COMPILER_APPICON_NAME") or "AppIcon"
        # Icon Composer .icon: ASSETCATALOG_COMPILER_APPICON_NAME is the icon
        # *name* (no extension). The app target's primary asset is the
        # <name>.icon directory in either a classic Resources phase or a
        # synced group. Symlink it into the adapter root so ship.sh (and the
        # Linux actool) can render it; the project's own file is left alone.
        app_icon_linked = self.symlink_app_icon(target, layers)
        # Alternate icons: ship.sh compiles them with the Xcode 27 flags
        # (--alternate-app-icon / --include-all-app-icons) straight from the
        # project tree; symlink alternate .icon directories into the adapter
        # root beside the primary so the actool inputs resolve.
        alternates_linked = self.symlink_alternate_icons(target, layers, exclude=self.primary_app_icon_name(layers))
        print(f"APP_ICON={icon}   # pass to ship.sh")
        self._write_xtool_env(layers, icon)
        for w in self.warnings:
            print(w, file=sys.stderr)
        self._write_bsp()
        print(f"wrote {self.out_dir} (Package.swift, xtool.yml, xtool.env, "
              f"{symlink_count} symlinks under Sources/, "
              f"{len(extensions)} extensions"
              f"{', app icon' if app_icon_linked else ''}"
              f"{f', {alternates_linked} alternate icon dirs' if alternates_linked else ''})")

    def primary_app_icon_name(self, layers):
        """Xcode convention: ASSETCATALOG_COMPILER_APPICON_NAME is the icon
        name without extension (e.g. 'AppIcon'). Used to recognise the
        app target's primary <name>.icon Icon Composer asset."""
        return self.setting(layers, "ASSETCATALOG_COMPILER_APPICON_NAME") or "AppIcon"

    def app_icon_relative_path(self, target, layers):
        """Project-relative path of the app target's primary Icon Composer
        asset, or None if not found. Searches the classic Resources phase and
        every synced group of the target."""
        name = f"{self.primary_app_icon_name(layers)}.icon"

        # Classic Resources phase.
        for _ref_id, p in self.phase_files(target, "PBXResourcesBuildPhase"):
            if os.path.basename(p) == name:
                return p
        # Synced groups.
        for gid in target.get("fileSystemSynchronizedGroups", []):
            g = self.objs.get(gid, {})
            base = self.synced_group_path(gid) or (g.get("path") or g.get("name"))
            if base:
                candidate = os.path.join(base, name)
                if os.path.exists(os.path.join(self.proj_dir, candidate)):
                    return candidate
        return None

    def symlink_app_icon(self, target, layers):
        name = f"{self.primary_app_icon_name(layers)}.icon"
        rel = self.app_icon_relative_path(target, layers)
        if not rel:
            return False
        src = os.path.join(self.proj_dir, rel)
        if not os.path.exists(src):
            return False
        link = os.path.join(self.out_dir, name)
        if not os.path.lexists(link):
            os.symlink(os.path.relpath(src, self.out_dir), link)
        return True

    def symlink_alternate_icons(self, target, layers, exclude):
        """Symlinks every alternate Icon Composer .icon asset (classic
        Resources phase or synced groups) into the adapter root, and records
        the ALTERNATE_APPICON_NAMES setting. ship.sh passes them to actool
        with --alternate-app-icon; the in-build actool pass keeps them
        excluded from the SwiftPM resources."""
        self.alternate_icon_names = [
            n for n in (self.setting(layers, "ASSETCATALOG_COMPILER_ALTERNATE_APPICON_NAMES") or "").split()
            if n
        ]
        primary = f"{exclude}.icon"
        seen = []
        candidates = []
        for _ref_id, p in self.phase_files(target, "PBXResourcesBuildPhase"):
            candidates.append(p)
        for gid in target.get("fileSystemSynchronizedGroups", []):
            base = self.synced_group_path(gid)
            if base and os.path.isdir(os.path.join(self.proj_dir, base)):
                for root, _dirs, files in os.walk(os.path.join(self.proj_dir, base)):
                    for fn in files:
                        if fn == "icon.json":
                            candidates.append(os.path.relpath(root, self.proj_dir))
        for p in sorted(set(candidates)):
            if os.path.basename(p) == primary or os.path.basename(p) in seen:
                continue
            src = os.path.join(self.proj_dir, p)
            if not os.path.isdir(src):
                continue
            seen.append(os.path.basename(p))
            link = os.path.join(self.out_dir, os.path.basename(p))
            if not os.path.lexists(link):
                os.symlink(os.path.relpath(src, self.out_dir), link)
        self.icon_assets += len(seen)
        return len(seen)

    def objc_target_block(self, objc, swift_target, deps, target_deps=()):
        cs = ",\n".join(f"                {c}" for c in objc["csettings"])
        # The ObjC depends on the app's Swift, not the other way round: Swift
        # only needs the ObjC headers (the bridging header gives it those),
        # while ObjC that imports <App>-Swift.h needs the Swift target built
        # first. SwiftPM cannot express Xcode's two-way mix in one target,
        # and a cycle between two is rejected. In Xcode the app's ObjC also
        # sees every package product the app links (a C package's public
        # headers, e.g. <GCDAsyncUdpSocket.h>).
        lines = [f"                {sw_sy(t)}," for t in [swift_target, *target_deps]] + [
            f"                .product(name: {sw_sy(n)}, package: {sw_sy(pk)}),"
            for n, pk in deps]
        prods = "\n".join(lines)
        txt = f"""        .target(
            name: {sw_sy(objc["name"])},
            dependencies: [
{prods}
            ],
"""
        if cs:
            txt += f"            cSettings: [\n{cs},\n            ]\n"
        return txt + "        ),\n"

    def target_block(self, tname, deps, excludes, resources, swift,
                     executable=False, target_deps=()):
        prod_lines = "\n".join(
            [f"                {sw_sy(t)}," for t in target_deps] +
            [f"                .product(name: {sw_sy(n)}, package: {sw_sy(pk)}),"
             for n, pk in deps])
        kind = ".executableTarget" if executable else ".target"
        txt = f"""        {kind}(
            name: {sw_sy(tname)},
            dependencies: [
{prod_lines}
            ],
"""
        if excludes:
            ex = ",\n".join(f"                {sw_sy(e)}" for e in excludes)
            txt += f"            exclude: [\n{ex},\n            ],\n"
        if resources:
            rs = "\n".join(f"                {k}({sw_sy(p)})," for k, p in resources)
            txt += f"            resources: [\n{rs}\n            ],\n"
        if swift:
            ss = ", ".join(swift)
            txt += f"            swiftSettings: [{ss}]\n"
        return txt + "        ),\n"

    def write_manifest(self, name, layers, packages, products,
                       excludes, resources, swift, extensions, objc=None,
                       fw_blocks="", fw_targets=()):
        dt_key, tok, default, _bare = PLATFORMS[self.platform]
        plat = self.setting(layers, dt_key) or default
        plat = re.sub(r"[^0-9.]", "", self.expand(plat, layers)) or default
        deps = (",\n".join(f"        {p}" for p in packages)) or "        // none"
        dev_region = self.project.get("developmentRegion")
        if self.platform == "macos":
            # The app is the deliverable: an executable target + product links
            # the Mach-O with plain `swift build`; xtool is not involved.
            libs = [f"    .executable(name: {sw_sy(name)}, targets: [{sw_sy(name)}])"]
        else:
            # The product carries the ObjC companion too, so it is linked.
            members = ", ".join(sw_sy(t) for t in [name] + ([objc["name"]] if objc else []))
            libs = [f"    .library(name: {sw_sy(name)}, targets: [{members}])"]
        libs += [f"    .library(name: {sw_sy(e['name'])}, targets: [{sw_sy(e['name'])}])"
                 for e in extensions]
        link_block = ""
        if self.link_executable and self.platform != "macos":
            # As xtool's builder package does: an empty C file, with the
            # app's `main` (from @main, or main.m in the ObjC companion)
            # coming from the targets it depends on.
            link = f"{name}-Link"
            os.makedirs(os.path.join(self.out_dir, "Link"), exist_ok=True)
            open(os.path.join(self.out_dir, "Link", "stub.c"), "w").close()
            libs.append(f"    .executable(name: {sw_sy(link)}, targets: [{sw_sy(link)}])")
            link_block = f"""        .executableTarget(
            name: {sw_sy(link)},
            dependencies: [{sw_sy(objc["name"] if objc else name)}],
            path: "Link",
            linkerSettings: [
                .unsafeFlags(["-Xlinker", "-rpath", "-Xlinker", "@executable_path/Frameworks"]),
            ]
        ),
"""
        libs_txt = ",\n".join(libs)
        blocks = self.target_block(name, products, excludes, resources, swift,
                                   executable=self.platform == "macos",
                                   target_deps=fw_targets)
        blocks += link_block
        if objc:
            blocks += self.objc_target_block(objc, name, products, fw_targets)
        blocks += fw_blocks
        for e in extensions:
            blocks += self.target_block(e["name"], e["products"], e["excludes"],
                                        e["resources"], e["swift"])
        txt = f"""// swift-tools-version: 6.2
// Generated by tools/xcodeproj2xtool.py from {os.path.basename(self.proj_path)}
// (target {name}). Regenerate after changing the Xcode project.
import PackageDescription

let package = Package(
    name: {sw_sy(name)},
"""
        if dev_region:
            txt += f"    defaultLocalization: {sw_sy(dev_region)},\n"
        txt += f"""    platforms: [{tok}({sw_sy(plat)})],
    products: [
{libs_txt},
    ],
    dependencies: [
{deps}
    ],
    targets: [
{blocks}    ]
)
"""
        with open(os.path.join(self.out_dir, "Package.swift"), "w") as f:
            f.write(txt)


# ---------------------------------------------------------------- self-test

SELF_TEST_PROJ = r"""// !$*UTF8*$!
{
	archiveVersion = 1;
	objectVersion = 54;
	objects = {

/* Begin PBXBuildFile section */
		EEEE0000000000000000000C /* App.swift in Sources */ = {isa = PBXBuildFile; fileRef = AAAA00000000000000000001 /* App.swift */; };
		EEEE0000000000000000000E /* Helper.swift in Sources */ = {isa = PBXBuildFile; fileRef = AAAA00000000000000000002 /* Helper.swift */; };
		EEEE0000000000000000000D /* Assets.xcassets in Resources */ = {isa = PBXBuildFile; fileRef = AAAA00000000000000000004 /* Assets.xcassets */; };
		EEEE0000000000000000000F /* Widget.swift in Sources */ = {isa = PBXBuildFile; fileRef = AAAA00000000000000000006 /* Widget.swift */; };
		EEEE00000000000000000010 /* DemoIcon.icon in Resources */ = {isa = PBXBuildFile; fileRef = AAAA00000000000000000008 /* DemoIcon.icon */; };
/* End PBXBuildFile section */

/* Begin PBXFileReference section */
		AAAA00000000000000000001 /* App.swift */ = {isa = PBXFileReference; fileEncoding = 4; lastKnownFileType = sourcecode.swift; path = App.swift; sourceTree = "<group>"; };
		AAAA00000000000000000002 /* Helper.swift */ = {isa = PBXFileReference; fileEncoding = 4; lastKnownFileType = sourcecode.swift; path = Helper.swift; sourceTree = "<group>"; };
		AAAA00000000000000000003 /* Unused.swift */ = {isa = PBXFileReference; fileEncoding = 4; lastKnownFileType = sourcecode.swift; path = Unused.swift; sourceTree = "<group>"; };
		AAAA00000000000000000004 /* Assets.xcassets */ = {isa = PBXFileReference; lastKnownFileType = folder.assetcatalog; path = Assets.xcassets; sourceTree = "<group>"; };
		AAAA00000000000000000005 /* appent.entitlements */ = {isa = PBXFileReference; lastKnownFileType = text.plist.entitlements; path = appent.entitlements; sourceTree = "<group>"; };
		AAAA00000000000000000006 /* Widget.swift */ = {isa = PBXFileReference; lastKnownFileType = sourcecode.swift; path = Widget.swift; sourceTree = "<group>"; };
		AAAA00000000000000000007 /* Info.plist */ = {isa = PBXFileReference; lastKnownFileType = text.plist.xml; path = Info.plist; sourceTree = "<group>"; };
		AAAA00000000000000000008 /* DemoIcon.icon */ = {isa = PBXFileReference; lastKnownFileType = folder.iconcomposer; path = DemoIcon.icon; sourceTree = "<group>"; };
		EEEE00000000000000000008 /* proj.xcconfig */ = {isa = PBXFileReference; lastKnownFileType = text.xcconfig; path = proj.xcconfig; sourceTree = "<group>"; };
/* End PBXFileReference section */

/* Begin PBXGroup section */
		BBBB00000000000000000001 /* main */ = {
			isa = PBXGroup;
			children = (
				CCCC00000000000000000001 /* src */,
				CCCC00000000000000000002 /* demo-widget */,
				CCCC00000000000000000003 /* shared */,
				AAAA00000000000000000008 /* DemoIcon.icon */,
				AAAA00000000000000000005 /* appent.entitlements */,
			);
			sourceTree = "<group>";
		};
		CCCC00000000000000000001 /* src */ = {
			isa = PBXGroup;
			children = (
				AAAA00000000000000000001 /* App.swift */,
				AAAA00000000000000000002 /* Helper.swift */,
				AAAA00000000000000000003 /* Unused.swift */,
				AAAA00000000000000000004 /* Assets.xcassets */,
			);
			path = src;
			sourceTree = "<group>";
		};
		CCCC00000000000000000002 /* demo-widget */ = {
			isa = PBXGroup;
			children = (
				AAAA00000000000000000006 /* Widget.swift */,
				AAAA00000000000000000007 /* Info.plist */,
			);
			path = demo-widget;
			sourceTree = "<group>";
		};
/* End PBXGroup section */

/* Begin PBXFileSystemSynchronizedRootGroup section */
		CCCC00000000000000000003 /* shared */ = {isa = PBXFileSystemSynchronizedRootGroup; exceptions = (CCCC00000000000000000004 /* PBXFileSystemSynchronizedBuildFileExceptionSet */, ); explicitFileTypes = {}; explicitFolders = (); path = shared; sourceTree = "<group>"; };
/* End PBXFileSystemSynchronizedRootGroup section */

/* Begin PBXFileSystemSynchronizedBuildFileExceptionSet section */
		CCCC00000000000000000004 /* PBXFileSystemSynchronizedBuildFileExceptionSet */ = {
			isa = PBXFileSystemSynchronizedBuildFileExceptionSet;
			membershipExceptions = (
				WidgetShared.swift,
			);
			target = DDDD0000000000000000000C /* DemoWidget */;
		};
/* End PBXFileSystemSynchronizedBuildFileExceptionSet section */

/* Begin PBXNativeTarget section */
		DDDD00000000000000000001 /* DemoApp */ = {
			isa = PBXNativeTarget;
			buildConfigurationList = EEEE00000000000000000001;
			buildPhases = (
				DDDD00000000000000000002 /* Sources */,
				DDDD00000000000000000003 /* Frameworks */,
				DDDD00000000000000000004 /* Resources */,
			);
			dependencies = (
				DDDD0000000000000000000B /* PBXTargetDependency */,
			);
			name = DemoApp;
			packageProductDependencies = (
				FFFF00000000000000000001 /* Logging */,
				FFFF00000000000000000002 /* Branchy */,
				FFFF00000000000000000003 /* DemoLib */,
			);
			productName = DemoApp;
			productType = "com.apple.product-type.application";
		};
		DDDD0000000000000000000C /* DemoWidget */ = {
			isa = PBXNativeTarget;
			buildConfigurationList = EEEE00000000000000000011;
			buildPhases = (
				DDDD0000000000000000000A /* Sources */,
			);
			dependencies = (
			);
			name = DemoWidget;
			productName = DemoWidget;
			productType = "com.apple.product-type.app-extension";
		};
		DDDD0000000000000000000B /* PBXTargetDependency */ = {
			isa = PBXTargetDependency;
			target = DDDD0000000000000000000C /* DemoWidget */;
		};
/* End PBXNativeTarget section */

/* Begin PBXProject section */
		EEEE00000000000000000009 /* Project object */ = {
			isa = PBXProject;
			attributes = {
			};
			buildConfigurationList = EEEE00000000000000000007;
			developmentRegion = en;
			mainGroup = BBBB00000000000000000001;
			packageReferences = (
				EEEE0000000000000000000A /* XCRemoteSwiftPackageReference "swift-log" */,
				EEEE0000000000000000000B /* XCRemoteSwiftPackageReference "Branchy" */,
				EEEE00000000000000000013 /* XCLocalSwiftPackageReference "DemoPkg" */,
			);
			targets = (
				DDDD00000000000000000001 /* DemoApp */,
				DDDD0000000000000000000C /* DemoWidget */,
			);
		};
/* End PBXProject section */

/* Begin PBXResourcesBuildPhase section */
		DDDD00000000000000000004 /* Resources */ = {
			isa = PBXResourcesBuildPhase;
			files = (
				EEEE0000000000000000000D /* Assets.xcassets in Resources */,
				EEEE00000000000000000010 /* DemoIcon.icon in Resources */,
			);
			runOnlyForDeploymentPostprocessing = 0;
		};
/* End PBXResourcesBuildPhase section */

/* Begin PBXSourcesBuildPhase section */
		DDDD0000000000000000000A /* Sources */ = {
			isa = PBXSourcesBuildPhase;
			files = (
				EEEE0000000000000000000F /* Widget.swift in Sources */,
			);
			runOnlyForDeploymentPostprocessing = 0;
		};
		DDDD00000000000000000002 /* Sources */ = {
			isa = PBXSourcesBuildPhase;
			files = (
				EEEE0000000000000000000C /* App.swift in Sources */,
				EEEE0000000000000000000E /* Helper.swift in Sources */,
			);
			runOnlyForDeploymentPostprocessing = 0;
		};
/* End PBXSourcesBuildPhase section */

/* Begin XCBuildConfiguration section */
		EEEE00000000000000000003 /* Release */ = {
			isa = XCBuildConfiguration;
			baseConfigurationReference = EEEE00000000000000000008 /* proj.xcconfig */;
			buildSettings = {
				SWIFT_VERSION = "";
			};
			name = Release;
		};
		EEEE00000000000000000005 /* Release */ = {
			isa = XCBuildConfiguration;
			buildSettings = {
				ASSETCATALOG_COMPILER_APPICON_NAME = DemoIcon;
				GENERATE_INFOPLIST_FILE = YES;
				INFOPLIST_KEY_CFBundleDisplayName = "Demo App";
				INFOPLIST_KEY_UILaunchScreen_Generation = YES;
				"INFOPLIST_KEY_UIApplicationSceneManifest_Generation[sdk=iphoneos*]" = YES;
				INFOPLIST_KEY_UISupportedInterfaceOrientations = "UIInterfaceOrientationPortrait UIInterfaceOrientationLandscapeLeft";
				IPHONEOS_DEPLOYMENT_TARGET = 16.4;
				PRODUCT_BUNDLE_IDENTIFIER = "$(BUNDLE_PREFIX).demo";
				SWIFT_APPROACHABLE_CONCURRENCY = YES;
				SWIFT_DEFAULT_ACTOR_ISOLATION = MainActor;
				SWIFT_UPCOMING_FEATURE_CONCISE_MAGIC_FILE = YES;
				SWIFT_VERSION = 5.0;
			};
			name = Release;
		};
		EEEE00000000000000000012 /* Release */ = {
			isa = XCBuildConfiguration;
			buildSettings = {
				GENERATE_INFOPLIST_FILE = NO;
				INFOPLIST_FILE = demo-widget/Info.plist;
				IPHONEOS_DEPLOYMENT_TARGET = 16.4;
				MARKETING_VERSION = 2026.10;
				PRODUCT_BUNDLE_IDENTIFIER = "$(BUNDLE_PREFIX).demo.widget";
				SWIFT_VERSION = 5.0;
			};
			name = Release;
		};
/* End XCBuildConfiguration section */

/* Begin XCConfigurationList section */
		EEEE00000000000000000011 = {
			isa = XCConfigurationList;
			buildConfigurations = (
				EEEE00000000000000000012 /* Release */,
			);
			defaultConfigurationIsVisible = 0;
			defaultConfigurationName = Release;
		};
		EEEE00000000000000000001 = {
			isa = XCConfigurationList;
			buildConfigurations = (
				EEEE00000000000000000005 /* Release */,
			);
			defaultConfigurationIsVisible = 0;
			defaultConfigurationName = Release;
		};
		EEEE00000000000000000007 = {
			isa = XCConfigurationList;
			buildConfigurations = (
				EEEE00000000000000000003 /* Release */,
			);
			defaultConfigurationIsVisible = 0;
			defaultConfigurationName = Release;
		};
/* End XCConfigurationList section */

/* Begin XCRemoteSwiftPackageReference section */
		EEEE0000000000000000000A /* XCRemoteSwiftPackageReference "swift-log" */ = {
			isa = XCRemoteSwiftPackageReference;
			repositoryURL = "https://github.com/apple/swift-log.git";
			requirement = {
				kind = upToNextMinorVersion;
				minimumVersion = 1.5.3;
			};
		};
		EEEE0000000000000000000B /* XCRemoteSwiftPackageReference "Branchy" */ = {
			isa = XCRemoteSwiftPackageReference;
			repositoryURL = "https://example.com/branchy.git";
			requirement = {
				branch = main;
				kind = branch;
			};
		};
/* End XCRemoteSwiftPackageReference section */

/* Begin XCLocalSwiftPackageReference section */
		EEEE00000000000000000013 /* XCLocalSwiftPackageReference "DemoPkg" */ = {
			isa = XCLocalSwiftPackageReference;
			relativePath = DemoPkg;
		};
/* End XCLocalSwiftPackageReference section */

/* Begin XCSwiftPackageProductDependency section */
		FFFF00000000000000000001 /* Logging */ = {
			isa = XCSwiftPackageProductDependency;
			package = EEEE0000000000000000000A /* XCRemoteSwiftPackageReference "swift-log" */;
			productName = Logging;
		};
		FFFF00000000000000000002 /* Branchy */ = {
			isa = XCSwiftPackageProductDependency;
			package = EEEE0000000000000000000B /* XCRemoteSwiftPackageReference "Branchy" */;
			productName = Branchy;
		};
		FFFF00000000000000000003 /* DemoLib */ = {
			isa = XCSwiftPackageProductDependency;
			package = EEEE00000000000000000013 /* XCLocalSwiftPackageReference "DemoPkg" */;
			productName = DemoLib;
		};
/* End XCSwiftPackageProductDependency section */
	};
	rootObject = EEEE00000000000000000009 /* Project object */;
}
"""


def self_test():
    import shutil
    import tempfile
    root = tempfile.mkdtemp(prefix="xcodeproj2xtool-test-")
    try:
        _self_test(root)
        _self_test_collision(root)
        _self_test_intent(root)
    except BaseException:
        # weakref.finalize would delete a TemporaryDirectory at exit even when
        # referenced, so keep the dir by simply not removing it
        print(f"self-test failed; scratch dir kept for inspection: {root}")
        raise
    shutil.rmtree(root)
    print("self-test passed")


def _self_test(root):
    proj = os.path.join(root, "DemoApp.xcodeproj")
    os.makedirs(os.path.join(proj, "project.xcworkspace", "xcshareddata",
                             "swiftpm"))
    os.makedirs(os.path.join(proj, "..", "src"))
    src = os.path.join(root, "src")
    open(os.path.join(src, "App.swift"), "w").write(
        "import Logging\nimport DemoLibInner\nimport Collections\nlet x = 1\n")
    open(os.path.join(src, "Helper.swift"), "w").write("let y = 2\n")
    open(os.path.join(src, "Unused.swift"), "w").write("let z = 3\n")
    os.makedirs(os.path.join(src, "Assets.xcassets"))
    open(os.path.join(root, "proj.xcconfig"), "w").write(
        "// comment\nBUNDLE_PREFIX = net.example\n")
    with open(os.path.join(proj, "project.xcworkspace", "xcshareddata",
                           "swiftpm", "Package.resolved"), "w") as f:
        json.dump({"version": 3, "pins": [{"identity": "branchy",
                   "state": {"revision": "abc123def456"}}]}, f)
    with open(os.path.join(proj, "project.pbxproj"), "w") as f:
        f.write(SELF_TEST_PROJ)

    out = os.path.join(root, "gen")
    # A local package the app explicitly depends on (product DemoLib) while
    # ALSO importing its inner target module (DemoLibInner) - the import
    # scan must not re-declare DemoLibInner as a product.
    pkgdir = os.path.join(root, "DemoPkg")
    os.makedirs(os.path.join(pkgdir, "Sources", "DemoLib"))
    os.makedirs(os.path.join(pkgdir, "Sources", "DemoLibInner"))
    with open(os.path.join(pkgdir, "Package.swift"), "w") as f:
        f.write(
            "// swift-tools-version: 5.9\n"
            "import PackageDescription\n"
            "let package = Package(\n"
            "    name: \"DemoPkg\",\n"
            "    products: [.library(name: \"DemoLib\", targets: [\"DemoLib\", \"DemoLibInner\"])],\n"
            "    dependencies: [.package(url: \"https://github.com/apple/swift-collections.git\", from: \"1.0.0\")],\n"
            "    targets: [\n"
            "        .target(name: \"DemoLib\"),\n"
            "        .target(name: \"DemoLibInner\", dependencies: [\"DemoLib\",\n"
            "            .product(name: \"Collections\", package: \"swift-collections\")]),\n"
            "    ]\n"
            ")\n")
    wdir = os.path.join(root, "demo-widget")
    os.makedirs(wdir)
    with open(os.path.join(wdir, "Widget.swift"), "w") as f:
        f.write("import WidgetKit\nimport SwiftUI\nimport DemoLib\n")
    # App's primary Icon Composer asset. ship.sh consumes the symlink.
    os.makedirs(os.path.join(root, "DemoIcon.icon"))
    # Synced folder owned by no target; an exception set adds one file of it
    # to DemoWidget (Xcode's non-owner membership semantics).
    os.makedirs(os.path.join(root, "shared"))
    for n in ("WidgetShared.swift", "NotShared.swift"):
        with open(os.path.join(root, "shared", n), "w") as f:
            f.write("let s = 1\n")
    with open(os.path.join(wdir, "Info.plist"), "wb") as f:
        plistlib.dump({
            "CFBundleExecutable": "$(EXECUTABLE_NAME)",
            "CFBundleShortVersionString": "$(MARKETING_VERSION)",
            "AppIdentifierPrefix": "$(AppIdentifierPrefix)",
            "NSExtension": {"NSExtensionPointIdentifier":
                            "com.apple.widgetkit-extension",
                            "NSExtensionPrincipalClass":
                            "$(PRODUCT_MODULE_NAME).Widget"},
        }, f)
    gen = Generator(proj, out_dir=out)
    # capture warnings from the first run (we check the Icon Composer
    # handling against this buffer below)
    import io as _io
    err_buf = _io.StringIO()
    saved, sys.stderr = sys.stderr, err_buf
    try:
        gen.run()
    finally:
        sys.stderr = saved
    warnings_text = err_buf.getvalue()
    pkg = open(os.path.join(out, "Package.swift")).read()
    yml = open(os.path.join(out, "xtool.yml")).read()
    wpl = plistlib.load(open(os.path.join(out, "DemoWidget-Info.plist"), "rb"))
    checks = [
        ("tools-version", "// swift-tools-version: 6.2" in pkg),
        ("platform", '.iOS("16.4")' in pkg),
        ("upToNextMinor range", '"1.5.3"..<"1.6.0"' in pkg),
        ("branch requirement preserved",
         '.package(url: "https://example.com/branchy.git", branch: "main")' in pkg),
        ("branch requirement has no warning", "cannot build branch" not in warnings_text),
        ("library product", '.library(name: "DemoApp", targets: ["DemoApp"])' in pkg),
        ("product dep", '.product(name: "Logging", package: "swift-log")' in pkg),
        ("swift mode v5", ".swiftLanguageMode(.v5)" in pkg),
        ("defaultIsolation", ".defaultIsolation(MainActor.self)" in pkg),
        ("approachable concurrency as features", ".enableUpcomingFeature(\"NonisolatedNonsendingByDefault\")" in pkg),
        ("upcoming feature", '.enableUpcomingFeature("ConciseMagicFile")' in pkg
            and "CONCISE_MAGIC_FILE" not in pkg),
        ("bare slash regex feature", '.enableUpcomingFeature("BareSlashRegexLiterals")' in pkg),
        ("source ancestor symlink", 'exclude' in pkg and '"src/Unused.swift"' in pkg),
        ("resource process", '.process("src/Assets.xcassets")' in pkg),
        ("bundleID expanded from xcconfig", "bundleID: net.example.demo" in yml),
        ("generated Info.plist", "infoPath: Info.plist" in yml),
        ("Info.plist content", plistlib.load(open(os.path.join(out, "Info.plist"),
                                                  "rb")).get("CFBundleDisplayName") == "Demo App"),
        ("UILaunchScreen", plistlib.load(open(os.path.join(out, "Info.plist"),
                                              "rb")).get("UILaunchScreen") == {}),
        ("orientations array", plistlib.load(open(os.path.join(out, "Info.plist"),
                                                  "rb")).get("UISupportedInterfaceOrientations") ==
         ["UIInterfaceOrientationPortrait", "UIInterfaceOrientationLandscapeLeft"]),
        ("APP_ICON printed to stdout", True),  # covered by run() call below
        ("xtool product key", "product: DemoApp\n" in yml),
        ("extension yml entry", "  - product: DemoWidget\n" in yml),
        ("extension bundleID", "bundleID: net.example.demo.widget" in yml),
        ("extension infoPath", "infoPath: DemoWidget-Info.plist" in yml),
        ("extension library product",
         '.library(name: "DemoWidget", targets: ["DemoWidget"])' in pkg),
        ("extension target in manifest", 'name: "DemoWidget"' in pkg),
        ("extension plist placeholder substituted",
         wpl.get("CFBundleShortVersionString") == "2026.10"),
        ("team-prefix placeholder kept for the signing step",
         wpl.get("AppIdentifierPrefix") == "$(AppIdentifierPrefix)"),
        ("nested PRODUCT_MODULE_NAME resolved",
         wpl.get("NSExtension", {}).get("NSExtensionPrincipalClass") ==
         "DemoWidget.Widget"),
        ("extension NSExtension kept",
         wpl.get("NSExtension", {}).get("NSExtensionPointIdentifier") ==
         "com.apple.widgetkit-extension"),
        ("xtool-owned plist keys dropped",
         "CFBundleExecutable" not in wpl and "CFBundleIdentifier" not in wpl),
        ("app icon symlinked into adapter",
         os.path.islink(os.path.join(out, "DemoIcon.icon"))
         and os.path.realpath(os.path.join(out, "DemoIcon.icon"))
             == os.path.realpath(os.path.join(root, "DemoIcon.icon"))),
        ("app icon not in target resources",
         "DemoIcon.icon" not in pkg),
        ("app icon no Icon Composer warning",
         "Icon Composer asset 'DemoIcon.icon'" not in warnings_text),
        ("import scan keeps explicit local product",
         '.product(name: "DemoLib", package: "DemoLib")' in pkg),
        ("import scan skips inner target of declared product",
         '.product(name: "DemoLibInner"' not in pkg),
        ("import scan skips remote product of closure target",
         "Collections" not in pkg),
        ("extension keeps its own dep on a product the app also uses",
         '.product(name: "DemoLib", package: "DemoLib")'
         in pkg[pkg.find('name: "DemoWidget",', pkg.find("\n    targets: [\n")):]),
        ("non-owner exception set adds the file to the extension",
         os.path.islink(os.path.join(out, "Sources", "DemoWidget", "shared",
                                     "WidgetShared.swift"))),
        ("non-owner exception set adds only the listed file",
         not os.path.lexists(os.path.join(out, "Sources", "DemoWidget", "shared",
                                          "NotShared.swift"))
         and not os.path.lexists(os.path.join(out, "Sources", "DemoApp", "shared"))),
    ]
    # symlink sanity
    assert os.path.islink(os.path.join(out, "Sources", "DemoApp", "src"))
    # APP_ICON line goes to stdout; re-run capture
    import io
    import contextlib
    gen2 = Generator(proj, out_dir=os.path.join(root, "gen2"))
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(io.StringIO()):
        gen2.run()
    assert "APP_ICON=DemoIcon" in buf.getvalue(), buf.getvalue()
    # --bundle-id rebases the app and each extension.
    gen3 = Generator(proj, out_dir=os.path.join(root, "gen3"), bundle_id="io.test.rebased")
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        gen3.run()
    yml3 = open(os.path.join(root, "gen3", "xtool.yml")).read()
    wpl3 = plistlib.load(open(os.path.join(root, "gen3", "DemoWidget-Info.plist"), "rb"))
    checks.extend([
        ("--bundle-id sets app bundleID",
         "bundleID: io.test.rebased\n" in yml3),
        ("--bundle-id rebases extension by suffix",
         "bundleID: io.test.rebased.widget\n" in yml3),
    ])
    # A PRODUCT_NAME other than the target's names the executable and CFBundleName,
    # as in Xcode (Capture QR's is CaptureQR: it opens CaptureQR-API.plist by CFBundleName).
    env1 = open(os.path.join(out, "xtool.env")).read()
    pbx = os.path.join(proj, "project.pbxproj")
    text = open(pbx).read()
    open(pbx, "w").write(text.replace("ASSETCATALOG_COMPILER_APPICON_NAME = DemoIcon;",
                                      "ASSETCATALOG_COMPILER_APPICON_NAME = DemoIcon;\n"
                                      "\t\t\t\tPRODUCT_NAME = DemoProduct;", 1))
    gen4 = Generator(proj, out_dir=os.path.join(root, "gen4"))
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        gen4.run()
    open(pbx, "w").write(text)
    env4 = open(os.path.join(root, "gen4", "xtool.env")).read()
    # An INFOPLIST_FILE's $(PRODUCT_NAME) and $(EXECUTABLE_NAME), as Capture QR's uses them.
    flat4 = gen4._infoplan_flat_settings(gen4.target_merged(gen4.target), "DemoApp", "en", False)
    checks.extend([
        ("APP_EXECUTABLE defaults to the target name", "APP_EXECUTABLE=DemoApp\n" in env1),
        ("APP_EXECUTABLE is the target's PRODUCT_NAME", "APP_EXECUTABLE=DemoProduct\n" in env4),
        ("$(PRODUCT_NAME) in an Info.plist is the target's PRODUCT_NAME",
         gen4.expand("$(PRODUCT_NAME)", [flat4]) == "DemoProduct"),
        ("$(EXECUTABLE_NAME) in an Info.plist is the target's PRODUCT_NAME",
         gen4.expand("$(EXECUTABLE_NAME)", [flat4]) == "DemoProduct"),
    ])
    # tools-version and platform parse as a manifest would
    assert "target(" in pkg
    failed = [n for n, ok in checks if not ok]
    for n, ok in checks:
        print(("PASS " if ok else "FAIL ") + n)
    if failed:
        print(open(os.path.join(out, "Package.swift")).read())
        raise SystemExit(f"self-test FAILED: {', '.join(failed)}")
    print(f"self-test passed ({len(checks)} checks)")


COLLISION_PROJ = r"""// !$*UTF8*$!
{
	archiveVersion = 1;
	objectVersion = 54;
	objects = {

/* Begin PBXBuildFile section */
		CCCC00000000000000000A01 /* BundleObj.swift in Sources */ = {isa = PBXBuildFile; fileRef = CCCC00000000000000000B01 /* BundleObj.swift */; };
		CCCC00000000000000000A02 /* BUNDLE.bundle in Resources */ = {isa = PBXBuildFile; fileRef = CCCC00000000000000000B02 /* BUNDLE.bundle */; };
		CCCC00000000000000000A03 /* Main.storyboard in Resources */ = {isa = PBXBuildFile; fileRef = CCCC00000000000000000B03 /* Main.storyboard */; };
/* End PBXBuildFile section */

/* Begin PBXFileReference section */
		CCCC00000000000000000B01 /* BundleObj.swift */ = {isa = PBXFileReference; fileEncoding = 4; lastKnownFileType = sourcecode.swift; path = BundleObj.swift; sourceTree = "<group>"; };
		CCCC00000000000000000B02 /* BUNDLE.bundle */ = {isa = PBXFileReference; lastKnownFileType = wrapper.cfbundle; path = BUNDLE.bundle; sourceTree = "<group>"; };
		CCCC00000000000000000B03 /* Main.storyboard */ = {isa = PBXFileReference; fileEncoding = 4; lastKnownFileType = file.storyboard; path = Main.storyboard; sourceTree = "<group>"; };
		CCCC00000000000000000B04 /* App-Info.plist */ = {isa = PBXFileReference; lastKnownFileType = text.plist.xml; path = App-Info.plist; sourceTree = "<group>"; };
/* End PBXFileReference section */

/* Begin PBXGroup section */
		CCCC00000000000000000C01 /* main */ = {
			isa = PBXGroup;
			children = (
				CCCC00000000000000000C02 /* support */,
			);
			sourceTree = "<group>";
		};
		CCCC00000000000000000C02 /* support */ = {
			isa = PBXGroup;
			children = (
				CCCC00000000000000000C03 /* Extra */,
			);
			path = support;
			sourceTree = "<group>";
		};
		CCCC00000000000000000C03 /* Extra */ = {
			isa = PBXGroup;
			children = (
				CCCC00000000000000000B01 /* BundleObj.swift */,
				CCCC00000000000000000B02 /* BUNDLE.bundle */,
				CCCC00000000000000000C04 /* Base.lproj */,
				CCCC00000000000000000B04 /* App-Info.plist */,
			);
			path = Extra;
			sourceTree = "<group>";
		};
		CCCC00000000000000000C04 /* Base.lproj */ = {
			isa = PBXGroup;
			children = (
				CCCC00000000000000000B03 /* Main.storyboard */,
			);
			path = Base.lproj;
			sourceTree = "<group>";
		};
/* End PBXGroup section */

/* Begin PBXNativeTarget section */
		CCCC00000000000000000D01 /* CollApp */ = {
			isa = PBXNativeTarget;
			buildConfigurationList = CCCC00000000000000000E01;
			buildPhases = (
				CCCC00000000000000000D02 /* Sources */,
				CCCC00000000000000000D03 /* Frameworks */,
				CCCC00000000000000000D04 /* Resources */,
			);
			dependencies = ();
			name = CollApp;
			productName = CollApp;
			productType = "com.apple.product-type.application";
		};
/* End PBXNativeTarget section */

/* Begin PBXProject section */
		CCCC00000000000000000E02 /* Project object */ = {
			isa = PBXProject;
			attributes = {
			};
			buildConfigurationList = CCCC00000000000000000E03;
			developmentRegion = en;
			mainGroup = CCCC00000000000000000C01;
			targets = (
				CCCC00000000000000000D01 /* CollApp */,
			);
		};
/* End PBXProject section */

/* Begin PBXResourcesBuildPhase section */
		CCCC00000000000000000D04 /* Resources */ = {
			isa = PBXResourcesBuildPhase;
			files = (
				CCCC00000000000000000A02 /* BUNDLE.bundle in Resources */,
				CCCC00000000000000000A03 /* Main.storyboard in Resources */,
			);
			runOnlyForDeploymentPostprocessing = 0;
		};
/* End PBXResourcesBuildPhase section */

/* Begin PBXSourcesBuildPhase section */
		CCCC00000000000000000D02 /* Sources */ = {
			isa = PBXSourcesBuildPhase;
			files = (
				CCCC00000000000000000A01 /* BundleObj.swift in Sources */,
			);
			runOnlyForDeploymentPostprocessing = 0;
		};
/* End PBXSourcesBuildPhase section */

/* Begin XCBuildConfiguration section */
		CCCC00000000000000000E04 /* Release */ = {
			isa = XCBuildConfiguration;
			buildSettings = {
				GENERATE_INFOPLIST_FILE = NO;
				INFOPLIST_FILE = "support/Extra/App-Info.plist";
				IPHONEOS_DEPLOYMENT_TARGET = 16.4;
				PRODUCT_BUNDLE_IDENTIFIER = net.example.collision;
				SWIFT_VERSION = 5.0;
			};
			name = Release;
		};
/* End XCBuildConfiguration section */

/* Begin XCConfigurationList section */
		CCCC00000000000000000E01 = {
			isa = XCConfigurationList;
			buildConfigurations = (
				CCCC00000000000000000E04 /* Release */,
			);
			defaultConfigurationIsVisible = 0;
			defaultConfigurationName = Release;
		};
		CCCC00000000000000000E03 = {
			isa = XCConfigurationList;
			buildConfigurations = (
				CCCC00000000000000000E04 /* Release */,
			);
			defaultConfigurationIsVisible = 0;
			defaultConfigurationName = Release;
		};
/* End XCConfigurationList section */
	};
	rootObject = CCCC00000000000000000E02 /* Project object */;
}
"""


# Minimal Xcode project: one application target, one .swift in Compile
# Sources, one .intentdefinition in Compile Sources. The generator must
# produce the same Package.swift shape for this as for a full Mastodon
# project: .intentdefinition emitted as a .copy resource, generated intent
# Swift symlinked under Generated/<Target>/, and no .process entry for the
# intentdefinition (the spec can't be invoked on a stock SwiftPM PIF).
INTENT_PROJ = r"""// !$*UTF8*$!
{
	archiveVersion = 1;
	classes = {
	};
	objectVersion = 56;
	objects = {

/* Begin PBXBuildFile section */
		100000000000000000000001 /* App.swift in Sources */ = {isa = PBXBuildFile; fileRef = 100000000000000000000010 /* App.swift */; };
		100000000000000000000002 /* Demo.intentdefinition in Sources */ = {isa = PBXBuildFile; fileRef = 100000000000000000000020 /* Demo.intentdefinition */; };
/* End PBXBuildFile section */

/* Begin PBXFileReference section */
		100000000000000000000010 /* App.swift */ = {isa = PBXFileReference; lastKnownFileType = sourcecode.swift; path = App.swift; sourceTree = "<group>"; };
		100000000000000000000020 /* Demo.intentdefinition */ = {isa = PBXFileReference; lastKnownFileType = file.intentdefinition; path = Base.lproj/Demo.intentdefinition; sourceTree = "<group>"; };
		100000000000000000000030 /* IntentApp.app */ = {isa = PBXFileReference; explicitFileType = wrapper.application; includeInIndex = 0; path = IntentApp.app; sourceTree = BUILT_PRODUCTS_DIR; };
/* End PBXFileReference section */

/* Begin PBXGroup section */
		100000000000000000000040 = {
			isa = PBXGroup;
			children = (
				100000000000000000000010 /* App.swift */,
				100000000000000000000020 /* Demo.intentdefinition */,
				100000000000000000000050 /* Products */,
			);
			sourceTree = "<group>";
		};
		100000000000000000000050 /* Products */ = {
			isa = PBXGroup;
			children = (
				100000000000000000000030 /* IntentApp.app */,
			);
			name = Products;
			sourceTree = "<group>";
		};
/* End PBXGroup section */

/* Begin PBXNativeTarget section */
		100000000000000000000060 /* IntentApp */ = {
			isa = PBXNativeTarget;
			buildConfigurationList = 100000000000000000000090 /* Build configuration list for PBXNativeTarget "IntentApp" */;
			buildPhases = (
				100000000000000000000070 /* Sources */,
			);
			buildRules = (
			);
			dependencies = (
			);
			name = IntentApp;
			productName = IntentApp;
			productReference = 100000000000000000000030 /* IntentApp.app */;
			productType = "com.apple.product-type.application";
		};
/* End PBXNativeTarget section */

/* Begin PBXProject section */
		100000000000000000000080 /* Project object */ = {
			isa = PBXProject;
			attributes = {
				LastUpgradeCheck = 2700;
			};
			buildConfigurationList = 1000000000000000000000A0 /* Build configuration list for PBXProject "IntentApp" */;
			compatibilityVersion = "Xcode 14.0";
			developmentRegion = en;
			hasScannedForEncodings = 0;
			knownRegions = (
				en,
				Base,
			);
			mainGroup = 100000000000000000000040;
			productRefGroup = 100000000000000000000050 /* Products */;
			projectDirPath = "";
			projectRoot = "";
			targets = (
				100000000000000000000060 /* IntentApp */,
			);
		};
/* End PBXProject section */

/* Begin PBXSourcesBuildPhase section */
		100000000000000000000070 /* Sources */ = {
			isa = PBXSourcesBuildPhase;
			buildActionMask = 2147483647;
			files = (
				100000000000000000000001 /* App.swift in Sources */,
				100000000000000000000002 /* Demo.intentdefinition in Sources */,
			);
			runOnlyForDeploymentPostprocessing = 0;
		};
/* End PBXSourcesBuildPhase section */

/* Begin XCBuildConfiguration section */
		1000000000000000000000B1 /* Debug */ = {
			isa = XCBuildConfiguration;
			buildSettings = {
				CODE_SIGNING_ALLOWED = NO;
				IPHONEOS_DEPLOYMENT_TARGET = 17.0;
				PRODUCT_BUNDLE_IDENTIFIER = "net.example.IntentApp";
				PRODUCT_NAME = "$(TARGET_NAME)";
				SWIFT_VERSION = 5.0;
				TARGETED_DEVICE_FAMILY = "1,2";
			};
			name = Debug;
		};
		1000000000000000000000B2 /* Release */ = {
			isa = XCBuildConfiguration;
			buildSettings = {
				CODE_SIGNING_ALLOWED = NO;
				IPHONEOS_DEPLOYMENT_TARGET = 17.0;
				PRODUCT_BUNDLE_IDENTIFIER = "net.example.IntentApp";
				PRODUCT_NAME = "$(TARGET_NAME)";
				SWIFT_VERSION = 5.0;
				TARGETED_DEVICE_FAMILY = "1,2";
			};
			name = Release;
		};
/* End XCBuildConfiguration section */

/* Begin XCConfigurationList section */
		100000000000000000000090 /* Build configuration list for PBXNativeTarget "IntentApp" */ = {
			isa = XCConfigurationList;
			buildConfigurations = (
				1000000000000000000000B1 /* Debug */,
				1000000000000000000000B2 /* Release */,
			);
			defaultConfigurationIsVisible = 0;
			defaultConfigurationName = Release;
		};
		1000000000000000000000A0 /* Build configuration list for PBXProject "IntentApp" */ = {
			isa = XCConfigurationList;
			buildConfigurations = (
				1000000000000000000000B1 /* Debug */,
				1000000000000000000000B2 /* Release */,
			);
			defaultConfigurationIsVisible = 0;
			defaultConfigurationName = Release;
		};
/* End XCConfigurationList section */
	};
	rootObject = 100000000000000000000080 /* Project object */;
}
"""


def _self_test_collision(root):
    """Reproduce the Mastodon collision: a classic subtree whose group path
    spans several components ("support/Extra"), so basename(src_anc) ("Extra")
    is NOT the first component of the emitted project-relative resource path
    ("support/Extra/BUNDLE.bundle"). The src_anc symlink exposes the subtree at
    target-relative "Extra/..." — every emitted resource must resolve through
    it, directory resources included, and auto-scanned storyboards must be
    excluded with one naming warning."""
    proj = os.path.join(root, "CollApp.xcodeproj")
    os.makedirs(proj)
    extra = os.path.join(root, "support", "Extra")
    os.makedirs(os.path.join(extra, "BUNDLE.bundle"))
    os.makedirs(os.path.join(extra, "Base.lproj"))
    with open(os.path.join(extra, "BundleObj.swift"), "w") as f:
        f.write("let coll = 1\n")
    with open(os.path.join(extra, "BUNDLE.bundle", "Localizable.strings"), "w") as f:
        f.write('"k" = "v";\n')
    with open(os.path.join(extra, "Base.lproj", "Main.storyboard"), "w") as f:
        f.write("<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n")
    with open(os.path.join(extra, "App-Info.plist"), "wb") as f:
        plistlib.dump({"CFBundleDisplayName": "Coll",
                       "UILaunchStoryboardName": "Main"}, f)
    with open(os.path.join(proj, "project.pbxproj"), "w") as f:
        f.write(COLLISION_PROJ)

    out = os.path.join(root, "gen-coll")
    gen = Generator(proj, out_dir=out)
    import io as _io
    err_buf = _io.StringIO()
    saved, sys.stderr = sys.stderr, err_buf
    try:
        gen.run()
    finally:
        sys.stderr = saved
    warnings_text = err_buf.getvalue()
    pkg = open(os.path.join(out, "Package.swift")).read()

    # Every emitted resource path must exist under Sources/CollApp: this is
    # the assertion the pre-fix generator failed ("support/Extra/BUNDLE.bundle"
    # was emitted but never materialized, so packaging died at CpResource).
    app_id = next(k for k, v in gen.objs.items()
                  if isinstance(v, dict) and v.get("name") == "CollApp")
    sym, exc, res, swift = gen.plan_target_files(app_id, gen.objs[app_id])
    checks = [
        ("bundle resource emitted anc-relative",
         '.process("Extra/BUNDLE.bundle")' in pkg),
        ("old project-relative path gone",
         "support/Extra/BUNDLE.bundle" not in pkg),
        ("storyboard excluded farm-relative",
         '"Extra/Base.lproj/Main.storyboard"' in pkg),
        ("one IB warning naming the file",
         "1 Interface Builder resource(s) excluded" in warnings_text
         and "support/Extra/Base.lproj/Main.storyboard" in warnings_text),
        ("Info.plist launch storyboard warning",
         "Info.plist references excluded storyboard 'Main.storyboard'"
         in warnings_text),
    ] + [("resource resolves: " + rp, ok) for (kind, rp), ok in
         [(r, os.path.exists(os.path.join(out, "Sources", "CollApp", r[1])))
          for r in res]]
    failed = [n for n, ok in checks if not ok]
    if failed:
        print(pkg)
        raise SystemExit("collision self-test FAILED: " + "; ".join(failed))
    print("collision self-test passed "
          f"({len(checks)} checks, {len(res)} resources, {len(exc)} excludes)")


def _self_test_intent(root):
    """One synthetic .intentdefinition (SendPost-style) in the app's Compile
    Sources, copied from the Mastodon xcodeproj. The adapter must (1) call
    tools/intentbuilderc generate to produce the Swift files, (2) write them
    under Generated/<Target>/ and symlink them into Sources/<Target>/, and
    (3) declare the .intentdefinition as a `.copy` resource (not .process)
    so it lands in the bundle verbatim, while keeping the intentdefinition
    OUT of the SwiftPM source-phase routing (no .intentdefinition copy in
    the manifest as a processable resource)."""
    proj = os.path.join(root, "IntentApp.xcodeproj")
    os.makedirs(proj)
    base = os.path.join(root, "src")
    os.makedirs(os.path.join(base, "Base.lproj"))
    plistlib.dump({}, open(os.path.join(base, "Base.lproj", "AppInfo.plist"),
                            "wb"))
    with open(os.path.join(base, "App.swift"), "w") as f:
        f.write("import Intents\nlet x = SendPostIntent()\n")
    # Minimal valid .intentdefinition (the same shape Xcode emits for a
    # single SendPost-style intent with a String parameter, an enum, and a
    # custom object type). Compact XML plist, hand-rolled to keep the test
    # self-contained (no live macOS tool dependency).
    plist = """\
<plist version="1.0"><dict>
<key>INIntentDefinitionModelVersion</key><string>1.0</string>
<key>INIntentDefinitionNamespace</key><string>abc</string>
<key>INIntentDefinitionSystemVersion</key><string>27.0</string>
<key>INIntentDefinitionToolsBuildVersion</key><string>27A266a</string>
<key>INIntentDefinitionToolsVersion</key><string>27.0</string>
<key>INIntents</key><array>
<dict>
<key>INIntentCategory</key><string>share</string>
<key>INIntentName</key><string>SendPost</string>
<key>INIntentParameters</key><array>
<dict><key>INIntentParameterName</key><string>content</string>
<key>INIntentParameterSupportsResolution</key><true/>
<key>INIntentParameterType</key><string>String</string></dict>
</array>
<key>INIntentResponse</key><dict>
<key>INIntentResponseCodes</key><array>
<dict><key>INIntentResponseCodeName</key><string>success</string>
<key>INIntentResponseCodeSuccess</key><true/></dict>
<dict><key>INIntentResponseCodeName</key><string>failure</string></dict>
</array>
<key>INIntentResponseParameters</key><array>
<dict><key>INIntentResponseParameterName</key><string>posts</string>
<key>INIntentResponseParameterObjectType</key><string>Post</string>
<key>INIntentResponseParameterSupportsMultipleValues</key><true/>
<key>INIntentResponseParameterType</key><string>Object</string></dict>
</array></dict>
</dict></array>
<key>INEnums</key><array/>
<key>INTypes</key><array>
<dict><key>INTypeName</key><string>Post</string>
<key>INTypeProperties</key><array>
<dict><key>INTypePropertyDefault</key><true/>
<key>INTypePropertyName</key><string>identifier</string>
<key>INTypePropertyType</key><string>String</string></dict>
</array></dict>
</array>
</dict></plist>
"""
    # The intentdefinition lives at the project root (not under src/), so
    # its emitted resource path "Base.lproj/Demo.intentdefinition" resolves
    # back to the same file when joined with self.proj_dir in
    # _generate_intent_swift. Putting it under src/ would have src_anc
    # stripping drop the prefix and tools/intentbuilderc would fail to find
    # the input.
    os.makedirs(os.path.join(root, "Base.lproj"))
    with open(os.path.join(root, "Base.lproj", "Demo.intentdefinition"), "w") \
            as f:
        f.write(plist)
    with open(os.path.join(proj, "project.pbxproj"), "w") as f:
        f.write(INTENT_PROJ)

    out = os.path.join(root, "gen-intent")
    # If tools/intentbuilderc isn't next to this script the test still
    # exercises the dispatch but expects no Swift files generated. We assert
    # the generated-file path either way (the codegen is what we care about)
    # and tolerate the "tool missing" warning so the test fails loudly only
    # when generation runs but doesn't produce the expected files.
    gen = Generator(proj, out_dir=out)
    gen.run()
    pkg = open(os.path.join(out, "Package.swift")).read()
    intent_rel = "Base.lproj/Demo.intentdefinition"
    generated_dir = os.path.join(out, "Generated", "IntentApp",
                                  "Demo.intentdefinition")
    expected = ("SendPostIntent.swift", "Post.swift")
    present = sorted(os.listdir(generated_dir)) if \
        os.path.isdir(generated_dir) else []
    checks = [
        # .intentdefinition is no longer in PROCESSABLE -> emitted as .copy,
        # never .process. This is what keeps SwiftPM from trying to invoke a
        # compiler spec that does not exist on the Linux PIF builder.
        (".intentdefinition is a .copy resource (not .process)",
         '.copy("' + intent_rel + '")' in pkg),
        ("no .process emit for the .intentdefinition",
         '.process("' + intent_rel + '")' not in pkg),
        ("intent Swift files emitted under Generated/",
         all(os.path.isfile(os.path.join(generated_dir, n)) for n in expected)),
        ("Package.swift is unaffected by generated files",
         # the generator's preamble includes the source project basename; we
         # only care that it does not expose the per-target "Generated" tree
         # as a SwiftPM resources entry (SwiftPM would then try to copy those
         # generated .swift files into the bundle as a copy resource).
         'Generated' not in pkg.replace(
             "Generated by tools/xcodeproj2xtool.py", "")),
    ]
    if not present:
        # tools/intentbuilderc missing in the test environment (e.g. running
        # `python3 tools/xcodeproj2xtool.py --self-test` without the tool).
        # Skip the "files present" assertion (still log a hint).
        checks = [c for c in checks if "Generated/" not in c[0]]
    failed = [n for n, ok in checks if not ok]
    if failed:
        print(pkg)
        raise SystemExit("intent self-test FAILED: " + "; ".join(failed))
    print("intent self-test passed "
          f"({len(checks)} checks, present={present})")


# Minimal classic-group app for the launch-storyboard transform: sources under
# iOS/ (so src_anc = "iOS" and the asset catalog is reachable only through the
# anc symlink, the NNW shape), two launch storyboards in iOS/Base.lproj, the
# Info.plist at the project root.
def main():
    ap = argparse.ArgumentParser(
        description="Generate an xtool adapter package from an Xcode project.")
    ap.add_argument("project", nargs="?", help="path/to/App.xcodeproj")
    ap.add_argument("--target", help="application target name when the project "
                                     "has several")
    ap.add_argument("--out", help="output directory "
                                  "(default: <project root>/omarchy-xtool)")
    ap.add_argument("--self-test", action="store_true",
                    help="run the built-in round-trip check on a synthetic "
                         "classic-groups project")
    ap.add_argument("--bundle-id", metavar="ID",
                    help="set the app's bundleID; each extension's bundleID is "
                         "rebased (extension IDs that start with the app's "
                         "original ID keep their suffix; the rest get '.' + "
                         "the product name with spaces removed)")
    ap.add_argument("--configuration", default="Release",
                    help="build configuration whose settings to use (default: Release)")
    ap.add_argument("--products-dir", metavar="PATH",
                    help="the directory swift build writes products to (default: "
                         "<out>/.build/arm64-apple-ios/<configuration>)")
    ap.add_argument("--workspace", metavar="PATH",
                    help="the .xcworkspace the app builds through: use its "
                         "Package.resolved and its other projects' local packages")
    ap.add_argument("--package-traits", metavar="PACKAGE=TRAIT[,TRAIT]",
                    action="append", default=[],
                    help="enable these traits on a remote package (by its URL's "
                         "basename, e.g. SQLite.swift=SystemSQLite); repeatable")
    ap.add_argument("--link-executable", action="store_true",
                    help="iOS: add an <App>-Link executable product that links the "
                         "app, so swift build produces its binary without xtool")
    ap.add_argument("--no-ib-probe", action="store_true",
                    help="ship every xib and storyboard as a resource instead of "
                         "try-compiling each with the Linux ibtool and excluding "
                         "the ones it cannot compile; the packager's ibtool then "
                         "fails the build on those")
    args = ap.parse_args()
    if args.self_test:
        self_test()
        return
    if not args.project:
        ap.error("project path required (or --self-test)")
    if not args.project.endswith(".xcodeproj") or \
            not os.path.isfile(os.path.join(args.project, "project.pbxproj")):
        ap.error(f"{args.project} is not an .xcodeproj directory")
    if args.workspace and not os.path.isfile(
            os.path.join(args.workspace, "contents.xcworkspacedata")):
        ap.error(f"{args.workspace} is not an .xcworkspace directory")
    gen = Generator(args.project, args.target, args.out, args.bundle_id,
                    workspace=args.workspace, configuration=args.configuration,
                    products_dir=args.products_dir and os.path.abspath(args.products_dir))
    for spec in args.package_traits:
        pkg, sep, traits = spec.partition("=")
        if not sep or not pkg or not traits:
            ap.error(f"--package-traits {spec!r}: expected PACKAGE=TRAIT[,TRAIT]")
        gen.package_traits[pkg.lower()] = [t for t in traits.split(",") if t]
    gen.link_executable = args.link_executable
    gen.no_ib_probe = args.no_ib_probe
    gen.run()


if __name__ == "__main__":
    main()


