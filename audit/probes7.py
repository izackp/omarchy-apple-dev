import sys; sys.path.insert(0, "/home/izackp/WorkProjects/omarchy-apple-dev-omo/audit")
from probelib import *
from harness import DEFAULT_ARGS
import harness
R = model('''<entity name="Person" representedClassName="Person" syncable="YES" codeGenerationType="class">
  <attribute name="name" attributeType="String" defaultValueString="x"/>
  <attribute name="age" optional="YES" attributeType="Integer 16" defaultValueString="0" usesScalarValueType="YES"/>
  <attribute name="tags" optional="YES" attributeType="Transformable" valueTransformerName="NSSecureUnarchiveFromData" customClassName="NSArray"/>
  <attribute name="blob" optional="YES" attributeType="Binary" allowsExternalBinaryDataStorage="YES"/>
  <attribute name="id" optional="YES" attributeType="UUID" usesScalarValueType="NO"/>
  <attribute name="home" optional="YES" attributeType="URI"/>
  <relationship name="pets" optional="YES" toMany="YES" deletionRule="No Action" destinationEntity="Pet"/>
  <relationship name="best" optional="YES" maxCount="1" deletionRule="Nullify" destinationEntity="Person" inverseName="fans" inverseEntity="Person"/>
  <relationship name="fans" optional="YES" toMany="YES" deletionRule="Cascade" ordered="YES" destinationEntity="Person" inverseName="best" inverseEntity="Person"/>
</entity>
<entity name="Pet" representedClassName="Pet" syncable="YES" codeGenerationType="category">
  <attribute name="kind" optional="YES" attributeType="String"/>
  <attribute name="when" optional="YES" attributeType="Date" usesScalarValueType="NO"/>
  <attribute name="w" optional="YES" attributeType="Decimal" defaultValueString="0.0"/>
</entity>
<entity name="Dog" parentEntity="Pet" representedClassName="Dog" syncable="YES" codeGenerationType="class"/>''')
X = make("R", {"A": R})
Xc = make("RnoCur", {"A": R, "B": R}, current=False)
Xb = bare("Rbare", R)
Xsp = make("R sp ace", {"A b": R})
Xu = make("Réu_ñ", {"Ä": R})
D = ["--sdkroot", "{SDKI}"]
def T(plat, v, sdk): return ["--sdkroot", "{%s}" % sdk, f"--{plat}-deployment-target", v, "--module", "M"]
C = []
for v in ["12.0", "13.0", "15.0", "16.6", "17.0", "18.0", "26.0"]:
    C.append(case(f"ios{v}", X, args=T("iphoneos", v, "SDKI")))
for v in ["10.15", "12.0", "14.0", "15.0", "26.0"]:
    C.append(case(f"mac{v}", X, args=T("macosx", v, "SDKM")))
C += [case("watch9", X, args=T("watchos", "9.0", "SDKW")), case("watch10", X, args=T("watchos", "10.0", "SDKW")), case("xros1", X, args=T("xros", "1.0", "SDKX")),
      case("tv16", X, args=T("appletvos", "16.0", "SDKT")), case("tv17", X, args=T("appletvos", "17.0", "SDKT"))]
C += [case("nomodule", X, args=["--sdkroot", "{SDKI}", "--iphoneos-deployment-target", "16.6"]),
      case("nodeploy", X, args=["--sdkroot", "{SDKI}", "--module", "M"]),
      case("nosdk", X, args=["--iphoneos-deployment-target", "16.6", "--module", "M"]),
      case("module_sp", X, args=["--sdkroot", "{SDKI}", "--iphoneos-deployment-target", "16.6", "--module", "My Mod"]),
      case("module_uni", X, args=["--sdkroot", "{SDKI}", "--iphoneos-deployment-target", "16.6", "--module", "Módulo"]),
      case("nowarn", X, args=DEFAULT_ARGS + ["--no-warnings"]),
      case("noinv", X, args=DEFAULT_ARGS + ["--no-inverse-relationship-warnings"]),
      case("nomax", X, args=DEFAULT_ARGS + ["--no-max-property-count-warnings"]),
      case("nodel", X, args=DEFAULT_ARGS + ["--no-delete-rule-warnings"]),
      case("dump", X, args=DEFAULT_ARGS + ["--dump-models"]),
      case("diagcat", X, args=DEFAULT_ARGS + ["--print-diagnostic-categories"]),
      case("nocurrent", Xc), case("bare", Xb), case("space", Xsp), case("unicode", Xu)]
for m in ["generate", "dry"]:
    for sv in [None, "5", "6", "4"]:
        a = DEFAULT_ARGS + (["--swift-version", sv] if sv else [])
        C.append(case(f"{m}_sv{sv}", X, args=a, mode=m))
    C.append(case(f"{m}_bare", Xb, mode=m)); C.append(case(f"{m}_nocur", Xc, mode=m)); C.append(case(f"{m}_space", Xsp, mode=m)); C.append(case(f"{m}_uni", Xu, mode=m))
    C.append(case(f"{m}_nomod", X, mode=m, args=["--sdkroot", "{SDKI}", "--iphoneos-deployment-target", "16.6"]))
res = harness.run(C, "pr7"); report(res)
