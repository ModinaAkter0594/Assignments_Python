import qrcode
import barcode
from barcode.writer import ImageWriter

qr = qrcode.make("Modina Akter")
qr.save("modina_qr.png")

code = barcode.get("code128", "1234567890", writer=ImageWriter())
code.save("modina_barcode")
print("QR code and Barcode Created")
