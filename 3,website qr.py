

# Function to generate QR for website
import qrcode

def website_qr():
    data = input("Enter website URL: ")

    qr = qrcode.make(data)

    qr.save("website_qr.png")

    print("Website QR Code generated and saved as website_qr.png")

website_qr()
