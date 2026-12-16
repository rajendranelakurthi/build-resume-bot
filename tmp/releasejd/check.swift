import PDFKit
let d=PDFDocument(url:URL(fileURLWithPath:"output/pdf/Rajendra-Prasad-DevOps.pdf"))!
for i in 0..<d.pageCount {
let p=d.page(at:i)!
print(p.string!.prefix(75),p.string!.suffix(110))
try! NSBitmapImageRep(data:p.thumbnail(of:NSSize(width:350,height:450),for:.mediaBox).tiffRepresentation!)!.representation(using:.png,properties:[:])!.write(to:URL(fileURLWithPath:"tmp/releasejd/\(i).png"))
}
