import re, io, os

p = r"C:\Users\lucian\Doubao\chats\2026-12-21\new-chat\bai-cao-yuan\index.html"
s = io.open(p, encoding="utf-8", errors="replace").read()
print("chars:", len(s))

# 1) data:image 出现位置与上下文标识
print("\n=== data:image occurrences ===")
for m in re.finditer(r"data:image/(png|webp|jpeg|jpg)", s):
    start = max(0, m.start() - 90)
    ctx = s[start:m.start()].replace("\n", " ")
    # 找该 data uri 的结束（引号）
    q = s.find('"', m.start())
    ln = q - m.start() if q > 0 else -1
    print("%8d  len=%7d  ...%s" % (m.start(), ln, ctx[-80:]))

# 2) 函数定义清单
print("\n=== function list ===")
fns = re.findall(r"function\s+([A-Za-z_$][\w$]*)\s*\(", s)
seen = []
for f in fns:
    if f not in seen:
        seen.append(f)
print(len(seen), "unique functions")
print(", ".join(seen))

# 3) 关键中文标记
print("\n=== keyword counts ===")
for kw in ["单词", "答题", "英语", "学习", "walk", "frame", "走路", "图片", "IMAGE", "SPRITES", "img"]:
    print(kw, s.count(kw))
