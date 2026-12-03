#!/usr/bin/env python3
"""내레이션 목소리(edge-tts, 남자 목소리) + 말에 맞춘 자막 만들기.

clips[].say 문장을 클립마다 읽어 <out-dir>/voice_<i>.mp3로 저장하고,
읽는 단어 시각에 맞춰 clips[].subs를 다시 써 준다 (2~3단어씩 묶어서, "즐라탄과 셰슈코"처럼).
clips[].cards가 true인 클립은 자막에 선수 이름(players[].label)이 나오면 그 선수 카드를 같이 띄운다.
읽는 시간이 클립보다 길면 말 속도를 조금씩 올린다.

사용법:
  pip install edge-tts
  python make_voice.py --config clips_new.json --out-dir build_v6
  (그다음 make_assets.py → make_short.py)
주의: 문장이 Microsoft 온라인 음성 서비스로 보내져서 목소리가 만들어진다.
"""
import argparse, asyncio, json, os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
LEAD = 0.12          # 클립 시작(디졸브 끝) 뒤 말 시작까지
MAX_CHARS = 11       # 자막 한 덩어리 최대 글자 수(공백 빼고)


def duration(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                       capture_output=True, text=True)
    return float(r.stdout.strip())


async def tts(text, voice, rate, out):
    import edge_tts
    try:
        com = edge_tts.Communicate(text, voice, rate=rate, boundary="WordBoundary")
    except TypeError:  # 옛 버전은 기본이 단어 단위
        com = edge_tts.Communicate(text, voice, rate=rate)
    words = []
    with open(out, "wb") as f:
        async for ch in com.stream():
            if ch["type"] == "audio":
                f.write(ch["data"])
            elif ch["type"] == "WordBoundary":
                words.append((ch["offset"] / 1e7, ch["text"]))
    return words


def chunks(words, text):
    """단어들을 자막 덩어리로: 문장부호에서 끊고, 너무 길어지면 끊는다."""
    out, cur, t0, pos = [], [], 0.0, 0
    for t, w in words:
        n = len("".join(cur).replace(" ", "")) + len(w)
        if cur and n > MAX_CHARS:
            out.append((t0, " ".join(cur)))
            cur = []
        if not cur:
            t0 = t
        cur.append(w)
        # 원문에서 이 단어 뒤에 쉼표/마침표가 오면 거기서 끊음
        k = text.find(w, pos)
        if k >= 0:
            pos = k + len(w)
        if pos < len(text) and text[pos] in ",.!?":
            out.append((t0, " ".join(cur)))
            cur = []
    if cur:
        out.append((t0, " ".join(cur)))
    return out


def chunks_marked(words, parts):
    """say에 '|'로 자막 끊는 곳을 직접 적었을 때: 각 부분이 처음 읽히는 시각에 그 부분을 띄운다."""
    text, bounds = "", []
    for p in parts:
        bounds.append(len(text))
        text += p + " "
    times, pos = [None] * len(parts), 0
    for t, w in words:
        k = text.find(w, pos)
        if k < 0:
            continue
        pos = k + len(w)
        j = max(n for n, b in enumerate(bounds) if b <= k)
        if times[j] is None:
            times[j] = t
    out = []
    for j, p in enumerate(parts):
        t = times[j] if times[j] is not None else (out[-1][0] + 0.5 if out else 0.0)
        out.append((t, p.rstrip(",.!? ")))
    return out


def dump(cfg, path):
    """clips_new.json 모양(클립 한 줄 + subs/track 줄)으로 저장."""
    top = {k: v for k, v in cfg.items() if k not in ("clips", "players", "outro")}
    L = ["{"] + [f"  {json.dumps(k)}: {json.dumps(v, ensure_ascii=False)}," for k, v in top.items()]
    L.append('  "players": {')
    pl = list(cfg["players"].items())
    for j, (k, v) in enumerate(pl):
        L.append(f"    {json.dumps(k, ensure_ascii=False)}: {json.dumps(v, ensure_ascii=False)}"
                 + ("," if j < len(pl) - 1 else ""))
    L += ["  },", '  "clips": [']
    for j, c in enumerate(cfg["clips"]):
        head = {k: v for k, v in c.items() if k not in ("subs", "track")}
        s = json.dumps(head, ensure_ascii=False)[:-1]
        s += f',\n     "subs": {json.dumps(c.get("subs", []), ensure_ascii=False)}'
        s += f',\n     "track": {json.dumps(c["track"])}}}' if "track" in c else "}"
        L.append("    " + s + ("," if j < len(cfg["clips"]) - 1 else ""))
    L += ["  ],", f'  "outro": {json.dumps(cfg["outro"], ensure_ascii=False)}', "}"]
    text = "\n".join(L) + "\n"
    json.loads(text)
    open(path, "w", encoding="utf-8").write(text)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default=os.path.join(HERE, "clips_new.json"))
    ap.add_argument("--out-dir", default=os.path.join(HERE, "build_new"))
    a = ap.parse_args()
    cfg = json.load(open(a.config, encoding="utf-8"))
    vc = cfg.get("voice", {})
    voice, base = vc.get("name", "ko-KR-InJoonNeural"), int(vc.get("rate", 15))
    trans = float(cfg.get("transition", 0.0))
    os.makedirs(a.out_dir, exist_ok=True)
    labels = {p.get("label", k): k for k, p in cfg.get("players", {}).items()}
    for i, c in enumerate(cfg["clips"]):
        if not c.get("say"):
            continue
        st = c.get("start", c["kick"] - cfg["pre"])
        room = c.get("end", c["goal"] + cfg["tail"]) - st - LEAD - trans - 0.1
        out = os.path.join(a.out_dir, f"voice_{i}.mp3")
        parts = [p.strip() for p in c["say"].split("|") if p.strip()]
        spoken = " ".join(parts)
        rate = base
        while True:
            words = asyncio.run(tts(spoken, voice, f"+{rate}%", out))
            d = duration(out)
            if d <= room or rate >= base + 20:  # 너무 빨라지지 않게 (넘으면 문장을 줄일 것)
                break
            rate += 5
        if d > room:
            print(f"  ! {i}번 클립 내레이션이 {d - room:.2f}초 김 — say를 줄이세요")
        subs, seen = [], set()
        for t, s in (chunks_marked(words, parts) if len(parts) > 1 else chunks(words, spoken)):
            e = [round(t + LEAD, 2), s]
            if c.get("cards"):  # 처음 이름이 나올 때만 카드
                names = [labels[l] for l in labels if l in s and labels[l] not in seen]
                seen.update(names)
                if names:
                    e.append(names)
            subs.append(e)
        subs[0][0] = 0.0 if i == 0 else subs[0][0]
        c["subs"] = subs
        print(f"{i}: {d:.2f}s / {room:.2f}s  rate +{rate}%  {len(subs)} subs")
    dump(cfg, a.config)


if __name__ == "__main__":
    main()
