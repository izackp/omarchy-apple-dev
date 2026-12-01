from xp import *
E = '<entity name="E" representedClassName="E" syncable="YES"><attribute name="uid" optional="YES" attributeType="Integer 32" indexed="YES"/><attribute name="w" optional="YES" attributeType="String" syncable="NO"/><attribute name="y" optional="YES" attributeType="String" syncable="YES"/><relationship name="r" optional="YES" maxCount="1" deletionRule="Nullify" destinationEntity="E" inverseName="s" inverseEntity="E"/><relationship name="s" optional="YES" maxCount="1" deletionRule="Nullify" destinationEntity="E" inverseName="r" inverseEntity="E"/><fetchIndex name="byW"><fetchIndexElement property="w" type="Binary" order="ascending"/></fetchIndex></entity>'
En = '<entity name="E"><attribute name="uid" optional="YES" attributeType="Integer 32"/></entity>'
P = {}
for l in [11050, 11100, 11200, 11300, 11400, 11450, 11499, 11500]:
    P[f"lst{l}"] = model(E, lst=str(l))
for m in ["Xcode 8.1", "Xcode 8.2", "Xcode 10.2", "Xcode 10.3", "Xcode 11.0"]:
    P["mtv" + m.replace(" ", "_")] = model(E, mtv=m)
P["nosync_old"] = model(En, mtv="Xcode 8.0")
P["nosync_new"] = model(En)
P["nosync_lst5000"] = model(En, lst="5000")
run_probes("xe15", P, verbose=False)
