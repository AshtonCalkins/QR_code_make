import qrcode

url = input("Enter the URL to generate QR code: ").strip()
file_path = input("Enter the file path to save the QR code: ").strip()

qr = qrcode.QRCode()
qr.add_data(url)

img = qr.make_image()
img.save(file_path)

print("QR code was generated!");