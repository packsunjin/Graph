#!/usr/bin/env python3
"""학습 앱 빌드: 데이터 JSON을 만들고 study/app.html에 끼워 넣어 study/index.html을 만든다.
사용법: python3 _tools/build_study_app.py   (AI-901 폴더에서 실행)
필요: pip install markdown pillow
"""
import base64, io, json, os, re, subprocess, sys
from PIL import Image
here = os.path.dirname(os.path.abspath(__file__))
root = os.path.dirname(here)
tmp = os.path.join(root, "study", "data.json")
subprocess.run([sys.executable, os.path.join(here, "build_study_data.py"), root, tmp], check=True)
data = json.load(open(tmp, encoding="utf-8"))
cache = {}
def inline(m):
    src = m.group(1)
    if src in cache: return f'src="{cache[src]}"'
    path = os.path.join(root, src.replace("%20", " "))
    im = Image.open(path).convert("RGB")
    if im.width > 1100: im = im.resize((1100, round(im.height * 1100 / im.width)))
    buf = io.BytesIO(); im.save(buf, "JPEG", quality=80)
    cache[src] = "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()
    return f'src="{cache[src]}"'
for q in data["questions"]:
    for k in ("stem", "explain"):
        q[k] = re.sub(r'src="(_assets/[^"]+)"', inline, q[k])
        # links to repo markdown files don't work inside the app; keep external links only
        q[k] = re.sub(r'<a target="_blank" rel="noopener" href="(?!https?:)[^"]*">(.*?)</a>', r"\1", q[k])
for k in ("cards", "points", "units", "labs"):
    for x in data[k]: x.pop("link", None)
for q in data["questions"]: q.pop("link", None)
blob = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
tpl = open(os.path.join(root, "study", "app.html"), encoding="utf-8").read()
out = tpl.replace("/*DATA*/", blob)
open(os.path.join(root, "study", "index.html"), "w", encoding="utf-8").write(out)
os.remove(tmp)
print("study/index.html", len(out) // 1024, "KB,", len(cache), "images inlined")
