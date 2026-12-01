# AREA: .mom/.omo byte diffs, real models, old-header and multi-version runs (agent "omo")
Scores (relin over cached Apple outputs): random rnd1 182/200 (was 78), fresh seeds rndf1 87/100, old-header rndold 55/60,
multi-version rndmulti 35/40, real models 21/24 (the other three are legacy elements/layout: legacy agent), pr10 100/102 with
the other agents' work. Goldens: tests/momc/golden/audit (30 Apple-verified probes, test AuditGoldens).
Fixed here: validation-bound .omo layout; fetch-request order; numbered `_Z<NAME>N` columns for same-named to-one relationships
of entities sharing a table; self-inverse relationship hash (inverse name left out); VersionInfo name sharing (tagged strings);
old tools versions (a stated minimumToolsVersion overrides lastSavedToolsVersion; lst 2..11116 is old; Xcode<=8, macOS, iOS and
unreadable minimums give old index names; Xcode<=10 or macOS 10.x leave unset `syncable` as NO; old compound index name
`a_b` is an NSMutableString); non-ascending fetch index errors on old models; model-version feature gates (UUID/URI/Persistent
History Xcode 9, Core Spotlight 9, Uniqueness Constraints 7, Derived 11; [4] errors, `feature_gate_errors`); legacy
`<compoundIndexes>` -> `compoundIndex`, `compoundIndex1`..; partialIndexPredicate; fetchLimit/fetchBatchSize/returnDistinctResults;
coreSpotlightDisplayNameExpression; unknown delete rule = No Action; unresolved inverse = none; duplicate index and
configuration names; empty uniquenessConstraint; fetched property user info; decimal mantissa data never shared; insecure
transformer warning only for the current version (diagnose reads `model.is_current`).
DIAGNOSTICS touched (diag agent please keep): `feature_gate_errors` calls in diagnose (attribute loop, entity_level), the old-index
non-ascending errors, `is_current` on the transformer warning, legacy compound index element error text.
Open, with reasons:
- .omo SQL key-list order inside subentities (about 3% of entities): colliding keys are inserted in an order no variant I tried
  reproduces (sorted, XML, reversed, hash orders, presized or cloned parent tables all score worse). Hits real StudioApp, uwithus.
- .mom NSSubentities key order when two children hash to the same bucket: Apple's order is stable per input but follows object
  addresses (not sorted, not XML, not the .omo flattened order); 6 of 21 colliding instances differ.
- Apple fails to build the optimized model ("Unable to generate optimized model", no .omo, message holds addresses) for a few
  relationships inside one inheritance hierarchy (about 2% of random models); the rule is not known. Deliberate difference: we write the .omo.
- r5099-type: two to-one relationships of one entity, ASC pool order of `_Z<NAME>` keys.
- f_fetched: fetched property with user info has a different .omo version-hash blob.
- minimize.py needs repair (crashes when the Mac run fails).
Deliberate differences: rc 134 aborts print only the exception line; XML parser wording for rare syntax errors.

