import base64
import io
import json
import os

from PIL import Image

ART = r"C:\Users\lucian\Doubao\chats\2026-12-21\new-chat\bai-cao-yuan\art"

# key -> (url, 目标高度)
SPRITES = [
    ("bamboo",  "https://aka.doubaocdn.com/s/k97Mjr6eiL", 300),
    ("lingcao", "https://aka.doubaocdn.com/s/tycKWyltuE", 300),
    ("stone",   "https://aka.doubaocdn.com/s/s5r335q6Gj", 260),
    ("plum",    "https://aka.doubaocdn.com/s/8JyWqWkaGW", 300),
    ("cracker", "https://aka.doubaocdn.com/s/SvJTEHnIei", 270),
    ("twin",    "https://aka.doubaocdn.com/s/4FIlQOZDQb", 310),
    ("youhun",  "https://aka.doubaocdn.com/s/YzUdL6KKHl", 340),
    ("jixing",  "https://aka.doubaocdn.com/s/rr2wmIbTBU", 330),
    ("tiejia",  "https://aka.doubaocdn.com/s/e2HhleXwr7", 340),
    ("chenggg", "https://aka.doubaocdn.com/s/8ctKb10jFf", 330),
    ("shiwang", "https://aka.doubaocdn.com/s/bT4OV5EepV", 430),
]

out = {}
meta = {}
for key, url, target_h in SPRITES:
    raw = os.path.join(ART, "raw_%s.png" % key)
    if not os.path.exists(raw):
        import urllib.request
        urllib.request.urlretrieve(url, raw)
    im = Image.open(raw).convert("RGBA")
    bbox = im.getchannel("A").point(lambda a: 255 if a > 10 else 0).getbbox()
    im = im.crop(bbox)
    w, h = im.size
    nw = max(1, round(w * target_h / h))
    im = im.resize((nw, target_h), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, format="WEBP", quality=90, method=6)
    data = buf.getvalue()
    out[key] = "data:image/webp;base64," + base64.b64encode(data).decode()
    meta[key] = {"w": nw, "h": target_h, "kb": round(len(data) / 1024, 1)}

js = "window.SPRITES=" + json.dumps(out) + ";"
js_path = os.path.join(ART, "sprites.js")
with open(js_path, "w", encoding="utf-8") as f:
    f.write(js)

print(json.dumps(meta, indent=1))
print("sprites.js", round(os.path.getsize(js_path) / 1024, 1), "KB")
