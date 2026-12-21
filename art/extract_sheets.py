import base64, io, os, re
from PIL import Image

p = r"C:\Users\lucian\Doubao\chats\2026-12-21\new-chat\bai-cao-yuan\index.html"
out_dir = r"C:\Users\lucian\Doubao\chats\2026-12-21\new-chat\bai-cao-yuan\art"
s = io.open(p, encoding="utf-8", errors="replace").read()

targets = {
    "sheet_plants": r"var PLANT_SHEET\s*=\s*'([^']+)'",
    "sheet_zombies": r"var ZOMBIE_SHEET\s*=\s*'([^']+)'",
    "sheet_zombie_walk": r"zombieWalkSheet\.src\s*=\s*'([^']+)'",
}

for name, pat in targets.items():
    m = re.search(pat, s)
    if not m:
        print(name, "NOT FOUND")
        continue
    uri = m.group(1)
    raw = base64.b64decode(uri.split(",", 1)[1])
    path = os.path.join(out_dir, name + ".png")
    with open(path, "wb") as f:
        f.write(raw)
    im = Image.open(io.BytesIO(raw))
    print("%-20s %-10s %s  %.0f KB" % (name, im.size, im.mode, len(raw) / 1024))