## omo area, update 2
Scores: rnd1 200/200 (rnd1 r2061 aside, a diag abort rule), fresh seeds rndf1 99/100, old-header rndold 60/60, multi-version rndmulti
40/40, real models 23/24 (PhotoDay: a diag stderr line), non-ASCII xe20 10/10, old tools xe15-xe19 all identical.
Done since: SQL tables and the ASCII pool as NSSQLEntity builds them (layout-order attributes and relationships; a subentity continues
its superentity's sequence; foreign columns last, ancestors' first), fetched property hash and flags (flags from optional),
`.mom` subentity order from cdtool's child dictionary (no override file), 32-bit and -1 clamped relationship counts with the
unsigned min>max warning, storedInTruthFile (.mom NSIsStoredInTruth + 512, .omo flags 0x40 on property and entity), first `<userInfo>`
block only, fetched property to an unknown entity (null entity name, .omo entity index 0xFFFFFFFF), a derived transient attribute counts
in the hash and is persistent in the .omo, a derived composite is derived, nested composites (elements of composites; flattened hash),
empty composites archive an empty array, non-ASCII names in the .omo ASCII pool (cut to the UTF-16 length in bytes; a split character
reads the scratch buffer's previous name) and in Apple's order lists.
Still open: valid fetch-index expression elements (Apple writes an NSIndexedProperty named expressionN; momc writes nothing); entities
whose names differ only by case (Apple's order is e before E, ours E before e; one probe, rule unknown); NSSQLEntity foreign-column
order for to-many pairs across a hierarchy (dg14 t2, t6); rndf1 r5096 (.mom bytes).

## omo area, update 3
Scores (fresh seeds rndf2 6000-6199): 198/200; rnd1 200/200, rndf1 100/100, rndmulti 40/40, rndold 60/60, real 23/24. The two rndf2 misses
(r6088, r6145) are diag: `CoreData: error: Cannot use uniqueness constraints ...` lines Apple prints.
Done: the three open items (fetch-index expression elements, case-insensitive entity dictionary order, foreign-column order), the
`.mom` bytes of r5096 (the second NSStringPredicateOperator ancestor is a fresh string), the fetched property with user info and
version hash modifier (key order refitted on 8 shapes, flags -0x40 / -0x80), configuration members (immutable dictionary order, 126/126).
Expression elements: Apple names them expression1.. over the whole model in entity-name order, writes an NSExpressionDescription
(`_P` 247, key NSExpressionType is a string of its own) per element and an extra .omo PROP record per expression (numbered ahead of the
entity's own properties, blob = the expression archive), compound-index lists use the expression text, and an index with a function
expression is left out of NSCompoundIndexes. Foreign columns of a hierarchy go root first in both the TAIL tables and the pool.
Entity dictionaries insert names in a localized, case-insensitive order, lowercase first (checksums still use UTF-16 order).
Not reproduced: the long userInfo keys of the legacy models (ci3): plain XML probes with XDPMUniquenessConstraints keys are identical.

# STATUS (running, newest first)
Branch claude/momc-omo. Tools: `audit/relin.py TAG...` re-runs only tools/momc over cached Apple outputs (scratch momc-audit/<tag>),
`audit/sigs.py TAG` clusters diffs, `audit/momobj.py`/`omodiff.py` diff .mom/.omo, own probes `audit/x*.py` (tags xe*, Mac dir omo-probe/audit).
- Item 1 done (parent loop/self/unknown), item 2 mostly (read errors, dup names, bad defaults, empty versions, bare models, XML errors;
  legacy elements/layout + non-ASCII .omo still open), item 3 (indexed key order, self-inverse omo TAIL, to-many dest with children: done;
  self-inverse version hash open), items 5-11 open. rnd1: 78 -> 140/200. Probe sets pr1-pr10/xe*: most identical.
- Deliberate differences so far: rc 134 aborts print only the exception line (no stack), XML parser messages for uncommon syntax errors.

# momc audit findings (work in progress)

Harness: `audit/harness.py` (Mac oracle + tools/momc, compares rc/stdout/stderr/bytes), `audit/probelib.py`,
probes `audit/probes1..10.py` (repros are built on disk by these scripts), `audit/randgen.py` + `runrand.py`
(random models), `audit/real_cases.py` (real models), `audit/classify.py` (diff signatures).

## Real models (24 unique models: PhotoDay x10, Mac ~/Projects, Xcode templates)
Identical: Capture x5, Capture-QR x2, CapturePro, RKSearch, PerformanceModel, SentryData, TestModel, Xcode templates x3,
PhotoDay, EasyReader, Blinq, plus the rest of the PhotoDay set.
Differ: RestKitCoreData (no versions), RKTwitterCoreData + CocoaLumberjack Log (legacy `elements`/`layout`),
StudioApp (old Dashboard copy, .omo), uwithus, TestObjects (version hash), SightHound (.mom/.omo).

## Gaps (ranked; repros are probe names in the probes*.py file named)
1. Self-inverse / self-referential relationship: entity version hash wrong (VersionInfo + checksum note on stderr),
   .omo differs. probes1 `self_inv_new` (rel `many` inverse = itself). Real: TestObjects, uwithus (Child/Family).
   Affects a real app: checksums printed and VersionInfo.plist hashes differ => migration/hash mismatch.
2. Legacy `.xcdatamodel` with binary-plist `elements` + `layout` and no `contents`: Apple compiles it; momc crashes
   with a Python traceback (FileNotFoundError). Real in RestKit example, CocoaLumberjack Log. (real_cases 04, 12)
3. Version dir with no `contents` / `.xcdatamodeld` with no versions: Apple rc 0 (empty model / VersionInfo only), momc
   errors or traceback. (real 03)
4. `minimumToolsVersion` / `lastSavedToolsVersion` ignored. probes3/probes4: lst < ~12000 or minimumToolsVersion <= Xcode 8
   -> Apple names implicit index after the attribute ("uid", NSEntity nil) not `byUidIndex`; mtv Xcode 9/10 -> attribute
   without `syncable` gets userInfo com.apple.syncservices.Syncable=NO and different flags (_P 179 vs 243). Real: SightHound.
5. Attribute dict key order when an attribute is indexed (explicit fetchIndex or indexed=YES) and not optional:
   .mom bytes differ (same size), 11-key attribute dict order. probes2 `fi_explicit`, `i_nonopt_str`, probes1 `idx_new`.
   Very common in real apps (any non-optional indexed attribute).
6. .omo TAIL for self relationship pair on one entity (names r/s): probes5 `RS`.
7. .omo for to-many relationship whose destination entity has subentities: probes9 `tm_noinv_dest_children`,
   `tm_inv_children` (8 bytes longer). Very common (inheritance + to-many).
8. Unsupported features (silently produce a different model): `coreSpotlightDisplayNameExpression` (entity), legacy
   `<compoundIndexes>` (Apple converts to fetch index), fetchIndex `partialIndexPredicate` (probes6 spotlight, compoundIdx, partialIdx).
   fetchRequest `fetchLimit`, `fetchBatchSize`, `returnDistinctResults` ignored (.mom and .omo differ); other fetchRequest
   options match.
9. RTree fetchIndexElement on a non Int16/Int32/Float attribute: Apple errors (rc 1,
   "R-Tree elements only support ..."); momc writes files (probes6 `rtreeIdx`).
10. `codeGenerationType="weird"`: Apple aborts rc 134; momc rc 0.
11. CLI: `--no-inverse-relationship-warnings` and `--no-delete-rule-warnings` are ignored by momc (probes7 noinv, nodel);
    `--dump-models` ignored (Apple dumps model XML to stderr); bare `.xcdatamodel`: Apple writes `<name>.mom` directly and
    no checksum note, momc writes `<name>.momd/<name>.mom` + VersionInfo and prints the note; no `.xccurrentversion`:
    Apple prints `warning: Missing current version declaration [0]` plus per-version warnings in another order.
12. Unicode names: Apple writes NFD file names (`Réu...momd`, `Ä.mom`), momc NFC.
13. (DONE, see `## codegen`) Codegen (`--action generate`): momc followed Xcode 27 text. Against 26.6: `nonisolated` on @NSManaged,
    blank lines, missing `extension X : Identifiable` blocks; header "Created by" name is machine dependent.
    Without `--swift-version` Apple succeeds, momc refuses (generate_svNone in probes7).
14. Diagnostics (probes10.py; 102 edge models, 53 identical, 49 differ). momc misses or mangles:
   - warnings missing: reserved names ("X conflicts with a method already on NSObject or NSManagedObject [6]": description,
     objectID, entity, hasChanges, class, copy...), "E.r should have an inverse [2]" for dangling inverseName,
     "inverse does not reciprocate [2]", "min count greater than max count [2]", "min value larger than max value [2]",
     ">100 properties" warning (many_props, 150/300 attrs; .mom also differs in bytes).
   - errors missing (momc exits 0 and writes files, or Python traceback instead of Apple's diagnostic):
     duplicate attribute/relationship name ("Entity already contains a property named a" rc 1), attribute overriding an
     inherited property ("conflicts with a property inherited from P [6]"), unknown uniqueness-constraint property,
     fetchIndex with unknown property / empty fetchIndex (rc 1), relationship without destination ("must have a destination
     entity [2]"), unknown fetch-request entity, bad XML (Python traceback, Apple prints NSXMLParserErrorDomain error).
   - HANG: parent_cycle and parent_self (entity inheriting from itself or a cycle) -> momc loops forever (needs kill).
   - Tracebacks where Apple succeeds (rc 0): duplicate entity names, duplicate fetch-request names, parentEntity naming a
     non-existent entity, defaultValueString not parsable for the type (Integer "abc", Date, Decimal, UUID, URI, Binary),
     non-ASCII entity names (ent_uname_unicode: traceback in omo writer + .mom differs).
   - Apple aborts (rc 134), momc rc 0: derived attribute with bad or even valid-looking expression (`derivationExpression`
     on a non-derivable setup, probes10 derived_ok/derived_bad), configuration with unknown member entity.
   - messages differ in text: "error: a must have a defined type" vs Apple "path:E.a: error: E.a must have a defined type [2]".
   - byte diffs with same warnings: bad deletionRule value (Apple maps to No Action, momc to other), bad inverse
     (rel_bad_inverse), fetchIndex duplicate names, fetchIndex on transient, indexed+transient, empty uniquenessConstraint,
     duplicate configuration names (.omo).
15. Random models: see below.

## Random models
200 models (seeds 2000-2199, `python3 audit/runrand.py 2000 200 rnd1`), one version, iOS 16.6, `--omo-order` taken from Apple's .omo:
**78/200 byte-identical** (.mom, .omo, VersionInfo, stderr, rc). Failure signatures (a model may have several):
 - 48 .mom key order of the attribute dict (indexed + non-optional, gap 5), 17 other .mom byte diffs (not yet minimised:
   r2002, r2018, r2019, r2035 in rnd1; some are fetchRequest fetchLimit-type or spotlight+transient, gap 8)
 - 34 stderr: warnings in another ORDER than Apple's across entities/properties, and missing warnings ("default value smaller /
   larger than minimum / maximum value [2]", uniqueness constraint + mandatory to-one inverse error [1], r2080 rc differs)
 - ~42 .omo (ENT+PROP+TAIL, gaps 6/7: relationship to entity with children, abstract/inherit 17/17 fail)
 - ~15 .mom configuration contents: entity order inside NSConfigurations differs (config 17/21 fail) and NSUniqueTuples order
 - 4 FILES/RC mismatches (uniqueness-constraint error missing)
Feature failure rates: dest_has_children 29/29, abstract 17/17, strvalid 4/4, inherit 45/52, indexed 79/94, config 17/21, spotlight 45/55.
Generator: `audit/randgen.py` (all attribute types, defaults, validation, transformers, rels, inheritance, indexes, constraints,
fetch requests, configurations, userInfo, elements, sourceLanguage). Apple runs ~9 s/model on the Mac (200 models = 40 min).
Codegen sample (`runrand.py 3000 12 rndg generate`, --swift-version 5): 3/12 identical; the rest differ in the Swift text
(gap 13) and in file sets: **sourceLanguage="Objective-C" -> Apple writes .h/.m (Entity+CoreDataClass.h/.m, ...+CoreDataModel.h/.m);
momc writes Swift**; entities with representedClassName "NSManagedObject" or none -> Apple names files `NSManagedObject+...`, momc `<Entity>+...`.

## Not covered / not done
 - Not run: iOS-target and platform sweeps for non-trivial models beyond probes7 (target flags changed nothing but .omo gap 7).
 - Multi-version random models and old-header (lastSavedToolsVersion < 12000) random models (gap 4 predicts failures).
 - Xcode schema inventory source: strings of IDEModelFoundation. Tested absent-from-corpus elements in probes6: usedWithSwiftData,
   usedWithCloudKit (configuration), model `name`, `elements`, userInfo on model/entity, fetchRequest options, `syncable` variants,
   sourceLanguage, codeGenerationType variants: all identical except those listed in gap 8-10.

## diag (momc diagnostics: stderr, order, [n] categories, exit codes)
Probes: `audit/probes11.py` .. `probes20.py` (tags dg1..dg10, Apple outputs cached under the scratch momc-audit/); tests: `Diagnostics` in tests/test_momc.py.
Scores (relin, only tools/momc re-run): probes10 53 -> 101/102 (the rest is NFD entity names in the omo order, not a diagnostic).
Done: warning order (abstract-entity warning before the entity's properties; to-one max > 1, to-one min > 1, to-many max = 1, min > max,
No Action, inverse; entity messages in the order >100 properties, uniqueness, fetch index errors, all before the next entity), the
`--no-inverse-relationship-warnings` (should have an inverse / advanced setting, not "does not reciprocate"), `--no-delete-rule-warnings`,
`--no-max-property-count-warnings` flags, inverse found on the entity named by inverseEntity only (not its ancestors; Apple then warns
and drops the inverse), property clashes only with the parent's own properties, min/max bounds read as NSString integerValue
(integer and string types) / doubleValue and ignored for Boolean, UUID, URI, Binary, Transformable, "minimum length longer than maximum
length", composite type checks (recursion + each referencing element, undefined type, external storage, reserved names, transformer;
run after all entities, gate error per declaration), derived attributes (missing expression, key path must lead to a modeled
non-derived property, trailing @operator allowed), Spotlight external record file (warning, error with a Core Spotlight display name),
fetch index expression elements (`expression`/`expressionType`), aborts rc 134 with no stderr (codeGenerationType not none/class/category,
inverseName without inverseEntity or the reverse, fetched property with two requests), cdtool crashes (many-to-many whose inverse does not name
it back, fetched property without a request: .mom written, rc 1), "Unable to generate optimized model" annotation (to-many without inverse
to P + to-one on a subentity of P: no .omo, `Model cannot be optimized`).
Harness: Apple's stack trace and 0x addresses are normalised in audit/harness.compare.
Deliberate differences: no stack trace after `*** Terminating app ...` / `*** First throw call stack:` (the exception line and the
`libc++abi:` line are printed); object addresses in the annotation are a fixed 0x600000000000.
Open (bytes, other areas): storedInTruthFile flag in .mom/.omo; expression fetch index elements (valid ones: no files yet, momc fails);
nested composites crash the mom builder; derived+transient omo; fetched property to an unknown entity (omo_write KeyError);
negative relationship counts (hash and omo); `$var` derived key path (cdtool crash 'Bad keypath for derived property'); duplicate
composite names and attribute case-duplicates (.mom bytes); two userInfo blocks on one entity (Apple keeps the first).

## codegen (momc --action generate / --dry-run; agent "codegen")
Status: done for everything measured; 26.x text is Apple 26.6's byte for byte, a 27 SDK keeps the old (Xcode 27) Swift text.
Tools: `audit/cgprobe.py` (build probes, run Apple + tools/momc), `audit/cg1..22.py` (probe sets, each prints/keeps a tag in momc-audit/),
`audit/cgen.py START N TAG` (random codegen models with random flags, `CGEN_EXT=1`: odd model names, 2 versions), `audit/real_cg.py TAG`
(the 24 real models, each as orig / all-class Swift / all-class ObjC / mixed class+category x2), `audit/relin.py TAG` (re-run only tools/momc),
`audit/cgdiff.py TAG CASE` (diff of Apple vs ours), `audit/show.py`, `audit/cg_goldens.py` (exports tests/momc/codegen), `audit/cgcommit.py`.
Scores (generate + --dry-run, files, stdout, stderr, rc, bytes): before: random 3/12 (rndg); real models: only models that generate nothing matched.
After: rndg 12/12, real models 120/120 (24 models x 5 variants: orig, class Swift, class ObjC, mixed Swift, mixed ObjC),
random cgr1+cgr2+cgr3 (+cgr4) 100% of 240+ models (see report), probe sets cg1..cg22 all identical except the listed deliberate differences.
What Apple does (all implemented):
 - Language: sourceLanguage "Objective-C" (any case) -> .h/.m; any other value, even "ObjC" or "", -> Swift; attribute absent -> ObjC when the model
   is old (the same test as the old scalar default: lastSavedToolsVersion 2..11116, or a stated minimum that is not Xcode 8+), else Swift.
 - Entities: codeGenerationType class (Class + Properties files), category (Properties only), none/absent nothing; unknown value (also "") aborts rc 134.
   No representedClassName -> nothing generated (and the entity reads as NSManagedObject to others). File names are the class names (module dropped,
   NSManagedObject+... for that class), NFD-normalised (also in the header comment and the dry-run paths). A model name has digits/underscores/spaces/accents stripped
   in the Swift typealiases (letters only: "r3000" -> "r"). dry-run lists doc order: Class, Properties per entity, then the model file(s).
 - Modules: "Mod.Class" (also ".Class") has no @objc, imports `import Mod` (first component) in the Properties file for relationship/transformable
   classes; ObjC imports use the full name ("Mymod.Modc+CoreDataClass.h") although the file is Modc+...; parent import by short name.
 - Super class: parent's class name (NSManagedObject when the parent has none); ObjC `#import "P.h"` for a category parent, "P+CoreDataClass.h" otherwise.
 - Types: scalars default YES except Date (and NO in old models, see language); Date scalar TimeInterval/NSTimeInterval; Transformable -> customClassName
   verbatim (module dropped; NSObject when none), Composite -> [String: Any] / NSDictionary <NSString *, id>, undefined/object-ID -> NSObject; derived -> `readonly` in ObjC.
   Swift version: major (first digit run) < 3 is rc 1 `Could not generate sources: Core Data code generation is not supported for Swift X`, 3 gives NSDate/NSData,
   missing/other fine. Only the Swift language checks (not ObjC, not --dry-run).
 - Identifiable extension: only for entities without a parent, and only when a deployment target is given and every given one is >= iOS 13/macOS 10.15/watchOS 6/tvOS 13
   (the last of repeated flags wins; no target at all -> none).
 - ObjC: `@class` list (Class.h, not for category) = rel destinations + transformable classes, sorted bytewise, minus the entity's own class and all ancestors' (compared
   by FULL name, so "Mm.P" is not removed) and NSManagedObject; fetchRequest has no NS_SWIFT_NAME when the entity has sub-entities; Model.h imports sorted.
 - Generate does not validate the model (duplicate names, bad predicates, missing destinations pass) but aborts 134 on: entity without name, fetched property with several
   requests, half an inverse, configuration member that is not an entity (with the NSException line), derivation expression that NSExpression cannot parse.
 - Errors (rc 1, `PATH:: error: Could not generate sources: ... [0]`): no current version (also no versions), unknown extension / no contents ("unknown model format"),
   XML errors (libxml text without the wrapper), Swift version. Several versions and no .xccurrentversion: the last version by name.
Deliberate / unmatched differences:
 - Two entities generating the same file (NSManagedObject twice; the same class name twice): Apple writes in parallel, the winner changes between runs (measured). momc keeps the first.
 - libxml2 wording for some XML syntax errors (line number, "error parsing attribute name" lines): shared with the compile stage (diag area).
 - "Created by": Apple prints the account's full name; here $MOMC_FULL_NAME, else the passwd full name, else the login name. Tests set it and ignore the date.
 - rc 134 aborts print only the exception line (no stack trace), as elsewhere.
 - `--iphoneos-deployment-target=16.6` (with `=`): Apple's generate does not read a target given that way (no Identifiable); parse_args (CLI area) reads it, so momc writes Identifiable. Not changed here.
 - Xcode 27 text of Swift codegen is the old guess (nonisolated, no Identifiable, no blank lines); there is no Xcode 27 to check.

## cli

Probes: audit/probes_cli.py .. probes_cli11.py (runner audit/clirun.py, viewers clishow.py / clisum.py; each runs the same
shell command on the Mac and here and compares rc, stdout, stderr, file tree with sha256). Status: ~97% of ~600 cases identical.

Matches Apple now:
- Argument parsing: last two arguments are source and destination whatever they look like; the rest is scanned for exact option
  names after any number of leading dashes (`-no-warnings`, `---module`); no abbreviations, no `=` forms (`--module=M`,
  `--no-warnings=1`, `--iphoneos-deployment-target=16.6`, `--action=generate` are ignored, in compile and generate), no case folding;
  a value option takes the next argument only inside the scanned part; unknown options, `--help`, `--version`, `-h` are ignored;
  fewer than 2 arguments prints the usage (stderr, rc 1). `--action X` other than compile/generate: `error: action no recognized: X` rc 1, before anything.
- `--no-warnings`, `--no-inverse-relationship-warnings`, `--no-delete-rule-warnings`, `--no-max-property-count-warnings`; `--print-diagnostic-categories` has no effect.
- Every version's warnings are listed (no cross-version dedupe); `<abs .xcdatamodeld>:: warning: Missing current version declaration [0]`
  last, for >1 versions and no usable `.xccurrentversion` (absent, empty, junk); not with `--no-warnings`; a named but missing version gives no warning.
- Error forms: `Unrecognized model path extension`, `Cannot read bundle contents (... Code=260/256/257 ...)`, `Could not create bundle folder at ... Code=4/512/513/514/516`,
  bare .xcdatamodel `cdtool: Failed to archive model ... / cdtool cannot compile`, unreadable `contents` (Code=257), generate-mode write failures; macOS errno numbers (63 not 36).
  The `NSUnderlyingError=0x...` pointer is a fixed 0x600000000000 (Apple's differs per run).
- The momd folder is created (empty, stale content removed) before the source is read, so it exists even when reading fails; empty destination = cwd.
- NFD: output file names and the argument-derived part of paths in messages are decomposed; version-directory names stay as listed.
- Bare `.xcdatamodel` writes `<name>.mom` directly with no checksum note (already fixed earlier).
- Deployment targets: one error per given `--<platform>-deployment-target` below a feature's first version, in the fixed order tvOS, watchOS, macOS, iOS
  (xros and driverkit have no checks; the `sdkroot` has no effect at all). Features: Derived 13/10.15/watch 6/tv 13; Persistent History, URI, UUID,
  Fetch Indexes (descending, R-Tree or partial elements), Core Spotlight (entity expression) 11/10.13/watch 4/tv 11; Uniqueness 9/10.11; Ordered To-Many 5/10.7;
  Binary (external storage) 5/10.7; Transformable macOS 10.5; Composite 17/14/watch 10/tv 17 (also UUID/URI inside a composite).
  A target is compared as dot-split ints, lists compared as is (`13` < `13.0`, `abc`/empty/`-1` = 0). A target below the fetch-index version also makes
  the .mom/.omo use the old index form (named after the attribute, no entity; entity kept when the entity has a compound index). Other output does not depend on the target.

Deliberate differences / not matched:
- `--dump-models` (now implemented, tools/momc_dump.py): Apple prints each version's model XML (re-serialised by the model editor: canonical attribute order, sorted entities/properties, 4-space indent,
  header lastSavedToolsVersion=24902 systemVersion=24H232) via NSLog (timestamp, pid) before that version's checksum note. Matches Apple byte for byte (apart from the real NSLog timestamp/pid/tid) for all 164 probes_cli11 models, real ones and multi-version included: stderr `<date> momc[pid:tid] <xml>` before each version's note; entities, properties, configurations, fetch requests sorted by localized name; fetch indexes include the implicit by<Name>Index and no `indexed`; defaults (optional NO, syncable per format) dropped. Canonical orders
  were harvested (entity: name representedClassName elementID isAbstract parentEntity versionHashModifier syncable codeGenerationType; relationship: name optional toMany
  minCount transient maxCount deletionRule ordered destinationEntity inverseName inverseEntity elementID versionHashModifier; see probes_cli11.py).
- `--sdkroot` as the last scanned argument: Apple aborts (NSRangeException, rc 134); momc prints `error: --sdkroot needs a value` and exits 1 (we do not copy crashes). `--sdkroot=<path>` and `--omo-order=` are accepted (usage text spells it so; Apple ignores it).
- `--dry-run` with compile: Apple compiles normally; same here.
- XML syntax error text for a truncated `contents` differs in extra lines/line numbers (probes_cli4 o_badcontents*), diagnostics area.
- For others: storedInTruthFile deprecation warning (`E.a is set to be stored using a Spotlight external record file ...` [5]) is printed by Apple only when every
  target >= iOS 11/macOS 10.13/watchOS 4/tvOS 11 (deploy_allows_truth_file in tools/momc); abstract-entity warning order, Sink model .mom bytes (probes_cli4 dt_none: graph equal, bytes differ) belong to the bytes/diag agents.
diag, round 2 (traced with a re-signed cdtool under lldb: ~/pd-compare/momc-diag/tr/cfk.py breaks on `-[NSSQLEntity _collectFKSlots:error:]` and prints each entity's `foreignKeyColumns`):
- FK-slot crash mechanism: the column of a to-many without inverse sits in its destination's table, every subentity lists it, a new column takes
  its position in the list and an inherited one keeps its slot; a clash with a non-to-one column makes `errorWithDomain:... dictionaryWithObject:nil forKey:` raise
  (a clash with a to-one's column is the "Unable to generate optimized model" error). The list order (the column's fetchIndex) is a name-dependent
  hash order (32 two-relationship models: not Leopard, not Foundation order, not sorted), so the rule in `_fk_slot_crash` stays an approximation:
  right when the owners differ (t3, u1, u4, u6, u9, r7026), a coin flip for two relationships of one owner (probe u8, P.q->P with P.r->C crashes, P.r->P with P.s->C does not).
  Two of the badly formed probes (e_dest_mid, i_abstract_chain: inverses naming the wrong entity) still crash in momc where Apple prints the annotation.
- `$name` derived key path: Apple writes the .mom (NSVariableExpression) and cdtool raises 'Bad keypath for derived property (unresolved variable)': done.
- Composite declared twice: Apple keeps both declarations' elements in one composite: done.
- `Object ID` attribute type: no XML spelling reaches it (16 spellings tried: all "must have a defined type"); only a legacy archive does (done by the legacy agent).
diag, crashes (user rule: momc does not match Apple's crashes): every case where Apple aborts (rc 134) or cdtool dies is a deliberate difference,
"Apple crashes; momc refuses with `<model>:<Entity.property>: error: <problem> (Apple's momc crashes). Fix: <how>. [0]`, rc 1, no files": unknown
codeGenerationType; half-declared inverse; fetched property with two requests or none; nameless entity; configuration with an unknown member; unparsable
derivation expression; `$variable` derived key path; many-to-many with a non-reciprocal to-many inverse; the FK slot clash (approximated: it never refuses a
model Apple compiles, it misses the one-owner case); legacy archive with a string root; `--sdkroot` last. Same for `--action generate` (codegen goldens with rc 134 now
expect the clear error and no files, tests/test_momc_codegen.py). Kept as Apple: "Unable to generate optimized model" (valid .mom, no .omo).

## legacy
Legacy `.xcdatamodel` packages (`elements` NSKeyedArchive, `layout` ignored) and non-ASCII names. Decoder: `tools/momc_legacy.py`
(builds the same element tree as `contents`, old tools version: lst 2). Tests: `tests/test_momc_legacy.py`, goldens in `tests/momc/legacy`
(88 models, Apple 24902: .mom, VersionInfo, .omo with Apple's array order, stderr, rc). Mac probes in `~/pd-compare/momc-legacy`.
Matches Apple byte for byte now:
- real: RKTwitterCoreData (bare), CocoaLumberjack Log (CocoaBotLog), RestKitCoreData (no versions: VersionInfo only).
- synthetic legacy (own archive builder): all attribute types, defaults, flags, validation, transformer, hash modifier, elementID, userInfo
  (sync keys at their default are dropped, Syncable non-YES -> NO, numbers as `1.5E0`, arrays space-joined, dicts as plist text),
  relationships (maxCount unset = 0, every relationship gets an index named after it), inheritance/abstract, class names, model identifier,
  versions with .omo, legacy+XML mixed versions, `elements` wins over `contents`, error texts for empty/garbage/non-archive/no-root/wrong-root.
- XML fixes found on the way: indexed relationships get by<Name>Index (after attributes); implicit index names sorted like
  localizedStandardCompare and made unique (byAIndex1); to-one with maxCount 0 warns; bare-model predicate failure ends "cdtool exited abnormally";
  non-literal (NFD) name order for version hashes/checksum; version order uses an NFD directory path.
- non-ASCII: each XML declaration is one string object (entity/property names shared by key, NSPropertyName, renaming, inverse, index element,
  unique constraint; class names, user info, defaults separate): .mom, VersionInfo, hashes, notes match for accents, CJK, emoji, combining marks, NFC/NFD names.
Deliberate differences:
- Apple crashes (NSUnknownKeyException in NSKnownKeysDictionary, exit 1, only .mom written) when writing the .omo if a non-ASCII entity name, or property
  name of one entity, follows a short ASCII one in name order; momc refuses (exit 1, "Fix:" text). Other crashes seen but NOT detected (momc compiles):
  models n2/n3/n5/n7-style (two non-ASCII entity names with CJK/surrogate/canonically equal names; rule unknown).
- legacy archives where Apple aborts (root a string, non-string Syncable/Exclude values, non-dict AutomaticResolutionPolicy on a property): momc exit 1.
- Non-ASCII names in the .omo: Apple's own .omo is BROKEN. Mac load test (`loadcheck.swift`: momd with the .mom swapped out so the .omo supplies the
  model, `NSManagedObjectModel(contentsOf: momd)`, then a SQLite store, insert/save/fetch): every Apple momd of xe20 u1..u10 and of my probes
  that has non-ASCII names loads wrongly (entities named `P`, `EF`, `CB`, `Un`), fails to add the store (134100) or crashes
  (`attempt to insert nil object`, `entityForName: could not locate`). An ASCII model loads identically. So momc writes the .mom and no .omo for
  a model with a non-ASCII entity, property, class, custom class, fetch request, configuration or index name (Core Data falls back to the .mom)
  and prints `warning: no optimized model (.omo) written: ...`. Golden cases carry `apple/ours-no-omo` (xe20_u1/u4/u5/u10).
  Crash cases n2/n3/n4/n5/n7 (Apple writes no .omo at all): same, ours writes none.
- abort/pointer texts (0x600...) are fake.

Legacy layout learned (2nd pass): XDPMFetchRequest(_name,_entity,_predicateString) in an entity's XD_PSK_fetchRequestsArray = model fetch request;
XDPMConfiguration(_name,_entities) in the model's _configurationsByName; XDPMFetchedProperty (stereotype XD_PFP_Stereotype, key XD_PFP_fetchRequestKey);
composite type 2100 (user info, version hash modifier). All match Apple (goldens f1-f6, cp1, ty2100). Compound indexes are not an `elements`
feature (the XDPMCompoundIndexes key is kept as plain user info). Open: a fetched property with optional + user info differs in key order
(.mom bytes), the same shape as in XML (diag area); long user info keys such as XDPMUniquenessConstraints differ in object order (ci3).
diag, round 3: "CoreData: error: Cannot use uniqueness constraints { <constraints> } on entity 'E' due to relationship 'r' having a mandatory to-one inverse
relationship 's' and not using a cascade delete rule on 'r'" (rc 0, printed by Core Data while it builds the .omo, before any annotation; r6088, r6145; probes27/28):
for each entity by name that has constraints (ancestors' first, then its own) or a subentity with its own, and declares or inherits a relationship whose inverse is a
mandatory to-one and whose delete rule is not Cascade: one line for the first such relationship by name (the constraint list is empty for an ancestor of the constrained
entity). The entity that declares both the constraints and the relationship is the validation error instead (now one error for each such relationship, in document
order, and constraint names must be the entity's own properties, not the parent's). The real model PhotoDay: a single version without .xccurrentversion is the
current one, so its four insecure-transformer warnings are printed.

