#!/usr/bin/env bash
# actool on a classic appiconset, iOS 16.6, --compress-pngs --accent-color: the loose icon files and the
# partial Info.plist must equal Xcode 26.6's actool output (golden/), byte for byte for the two PNGs.
#
# The golden files come from Xcode 26.6 (macOS 15.8.2):
#   xcrun actool Assets.xcassets --compile out --output-partial-info-plist out.plist --app-icon AppIcon \
#     --accent-color AccentColor --compress-pngs --target-device iphone --target-device ipad \
#     --minimum-deployment-target 16.6 --platform iphoneos
# on tests/actool/fixture (regenerate the PNGs with make-fixture.py).
#
# Needs a built actool: ACTOOL=<path> (default: the packager's darwin-tools build).
set -euo pipefail
here=$(dirname "$(readlink -f "$0")")
actool=${ACTOOL:-${BUILD_ROOT:-$HOME/.cache/pd-ios-build}/darwin-tools/release/actool}
[ -x "$actool" ] || { echo "SKIP no actool at $actool (set ACTOOL)"; exit 0; }
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
mkdir "$tmp/out"
"$actool" "$here/fixture/Assets.xcassets" --compile "$tmp/out" --platform iphoneos \
  --minimum-deployment-target 16.6 --app-icon AppIcon --accent-color AccentColor --compress-pngs \
  --target-device iphone --target-device ipad \
  --output-partial-info-plist "$tmp/out.plist" --output-format human-readable-text >"$tmp/log.txt" 2>&1 \
  || { cat "$tmp/log.txt"; exit 1; }
fail=0
for f in "AppIcon60x60@2x.png" "AppIcon76x76@2x~ipad.png"; do
  if cmp -s "$tmp/out/$f" "$here/golden/$f"; then echo "ok   $f"
  else echo "FAIL $f differs from Xcode's"; fail=1; fi
done
extra=$(cd "$tmp/out" && ls | grep -v '^Assets.car$' | grep -v -e '^AppIcon60x60@2x.png$' -e '^AppIcon76x76@2x~ipad.png$' || true)
if [ -z "$extra" ]; then echo "ok   no other loose files"; else echo "FAIL extra files: $extra"; fail=1; fi
if python3 -I - "$tmp/out.plist" "$here/golden/partial-info.json" <<'PY'
import json, plistlib, sys
sys.exit(0 if plistlib.load(open(sys.argv[1], "rb")) == json.load(open(sys.argv[2])) else 1)
PY
then echo "ok   partial Info.plist"; else echo "FAIL partial Info.plist differs from Xcode's"; fail=1; fi
exit $fail
