#!/bin/bash
# Re-make the probe mapping models and Apple's output for them, on a Mac with Xcode.
#   MAPC_MAC=user@host tests/mapc/probes/regenerate.sh [probe ...]
# For each probe in probes.json: mkmap.m (Xcode's own model classes, as "New Mapping Model"
# and the mapping inspectors) writes <probe>.xcmappingmodel from two models in ../models and
# the probe's edits; Apple's mapc compiles it. Kept here per probe: the mapping model's
# xcmapping.xml (gzipped, its embedded models moved to xdpm/ by pack.py), and Apple's .cdm (when
# it wrote one), stdout, stderr and exit code.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
mac=${MAPC_MAC:?set MAPC_MAC to the ssh target of a Mac with Xcode}
remote=mapc-probes
ssh "$mac" "rm -rf ~/$remote && mkdir -p ~/$remote/out"
scp -rq "$here/mkmap.m" "$here/probes.json" "$here/../models" "$mac:$remote/"
ssh "$mac" "cd ~/$remote && X=/Applications/Xcode.app/Contents && clang -fobjc-arc -Wno-objc-method-access \
  -Wno-arc-performSelector-leaks -framework Foundation -framework CoreData mkmap.m -o mkmap \
  -Wl,-rpath,\$X/SharedFrameworks -Wl,-rpath,\$X/PlugIns -Wl,-rpath,\$X/Frameworks"
python3 - "$here/probes.json" "$@" > "$here/.plan" <<'PY'
import json, sys
probes = json.load(open(sys.argv[1]))
want = set(sys.argv[2:])
for p in probes:
    if want and p["name"] not in want:
        continue
    print(p["name"], p["src"], p["dst"], json.dumps(p.get("edits", [])))
PY
while read -r name src dst edits; do
  printf '%s\n' "$edits" | ssh "$mac" "cat > ~/$remote/out/$name.json"
  # a probe the model editor itself refuses to save (an unparsable expression) is skipped
  if ! ssh -n "$mac" "cd ~/$remote/out && rm -rf $name.xcmappingmodel $name.cdm && \
      ../mkmap ~/$remote/models/$src.xcdatamodel ~/$remote/models/$dst.xcdatamodel ~/$remote/out/$name.xcmappingmodel $name.json"; then
    echo "$name: the model editor refuses it, skipped"; rm -rf "${here:?}/$name"; continue
  fi
  ssh -n "$mac" "cd ~/$remote/out && { xcrun mapc $name.xcmappingmodel $name.cdm >$name.stdout 2>$name.stderr; echo \$? >$name.rc; }"
  rm -rf "$here/$name" && mkdir -p "$here/$name"
  scp -q "$mac:$remote/out/$name.xcmappingmodel/xcmapping.xml" "$here/$name/xcmapping.xml" </dev/null
  gzip -9n "$here/$name/xcmapping.xml" </dev/null
  python3 "$here/pack.py" "$here/$name" "$src" "$dst"
  for f in stdout stderr rc cdm; do
    scp -q "$mac:$remote/out/$name.$f" "$here/$name/apple.$f" </dev/null 2>/dev/null || true
  done
  echo "$name: rc $(cat "$here/$name/apple.rc")"
done < "$here/.plan"
rm -f "$here/.plan"
ssh "$mac" "rm -rf ~/$remote"
