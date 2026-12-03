#!/usr/bin/env python3
"""FC 온라인 클립 → 유튜브 쇼츠(1080x1920) 만들기.

clips.json 순서대로 각 클립을 [슈팅 - pre, 골 + tail] 구간만 잘라 이어 붙인다.
- 화면: 원본(1738x720)에서 골대 쪽 960x720을 잘라 1080x810으로 키워 검은 배경 가운데(y=560)에 배치
- 자막: Pretendard로 그린 라벨 + 큰 글씨(title.png)를 위에 얹음
- 소리: 게임 소리(audio_track, 기본 0번, 라우드니스 -16 LUFS) + 슈팅 순간 효과음(휙 → 쿵)

설정에 있을 때만 쓰는 것 (make_assets.py가 그림 파일을 만든다):
- clips[].start / end : 그 구간을 그대로 씀 (예: 풀영상)
- hook                : 첫 hook.seconds초 동안 영상 가운데 한 줄 문구 (hook.png)
- captions            : 클립마다 영상 아래 'GOAL n/N + 선수 이름' (cap_<i>.png)
- audio_offset        : 녹화에서 게임 소리가 화면보다 늦은 만큼(초) 소리를 당겨 맞춤
- bgm                 : 배경음악을 작게 깔고 마지막 1초 페이드아웃
- master_lufs         : 최종 음량을 이 값(LUFS)에 맞추고, 피크는 리미터로 -1.5dB 아래로
- layout: "full"      : 레퍼런스 스타일. 게임 화면을 세로로 꽉 채우고(60fps), clips[].track 경로로 공을 따라가며
                        위쪽 제목 바(title_full.png) + 왼쪽 위 선수 배지(badge_<i>.png) + 가운데 자막(sub_<i>_<k>.png)
  clips[].track       : [[원본 시각(초), 공의 x(원본 px)], ...]. 같은 시각이 두 번 나오면 그 순간 카메라가 바뀐 것
  clips[].subs        : [[클립 안 시각(초), "자막"], ...]. 다음 자막(또는 클립 끝)까지 보임
  transition          : 클립 사이를 이 초만큼 겹쳐 디졸브(소리도 같이 크로스페이드). 클립 마지막 자막은 이때 같이 사라짐
  intro_frame         : 첫 INTRO_SEC초에 썸네일 그림(intro.png: 가운데 제목 + 스쿼드 사진)

사용법:
  python3 make_short.py --clips-dir clips --out short.mp4
"""
import argparse, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1920
VW, VH, VY = 1080, 810, 560
CROP_W, CROP_H = 960, 720
SFX_LEAD = 0.5          # 효과음 파일에서 '쿵'이 0.5초 지점에 있음
GAME_LUFS = -16
# layout "full" (make_assets.py와 같은 값)
FULL_Y0, FULL_H = 21, 678   # 녹화 위아래 검은 줄을 뺀 게임 화면 (1706x720 기준 y 21~698)
S1_W, S2_W = 386, 1094      # 1단계로 자르는 폭 → 세로 1920에 맞춰 키운 폭 (약 2.83배)
ZX = S2_W / S1_W
HALF = W / ZX / 2           # 화면에 보이는 원본 폭의 절반 (약 190.5px)
SIGMA = 0.15                # 따라가기 경로를 부드럽게 하는 정도(초)
SUB_Y = 1170                # 자막 띠(1080x240) 위치. 글자 가운데 y=1290 (레퍼런스 1190보다 조금 아래)
INTRO_SEC = 0.05            # 첫 프레임 썸네일(intro.png)을 보여 줄 시간
VOICE_LEAD = 0.12           # 클립 시작 뒤 내레이션 시작까지 (make_voice.py의 LEAD와 같게)
BADGE_X, BADGE_Y = 0, 250
BAND_H = 245


def sh(*args):
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *args], check=True)


