"""Crop and compress the chosen photos for the card.

Run with a Python that has pillow and pillow-heif:
    python prep.py <photo folder>
Writes img/*.jpg next to this script.
"""
import os, sys
from PIL import Image, ImageOps
import pillow_heif

pillow_heif.register_heif_opener()

# name: (source file, aspect w/h, focus x, focus y, long side px)
# focus is where the crop centres, 0..1 of the source picture; optional zoom crops tighter.
PICS = {
    "hero":   ("8e6257a4-2246-438e-833a-369e0adbe8b4.JPG", 4 / 5, 0.50, 0.33, 1000, 1.45),
    "boat":   ("2ebffc7c-6e6f-4911-b4b4-4785755ba6d6.JPG", 4 / 5, 0.55, 0.55, 900),
    "bike":   ("c60b3a61-2417-4ec8-9439-88e3e08f0dbd.JPG", 4 / 5, 0.50, 0.55, 900),
    "walk":   ("edea48da-05f3-4968-9bed-151e249c8e26.JPG", 4 / 5, 0.52, 0.55, 900),
    "mehendi": ("860EE90C-E998-44AD-9209-6A33E0E76EAC.JPG", 4 / 5, 0.50, 0.45, 804),
    "bride":  ("00DAD136-DE74-4A52-BD66-BFF819731219.JPG", 4 / 5, 0.50, 0.40, 804),
    "pair":   ("e45c4ec7-52b3-43bf-81c1-56278ff655a6.JPG", 4 / 5, 0.50, 0.40, 900),
    "portrait": ("6F718D7E-6E71-4342-A736-44B8450E63F3.JPG", 4 / 5, 0.52, 0.36, 804, 1.6),
}


def crop(im, aspect, fx, fy, zoom=1.0):
    w, h = im.size
    if w / h > aspect:
        cw, ch = round(h * aspect), h
    else:
        cw, ch = w, round(w / aspect)
    cw, ch = round(cw / zoom), round(ch / zoom)
    x = min(max(round(fx * w - cw / 2), 0), w - cw)
    y = min(max(round(fy * h - ch / 2), 0), h - ch)
    return im.crop((x, y, x + cw, y + ch))


def main():
    src = sys.argv[1]
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "img")
    os.makedirs(out, exist_ok=True)
    for name, (f, aspect, fx, fy, long_side, *zoom) in PICS.items():
        im = ImageOps.exif_transpose(Image.open(os.path.join(src, f))).convert("RGB")
        im = crop(im, aspect, fx, fy, *zoom)
        im.thumbnail((long_side, long_side), Image.LANCZOS)
        path = os.path.join(out, name + ".jpg")
        im.save(path, quality=80, optimize=True, progressive=True)
        print(f"{name:8} {im.size[0]}x{im.size[1]} {os.path.getsize(path) // 1024} KB")


if __name__ == "__main__":
    main()
