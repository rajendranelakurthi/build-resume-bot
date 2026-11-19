import Foundation
import PDFKit
import AppKit
let source = URL(fileURLWithPath: CommandLine.arguments[1])
let document = PDFDocument(url: source)!
print("Pages: \(document.pageCount)")
for index in 0..<document.pageCount {
    let page = document.page(at:index)!
    let thumbnail = page.thumbnail(of: NSSize(width:1000,height:1415), for:.mediaBox)
    let bitmap = NSBitmapImageRep(data:thumbnail.tiffRepresentation!)!
    let data = bitmap.representation(using:.png,properties:[:])!
    try data.write(to:URL(fileURLWithPath:"tmp/aks-page-\(index+1).png"))
    print("Page \(index+1): \((page.string ?? "").count) characters")
}
try (document.string ?? "").write(toFile:"tmp/aks-pdf-text.txt",atomically:true,encoding:.utf8)
