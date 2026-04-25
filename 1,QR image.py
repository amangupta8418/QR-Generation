import qrcode


data = input("Enter text for QR Code: ")


qr = qrcode.make(data)


qr.save("text_qr.png")

print("QR Code Generated Successfully!")