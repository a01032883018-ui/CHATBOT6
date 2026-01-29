"""templates/index.html 내용을 embed_template.py로 내보냅니다. (Vercel용 폴백)"""
import os

BASE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(BASE, "templates", "index.html")
OUT = os.path.join(BASE, "embed_template.py")

with open(SRC, "r", encoding="utf-8") as f:
    content = f.read()

with open(OUT, "w", encoding="utf-8") as f:
    f.write("# Auto-generated from templates/index.html - run: python build_embed.py\n\n")
    f.write("def get_index_html():\n")
    f.write("    return '''")
    f.write(content)
    f.write("'''\n")

print("Wrote", OUT)
