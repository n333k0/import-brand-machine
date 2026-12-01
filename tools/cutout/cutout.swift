// Cuts the main subject(s) out of a photo with macOS Vision (on-device, no network).
// usage: swift cutout.swift <in.jpg|png> <out.png> [maxSide]
import Foundation
import Vision
import CoreImage
import AppKit

let args = CommandLine.arguments
guard args.count >= 3 else { print("usage: cutout in out [maxSide]"); exit(1) }
let inURL = URL(fileURLWithPath: args[1]), outURL = URL(fileURLWithPath: args[2])
let maxSide = args.count > 3 ? Double(args[3]) ?? 1400 : 1400
guard var ci = CIImage(contentsOf: inURL) else { print("cannot read"); exit(2) }
let s = min(1.0, maxSide / max(ci.extent.width, ci.extent.height))
if s < 1 { ci = ci.transformed(by: CGAffineTransform(scaleX: s, y: s)) }
let req = VNGenerateForegroundInstanceMaskRequest()
let h = VNImageRequestHandler(ciImage: ci)
try h.perform([req])
guard let r = req.results?.first else { print("no subject"); exit(3) }
let buf = try r.generateMaskedImage(ofInstances: r.allInstances, from: h, croppedToInstancesExtent: false)
let out = CIImage(cvPixelBuffer: buf)
let ctx = CIContext()
try ctx.writePNGRepresentation(of: out, to: outURL, format: .RGBA8, colorSpace: CGColorSpace(name: CGColorSpace.sRGB)!)
print("ok", Int(out.extent.width), Int(out.extent.height), r.allInstances.count)
