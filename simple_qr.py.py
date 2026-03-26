import qrcode

print("Simple QR Code Generator")
print("-" * 30)

name = "DEVAPRIYA PAUL KUNDU"
email = "devapriya2006paul@gmail.com"

print(f"Name: {name}")
print(f"Email: {email}")

text = f"Name: {name}\nEmail: {email}"

qr = qrcode.make(text)
filename = "my_contact.png"
qr.save(filename)

print(f"\nQR code saved as '{filename}'")
print("Location:", __file__.replace("simple_qr.py", filename))
