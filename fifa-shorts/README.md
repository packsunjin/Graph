# FC 온라인 골 클립 → 유튜브 쇼츠

Medal로 녹화한 FC 온라인 골 클립 여러 개를 세로 쇼츠(1080×1920) 한 편으로 만드는 스크립트입니다.
FFmpeg와 Python(Pillow)만 씁니다.

## 결과물 모양

- 클립마다 **슈팅 3.5초 전 ~ 골 1.3초 뒤**만 잘라 `clips.json` 순서대로 이어 붙임 (골이 들어가기 전에 다음 클립으로 넘어가지 않음)
- 원본(1738×720 울트라와이드)에서 **골대 쪽 960×720**만 잘라 1080×810으로 키워 검은 배경 가운데에 배치
- 위쪽 자막: 연두색 라벨 + 큰 흰 글씨 (Pretendard)
- 소리: 게임 소리 그대로(라우드니스 -16 LUFS) + **발이 공에 닿는 순간 "휙 → 쿵" 효과음**
- 마지막 2.5초: 스쿼드 사진 + 강조 자막 (사진 파일이 없으면 자동으로 빠짐)

## 준비물

```bash
# FFmpeg, Python 3, Pillow, numpy
pip install pillow numpy
# 폰트 (이 폴더에서)
npm pack pretendard@1.3.9 && tar xzf pretendard-1.3.9.tgz
```

## 순서

1. **클립 받기**: `clips/` 폴더에 영상과 마지막 장면 사진(`squad.png`)을 넣습니다.
   구글 드라이브 공유 링크면 `clips.json`의 `drive_id`로 받을 수 있습니다.
   ```bash
   mkdir -p clips && python3 - <<'EOF'
   import json, subprocess
   for c in json.load(open("clips.json", encoding="utf-8"))["clips"]:
       subprocess.run(["curl", "-sSL", "-o", f"clips/{c['file']}",
           f"https://drive.usercontent.google.com/download?id={c['drive_id']}&export=download&confirm=t"], check=True)
   EOF
   ```
2. **골/슈팅 시점 찾기**: `python3 find_goals.py clips/*.mp4`
   - 골 = 왼쪽 위 스코어가 바뀌는 순간 (0.1초 단위)
   - 슈팅 = 소리 피크 후보. 실제 발이 공에 닿는 순간은 보통 이보다 0.05~0.12초 빠르니,
     0.05초 간격 프레임을 직접 보고 정해서 `clips.json`의 `kick`에 적습니다.
   - `crop_x`: 골대가 화면 안에 들어오게 잘라낼 왼쪽 x (0~778). 골대가 오른쪽이면 480~520, 왼쪽이면 150 정도.
3. **자막·효과음 만들기**: `python3 make_assets.py` → `build/title.png`, `build/outro_text.png`, `build/sfx_kick.wav`
4. **영상 만들기**: `python3 make_short.py` → `build/short.mp4`

## clips.json

| 항목 | 뜻 |
|---|---|
| `title.tag` / `title.main` | 위쪽 연두색 라벨 / 큰 글씨 |
| `pre` / `tail` | 슈팅 전 / 골 뒤에 남길 초 |
| `clips[].kick` | 발이 공에 닿는 시점(초, 원본 기준) — 효과음이 여기에 들어감 |
| `clips[].goal` | 스코어가 바뀌는 시점(초) |
| `clips[].crop_x` | 잘라낼 영역의 왼쪽 x |
| `outro` | 마지막 장면: 사진 파일, 길이(초), 라벨, 큰 글씨(`\n` 줄바꿈) |

순서를 바꾸려면 `clips` 배열 순서를 바꾸면 됩니다. (지금은 홀란 골 5개 → 나머지 3개)

### 추가 옵션 (설정에 넣었을 때만 동작, `clips_new.json` 참고)

| 항목 | 뜻 |
|---|---|
| 글자 안 `{...}` | 그 부분만 연두색 (예: `"{3억} 가성비 맨유"`). `title.tag`를 `""`로 두면 라벨 없이 큰 글씨만 |
| `hook.text` / `hook.seconds` | 첫 몇 초 동안 영상 가운데 반투명 띠 위에 띄우는 한 줄 문구 |
| `captions: true` | 클립마다 영상 바로 아래 `GOAL n/N` 라벨 + `clips[].scorer` 이름 (첫 클립은 후킹 문구가 사라진 뒤) |
| `clips[].start` / `end` | 이 클립은 그 구간을 그대로 씀 (풀영상) |
| `audio_track` | 쓸 오디오 트랙. 새 Medal 클립은 0번=게임+마이크, **1번=게임 소리만**, 4번=마이크 |
| `audio_offset` | 녹화된 게임 소리가 화면보다 늦은 만큼(초) 당겨 맞춤. 12/3 클립은 0.13초 |
| `bgm.file` / `bgm.volume` | 배경음악을 게임 소리 뒤에 작게 깔고 마지막 1초 페이드아웃 |
| `master_lufs` | 최종 음량 (유튜브 기준 -14). 최종 AAC의 트루피크가 -1 dBTP를 넘지 않게 리미터 조절 |

