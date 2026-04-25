# Function to create UPI payment QR
import qrcode


def payment_qr():
    upi_id = input("Enter UPI ID: ")
    name = input("Enter Name: ")
    amount = input("Enter Amount: ")

    upi_url = f"upi://pay?pa={upi_id}&pn={name}&am={amount}&cu=INR"

    qr = qrcode.make(upi_url)
    qr.save("payment_qr.png")

    print("QR Code Generated Successfully!")

# Function call
payment_qr()