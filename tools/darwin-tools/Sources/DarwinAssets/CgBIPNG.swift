import CZlib
import Foundation
import PNG

// Apple's "iPhone-optimized" PNG, which actool writes for the loose files it
// copies out of a catalog when it gets --compress-pngs (Xcode passes it for
// every iOS build). Layout, from Xcode 26.6 actool output of the PhotoDay
// Capture QR app icon (AppIcon60x60@2x.png, AppIcon76x76@2x~ipad.png):
//
// - chunks: CgBI, IHDR, then the source's gAMA, sRGB, cHRM and pHYs in that
//   order, iDOT, IDAT, IDAT, IEND. Only those four survive. An sRGB chunk
//   brings gAMA (45455) and cHRM (the sRGB primaries) with it when the source
//   lacks them (probed on the Mac with sources carrying one chunk each),
// - pixels are premultiplied BGRA, 8 bit, filter type 0 on every row, with
//   the premultiply rounded as (c * a + 127) / 255,
// - the deflate stream has no zlib header or trailer: raw deflate, memLevel
//   9, Z_FILTERED, full-flushed after the first half of the rows, so the two
//   IDAT chunks hold independent halves. iDOT tells the decoder where the
//   second half starts. Level 8 and 9 both reproduce Xcode's bytes on every
//   file tried (the Capture QR icons and the tests/actool fixture); 9 is used.
//   Stock zlib and zlib-ng gave the same bytes here.
public enum CgBIPNG {
    public struct EncodeError: Error, CustomStringConvertible {
        public let description: String
    }

    /// `png` re-encoded the way actool --compress-pngs writes it. Returns
    /// `png` unchanged when it already is a CgBI file.
    public static func convert(_ png: Data) throws -> Data {
        let bytes = [UInt8](png)
        if bytes.count > 16, Array(bytes[12..<16]) == Array("CgBI".utf8) { return png }
        var stream = MemoryStream(bytes: bytes)
        let image = try PNG.Image.decompress(stream: &stream)
        let width = image.size.x, height = image.size.y
        let rgba = image.unpack(as: PNG.RGBA<UInt16>.self)
        var rows = [UInt8](repeating: 0, count: height * (width * 4 + 1))
        var opaque = true
        for y in 0..<height {
            let row = y * (width * 4 + 1)
            for x in 0..<width {
                let px = rgba[y * width + x]
                // swift-png widens 8-bit samples by 257, so the high byte is exact.
                let a = UInt16(px.a >> 8)
                if a != 255 { opaque = false }
                let o = row + 1 + x * 4
                rows[o] = UInt8((UInt16(px.b >> 8) * a + 127) / 255)
                rows[o + 1] = UInt8((UInt16(px.g >> 8) * a + 127) / 255)
                rows[o + 2] = UInt8((UInt16(px.r >> 8) * a + 127) / 255)
                rows[o + 3] = UInt8(a)
            }
        }
        let half = height / 2
        let split = half * (width * 4 + 1)
        let (first, second) = try deflateHalves(rows, split: split)

        func be(_ v: Int) -> [UInt8] { withUnsafeBytes(of: UInt32(v).bigEndian) { Array($0) } }
        var out = Data([0x89, 0x50, 0x4E, 0x47, 0x0D, 0x0A, 0x1A, 0x0A])
        func chunk(_ type: String, _ body: [UInt8]) {
            let head = Array(type.utf8) + body
            out.append(contentsOf: be(body.count))
            out.append(contentsOf: head)
            out.append(contentsOf: be(Int(crc32(0, head, UInt32(head.count)))))
        }
        // The CgBI word is 0x50002002, plus 4 when every pixel is opaque
        // (the 152 px icon is opaque and reads ...06, the 120 px one is not
        // and reads ...02).
        chunk("CgBI", [0x50, 0x00, 0x20, opaque ? 0x06 : 0x02])
        chunk("IHDR", be(width) + be(height) + [8, 6, 0, 0, 0])
        let source = ancillary(bytes)
        if source["sRGB"] != nil || source["gAMA"] != nil {
            chunk("gAMA", source["gAMA"] ?? be(45455))
        }
        if let intent = source["sRGB"] { chunk("sRGB", intent) }
        if source["sRGB"] != nil || source["cHRM"] != nil {
            chunk("cHRM", source["cHRM"]
                ?? be(31270) + be(32900) + be(64000) + be(33000) + be(30000) + be(60000) + be(15000) + be(6000))
        }
        if let phys = source["pHYs"] { chunk("pHYs", phys) }
        // iDOT: divisor, 0, first half's rows, offset of the first IDAT from
        // the start of iDOT, second half's first row and row count, offset of
        // the second IDAT from the start of iDOT.
        let idat1 = 40
        chunk("iDOT", be(2) + be(0) + be(half) + be(idat1) + be(half) + be(height - half)
            + be(idat1 + 12 + first.count))
        chunk("IDAT", first)
        chunk("IDAT", second)
        chunk("IEND", [])
        return out
    }