### 꽉 찬 세로 화면 스타일 (`"layout": "full"`, `clips_new.json` 참고)

게임 화면을 세로 1080×1920에 꽉 채우고(60fps) 공을 따라 좌우로 움직입니다.
위쪽 반투명 띠 + 검은 제목 상자, 왼쪽 위 선수 배지, 가운데 큰 자막이 들어갑니다.

| 항목 | 뜻 |
|---|---|
| `layout: "full"` | 이 스타일 사용. 없으면 위의 기존 스타일 |
| `title.main` | 제목 상자 글씨. `{...}` 부분은 민트색 |
| `players` | `"선수 이름": {"label": 배지 아래 이름, "card": [x0, y0, x1, y1]}` — 스쿼드 사진에서 그 선수 카드 위치(px) |
| `players_image` | 배지 카드를 잘라낼 사진 (없으면 `outro.image`) |
| `clips[].track` | `[[원본 시각(초), 공의 x(px)], ...]` — 화면이 이 점들을 부드럽게 따라감. 같은 시각을 두 번 적으면 그 순간 카메라가 바뀐 것(따로 부드럽게 함). 없으면 `crop_x` 가운데 고정 |
| `clips[].subs` | `[[클립 안 시각(초), "자막"], ...]` — 다음 자막(또는 클립 끝)까지 보이고 바로 바뀜 |
| `transition` | 클립 사이 디졸브 길이(초, 예: 0.12). 소리도 같이 크로스페이드, 클립 마지막 자막은 같이 사라짐 |
| `intro_frame` | `true`면 첫 0.05초에 썸네일(가운데 제목 + `outro.image` 사진) |
| `badge_cutout` / `badge_width` | 배지 카드를 배경 없이 카드 모양대로 잘라냄 / 배지 크기(카드 높이 = 폭×1.4로 모든 카드 같은 높이) |
| `clips[].say` | 내레이션 대본. `|`는 자막이 끊기는 곳 (예: `"중원은 맥토미니와 베론, | 최전방은 즐라탄과 셰슈코,"`) |
| `clips[].cards` | `true`면 자막에 선수 `label`이 처음 나올 때 그 선수 카드(들)를 자막 위에 띄움. 한 자막에 두 명이면 나란히 |
| `voice` | `name`(edge-tts 목소리, 기본 `ko-KR-InJoonNeural` 남자), `rate`(말 속도 %, 클립보다 길면 +20%까지 자동으로 올림), `game_volume`/`bgm_scale`(목소리 나올 때 게임 소리·브금 크기) |

#### 지금 방향 (3억 가성비 맨유, `clips_new.json`)

레퍼런스 쇼츠(팀컬러 랭킹 영상)처럼 만든다.

- **순서**: 첫 클립에서 스쿼드 소개 → 같은 선수 골끼리 묶어서 (베론 3골 → 즐라탄 3골 → 셰슈코 3골)
- **내레이션**: 남자 TTS가 처음부터 끝까지 이어지는 이야기로 읽고, 자막은 읽는 시각에 맞춰 말 덩어리로 나옴
  - 첫 클립: 포지션별로 소개 ("중원은 맥토미니와 베론, 최전방은 즐라탄과 셰슈코, 측면엔 베컴까지") + 카드 띄우기
  - 골 설명은 화면으로 확인한 것만 ("아크로바틱 골"처럼). 안 한 슛(중거리 등)·실축처럼 들리는 말은 쓰지 않기
  - 같은 선수를 두 번 소개하지 않기. "두 번째 골" 같은 숫자 세기 대신 골 자체를 묘사
- **화면**: 공 따라가는 꽉 찬 세로 화면, 제목 바, 왼쪽 위 득점자 카드 배지, 클립 사이 0.12초 디졸브, 첫 프레임 썸네일
- 영상·클립·음성 파일은 GitHub에 올리지 않음 (`.gitignore`)

```bash
pip install edge-tts   # 대본이 Microsoft 온라인 음성 서비스로 보내져 목소리가 만들어짐
python3 make_voice.py  --config clips_new.json --out-dir build_v8                       # voice_<i>.mp3 + subs 다시 씀
python3 make_assets.py --config clips_new.json --out-dir build_v8 --clips-dir clips_new
python3 make_short.py  --config clips_new.json --clips-dir clips_new --title build_v8/title.png --sfx build_v8/sfx_kick.wav --out build_v8/short.mp4
```

`make_short.py`는 full 레이아웃에서 클립마다 따로 그려(`tmp/clip<i>.mp4`) 디졸브로 잇는다.
클립 10개와 그림 수십 장을 한 FFmpeg 그래프에 넣으면 순서에 따라 멈추는 문제가 있었다.

`kick`은 화면에서 발이 공에 닿는 순간입니다. 12/3 클립은 게임 소리가 0.13초 늦게 녹음돼 있어서,
소리 피크 시점에서 0.13초를 빼면 거의 정확합니다.

배경음악 "Monkeys Spinning Monkeys"(Kevin MacLeod, incompetech.com)는 CC BY 4.0이라 영상 설명란에 출처를 적어야 합니다.
