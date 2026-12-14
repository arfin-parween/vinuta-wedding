"""Inline img/*.jpg into card.template.html and write index.html (one self-contained file)."""
import base64, os, re

here = os.path.dirname(os.path.abspath(__file__))
html = open(os.path.join(here, "card.template.html"), encoding="utf-8").read()


def data_uri(m):
    path = os.path.join(here, "img", m.group(1) + ".jpg")
    return "data:image/jpeg;base64," + base64.b64encode(open(path, "rb").read()).decode()


html = re.sub(r"__IMG_(\w+)__", data_uri, html)

# optional background song: put music.mp3 next to this script; without it the
# card plays its own synthesised music-box tune
mp3 = os.path.join(here, "music.mp3")
song = "data:audio/mpeg;base64," + base64.b64encode(open(mp3, "rb").read()).decode() if os.path.exists(mp3) else ""
html = html.replace("__AUDIO_music__", song)
out = os.path.join(here, "index.html")
open(out, "w", encoding="utf-8", newline="\n").write(html)
print(f"wrote {out} ({os.path.getsize(out) // 1024} KB)")
