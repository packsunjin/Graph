#!/usr/bin/env python3
"""AI-901 Markdown 자료에서 학습 앱용 데이터(문항·플래시카드·핵심 정리)를 뽑아 JSON으로 만든다.

사용법: python3 build_study_data.py <AI-901 폴더> <출력 json>
필요: pip install markdown
"""
import json, os, re, sys, glob
import markdown

ROOT = sys.argv[1]
OUT = sys.argv[2]

TOPICS = {
    1: "AI 기본·책임 있는 AI",
    2: "생성형 AI·에이전트",
    3: "자연어 처리(NLP)",
    4: "음성 AI",
    5: "컴퓨터 비전",
    6: "정보 추출",
}
YES = {"예", "a. 예", "yes"}
NO = {"아니오", "아니요", "b. 아니요", "b. 아니오", "no"}


def md2html(s, base_dir):
    s = re.sub(r"<br>\n", "\n", s)
    html = markdown.markdown(s, extensions=["tables", "fenced_code"])
    # make relative asset paths relative to AI-901 root (where the app lives)
    def fix(m):
        src = m.group(2)
        if src.startswith(("http", "data:", "#")):
            return m.group(0)
        p = os.path.normpath(os.path.join(base_dir, src.replace("%20", " ")))
        rel = os.path.relpath(p, ROOT).replace(os.sep, "/")
        return f'{m.group(1)}"{rel}"'
    html = re.sub(r'(src=|href=)"([^"]+)"', fix, html)
    html = html.replace("<a href=", '<a target="_blank" rel="noopener" href=')
    return html


def unquote(block):
    return "\n".join(re.sub(r"^> ?", "", l) for l in block.split("\n"))


def strip_md(s):
    s = re.sub(r"[*`]", "", s)
    return re.sub(r"\s+", " ", s).strip()


def parse_answer_text(details):
    m = re.search(r"\*\*정답:?\*\*:?\s*(.+)|\*\*정답:\s*([^*]+)\*\*(.*)", details)
    if not m:
        return ""
    raw = m.group(1) if m.group(1) is not None else (m.group(2) + (m.group(3) or ""))
    return strip_md(raw).lstrip(":").strip()


def build_grading(stem_md, ans):
    """Return dict describing how to grade: kind in mc|multi|yn|self."""
    text = unquote(stem_md)
    lines = [l.strip() for l in text.split("\n")]
    # Yes/No series
    parts = [re.sub(r"^\d+번\s*", "", p.strip()) for p in ans.split("/")]
    if len(parts) >= 2 and all(p.lower() in YES | NO for p in parts):
        stmts = []
        for l in lines:
            m = re.match(r"^(?:\*\*)?(\d+)[.)](?:\*\*)?\s+(.+)", l)
            if m:
                stmts.append(re.sub(r"\*\*선택지:\*\*.*$", "", m.group(2)).strip())
        if len(stmts) != len(parts):
            stmts = [f"문장 {i+1}" for i in range(len(parts))]
        return {"kind": "yn", "statements": [strip_md(s) for s in stmts],
                "answer": [p.lower() in YES for p in parts]}
    # lettered options
    opts = {}
    for l in lines:
        m = re.match(r"^(?:[-*]\s+)?([A-H])[.)]\s+(.+)$", l)
        if m and m.group(1) not in opts:
            opts[m.group(1)] = strip_md(m.group(2))
    for l in lines:
        if "선택지:" in l:
            for k, v in re.findall(r"([A-H])\.\s*([^/]+?)\s*(?:/|$)", strip_md(l.split("선택지:", 1)[1])):
                opts.setdefault(k, v.strip())
    raw_parts = [p.strip() for p in re.split(r"\s+/\s+", ans) if p.strip()]
    # one choice per slot: "1번 B. x / 2번 A. y"  or  "문장 → A. 공정성 / ..."
    slot = [re.match(r"^(?:(\d+)번\s*)?(?:(.+?)\s*→\s*)?([A-H])\.\s*(.*)$", p) for p in raw_parts]
    if len(raw_parts) >= 2 and all(slot) and all(m.group(1) or m.group(2) for m in slot):
        for m in slot:
            opts.setdefault(m.group(3), m.group(4))
        stmts = []
        for l in lines:
            mm = re.match(r"^(?:\*\*)?(\d+)[.)](?:\*\*)?\s+(.+)", l)
            if mm:
                stmts.append(strip_md(mm.group(2)))
        if len(stmts) != len(slot):
            stmts = [strip_md(m.group(2)) if m.group(2) else f"{i+1}번" for i, m in enumerate(slot)]
        return {"kind": "slots", "statements": stmts,
                "options": [[k, v] for k, v in sorted(opts.items())],
                "answer": [m.group(3) for m in slot]}
    # choose several: "A. x / D. y" or "A. x E. y" with a "두 개 선택" stem
    many = re.findall(r"(?:^|\s|/)([A-H])\.\s", " " + ans)
    if len(opts) >= 2 and len(set(many)) >= 2 and (len(raw_parts) >= 2 or re.search(r"두 개|두 가지|세 개|모두", text)):
        letters = [x for x in dict.fromkeys(many) if x in opts]
        if len(letters) >= 2:
            return {"kind": "multi", "options": [[k, v] for k, v in sorted(opts.items())], "answer": letters}
    opts = {}
    for l in lines:
        m = re.match(r"^(?:[-*]\s+)?([A-H])[.)]\s+(.+)$", l)
        if m and m.group(1) not in opts:
            opts[m.group(1)] = strip_md(m.group(2))
    if len(opts) >= 2:
        letters = re.findall(r"(?:^|[,\s/와및])([A-H])(?=[.,)\s]|$)", ans[:12])
        lead = re.match(r"^([A-H](?:\s*,\s*[A-H])*)(?:[.)]|\s|$)", ans)
        if lead:
            letters = re.findall(r"[A-H]", lead.group(1))
        letters = [x for x in dict.fromkeys(letters) if x in opts]
        if not letters:
            na = strip_md(ans).lower()
            letters = [k for k, v in opts.items() if v.lower() == na]
        if letters:
            return {"kind": "multi" if len(letters) > 1 else "mc",
                    "options": [[k, v] for k, v in sorted(opts.items())],
                    "answer": letters}
    # unlettered bullet options, answer equals one bullet
    bullets = [strip_md(re.sub(r"^[-*]\s+", "", l)) for l in lines if re.match(r"^[-*]\s+", l)]
    if 2 <= len(bullets) <= 8:
        na = strip_md(ans).lower()
        hits = [i for i, b in enumerate(bullets) if b.lower() == na]
        if len(hits) == 1:
            letters = "ABCDEFGH"
            return {"kind": "mc", "options": [[letters[i], b] for i, b in enumerate(bullets)],
                    "answer": [letters[hits[0]]], "unlettered": True}
    return {"kind": "self"}


