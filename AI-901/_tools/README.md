# Notion → Markdown 추출 스크립트

공개 Notion 페이지(`dog-daughter-ac1.notion.site`)를 다시 받아 이 폴더를 갱신할 때 사용합니다.
빈 작업 폴더에서 아래 순서로 실행합니다. Python 3 표준 라이브러리와 `curl`만 필요합니다.

1. `python3 crawl.py 57ba6598-e25a-8377-abd6-01c2088be84c` – 페이지 트리 수집 → `notion/raw/blocks.json`
2. `python3 fill.py` – 접힌 토글 등 빠진 블록을 채움
3. (선택) 문제은행 DB를 `queryCollection` API로 받아 `notion/raw/collection.json`에 저장
4. `python3 dl.py` – 첨부 이미지·파일 다운로드 (`file.notion.com` 접근 필요) → `notion/assets_map.json`
5. `python3 render_md.py <출력폴더>` – Markdown으로 변환
6. `python3 redact.py <출력폴더>` – 실습 계정·비밀번호 가리기 (**공개 저장소에 올리기 전 반드시 실행**)

`render_md.py`를 실행하기 전에 `assets_map.json`에서 PDF 항목을 지워야 공식 교재 PDF가 링크되지 않습니다.