def loudness(path):
    """(통합 라우드니스 LUFS, 트루피크 dBTP)를 잰다."""
    r = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-i", path, "-af", "loudnorm=print_format=json",
                        "-f", "null", "-"], capture_output=True, text=True, encoding="utf-8", errors="replace")
    i, tp = (float(re.search(rf'"{k}"\s*:\s*"([-\d.]+)"', r.stderr).group(1)) for k in ("input_i", "input_tp"))
    return i, tp


def img_width(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width",
                        "-of", "csv=p=0", path], capture_output=True, text=True, encoding="utf-8", errors="replace")
    return int(r.stdout.strip())


def track_segments(track, st, dur, src_w):
    """[[원본 시각, 공 x], ...] → 클립 시각 기준 (t0, t1, L0, L1) 꺾은선 목록. L = 화면에 보일 원본 영역의 왼쪽 x.
    점 사이를 직선으로 잇고 SIGMA초로 부드럽게 한 뒤 0.1초 간격으로 다시 찍는다.
    같은 시각이 두 번 나오면(카메라 전환) 거기서 끊어 따로 부드럽게 한다."""
    import numpy as np
    pieces, cur = [], [track[0]]
    for p in track[1:]:
        if abs(p[0] - cur[-1][0]) < 1e-6:
            pieces.append(cur)
            cur = [p]
        else:
            cur.append(p)
    pieces.append(cur)
    k = int(3 * SIGMA / 0.01)
    ker = np.exp(-0.5 * (np.arange(-k, k + 1) * 0.01 / SIGMA) ** 2)
    ker /= ker.sum()
    segs, a = [], st
    for j, pc in enumerate(pieces):
        b = pieces[j + 1][0][0] if j + 1 < len(pieces) else st + dur
        ts = np.arange(a, b + 0.01, 0.01)
        xs = np.interp(ts, [p[0] for p in pc], [p[1] for p in pc])
        xs = np.convolve(np.pad(xs, k, mode="edge"), ker, mode="valid")
        xs = np.clip(xs, HALF + 0.5, src_w - (S1_W - HALF) - 1)  # 잘라낼 영역이 화면 밖으로 안 나가게
        tq = list(np.arange(a, b - 0.05, 0.1)) + [b]
        xq = np.interp(tq, ts, xs)
        segs += [(tq[i] - st, tq[i + 1] - st, xq[i] - HALF, xq[i + 1] - HALF) for i in range(len(tq) - 1)]
        a = b
    return segs


def left_expr(segs):
    """꺾은선을 ffmpeg 식으로. 구간이 많아도 식이 깊어지지 않게 if(lt(t,경계),왼쪽,오른쪽)로 반씩 나눠 찾는다
    (구간 100개 넘게 한 줄로 더하면 FFmpeg가 식을 거부함). 마지막 구간 뒤로는 마지막 값을 유지."""
    leaves = [(a, f"({v0:.3f}+(t-{a:.4f})*{(v1 - v0) / (b - a):.4f})") for a, b, v0, v1 in segs]
    leaves.append((segs[-1][1], f"{segs[-1][3]:.3f}"))

    def tree(lo, hi):
        if lo == hi:
            return leaves[lo][1]
        mid = (lo + hi + 1) // 2
        return f"if(lt(t,{leaves[mid][0]:.4f}),{tree(lo, mid - 1)},{tree(mid, hi)})"
    return tree(0, len(leaves) - 1)


def full_view(c, st, dur, src_w, fps):
    """원본을 세로로 꽉 채우게 자르는 필터. 원본 정수 픽셀로 386px를 자르고 1094x1920으로 키운 뒤,
    남은 소수점 이동만큼 다시 1080px를 잘라서 느린 이동도 끊기지 않게 한다."""
    track = c.get("track") or [[st, c["crop_x"] + CROP_W / 2]]
    L = left_expr(track_segments(track, st, dur, src_w))
    return (f"setpts=PTS-STARTPTS,fps={fps},crop=iw:{FULL_H}:0:{FULL_Y0},format=yuv444p,"
            f"crop=w={S1_W}:h={FULL_H}:x='floor({L})':y=0,scale={S2_W}:{H}:flags=lanczos,"
            f"cas=strength=0.5,"  # 720p 녹화를 2.8배 키워 흐려진 만큼 살짝 선명하게 (unsharp보다 훨씬 빠름)
            f"crop=w={W}:h={H}:x='st(0,{L});round((ld(0)-floor(ld(0)))*{ZX:.5f})':y=0,setsar=1")


