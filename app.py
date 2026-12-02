
import qrcode

# URL you want to convert into a QR code
url = "https://great-learning-2026.vercel.app/certificate/vtvk43h6"

# Generate QR code
qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=10,
    border=4
)

qr.add_data(url)
qr.make(fit=True)

# Create QR code image
img = qr.make_image(
    fill_color="black",
    back_color="white"
)

# Save the QR code
img.save("d_qr_code.png")

print("QR Code generated successfully!")
