"""Make reports/qr.png so phones on the same Wi-Fi can open the app."""
import socket
import qrcode

s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.connect(("8.8.8.8", 80))
ip = s.getsockname()[0]
s.close()
url = f"http://{ip}:8000"
qrcode.make(url).save("reports/qr.png")
print("QR saved to reports/qr.png ->", url)
