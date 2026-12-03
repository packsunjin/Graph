#!/usr/bin/env python3
"""자막 이미지와 슈팅 효과음을 만든다.

- title.png      : 위쪽 연두색 라벨 + 큰 흰 글씨
- outro_text.png : 마지막 장면 자막 (설정에 outro가 있으면)
- hook.png       : 첫 몇 초 동안 영상 가운데에 띄우는 한 줄 문구 (설정에 hook이 있으면)
- cap_<i>.png    : 클립마다 영상 아래 'GOAL n/N + 선수 이름' (설정에 captions: true면, 이름은 clips[].scorer)
- sfx_kick.wav   : 슈팅 효과음

layout: "full" (꽉 찬 세로 화면 스타일)일 때는 위 대신 아래를 만든다:
- title_full.png  : 화면 위 245px를 반투명 검정으로 덮고, 가운데 검은 상자 안에 흰 글씨 + {민트} 강조
- badge_<i>.png   : 왼쪽 위 배지. 스쿼드 사진에서 잘라낸 득점 선수 카드 + 아래 이름 (players[scorer])
- sub_<i>_<k>.png : 화면 가운데 큰 자막 한 줄 (clips[i].subs[k])

글자 안에서 {중괄호}로 감싼 부분은 강조색(기본 연두, full 레이아웃은 민트)으로 그린다. 예: "{3억} 가성비 맨유"

폰트: Pretendard (npm 패키지에서 받음)
  npm pack pretendard@1.3.9 && tar xzf pretendard-1.3.9.tgz  → package/dist/public/static/*.otf
"""
import argparse, json, os, re, subprocess
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1920
VY, VH = 560, 810            # make_short.py의 영상 위치와 같게
LIME = (198, 255, 61, 255)
WHITE = (255, 255, 255, 255)
INK = (10, 10, 10, 255)
# full 레이아웃 (레퍼런스 영상에서 잰 값)
MINT = (14, 254, 205, 255)
BAND_H = 245                 # 위쪽 반투명 검은 띠 높이
BOX_Y0, BOX_Y1 = 91, 225     # 제목 상자 위/아래
SUB_Y, SUB_H = 1170, 240     # 자막 띠 위치/높이 (글자 가운데 y=1290, make_short.py와 같게)
BADGE_X, BADGE_Y = 0, 250    # 배지 그림을 놓는 위치 (make_short.py와 같게)
OUTLINE = (20, 20, 20, 255)


def font(font_dir, weight, size):
    return ImageFont.truetype(os.path.join(font_dir, f"Pretendard-{weight}.otf"), size)


def plain(text):
    return text.replace("{", "").replace("}", "")


def ink_w(d, text, fnt):
    bb = d.textbbox((0, 0), plain(text), font=fnt)
    return bb[2] - bb[0]


def fit(d, lines, font_dir, weight, size, max_w):
    """가장 긴 줄이 max_w 안에 들어올 때까지 글자 크기를 줄인다."""
    while True:
        f = font(font_dir, weight, size)
        if max(ink_w(d, ln, f) for ln in lines) <= max_w:
            return f, size
        size -= 4


def draw_line(d, ty, text, fnt, fill=WHITE):
    """한 줄을 가운데 정렬로, 글자 윗선을 ty에 맞춰 그린다. {} 안은 연두색."""
    bb = d.textbbox((0, 0), plain(text), font=fnt)
    x, y = (W - (bb[2] - bb[0])) // 2 - bb[0], ty - bb[1]
    for part in re.split(r"(\{[^}]*\})", text):
        if part:
            s = part.strip("{}")
            d.text((round(x), y), s, font=fnt, fill=LIME if part.startswith("{") else fill)
            x += fnt.getlength(s)


