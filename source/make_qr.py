"""Make a QR code image for the card's link, in the card's colours.

    python make_qr.py <url>
Writes qr.png next to this script.
"""
import os, sys
import qrcode
from PIL import Image, ImageDraw, ImageFont

url = sys.argv[1]
here = os.path.dirname(os.path.abspath(__file__))

RED, CREAM, GOLD = (125, 31, 44), (253, 246, 244), (176, 137, 79)

qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_H, box_size=18, border=2)
qr.add_data(url)
code = qr.make_image(fill_color=RED, back_color=CREAM).convert("RGB")

W = code.width + 120
H = code.height + 260
img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)
d.rounded_rectangle((20, 20, W - 20, H - 20), radius=36, outline=GOLD, width=4)
img.paste(code, ((W - code.width) // 2, 90))


def font(names, size):
    for n in names:
        try:
            return ImageFont.truetype(n, size)
        except OSError:
            pass
    return ImageFont.load_default()


title = font(["georgiai.ttf", "georgia.ttf", "times.ttf"], 46)
small = font(["georgiai.ttf", "georgia.ttf", "times.ttf"], 30)
d.text((W / 2, 55), "For Vinuta & Vishal", fill=GOLD, font=title, anchor="mm")
d.text((W / 2, 90 + code.height + 50), "Scan to open your card", fill=RED, font=small, anchor="mm")
d.text((W / 2, 90 + code.height + 100), "with love from all of us", fill=GOLD, font=small, anchor="mm")

# a small heart in the middle of the code (high error correction keeps it readable)
cx, cy, r = W // 2, 90 + code.height // 2, 34
d.ellipse((cx - r - 8, cy - r - 8, cx + r + 8, cy + r + 8), fill=CREAM)
heart = font(["seguisym.ttf", "arial.ttf"], 64)
d.text((cx, cy + 4), "♥", fill=RED, font=heart, anchor="mm")

out = os.path.join(here, "qr.png")
img.save(out)
print("wrote", out)
