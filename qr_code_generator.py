import os
import qrcode
user_input = input("Enter the text or URL for the QR Code: ")
file_name = input("Enter the file name: ")
if not file_name.lower().endswith(".png"):
    file_name += '.png'
qr_code = qrcode.make(user_input)
type(qr_code)


path = os.path.join("qr_codes", file_name)
qr_code.save(path)
print("QR Code saved successfully as {path}")
