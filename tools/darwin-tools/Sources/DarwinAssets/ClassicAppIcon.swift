import AssetKit
import Foundation

// What Xcode 26.6's actool writes for a classic appiconset (one image per size
// and scale) when the deployment target is iOS 11 or later. Oracle: actool on
// the PhotoDay Capture QR catalog, minimum targets 11.0, 12.0 and 16.6, with
// --target-device iphone, ipad or both (the device list changes nothing):
//
// - only two loose files, AppIcon60x60@2x.png (the iPhone 60 pt @2x image) and
//   AppIcon76x76@2x~ipad.png (the iPad 76 pt @2x image). Every other size is
//   read from Assets.car through CFBundleIconName; the sizes AssetKit used to
//   copy loose (20, 29, 40, 83.5 pt, the 1024 px marketing image) are not
//   written,
// - a partial Info.plist with CFBundleIcons.CFBundlePrimaryIcon
//   {CFBundleIconFiles [AppIcon60x60], CFBundleIconName} and
//   CFBundleIcons~ipad.CFBundlePrimaryIcon {CFBundleIconFiles [AppIcon60x60,
//   AppIcon76x76], CFBundleIconName}; no top-level CFBundleIconFiles or
//   CFBundleIconName, and no CFBundleIconName beside CFBundlePrimaryIcon.
//
// Targets before iOS 11 (10.3 probed) get the old full set with ~ipad names;
// that form is not reproduced here and keeps AssetKit's output.
public enum ClassicAppIcon {
    /// iOS version from which actool writes only the two home-screen files.
    public static let modernTarget = (major: 11, minor: 0)

    public static func appliesTo(deploymentTarget: String) -> Bool {
        let parts = deploymentTarget.split(separator: ".").compactMap { Int($0) }
        guard let major = parts.first else { return false }
        return major >= modernTarget.major
    }

    /// The bundle for `name` in `catalog`, or nil when the appiconset has
    /// neither an iPhone 60 pt @2x nor an iPad 76 pt @2x image.
    /// `compress`: actool got --compress-pngs, so the files are CgBI PNGs.
    public static func bundle(catalog: URL, name: String, compress: Bool) throws -> AppIconBundle? {
        let set = catalog.appendingPathComponent("\(name).appiconset")
        guard let data = try? Data(contentsOf: set.appendingPathComponent("Contents.json")),
              let contents = try JSONSerialization.jsonObject(with: data) as? [String: Any],
              let images = contents["images"] as? [[String: Any]]
        else { return nil }
        func file(idiom: String, size: String) -> URL? {
            for image in images where image["appearances"] == nil {
                guard image["idiom"] as? String == idiom, image["size"] as? String == size,
                      image["scale"] as? String == "2x",
                      let filename = image["filename"] as? String, !filename.isEmpty
                else { continue }
                return set.appendingPathComponent(filename)
            }
            return nil
        }
        let iphone = file(idiom: "iphone", size: "60x60")
        let ipad = file(idiom: "ipad", size: "76x76")
        guard iphone != nil || ipad != nil else { return nil }

        var loose: [LooseFile] = []
        for (source, target) in [(iphone, "\(name)60x60@2x.png"), (ipad, "\(name)76x76@2x~ipad.png")] {
            guard let source else { continue }
            var bytes = try Data(contentsOf: source)
            if compress { bytes = try CgBIPNG.convert(bytes) }
            loose.append(LooseFile(name: target, data: bytes))
        }
        var additions: [String: any Sendable] = [:]
        if iphone != nil {
            additions["CFBundleIcons"] = [
                "CFBundlePrimaryIcon": [
                    "CFBundleIconFiles": ["\(name)60x60"],
                    "CFBundleIconName": name,
                ] as [String: any Sendable],
            ] as [String: any Sendable]
        }
        let ipadFiles = (iphone != nil ? ["\(name)60x60"] : []) + (ipad != nil ? ["\(name)76x76"] : [])
        additions["CFBundleIcons~ipad"] = [
            "CFBundlePrimaryIcon": [
                "CFBundleIconFiles": ipadFiles,
                "CFBundleIconName": name,
            ] as [String: any Sendable],
        ] as [String: any Sendable]
        return AppIconBundle(primaryIconName: name, infoPlistAdditions: additions, looseFiles: loose)
    }
}
