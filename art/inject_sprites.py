import io
import os
import re

BASE = r"C:\Users\lucian\Doubao\chats\2026-12-21\new-chat\bai-cao-yuan"
html_path = os.path.join(BASE, "index.html")
js_path = os.path.join(BASE, "art", "sprites.js")

html = io.open(html_path, encoding="utf-8").read()
payload = io.open(js_path, encoding="utf-8").read()

# 去掉上一次注入的贴图块，保证可重复执行
html = re.sub(r"<script>/\*SPRITES\*/.*?</script>\n?", "", html, flags=re.S)

anchor = "<script>\n(function(){\n'use strict';"
assert anchor in html, "main script anchor not found"

block = "<script>/*SPRITES*/" + payload + "</script>\n"
html = html.replace(anchor, block + anchor, 1)

io.open(html_path, "w", encoding="utf-8", newline="").write(html)
print("injected payload KB:", round(len(payload)/1024, 1))
print("html KB:", round(os.path.getsize(html_path)/1024, 1))
