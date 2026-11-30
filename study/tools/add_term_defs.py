"""필기 속 '#개념어'에 쉬운 뜻을 붙인다 (CLAUDE.md '용어 뜻 필수' 규칙).
이미 '개념어 =' 형태로 뜻이 붙어 있으면 건너뛴다. 사용법: python3 study/tools/add_term_defs.py 파일...
"""
import re, sys
G = {
 '의인화':'사람 아닌 것을 사람처럼 표현', '영탄법':'감탄하는 말투(~도다·~하노라)로 감정을 강하게 드러냄',
 '설의법':'답이 뻔한 것을 질문으로 물어 강조', '설의':'답이 뻔한 것을 질문으로 물어 강조',
 '반복법':'같은 말을 되풀이해 강조', '반복':'같은 말을 되풀이해 강조', '과장법':'실제보다 크게 부풀려 표현',
 '희화화':'우스꽝스럽게 그려 웃음을 줌', '후렴구':'각 수(연) 끝에 되풀이되는 구절', '형상화':'눈에 보이듯 구체적으로 표현',
 '직유':"'~처럼·~같이'로 빗댐", '비유':'다른 것에 빗대어 표현', '중의적':'한 말에 뜻이 두 가지', '점층':'점점 크게·강하게',
 '자조적':'스스로를 비웃는', '유추':'비슷한 것에 빗대어 미루어 생각함', '열거':'비슷한 것을 죽 늘어놓음',
 '연군지정':'임금을 그리워하고 섬기는 마음', '안분지족':'제 분수를 알고 만족함', '문답법':'묻고 답하는 형식',
 '대비':'반대되는 것을 맞세움', '대구법':'비슷한 짜임의 구절을 짝지음', '대구':'비슷한 짜임의 구절을 짝지음',
 '감정 이입':'내 감정을 대상에 옮겨 담음', '경어체':'높임말(~습니다) 말투', '강호가도':'자연의 즐거움 + 임금 은혜 찬양',
 '가사':'4음보로 길게 이어지는 조선 시가', '고사':'옛이야기 속 인물·사건', '시각적 이미지':'눈으로 보는 듯한 이미지',
 '반어적':'겉말과 속뜻이 반대', '감탄형 어미':'~구나·~도다 같은 감탄 끝말', '추상적':'눈에 보이지 않는 생각·개념',
 '은사':'숨어 사는 선비', '시경':'중국의 옛 시집', '청자 호명':'듣는 이를 불러 말함', '일상적 소재':'생활 속 물건·일',
 '현재형':'지금 일어나는 일처럼 씀', '가정적 상황':"'만약 ~라면' 하고 꾸민 상황", '말을 건네는 방식':'듣는 이에게 직접 말하듯 씀',
 '유교적 충의 사상':'임금께 충성하는 유교 사상', '대화':'인물끼리 말을 주고받음',
}
terms = sorted(G, key=len, reverse=True)
def fix_text(t):
    for term in terms:
        def rep(m):
            after = t[m.end():m.end()+8]
            if re.match(r'\s*(\(|=|법)', after): return m.group(0)        # 이미 뜻이 있거나 더 긴 말의 일부
            if re.search(re.escape(term) + r'\s*=', t): return m.group(0)
            return m.group(0) + f'({G[term]})'
        t = re.sub('#' + re.escape(term) + r'(?![가-힣])', rep, t)
    return t
for path in sys.argv[1:]:
    s = open(path).read()
    # 필기 span 안쪽 텍스트와 data-o 속성만 고친다
    s2 = re.sub(r'(<span class="[^"]*\bn\b[^"]*"[^>]*>)(.*?)(</span>)', lambda m: m.group(1) + fix_text(m.group(2)) + m.group(3), s)
    # 글자 위 필기(data-o)는 좁아서 뜻을 거기 넣지 않고, 바로 뒤에 줄 끝 필기로 붙인다
    def ov(m):
        found = [t for t in terms if ('#' + t) in m.group(2)]
        found = [t for t in found if not any(t != u and t in u for u in found)]
        if not found: return m.group(0)
        return m.group(0) + ''.join(f'<span class="n c-g def">{t} = {G[t]}</span>' for t in found)
    s2 = re.sub(r'(<span class="[^"]*\bov\b[^"]*" data-o=")([^"]*)(">[^<]*</span>)', ov, s2)
    if s2 != s:
        open(path, 'w').write(s2); print('updated', path, s2.count('(') - s.count('('))