def master(src, dst, target, tp=-1.0):
    """전체 음량을 target LUFS로 올리고, 튀는 피크는 리미터로 누른다.
    AAC로 줄인 최종 파일을 직접 재서, 트루피크가 tp dBTP를 넘으면 리미터 천장을 낮춰 다시 만든다.
    (최종 LUFS, 트루피크)를 돌려준다."""
    gain, ceil, tmp = target - loudness(src)[0], tp - 1.0, dst + ".wav"
    for _ in range(6):
        sh("-i", src, "-af", f"volume={gain:.2f}dB,aresample=192000,"
           f"alimiter=limit={10 ** (ceil / 20):.4f}:attack=5:release=100:level=disabled,aresample=48000",
           "-c:a", "pcm_f32le", tmp)
        sh("-i", tmp, "-c:a", "aac", "-b:a", "192k", dst)
        got, peak = loudness(dst)
        if peak > tp:
            ceil -= peak - tp + 0.2
        elif abs(got - target) > 0.3:
            gain += target - got
        else:
            break
    os.remove(tmp)
    return got, peak


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default=os.path.join(HERE, "clips.json"))
    ap.add_argument("--clips-dir", default=os.path.join(HERE, "clips"))
    ap.add_argument("--title", default=os.path.join(HERE, "build", "title.png"))
    ap.add_argument("--sfx", default=os.path.join(HERE, "build", "sfx_kick.wav"))
    ap.add_argument("--out", default=os.path.join(HERE, "build", "short.mp4"))
    a = ap.parse_args()

    cfg = json.load(open(a.config, encoding="utf-8"))
    full = cfg.get("layout") == "full"
    fps = 60 if full else 30
    pre, tail = cfg["pre"], cfg["tail"]
    track, aoff = cfg.get("audio_track", 0), cfg.get("audio_offset", 0.0)
    mastered = "master_lufs" in cfg
    hook = cfg.get("hook")
    asset_dir = os.path.dirname(os.path.abspath(a.title))
    out_dir = os.path.dirname(os.path.abspath(a.out))
    tmp = os.path.join(out_dir, "tmp")
    os.makedirs(tmp, exist_ok=True)

    inputs, g = [], []

    def add(*args):  # ffmpeg 입력을 붙이고 그 입력 번호를 돌려준다
        inputs.extend(args)
        return inputs.count("-i") - 1

    # 1) 클립별 게임 소리를 구간 길이에 정확히 맞춘 wav로 먼저 뽑는다
    #    (한 그래프 안에서 영상과 같이 concat 하면 오디오가 짧게 잘리는 문제가 있었음)
    cat, kicks, wavs, off = "", [], [], 0.0
    labs, durs, starts = [], [], []
    trans = float(cfg.get("transition", 0.0)) if full else 0.0
    n = len(cfg["clips"])
    for i, c in enumerate(cfg["clips"]):
        src = os.path.join(a.clips_dir, c["file"])
        st = c.get("start", max(0.0, c["kick"] - pre))
        dur = c.get("end", c["goal"] + tail) - st
        wav = os.path.join(tmp, f"a{i}.wav")
        sh("-ss", f"{st + aoff:.3f}", "-t", f"{dur:.3f}", "-i", src, "-map", f"0:a:{track}",
           "-af", f"aresample=48000,apad,atrim=0:{dur:.3f}"
           + (f",afade=t=in:d=0.01,afade=t=out:st={dur - 0.01:.3f}:d=0.01" if mastered else ""),  # 이음새 '틱' 소리 방지
           "-ac", "2", "-c:a", "pcm_s16le", wav)
        wavs.append(wav)
        if full:
            # 클립마다 따로 그려 파일로 저장 (클립 10개 + 그림 수십 장을 한 그래프에 넣으면 FFmpeg가 멈출 때가 있음)
            # 세로로 꽉 채운 화면 + 왼쪽 위 배지 + 가운데 자막(각자 정해진 시각에만)
            main_inputs, main_g = inputs, g
            inputs, g = [], []
            vi = add("-ss", f"{st:.3f}", "-t", f"{dur:.3f}", "-i", src)
            g.append(f"[{vi}:v]{full_view(c, st, dur, img_width(src), fps)}[v{i}]")
            last = f"v{i}"
            badge = os.path.join(asset_dir, f"badge_{i}.png")
            if os.path.exists(badge):
                bi = add("-loop", "1", "-framerate", str(fps), "-t", f"{dur:.3f}", "-i", badge)
                g.append(f"[{bi}:v]format=rgba[bd{i}];[{last}][bd{i}]overlay={BADGE_X}:{BADGE_Y}:shortest=1[b{i}]")
                last = f"b{i}"
            subs = c.get("subs", [])
            for k, s in enumerate(subs):
                ta = s[0]
                tb = subs[k + 1][0] if k + 1 < len(subs) else dur
                if trans and i > 0 and k == 0:  # 앞 클립 자막이 사라진 뒤(디졸브 끝)에 첫 자막
                    ta = max(ta, trans)
                # 클립의 마지막 자막(과 카드)은 디졸브 동안 같이 사라짐
                fo = (f",fade=t=out:st={tb - ta - trans:.3f}:d={trans}:alpha=1"
                      if trans and k + 1 == len(subs) and tb - ta > trans else "")
                pop = os.path.join(asset_dir, f"pop_{i}_{k}.png")
                if len(s) > 2 and os.path.exists(pop):  # 선수 소개: 자막 위에 그 선수 카드
                    pi = add("-loop", "1", "-framerate", str(fps), "-t", f"{tb - ta:.3f}", "-i", pop)
                    g.append(f"[{pi}:v]format=rgba{fo},setpts=PTS+{ta:.3f}/TB[pp{i}_{k}];"
                             f"[{last}][pp{i}_{k}]overlay=0:0:eof_action=pass[q{i}_{k}]")
                    last = f"q{i}_{k}"
                si = add("-loop", "1", "-framerate", str(fps), "-t", f"{tb - ta:.3f}", "-i",
                         os.path.join(asset_dir, f"sub_{i}_{k}.png"))
                g.append(f"[{si}:v]format=rgba{fo},setpts=PTS+{ta:.3f}/TB[sb{i}_{k}];"
                         f"[{last}][sb{i}_{k}]overlay=0:{SUB_Y}:eof_action=pass[u{i}_{k}]")
                last = f"u{i}_{k}"
            g.append(f"[{last}]format=yuv420p,setsar=1[clip]")
            cscript = os.path.join(tmp, f"clip{i}_graph.txt")
            open(cscript, "w", encoding="utf-8").write(";\n".join(g))
            cfile = os.path.join(tmp, f"clip{i}.mp4")
            sh(*inputs, "-filter_complex_script", cscript, "-map", "[clip]", "-c:v", "libx264", "-preset", "fast",
               "-crf", "10", "-pix_fmt", "yuv420p", "-r", str(fps), "-t", f"{dur:.3f}", cfile)
            inputs, g = main_inputs, main_g
            ci = add("-i", cfile)
            g.append(f"[{ci}:v]settb=1/{fps},setsar=1[e{i}]")
            cat += f"[e{i}]"
            labs.append(f"e{i}")
            durs.append(dur)
            starts.append(off)
            kicks.append(off + c["kick"] - st)
            off += dur - trans  # 다음 클립은 trans초 겹쳐서 시작
            continue
        vi = add("-ss", f"{st:.3f}", "-t", f"{dur:.3f}", "-i", src)
        g.append(
            f"[{vi}:v]setpts=PTS-STARTPTS,fps=30,crop={CROP_W}:{CROP_H}:{c['crop_x']}:0,"
            f"scale={VW}:{VH}:flags=lanczos,setsar=1[f{i}];"
            f"color=c=0x0a0a0a:s={W}x{H}:r=30:d={dur:.3f}[bk{i}];"
            f"[bk{i}][f{i}]overlay=0:{VY}:shortest=1[v{i}]")
        cap = os.path.join(asset_dir, f"cap_{i}.png")
        if cfg.get("captions") and os.path.exists(cap):
            # 선수 이름 자막: 0.2초 동안 아래에서 살짝 올라오며 나타남 (첫 클립은 후킹 문구가 사라진 뒤)
            cs = hook["seconds"] if (hook and i == 0) else 0.0
            ci = add("-loop", "1", "-framerate", "30", "-t", f"{dur:.3f}", "-i", cap)
            g.append(
                f"[{ci}:v]format=rgba,fade=t=in:st={cs}:d=0.2:alpha=1[c{i}];"
                f"[v{i}][c{i}]overlay=x=0:y='if(lt(t,{cs}),24,if(lt(t,{cs + 0.2}),24*(1-(t-{cs})/0.2),0))'"
                f":eval=frame:shortest=1[w{i}]")
            cat += f"[w{i}]"
        else:
            cat += f"[v{i}]"
        kicks.append(off + c["kick"] - st)
        off += dur

    # 2) 영상: 이어 붙이고 자막 얹기
    off += trans  # 마지막 클립은 뒤에 겹치는 클립이 없음
    title_png = os.path.join(asset_dir, "title_full.png") if full else a.title
    ti = add("-loop", "1", "-framerate", str(fps), "-i", title_png)
    if trans:  # 클립 사이 디졸브
        prev, acc = labs[0], durs[0]
        for i in range(1, n):
            g.append(f"[{prev}][{labs[i]}]xfade=transition=fade:duration={trans}:offset={acc - trans:.3f}[x{i}]")
            prev, acc = f"x{i}", acc + durs[i] - trans
        g.append(f"[{prev}]null[vc]")
    else:
        g.append(f"{cat}concat=n={n}:v=1:a=0[vc]")
    g.append(f"[{ti}:v]format=rgba[tt];[vc][tt]overlay=0:0:shortest=1[vt]")
    last = "vt"
    hook_png = os.path.join(asset_dir, "hook.png")
    if hook and os.path.exists(hook_png) and not full:  # 후킹 문구: 첫 프레임부터 보이고 마지막 0.3초에 사라짐
        hs = hook["seconds"]
        hi = add("-loop", "1", "-framerate", "30", "-t", f"{hs}", "-i", hook_png)
        g.append(f"[{hi}:v]format=rgba,fade=t=out:st={hs - 0.3:.2f}:d=0.3:alpha=1[hk];"
                 f"[vt][hk]overlay=0:0:eof_action=pass[vh]")
        last = "vh"
    intro_png = os.path.join(asset_dir, "intro.png")
    if full and cfg.get("intro_frame") and os.path.exists(intro_png):  # 첫 프레임 썸네일
        ii = add("-loop", "1", "-framerate", str(fps), "-t", f"{INTRO_SEC}", "-i", intro_png)
        g.append(f"[{ii}:v]format=rgba[itr];[{last}][itr]overlay=0:0:eof_action=pass[vin]")
        last = "vin"
    outro = cfg.get("outro")
    outro_img = os.path.join(a.clips_dir, outro["image"]) if outro else None
    if outro and not os.path.exists(outro_img):
        print(f"(마지막 장면 사진 {outro_img} 이 없어 마지막 장면은 빼고 만듭니다)")
        outro = None
    if not outro:
        g.append(f"[{last}]format=yuv420p[vout]")
    else:
        # 마지막 강조 장면: 스쿼드 사진(폭 1080, y=600) 고정, 위에 강조 자막
        sec = outro["seconds"]
        oi = add("-loop", "1", "-framerate", str(fps), "-t", f"{sec}", "-i", outro_img)
        sharpen = ",unsharp=5:5:0.7:5:5:0" if img_width(outro_img) < W else ""  # 작은 사진을 키울 때만 살짝 선명하게
        g.append(f"[{last}]format=yuv420p,setsar=1[vmain]")
        if full:  # 스쿼드 사진을 제목 바 아래 가운데에, 제목 바는 그대로
            t2 = add("-loop", "1", "-framerate", str(fps), "-t", f"{sec}", "-i", title_png)
            g.append(f"[{oi}:v]scale=1080:-2:flags=lanczos{sharpen},format=rgba,"
                     f"fade=t=in:st=0:d=0.2:alpha=1,setsar=1[img]")
            g.append(f"color=c=black:s={W}x{H}:r={fps}:d={sec}[obk]")
            g.append(f"[obk][img]overlay=0:'{BAND_H}+(H-{BAND_H}-h)/2':shortest=1[o1]")
            g.append(f"[{t2}:v]format=rgba[tt2];[o1][tt2]overlay=0:0:shortest=1,format=yuv420p,setsar=1[vout2]")
        else:
            oti = add("-loop", "1", "-framerate", "30", "-t", f"{sec}", "-i", os.path.join(asset_dir, "outro_text.png"))
            g.append(f"[{oi}:v]scale=1080:-2:flags=lanczos{sharpen},setsar=1[img]")
            g.append(f"color=c=0x0a0a0a:s={W}x{H}:r=30:d={sec}[obk]")
            g.append(f"[obk][img]overlay=0:600:shortest=1[o1]")
            g.append(f"[{oti}:v]format=rgba[otxt];[o1][otxt]overlay=0:0:shortest=1,"
                     f"fade=t=in:st=0:d=0.2,format=yuv420p,setsar=1[vout2]")
        g.append("[vmain][vout2]concat=n=2:v=1:a=0[vout]")
        off += sec
    script = os.path.join(tmp, "video_graph.txt")
    open(script, "w", encoding="utf-8").write(";\n".join(g))
    video = os.path.join(tmp, "video.mp4")
    sh(*inputs, "-filter_complex_script", script, "-map", "[vout]",
       "-c:v", "libx264", "-preset", "medium", "-crf", "15" if full else "18", "-pix_fmt", "yuv420p",
       "-r", str(fps), video)

    # 3) 소리: 게임 소리 이어 붙여 라우드니스 맞추고, 슈팅 순간 효과음(+배경음악) 섞기
    if outro:  # 마지막 장면 동안 게임 소리는 무음
        sil = os.path.join(tmp, "outro_silence.wav")
        sh("-f", "lavfi", "-t", f"{outro['seconds']}", "-i", "anullsrc=r=48000:cl=stereo", "-c:a", "pcm_s16le", sil)
        wavs.append(sil)
    game = os.path.join(tmp, "game.wav")
    if trans:  # 영상 디졸브와 같은 길이로 소리도 크로스페이드
        fin, fg, prev = [], [], "0:a"
        for w in wavs:
            fin += ["-i", w]
        for j in range(1, n):
            fg.append(f"[{prev}][{j}:a]acrossfade=d={trans}:c1=tri:c2=tri[ac{j}]")
            prev = f"ac{j}"
        if len(wavs) > n:  # 마지막 장면 무음
            fg.append(f"[{prev}][{n}:a]concat=n=2:v=0:a=1[acat]")
            prev = "acat"
        fg.append(f"[{prev}]loudnorm=I={GAME_LUFS}:TP=-2,aresample=48000[ag]")
        sh(*fin, "-filter_complex", ";".join(fg), "-map", "[ag]", game)
    else:
        lst = os.path.join(tmp, "list.txt")
        open(lst, "w", encoding="utf-8").write("".join(f"file '{w}'\n" for w in wavs))
        sh("-f", "concat", "-safe", "0", "-i", lst, "-af", f"loudnorm=I={GAME_LUFS}:TP=-2", "-ar", "48000", game)
    # 내레이션(make_voice.py가 만든 voice_<i>.mp3)이 있으면 게임 소리·효과음·브금은 그 밑으로 낮춤
    voices = [(i, os.path.join(asset_dir, f"voice_{i}.mp3")) for i in range(len(starts))] if full else []
    voices = [(i, p) for i, p in voices if os.path.exists(p)]
    vc = cfg.get("voice", {})
    duck = vc.get("game_volume", 0.45) if voices else 1.0
    ainputs, ag, mix = ["-i", game], [f"[0:a]volume={duck}[gm]"], "[gm]"
    for j, k in enumerate(kicks):
        d = max(0, int((k - SFX_LEAD) * 1000))
        ainputs += ["-i", a.sfx]
        ag.append(f"[{j + 1}:a]adelay={d}|{d},volume={0.9 * duck:.3f}[s{j}]")
        mix += f"[s{j}]"
    bgm = cfg.get("bgm")
    if bgm:  # 배경음악: 처음부터 끝까지 작게 깔고, 마지막 1초 페이드아웃
        bv = bgm.get("volume", 0.25) * (vc.get("bgm_scale", 0.6) if voices else 1.0)
        ainputs += ["-stream_loop", "-1", "-i", os.path.join(HERE, bgm["file"])]
        ag.append(f"[{len(kicks) + 1}:a]atrim=0:{off:.3f},aresample=48000,aformat=channel_layouts=stereo,"
                  f"loudnorm=I={GAME_LUFS}:TP=-2,volume={bv:.3f},"
                  f"afade=t=out:st={off - 1:.3f}:d=1[bgm]")
        mix += "[bgm]"
    base_in = len(kicks) + 1 + (1 if bgm else 0)
    for j, (i, p) in enumerate(voices):  # 클립 시작(디졸브 끝) + 0.12초에 말 시작
        ms = int((starts[i] + VOICE_LEAD) * 1000)
        ainputs += ["-i", p]
        ag.append(f"[{base_in + j}:a]aresample=48000,aformat=channel_layouts=stereo,"
                  f"loudnorm=I=-13:TP=-2,aresample=48000,adelay={ms}|{ms}[vo{j}]")
        mix += f"[vo{j}]"
    n_in = base_in + len(voices)
    audio = os.path.join(tmp, "audio.m4a")
    if mastered:
        ag.append(f"{mix}amix=inputs={n_in}:normalize=0:duration=first[aout]")
        mixwav = os.path.join(tmp, "mix.wav")
        sh(*ainputs, "-filter_complex", ";".join(ag), "-map", "[aout]", "-c:a", "pcm_f32le", mixwav)
        got, peak = master(mixwav, audio, cfg["master_lufs"])
        print(f"음량: {got:.1f} LUFS, 트루피크 {peak:.1f} dBTP")
    else:
        ag.append(f"{mix}amix=inputs={n_in}:normalize=0:duration=first,alimiter=limit=0.9[aout]")
        sh(*ainputs, "-filter_complex", ";".join(ag), "-map", "[aout]", "-c:a", "aac", "-b:a", "192k", audio)

    # 4) 합치기
    sh("-i", video, "-i", audio, "-map", "0:v", "-map", "1:a", "-c", "copy", "-movflags", "+faststart", a.out)
    print(f"done: {a.out} ({off:.1f}s)")
    for c, k in zip(cfg["clips"], kicks):
        print(f"  {c['scorer']}: 슈팅 {k:.2f}s")


if __name__ == "__main__":
    sys.exit(main())
