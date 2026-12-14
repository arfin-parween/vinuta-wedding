"""Copy the built card into the GitHub Pages folder.

    python deploy.py <pages folder>
Writes index.html, preview.jpg and .nojekyll.
"""
import os, sys
from PIL import Image

here = os.path.dirname(os.path.abspath(__file__))
dest = sys.argv[1]
os.makedirs(dest, exist_ok=True)

html = open(os.path.join(here, "index.html"), encoding="utf-8").read()
open(os.path.join(dest, "index.html"), "w", encoding="utf-8", newline="\n").write(html)

# link preview for WhatsApp etc.: the couple, square-ish, small
im = Image.open(os.path.join(here, "img", "hero.jpg"))
w, h = im.size
im = im.crop((0, 0, w, w)).resize((600, 600), Image.LANCZOS)
im.save(os.path.join(dest, "preview.jpg"), quality=82, optimize=True)

open(os.path.join(dest, ".nojekyll"), "w").close()
print("deployed to", dest, f"({os.path.getsize(os.path.join(dest, 'index.html')) // 1024} KB)")