def split_details(sec):
    i = sec.find("<details>")
    if i < 0:
        return sec, ""
    stem = sec[:i]
    rest = sec[i:]
    rest = re.sub(r"^<details>\s*<summary>.*?</summary>", "", rest, flags=re.S)
    rest = rest.split("</details>")[0]
    return stem, rest


def remove_options_from_stem(stem_md, grading):
    if grading["kind"] in ("mc", "multi", "slots"):
        out = []
        for l in stem_md.split("\n"):
            c = re.sub(r"^> ?", "", l).strip()
            if re.match(r"^(?:[-*]\s+)?([A-H])[.)]\s+", c) or c in ("**선택지:**",) or (grading["kind"] == "slots" and "선택지:" in c):
                continue
            if grading.get("unlettered") and re.match(r"^[-*]\s+", c):
                continue
            out.append(l)
        return "\n".join(out)
    if grading["kind"] == "yn":
        stem_md = re.sub(r"\*\*선택지:\*\*\s*A\. 예 / B\. 아니요", "", stem_md)
        return "\n".join(l for l in stem_md.split("\n")
                         if re.sub(r"^> ?", "", l).strip() not in ("A. 예", "B. 아니오", "B. 아니요"))
    return stem_md


questions = []

# 1) module question set (126)
mod_dir = glob.glob(os.path.join(ROOT, "06. 모듈별 문제풀이*"))[0]
for md in sorted(glob.glob(os.path.join(mod_dir, "*", "README.md"))):
    folder = os.path.basename(os.path.dirname(md))
    topic = int(re.search(r"모듈 (\d)", folder).group(1))
    src = open(md, encoding="utf-8").read()
    secs = re.split(r"\n## 문제 ", src)[1:]
    for sec in secs:
        head, _, body = sec.partition("\n")
        num = re.match(r"(\d+)", head).group(1)
        body = body.split("\n---")[0] if "\n---\n" in body.split("</details>")[-1] or True else body
        stem, det = split_details(body)
        ans = parse_answer_text(det)
        g = build_grading(stem, ans)
        stem2 = remove_options_from_stem(stem, g)
        bd = os.path.dirname(md)
        questions.append({
            "id": f"M{topic}-{int(num):02d}", "set": "모듈별 126", "topic": topic,
            "title": f"모듈 {topic} · 문제 {num}", "type": "",
            "stem": md2html(unquote(stem2), bd), "explain": md2html(det, bd),
            "answerText": ans, "grading": g,
            "link": os.path.relpath(md, ROOT).replace(os.sep, "/"),
        })

