# 미적분1_교과서.pdf를 뷰어 안에 넣는다: python3 study/math/tools/build_viewer.py
import base64, pathlib
d = pathlib.Path(__file__).resolve().parent
b = base64.b64encode((d.parent / '미적분1_교과서.pdf').read_bytes()).decode()
(d.parent / '미적분1_뷰어.html').write_text((d / 'viewer.template.html').read_text().replace('__PDF_B64__', b))
