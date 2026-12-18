import AppKit
import Foundation
let directory = CommandLine.arguments[1]
try FileManager.default.createDirectory(atPath:directory,withIntermediateDirectories:true)
func draw(_ size:Int)->Data {
 let rep=NSBitmapImageRep(bitmapDataPlanes:nil,pixelsWide:size,pixelsHigh:size,bitsPerSample:8,samplesPerPixel:4,hasAlpha:true,isPlanar:false,colorSpaceName:.deviceRGB,bytesPerRow:0,bitsPerPixel:0)!
 NSGraphicsContext.saveGraphicsState()
 NSGraphicsContext.current=NSGraphicsContext(bitmapImageRep:rep)
 let scale=CGFloat(size)/1024
 let transform=NSAffineTransform();transform.scale(by:scale);transform.concat()
 let tile=NSBezierPath(roundedRect:NSRect(x:64,y:64,width:896,height:896),xRadius:206,yRadius:206)
 NSGradient(starting:NSColor(calibratedRed:0.23,green:0.46,blue:0.35,alpha:1),ending:NSColor(calibratedRed:0.10,green:0.28,blue:0.23,alpha:1))!.draw(in:tile,angle:110)
 NSColor(calibratedRed:0.91,green:0.96,blue:0.84,alpha:1).setStroke()
 let envelope=NSBezierPath(roundedRect:NSRect(x:235,y:325,width:554,height:380),xRadius:38,yRadius:38);envelope.lineWidth=32;envelope.stroke()
 let flap=NSBezierPath();flap.move(to:NSPoint(x:250,y:677));flap.line(to:NSPoint(x:512,y:480));flap.line(to:NSPoint(x:774,y:677));flap.lineJoinStyle = .round;flap.lineCapStyle = .round;flap.lineWidth=32;flap.stroke()
 NSColor(calibratedRed:0.71,green:0.84,blue:0.52,alpha:1).setFill()
 let badge=NSBezierPath(ovalIn:NSRect(x:616,y:210,width:240,height:240));badge.fill()
 NSColor(calibratedRed:0.13,green:0.32,blue:0.24,alpha:1).setStroke()
 let arrow=NSBezierPath();arrow.move(to:NSPoint(x:682,y:278));arrow.line(to:NSPoint(x:787,y:383));arrow.move(to:NSPoint(x:696,y:383));arrow.line(to:NSPoint(x:787,y:383));arrow.line(to:NSPoint(x:787,y:292));arrow.lineWidth=21;arrow.lineCapStyle = .round;arrow.lineJoinStyle = .round;arrow.stroke()
 NSGraphicsContext.restoreGraphicsState()
 return rep.representation(using:.png,properties:[:])!
}
for size in [16,32,128,256,512] {
 try draw(size).write(to:URL(fileURLWithPath:directory+"/icon_\(size)x\(size).png"))
 try draw(size*2).write(to:URL(fileURLWithPath:directory+"/icon_\(size)x\(size)@2x.png"))
}