def make_title(tag, main, font_dir, out, y=250, size=150):
    """연두색 라벨(tag) + 큰 흰 글씨(main, 줄바꿈 가능)를 1080x1920 투명 PNG로 그린다. tag가 비면 큰 글씨만."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    ph = 0
    if tag:
        tag_font = font(font_dir, "ExtraBold", 64)
        bb = d.textbbox((0, 0), tag, font=tag_font)
        tw, th = bb[2] - bb[0], bb[3] - bb[1]
        px, py = 34, 18
        pw, ph = tw + 2 * px, th + 2 * py
        x = (W - pw) // 2
        d.rounded_rectangle((x, y, x + pw, y + ph), radius=ph // 2, fill=LIME)
        d.text((x + px - bb[0], y + py - bb[1]), tag, font=tag_font, fill=INK)
    else:
        y += 60
    lines = main.split("\n")
    big, size = fit(d, lines, font_dir, "Black", size, W - 120)  # 화면 폭에 맞게 큰 글씨 크기 자동 조절
    ty = y + ph + 28
    for ln in lines:
        draw_line(d, ty, ln, big)
        ty += int(size * 1.12)
    im.save(out)


def make_hook(text, font_dir, out, size=124):
    """첫 몇 초 동안 영상 가운데에 띄우는 한 줄 문구 (반투명 검은 띠 위)."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f, size = fit(d, [text], font_dir, "Black", size, W - 160)
    bb = d.textbbox((0, 0), plain(text), font=f)
    th, cy, pad = bb[3] - bb[1], VY + VH // 2, 46
    d.rectangle((0, cy - th // 2 - pad, W, cy + th // 2 + pad), fill=(0, 0, 0, 165))
    draw_line(d, cy - th // 2, text, f)
    im.save(out)


def make_caption(label, name, font_dir, out, cy=VY + VH + 58):
    """영상 바로 아래 한 줄: 연두색 라벨('GOAL 1/10') + 선수 이름. 쇼츠 하단 UI에 안 가리게 영상 바로 밑에 둔다."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    lf, nf = font(font_dir, "ExtraBold", 44), font(font_dir, "Black", 66)
    lb, nb = d.textbbox((0, 0), label, font=lf), d.textbbox((0, 0), name, font=nf)
    lw, lh, nw, nh = lb[2] - lb[0], lb[3] - lb[1], nb[2] - nb[0], nb[3] - nb[1]
    px, py, gap = 24, 13, 22
    pw, ph = lw + 2 * px, lh + 2 * py
    x = (W - (pw + gap + nw)) // 2
    d.rounded_rectangle((x, cy - ph // 2, x + pw, cy + ph // 2), radius=ph // 2, fill=LIME)
    d.text((x + px - lb[0], cy - lh // 2 - lb[1]), label, font=lf, fill=INK)
    d.text((x + pw + gap - nb[0], cy - nh // 2 - nb[1]), name, font=nf, fill=WHITE)
    im.save(out)


def spans(text):
    """'3억 {가성비 맨유}' -> [('3억 ', False), ('가성비 맨유', True)]"""
    return [(p.strip("{}"), p.startswith("{")) for p in re.split(r"(\{[^}]*\})", text) if p]


def draw_outlined(d, x, y, text, fnt, accent, stroke=0, base=WHITE):
    """{} 강조가 섞인 한 줄을 (x, y)부터 그린다. 외곽선은 모든 글자를 먼저 그리고 그 위에 글자색을 칠해 겹침이 없게."""
    for pass_ in ((0, 1) if stroke else (1,)):
        xx = x
        for s, acc in spans(text):
            if pass_ == 0:
                d.text((round(xx), y), s, font=fnt, fill=OUTLINE, stroke_width=stroke, stroke_fill=OUTLINE)
            else:
                d.text((round(xx), y), s, font=fnt, fill=accent if acc else base)
            xx += fnt.getlength(s)


def make_bar_title(main, font_dir, out, ink_h=98):
    """레퍼런스처럼: 위 245px 반투명(75%) 검정 띠 + 가운데 검은 상자 + 흰 글씨/{민트} 강조 (글자 높이 약 98px)."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, BAND_H - 1), fill=(0, 0, 0, 191))
    f = font(font_dir, "Black", 130)
    bb = d.textbbox((0, 0), plain(main), font=f)
    size = round(130 * ink_h / (bb[3] - bb[1]))
    f, size = fit(d, [main], font_dir, "Black", size, W - 120)
    bb = d.textbbox((0, 0), plain(main), font=f)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    d.rectangle((W // 2 - tw // 2 - 20, BOX_Y0, W // 2 + tw // 2 + 20, BOX_Y1), fill=(0, 0, 0, 255))
    draw_outlined(d, W / 2 - tw / 2 - bb[0], (BOX_Y0 + BOX_Y1) / 2 - th / 2 - bb[1] + 2, main, f, MINT)
    im.save(out)


def make_sub(text, font_dir, out, size=84):
    """화면 가운데(y=1190) 큰 자막: 흰 글씨 + 진한 외곽선 + 살짝 그림자. 1080x240 띠로 저장(SUB_Y에 얹음)."""
    im = Image.new("RGBA", (W, SUB_H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f, size = fit(d, [text], font_dir, "Black", size, W - 90)
    bb = d.textbbox((0, 0), plain(text), font=f)
    x, y = W / 2 - (bb[2] - bb[0]) / 2 - bb[0], SUB_H / 2 - (bb[3] - bb[1]) / 2 - bb[1]
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    draw_outlined(ImageDraw.Draw(sh), x + 3, y + 4, text, f, OUTLINE, stroke=6, base=OUTLINE)
    sh.putalpha(sh.getchannel("A").point(lambda v: v * 130 // 255))
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(2)))
    draw_outlined(ImageDraw.Draw(im), x, y, text, f, MINT, stroke=6)
    im.save(out)


def card_cutout(img):
    """스쿼드 화면에서 잘라낸 카드의 어두운 회색 배경을 가장자리부터 지워 카드 모양만 남긴다."""
    rgb = img.convert("RGB")
    probe = rgb.copy()
    w, h = probe.size
    seeds = [(x, 0) for x in range(0, w, 4)] + [(x, h - 1) for x in range(0, w, 4)] + \
            [(0, y) for y in range(0, h, 4)] + [(w - 1, y) for y in range(0, h, 4)]
    for p in seeds:
        r, g, b = probe.getpixel(p)
        if max(r, g, b) < 90 and max(r, g, b) - min(r, g, b) < 18:  # 배경(무채색 어두운 회색)에서만 시작
            ImageDraw.floodfill(probe, p, (255, 0, 255), thresh=28)
    import numpy as np
    filled = (np.asarray(probe) == (255, 0, 255)).all(axis=-1)
    mask = Image.fromarray(np.where(filled, 0, 255).astype(np.uint8))
    out = img.convert("RGBA")
    out.putalpha(mask.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.6)))
    bb = out.getchannel("A").point(lambda v: 255 if v > 40 else 0).getbbox()  # 카드 테두리에 딱 맞게
    return out.crop(bb) if bb else out


def make_badge(squad_png, box, label, font_dir, out, width=230, cutout=False):
    """왼쪽 위 배지: 스쿼드 사진에서 잘라낸 선수 카드 + 아래 이름. 300x420 그림(BADGE_X, BADGE_Y에 얹음).
    cutout이면 카드 전체를 배경 없이(카드 모양대로), 아니면 네모(모서리 둥글게)로 자른다."""
    card = Image.open(squad_png).convert("RGBA").crop(tuple(box))
    if cutout:  # 카드마다 폭이 달라서(장식) 높이를 맞춘다: 폭 width 카드의 높이 = width*1.4
        card = card_cutout(card)
        h = round(width * 1.4)
        card = card.resize((round(card.width * h / card.height), h), Image.LANCZOS)
    else:
        card = card.resize((width, round(card.height * width / card.width)), Image.LANCZOS)
    if cutout:  # 작은 카드를 키운 것이라 살짝 선명하게
        a = card.getchannel("A")
        card = card.filter(ImageFilter.UnsharpMask(radius=2, percent=70, threshold=2))
        card.putalpha(a)
        mask = a
    else:
        mask = Image.new("L", card.size, 0)
        ImageDraw.Draw(mask).rounded_rectangle((0, 0, card.width - 1, card.height - 1), radius=16, fill=255)
    im = Image.new("RGBA", (300, 420), (0, 0, 0, 0))
    cx, cy = 14, 20
    im.paste(card, (cx, cy), mask)
    d = ImageDraw.Draw(im)
    f = font(font_dir, "Black", 50)
    bb = d.textbbox((0, 0), label, font=f)
    draw_outlined(d, cx + card.width / 2 - (bb[2] - bb[0]) / 2 - bb[0], cy + card.height + 16 - bb[1], label, f, MINT,
                  stroke=5)
    im.save(out)


def make_pop(squad_png, boxes, out, height=300, gap=36, bottom=SUB_Y + 20):
    """선수를 소개하는 자막과 같이 자막 바로 위에 띄우는 카드들(여러 명이면 나란히). 1080x1920 투명 PNG.
    카드는 같은 높이로 맞춘다 (원본이 작아서 너무 키우면 흐려짐)."""
    src = Image.open(squad_png).convert("RGBA")
    cards = []
    for box in boxes:
        card = card_cutout(src.crop(tuple(box)))
        card = card.resize((round(card.width * height / card.height), height), Image.LANCZOS)
        a = card.getchannel("A")
        card = card.filter(ImageFilter.UnsharpMask(radius=1.5, percent=60, threshold=2))
        card.putalpha(a)
        cards.append(card)
    total = sum(c.width for c in cards) + gap * (len(cards) - 1)
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))  # 뒤에 옅은 그림자
    x, y = (W - total) // 2, bottom - height
    for c in cards:
        sh.paste((0, 0, 0, 150), (x + 6, y + 10), c.getchannel("A"))
        x += c.width + gap
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(8)))
    x = (W - total) // 2
    for c in cards:
        im.alpha_composite(c, (x, y))
        x += c.width + gap
    im.save(out)


def make_intro(title_png, image, out, title_cy=560, img_y=700):
    """첫 프레임(썸네일)용: 검은 화면 가운데쯤 제목 상자 + 그 아래 스쿼드 사진 (레퍼런스 첫 장면처럼)."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    pic = Image.open(image).convert("RGBA")
    pic = pic.resize((W, round(pic.height * W / pic.width)), Image.LANCZOS)
    im.alpha_composite(pic, (0, img_y))
    bar = Image.open(title_png).crop((0, 0, W, BAND_H))
    im.alpha_composite(bar, (0, title_cy - (BOX_Y0 + BOX_Y1) // 2))
    im.convert("RGB").save(out)


def make_sfx(out):
    # 0~0.5초: 점점 커지는 '휙'(노이즈), 0.5초: 묵직한 '쿵'(하강 사인 + 노이즈 버스트) + 약한 잔향
    expr = ("if(lt(t,0.5),0.35*(random(0)*2-1)*pow(t/0.5,3),"
            "0.95*sin(2*PI*(36+170*exp(-25*(t-0.5)))*(t-0.5))*exp(-4*(t-0.5))"
            "+0.3*(random(1)*2-1)*exp(-20*(t-0.5)))")
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi",
                    "-i", f"aevalsrc=exprs='{expr}':d=1.8:s=48000",
                    "-af", "highpass=f=25,lowpass=f=7000,aecho=0.8:0.4:70|140:0.25|0.15",
                    "-ac", "2", out], check=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default=os.path.join(HERE, "clips.json"))
    ap.add_argument("--font-dir", default=os.path.join(HERE, "package", "dist", "public", "static"))
    ap.add_argument("--out-dir", default=os.path.join(HERE, "build"))
    ap.add_argument("--clips-dir", default=os.path.join(HERE, "clips"))  # 배지용 스쿼드 사진이 있는 곳
    a = ap.parse_args()
    os.makedirs(a.out_dir, exist_ok=True)
    cfg = json.load(open(a.config, encoding="utf-8"))
    t = cfg["title"]
    full = cfg.get("layout") == "full"
    if full:
        make_bar_title(t["main"], a.font_dir, os.path.join(a.out_dir, "title_full.png"))
        made = ["title_full.png"]
        players = cfg.get("players", {})
        squad = os.path.join(a.clips_dir, cfg.get("players_image", cfg.get("outro", {}).get("image", "squad.png")))
        nb = ns = npop = 0
        for i, c in enumerate(cfg["clips"]):
            p = players.get(c["scorer"])
            if p and os.path.exists(squad):
                make_badge(squad, p["card"], p.get("label", c["scorer"]), a.font_dir,
                           os.path.join(a.out_dir, f"badge_{i}.png"), width=cfg.get("badge_width", 230),
                           cutout=cfg.get("badge_cutout", False))
                nb += 1
            for k, s in enumerate(c.get("subs", [])):
                make_sub(s[1], a.font_dir, os.path.join(a.out_dir, f"sub_{i}_{k}.png"))
                ns += 1
                names = ([s[2]] if isinstance(s[2], str) else s[2]) if len(s) > 2 else []
                if names and all(nm in players for nm in names) and os.path.exists(squad):  # 이 자막 동안 그 선수 카드
                    make_pop(squad, [players[nm]["card"] for nm in names], os.path.join(a.out_dir, f"pop_{i}_{k}.png"))
                    npop += 1
        made += [f"badge x{nb}", f"sub x{ns}", f"pop x{npop}"]
        intro_img = os.path.join(a.clips_dir, cfg.get("outro", {}).get("image", "squad.png"))
        if cfg.get("intro_frame") and os.path.exists(intro_img):
            make_intro(os.path.join(a.out_dir, "title_full.png"), intro_img, os.path.join(a.out_dir, "intro.png"))
            made.append("intro.png")
    else:
        make_title(t["tag"], t["main"], a.font_dir, os.path.join(a.out_dir, "title.png"))
        made = ["title.png"]
    if "outro" in cfg and not full:  # 마지막 강조 장면 자막: 사진 위쪽에 라벨 + 큰 글씨
        o = cfg["outro"]
        make_title(o["tag"], o["main"], a.font_dir, os.path.join(a.out_dir, "outro_text.png"), y=120, size=130)
        made.append("outro_text.png")
    if "hook" in cfg and not full:
        make_hook(cfg["hook"]["text"], a.font_dir, os.path.join(a.out_dir, "hook.png"))
        made.append("hook.png")
    if cfg.get("captions") and not full:
        n = len(cfg["clips"])
        for i, c in enumerate(cfg["clips"]):
            make_caption(f"GOAL {i + 1}/{n}", c["scorer"], a.font_dir, os.path.join(a.out_dir, f"cap_{i}.png"))
        made.append(f"cap_0~{n - 1}.png")
    make_sfx(os.path.join(a.out_dir, "sfx_kick.wav"))
    made.append("sfx_kick.wav")
    print(", ".join(made), "->", a.out_dir)