    /// The gAMA, sRGB, cHRM and pHYs chunk bodies of a PNG file.
    private static func ancillary(_ bytes: [UInt8]) -> [String: [UInt8]] {
        var found: [String: [UInt8]] = [:]
        var at = 8
        while at + 8 <= bytes.count {
            let length = Int(bytes[at]) << 24 | Int(bytes[at + 1]) << 16 | Int(bytes[at + 2]) << 8 | Int(bytes[at + 3])
            let type = String(decoding: bytes[at + 4..<at + 8], as: UTF8.self)
            guard at + 12 + length <= bytes.count else { break }
            if ["gAMA", "sRGB", "cHRM", "pHYs"].contains(type) { found[type] = Array(bytes[at + 8..<at + 8 + length]) }
            if type == "IDAT" || type == "IEND" { break }
            at += 12 + length
        }
        return found
    }

    private static func deflateHalves(_ rows: [UInt8], split: Int) throws -> ([UInt8], [UInt8]) {
        var z = z_stream()
        guard deflateInit2_(&z, 9, Z_DEFLATED, -15, 9, Z_FILTERED, ZLIB_VERSION, Int32(MemoryLayout<z_stream>.size)) == Z_OK
        else { throw EncodeError(description: "zlib deflateInit2 failed") }
        defer { deflateEnd(&z) }
        func run(_ input: ArraySlice<UInt8>, flush: Int32) throws -> [UInt8] {
            var inBuf = Array(input)
            var out = [UInt8](repeating: 0, count: Int(deflateBound(&z, UInt(inBuf.count))) + 64)
            let produced: Int = try inBuf.withUnsafeMutableBufferPointer { inp in
                try out.withUnsafeMutableBufferPointer { outp in
                    z.next_in = inp.baseAddress
                    z.avail_in = UInt32(inp.count)
                    z.next_out = outp.baseAddress
                    z.avail_out = UInt32(outp.count)
                    let rc = CZlib.deflate(&z, flush)
                    guard rc == Z_OK || rc == Z_STREAM_END, z.avail_in == 0 else {
                        throw EncodeError(description: "zlib deflate failed (\(rc))")
                    }
                    return outp.count - Int(z.avail_out)
                }
            }
            return Array(out[0..<produced])
        }
        let first = try run(rows[0..<split], flush: Z_FULL_FLUSH)
        let second = try run(rows[split...], flush: Z_FINISH)
        return (first, second)
    }

    private struct MemoryStream: PNG.BytestreamSource {
        var bytes: [UInt8]
        var offset = 0
        mutating func read(count: Int) -> [UInt8]? {
            guard offset + count <= bytes.count else { return nil }
            defer { offset += count }
            return Array(bytes[offset..<offset + count])
        }
    }
}
