import qrcode

url = input("Enter the URL to generate QR code: ").strip()
file_path = 'qrcode.png'
qr = qrcode.QRCode()
qr.add_data(url)
qr.make()

img = qr.make_image(fill_color="black", back_color="white")
img.save(file_path)
print(f"QR code saved to {file_path}")