# 2) question bank (52)
qb_dir = os.path.join(ROOT, "AI-901 문제은행(52문항)")
AREA = {"A1": 1, "A2": 2, "A3": 3, "A4": 4, "A5": 5, "A6": 6}
for md in sorted(glob.glob(os.path.join(qb_dir, "Q*.md"))):
    src = open(md, encoding="utf-8").read()
    title = src.split("\n", 1)[0].lstrip("# ").strip()
    meta = dict(re.findall(r"^- \*\*(.+?)\*\*: (.+)$", src, flags=re.M))
    area = meta.get("시험 영역", "A1")[:2]
    sec = src.split("## 문제", 1)[1].split("\n## 학습 기록")[0]
    sec = sec.split("\n", 1)[1]
    stem, det = split_details(sec)
    ans = parse_answer_text(det) or strip_md(meta.get("정답", ""))
    g = build_grading(stem, ans)
    stem2 = remove_options_from_stem(stem, g)
    bd = os.path.dirname(md)
    questions.append({
        "id": title.split(" ")[0], "set": "문제은행 52", "topic": AREA.get(area, 1),
        "title": title, "type": meta.get("유형", ""), "module": meta.get("모듈", ""),
        "stem": md2html(stem2, bd), "explain": md2html(det, bd),
        "answerText": ans, "grading": g,
        "link": os.path.relpath(md, ROOT).replace(os.sep, "/"),
    })

# 3) flashcards from "핵심 용어" + key points from "핵심 정리"
cards, points = [], []
seen = set()
for md in sorted(glob.glob(os.path.join(ROOT, "0[23]. Path*", "**", "README.md"), recursive=True)):
    unit = os.path.basename(os.path.dirname(md))
    m = re.match(r"\d+\. ([AC])(\d)-U\d+", unit)
    if not m:
        continue
    topic = int(m.group(2))
    path = "개념" if m.group(1) == "C" else "구현"
    src = open(md, encoding="utf-8").read()
    link = os.path.relpath(md, ROOT).replace(os.sep, "/")
    uname = re.sub(r"^\d+\. ", "", unit)
    tm = re.search(r"## 🧠 핵심 용어\n(.*?)(?:\n## |\Z)", src, flags=re.S)
    if tm:
        for t, d in re.findall(r"^- \*\*(.+?):\*\*\s*(.+)$", tm.group(1), flags=re.M):
            hot = "[시험출제]" in d
            d = strip_md(d.replace("[시험출제]", ""))
            key = (t.lower(), d)
            if key in seen:
                continue
            seen.add(key)
            cards.append({"id": f"T{len(cards)+1:03d}", "term": strip_md(t), "def": d, "topic": topic,
                          "path": path, "unit": uname, "hot": hot, "link": link})
    pm = re.search(r"## ✅ 핵심 정리\n(.*?)(?:\n## |\Z)", src, flags=re.S)
    if pm:
        for p in re.findall(r"^\s*(?:\d+\.|-)\s+(.+)$", pm.group(1), flags=re.M):
            hot = "[시험출제]" in p
            points.append({"text": strip_md(p.replace("[시험출제]", "")), "hot": hot, "topic": topic,
                           "path": path, "unit": uname, "link": link})

# 4) reading units for the plan
units = []
for md in sorted(glob.glob(os.path.join(ROOT, "0[23]. Path*", "*", "*", "README.md"))):
    unit = os.path.basename(os.path.dirname(md))
    m = re.match(r"\d+\. ([AC])(\d)-U(\d+)", unit)
    if m:
        units.append({"code": f"{m.group(1)}{m.group(2)}-U{m.group(3)}", "name": re.sub(r"^\d+\. ", "", unit),
                      "topic": int(m.group(2)), "path": "개념" if m.group(1) == "C" else "구현",
                      "link": os.path.relpath(md, ROOT).replace(os.sep, "/")})
labs = []
for d, kind in (("05. Azure 실습", "Azure"), ("04. Ask Anton 실습", "Ask Anton")):
    for md in sorted(glob.glob(os.path.join(ROOT, d, "*", "README.md"))):
        name = re.sub(r"^\d+\. ", "", os.path.basename(os.path.dirname(md)))
        labs.append({"kind": kind, "name": name, "link": os.path.relpath(md, ROOT).replace(os.sep, "/")})

data = {"topics": TOPICS, "questions": questions, "cards": cards, "points": points,
        "units": units, "labs": labs}
json.dump(data, open(OUT, "w", encoding="utf-8"), ensure_ascii=False)

from collections import Counter
print("questions", len(questions), Counter(q["grading"]["kind"] for q in questions))
print("by topic", Counter(q["topic"] for q in questions))
print("cards", len(cards), "hot", sum(c["hot"] for c in cards), "points", len(points), "units", len(units), "labs", len(labs))
