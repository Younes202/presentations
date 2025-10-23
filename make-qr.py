import qrcode

url = "file:///Users/mac/Desktop/jobintech-pro/presentation.html"
qr = qrcode.make(url)
qr.save("presentation.png")