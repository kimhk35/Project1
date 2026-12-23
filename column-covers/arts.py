"""표지 일러스트 모음

칼럼마다 art_<이름>(theme) 함수 하나를 두고 600x420 viewBox SVG 문자열을 돌려준다
theme 키는 bg ink acc acc2 mute dark
새 칼럼 표지를 만들 때 이 파일 끝에 함수를 추가한다
"""
import math

def art_prologue(c):
    # dot lattice: explicit structure (solid) vs implicit (faint)
    cols, rows = 9, 7
    sx, sy, ox, oy = 62, 62, 40, 30
    pts = {(i, j): (ox + i * sx, oy + j * sy) for i in range(cols) for j in range(rows)}
    explicit = [(2,1),(4,1),(3,2),(5,2),(2,3),(4,3),(6,3),(3,4),(5,4),(4,5)]
    edges = [((2,1),(3,2)),((4,1),(3,2)),((4,1),(5,2)),((3,2),(2,3)),((3,2),(4,3)),
             ((5,2),(4,3)),((5,2),(6,3)),((2,3),(3,4)),((4,3),(3,4)),((4,3),(5,4)),
             ((6,3),(5,4)),((3,4),(4,5)),((5,4),(4,5)),((2,1),(4,1))]
    s = []
    # faint implicit haze
    for (i, j), (x, y) in pts.items():
        if (i, j) not in explicit:
            s.append(f'<circle cx="{x}" cy="{y}" r="3" fill="{c["ink"]}" opacity=".16"/>')
    s.append(f'<path d="M70 360 C 160 300, 220 420, 330 350 S 500 300, 560 380" fill="none" stroke="{c["ink"]}" stroke-width="1.2" stroke-dasharray="3 6" opacity=".35"/>')
    s.append(f'<path d="M60 80 C 150 20, 260 120, 360 60 S 520 30, 560 90" fill="none" stroke="{c["ink"]}" stroke-width="1.2" stroke-dasharray="3 6" opacity=".35"/>')
    for a, b in edges:
        (x1, y1), (x2, y2) = pts[a], pts[b]
        s.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c["ink"]}" stroke-width="2.2"/>')
    for p in explicit:
        x, y = pts[p]
        hl = p == (4, 3)
        s.append(f'<circle cx="{x}" cy="{y}" r="{15 if hl else 9}" fill="{c["acc"] if hl else c["bg"]}" stroke="{c["ink"]}" stroke-width="2.2"/>')
    x, y = pts[(4, 3)]
    s.append(f'<circle cx="{x}" cy="{y}" r="30" fill="none" stroke="{c["acc"]}" stroke-width="1.5" stroke-dasharray="2 5"/>')
    for (p, t, dx, dy) in [((2,1),'개체',-18,-22),((6,3),'관계',20,6),((4,5),'제약',20,8),((4,3),'검증',38,6)]:
        px, py = pts[p]
        s.append(f'<text x="{px+dx}" y="{py+dy}" class="lbl" fill="{c["acc"] if t=="검증" else c["ink"]}" text-anchor="{"end" if dx<0 else "start"}">{t}</text>')
    s.append(f'<text x="560" y="410" class="lbl" fill="{c["ink"]}" opacity=".55" text-anchor="end">implicit → explicit</text>')
    return '<svg viewBox="0 0 600 420">' + ''.join(s) + '</svg>'


def art_screen(c):
    ink, acc, bg = c['ink'], c['acc'], c['bg']
    s = []
    # screen
    s.append(f'<rect x="230" y="40" width="330" height="230" rx="18" fill="{ink}"/>')
    s.append(f'<rect x="246" y="56" width="298" height="198" rx="8" fill="{acc}" opacity=".95"/>')
    for k in range(6):
        w = [200, 150, 230, 120, 180, 90][k]
        s.append(f'<rect x="270" y="{78+k*14}" width="{w}" height="5" rx="2.5" fill="{bg}" opacity=".35"/>')
    s.append(f'<text x="270" y="220" font-family="Playfair Display" font-weight="900" font-size="64" fill="{bg}">x = 3</text>')
    s.append(f'<path d="M478 188 l18 20 l36 -44" fill="none" stroke="{bg}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>')
    s.append(f'<rect x="370" y="270" width="50" height="34" fill="{ink}"/><rect x="330" y="302" width="130" height="10" rx="5" fill="{ink}"/>')
    # speech bubble 왜
    s.append(f'<path d="M40 90 h140 a22 22 0 0 1 22 22 v70 a22 22 0 0 1 -22 22 h-80 l-30 30 v-30 h-30 a22 22 0 0 1 -22 -22 v-70 a22 22 0 0 1 22 -22z" fill="{bg}" stroke="{ink}" stroke-width="3"/>')
    s.append(f'<text x="110" y="172" font-family="Noto Serif KR" font-weight="900" font-size="64" fill="{ink}" text-anchor="middle">왜?</text>')
    # glance arrows
    s.append(f'<path d="M120 300 C 170 380, 330 390, 420 330" fill="none" stroke="{ink}" stroke-width="2" stroke-dasharray="6 7"/>')
    s.append(f'<path d="M412 322 l14 6 l-6 14" fill="none" stroke="{ink}" stroke-width="2"/>')
    s.append(f'<path d="M150 250 C 200 290, 260 260, 300 280" fill="none" stroke="{c["acc2"]}" stroke-width="3"/>')
    s.append(f'<path d="M290 270 l12 10 l-14 6" fill="none" stroke="{c["acc2"]}" stroke-width="3" stroke-linejoin="round"/>')
    s.append(f'<circle cx="120" cy="300" r="7" fill="{ink}"/>')
    s.append(f'<text x="136" y="398" class="lbl" fill="{ink}">두 번째로 화면을 보는 동작</text>')
    return '<svg viewBox="0 0 600 420">' + ''.join(s) + '</svg>'


def art_ontology(c):
    ink, acc, bg, a2 = c['ink'], c['acc'], c['bg'], c['acc2']
    nodes = {'개념': (300, 205, 48), '정의': (120, 90, 34), '관계': (480, 85, 34),
             '예시': (110, 330, 30), '제약': (490, 330, 34), '성질': (300, 45, 24), '반례': (300, 380, 24)}
    edges = [('개념','정의','is-defined-by'),('개념','관계','relates-to'),('개념','예시','instance-of'),
             ('개념','제약','constrained-by'),('정의','성질','has'),('관계','성질',''),('예시','반례','vs'),('제약','반례','')]
    s = []
    s.append(f'<circle cx="300" cy="205" r="180" fill="none" stroke="{ink}" stroke-width="1" stroke-dasharray="2 6" opacity=".4"/>')
    for a, b, t in edges:
        x1, y1, _ = nodes[a]; x2, y2, _ = nodes[b]
        s.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{ink}" stroke-width="2"/>')
        if t:
            mx, my = (x1+x2)/2, (y1+y2)/2
            w = len(t)*7.2+14
            s.append(f'<rect x="{mx-w/2}" y="{my-11}" width="{w}" height="22" rx="11" fill="{bg}" stroke="{ink}" stroke-width="1.2"/>')
            s.append(f'<text x="{mx}" y="{my+4.5}" class="mono" fill="{ink}" text-anchor="middle">{t}</text>')
    for n, (x, y, r) in nodes.items():
        main = n == '개념'
        fill = acc if main else (a2 if n in ('제약',) else bg)
        tc = bg if main or n == '제약' else ink
        s.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{ink}" stroke-width="2.4"/>')
        fs = 22 if main else (16 if r > 26 else 13)
        s.append(f'<text x="{x}" y="{y+fs*0.36}" font-family="Noto Serif KR" font-weight="900" font-size="{fs}" fill="{tc}" text-anchor="middle">{n}</text>')
    return '<svg viewBox="0 0 600 420">' + ''.join(s) + '</svg>'


def art_split(c):
    ink, acc, bg, a2 = c['ink'], c['acc'], c['bg'], c['acc2']
    s = []
    # left: agent grid
    for i in range(5):
        for j in range(6):
            x, y = 50 + i*48, 50 + j*56
            s.append(f'<rect x="{x-5}" y="{y-5}" width="10" height="10" fill="{ink}"/>')
            if i < 4:
                s.append(f'<line x1="{x+5}" y1="{y}" x2="{x+43}" y2="{y}" stroke="{ink}" stroke-width="1.4"/>')
            if j < 5:
                s.append(f'<line x1="{x}" y1="{y+5}" x2="{x}" y2="{y+51}" stroke="{ink}" stroke-width="1.4"/>')
    s.append(f'<rect x="133" y="157" width="30" height="30" fill="{acc}"/>')
    # divider
    s.append(f'<line x1="300" y1="20" x2="300" y2="400" stroke="{ink}" stroke-width="2"/>')
    s.append(f'<circle cx="300" cy="210" r="30" fill="{bg}" stroke="{ink}" stroke-width="2"/>')
    s.append(f'<text x="300" y="224" font-family="Playfair Display" font-weight="900" font-size="40" fill="{ink}" text-anchor="middle">≠</text>')
    # right: organic contour lines
    for k in range(9):
        o = k*11
        s.append(f'<path d="M{340+o*0.3} {380-o} C {360+o} {300-o}, {420-o*0.5} {330-o*1.2}, {450} {250-o*0.6} S {560-o*0.4} {150+o*0.2}, {520-o*0.5} {70+o*0.6} S {400} {40+o}, {380+o*0.4} {110+o*0.8}" fill="none" stroke="{a2 if k==4 else ink}" stroke-width="{2.6 if k==4 else 1.1}" opacity="{1 if k==4 else .55}"/>')
    s.append(f'<text x="50" y="405" class="lbl" fill="{ink}">AGENT · 명세된 요건</text>')
    s.append(f'<text x="560" y="405" class="lbl" fill="{ink}" text-anchor="end">HUMAN · 몸과 상황</text>')
    return '<svg viewBox="0 0 600 420">' + ''.join(s) + '</svg>'


def art_click(c):
    ink, acc, bg = c['ink'], c['acc'], c['bg']
    s = []
    cx, cy = 250, 180
    for k, r in enumerate([40, 80, 125, 175, 230]):
        s.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{acc}" stroke-width="{3-k*0.45}" opacity="{1-k*0.17}"/>')
    # polished object with empty core (bottom right)
    s.append(f'<g transform="translate(380 230)">'
             f'<polygon points="80,0 160,45 80,90 0,45" fill="{acc}"/>'
             f'<polygon points="0,45 80,90 80,180 0,135" fill="{acc}" opacity=".7"/>'
             f'<polygon points="160,45 80,90 80,180 160,135" fill="{acc}" opacity=".45"/>'
             f'<polygon points="80,30 118,52 80,74 42,52" fill="{bg}"/>'
             f'<text x="80" y="206" class="lbl" fill="{ink}" text-anchor="middle" opacity=".7">산출물 ≠ 이해</text></g>')
    # cursor
    s.append(f'<g transform="translate({cx-8} {cy-6}) rotate(-8)"><path d="M0 0 L0 120 L30 92 L50 140 L72 130 L52 84 L92 84 Z" fill="{bg}" stroke="{ink}" stroke-width="5" stroke-linejoin="round"/></g>')
    s.append(f'<text x="40" y="70" font-family="Noto Serif KR" font-weight="900" font-size="54" fill="{ink}" transform="rotate(-8 40 70)">딸깍!</text>')
    return '<svg viewBox="0 0 600 420">' + ''.join(s) + '</svg>'


def art_fluid(c):
    s = ['<defs>'
         '<linearGradient id="g1" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7B6CFF"/><stop offset="1" stop-color="#3FD0C9"/></linearGradient>'
         '<linearGradient id="g2" x1="1" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FF7AB6"/><stop offset="1" stop-color="#7B6CFF"/></linearGradient>'
         '<filter id="bl" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="18"/></filter>'
         '</defs>']
    s.append('<path d="M120 90 C 220 10, 380 60, 430 150 S 520 330, 380 360 S 120 380, 90 280 S 40 150, 120 90Z" fill="url(#g1)" opacity=".85" filter="url(#bl)"/>')
    s.append('<path d="M330 120 C 420 60, 560 120, 540 230 S 430 380, 350 300 S 260 170, 330 120Z" fill="url(#g2)" opacity=".75" filter="url(#bl)"/>')
    for k in range(7):
        y = 70 + k*46
        s.append(f'<path d="M20 {y} C 140 {y-40+k*6}, 260 {y+40-k*4}, 380 {y-10} S 540 {y+30}, 590 {y-10}" fill="none" stroke="#EEF0FF" stroke-width="1" opacity=".35"/>')
    nodes = [(170, 170), (250, 120), (300, 210), (230, 270), (380, 250), (420, 160)]
    for a, b in [(0,1),(1,2),(0,3),(2,3),(2,4),(4,5),(1,5)]:
        (x1, y1), (x2, y2) = nodes[a], nodes[b]
        s.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#FFFFFF" stroke-width="2" opacity=".9"/>')
    for i, (x, y) in enumerate(nodes):
        s.append(f'<circle cx="{x}" cy="{y}" r="{11 if i==2 else 7}" fill="{"#FFFFFF" if i!=2 else "#0E1230"}" stroke="#FFFFFF" stroke-width="3"/>')
    s.append('<circle cx="480" cy="330" r="6" fill="none" stroke="#FFFFFF" stroke-width="2" stroke-dasharray="2 3"/>')
    s.append('<line x1="380" y1="250" x2="480" y2="330" stroke="#FFFFFF" stroke-width="1.5" stroke-dasharray="3 5" opacity=".8"/>')
    s.append('<text x="560" y="358" class="lbl" fill="#EEF0FF" opacity=".8" text-anchor="end">다음 판단에 충분한 구조</text>')
    return '<svg viewBox="0 0 600 420">' + ''.join(s) + '</svg>'


def art_elephant(c):
    ink, bg = c['ink'], c['bg']
    T, D, P = '#C8553D', '#2E5C8A', '#D99A1E'
    s = []
    dash = f'fill="none" stroke="{ink}" stroke-width="2.4" stroke-dasharray="7 7" stroke-linecap="round"'
    s.append(f'<path d="M215 128 C 250 92, 340 84, 405 94 C 470 104, 505 155, 500 215 C 497 250, 486 272, 474 284 L474 352 L436 352 L431 294 C 385 302, 325 302, 285 294 L281 352 L243 352 L239 282 C 222 270, 210 250, 206 232" {dash}/>')
    s.append(f'<path d="M215 128 C 190 100, 125 100, 110 150 C 98 192, 108 222, 124 238 C 120 278, 100 318, 82 334 C 74 342, 84 354, 94 347 C 124 324, 148 286, 158 252 C 176 256, 196 248, 206 232" {dash}/>')
    s.append(f'<path d="M186 124 C 238 112, 268 170, 250 222 C 240 250, 212 256, 196 236" {dash}/>')
    s.append(f'<path d="M500 200 C 520 210, 526 236, 518 262 l-6 12 l14 -4" {dash}/>')
    s.append(f'<circle cx="142" cy="162" r="4.5" fill="{ink}"/>')
    # three touches
    def touch(x, y, col, label, lx, ly, anchor='start'):
        return (f'<circle cx="{x}" cy="{y}" r="34" fill="{col}" opacity=".9"/>'
                f'<circle cx="{x}" cy="{y}" r="50" fill="none" stroke="{col}" stroke-width="2"/>'
                f'<text x="{lx}" y="{ly}" font-family="Noto Serif KR" font-weight="900" font-size="22" fill="{ink}" text-anchor="{anchor}">{label}</text>')
    s.append(touch(96, 322, T, '교사', 40, 405))
    s.append(touch(232, 180, D, '개발자', 205, 92, 'end'))
    s.append(touch(455, 322, P, '정부', 520, 405, 'start'))
    s.append(f'<text x="330" y="40" class="lbl" fill="{ink}" opacity=".6" text-anchor="middle">아무도 전체를 보지 않는다</text>')
    return '<svg viewBox="0 0 600 420">' + ''.join(s) + '</svg>'


def art_translate(c):
    ink, bg = c['ink'], c['bg']
    D, P, T = '#2E5C8A', '#D99A1E', '#C8553D'
    s = []
    cx, cy = 360, 210
    groups = [(D, 60, '개발의 언어', '&lt;/&gt;'), (P, 210, '정책의 언어', '§'), (T, 360, '수업의 언어', '가')]
    for col, y0, lab, glyph in groups:
        for k in range(6):
            dy = (k - 2.5) * 7
            s.append(f'<path d="M70 {y0+dy} C 190 {y0+dy}, 230 {cy+dy*0.35}, {cx-58} {cy+dy*0.35}" fill="none" stroke="{col}" stroke-width="2" opacity="{0.45+k*0.09}"/>')
        s.append(f'<circle cx="46" cy="{y0}" r="22" fill="{col}"/>')
        s.append(f'<text x="46" y="{y0+7}" font-family="JetBrains Mono" font-weight="500" font-size="{17 if glyph.startswith("&") else 21}" fill="{bg}" text-anchor="middle">{glyph}</text>')
        s.append(f'<text x="76" y="{y0-26}" class="lbl" fill="{ink}">{lab}</text>')
    # braided output
    for k, col in enumerate([D, P, T]):
        for j in range(2):
            o = (k*2 + j - 2.5) * 5
            s.append(f'<path d="M{cx+58} {cy+o*0.6} C 450 {cy+o*0.6}, 470 {cy-40+o}, 510 {cy-40+o} S 560 {cy+o}, 600 {cy+o}" fill="none" stroke="{col}" stroke-width="2.2"/>')
    # table
    s.append(f'<circle cx="{cx}" cy="{cy}" r="74" fill="none" stroke="{ink}" stroke-width="1.2" stroke-dasharray="2 5"/>')
    s.append(f'<circle cx="{cx}" cy="{cy}" r="58" fill="{ink}"/>')
    s.append(f'<text x="{cx}" y="{cy+11}" font-family="Noto Serif KR" font-weight="900" font-size="32" fill="{bg}" text-anchor="middle">번역</text>')
    for ang, col in [(-90, D), (30, P), (150, T)]:
        x = cx + 74*math.cos(math.radians(ang)); y = cy + 74*math.sin(math.radians(ang))
        s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="8" fill="{col}" stroke="{bg}" stroke-width="3"/>')
    s.append(f'<text x="600" y="{cy+48}" class="lbl" fill="{ink}" text-anchor="end">공통 언어</text>')
    s.append(f'<text x="{cx}" y="{cy+118}" class="lbl" fill="{ink}" opacity=".6" text-anchor="middle">같은 테이블에 앉는다</text>')
    return '<svg viewBox="0 0 600 420">' + ''.join(s) + '</svg>'


def art_blank(c):
    ink, acc, bg, a2 = c['ink'], c['acc'], c['bg'], c['acc2']
    s = []
    # worksheet
    s.append(f'<g transform="rotate(-4 200 150)">')
    s.append(f'<rect x="60" y="20" width="300" height="250" rx="4" fill="#FFFDF8" stroke="{ink}" stroke-width="2"/>')
    s.append(f'<text x="84" y="54" font-family="Noto Serif KR" font-weight="900" font-size="15" fill="{ink}">활동지</text>')
    for k, w in enumerate([240, 200]):
        s.append(f'<rect x="84" y="{70+k*14}" width="{w}" height="5" rx="2.5" fill="{ink}" opacity=".25"/>')
    s.append(f'<text x="84" y="124" class="lbl" fill="{ink}" style="font-size:12px">AI의 답을 비판적으로 검토하고</text>')
    s.append(f'<text x="84" y="142" class="lbl" fill="{ink}" style="font-size:12px">문제점을 적어 보시오</text>')
    s.append(f'<rect x="84" y="156" width="252" height="92" fill="none" stroke="{ink}" stroke-width="1.6" stroke-dasharray="6 5"/>')
    s.append(f'<text x="210" y="210" font-family="Playfair Display" font-style="italic" font-size="20" fill="{a2}" text-anchor="middle">(blank)</text>')
    s.append('</g>')
    # 확인 도장
    s.append(f'<g transform="rotate(10 470 120)"><circle cx="470" cy="120" r="58" fill="none" stroke="{a2}" stroke-width="3"/>'
             f'<circle cx="470" cy="120" r="49" fill="none" stroke="{a2}" stroke-width="1.2"/>'
             f'<text x="470" y="113" font-family="Noto Serif KR" font-weight="900" font-size="17" fill="{a2}" text-anchor="middle">특별한</text>'
             f'<text x="470" y="136" font-family="Noto Serif KR" font-weight="900" font-size="17" fill="{a2}" text-anchor="middle">문제 없음</text></g>')
    # timeline
    y = 340
    s.append(f'<line x1="30" y1="{y}" x2="575" y2="{y}" stroke="{ink}" stroke-width="2"/>')
    s.append(f'<path d="M565 {y-7} l12 7 l-12 7" fill="none" stroke="{ink}" stroke-width="2"/>')
    s.append(f'<rect x="170" y="{y-26}" width="16" height="52" fill="{acc}"/>')
    s.append(f'<text x="178" y="{y+48}" class="lbl" fill="{acc}" text-anchor="middle">AI 답 출력</text>')
    s.append(f'<circle cx="95" cy="{y}" r="8" fill="{bg}" stroke="{ink}" stroke-width="2"/>')
    s.append(f'<text x="95" y="{y-18}" class="lbl" style="font-size:12px" fill="{ink}" text-anchor="middle">프롬프트</text>')
    for k, t in enumerate(['의심', '출처 확인', '환각 점검', '비교', '최종 판단']):
        x = 250 + k*66
        s.append(f'<circle cx="{x}" cy="{y}" r="8" fill="{ink}"/>')
        s.append(f'<text x="{x}" y="{y-18}" class="lbl" style="font-size:12px" fill="{ink}" text-anchor="middle">{t}</text>')
    s.append(f'<path d="M236 {y+18} q0 10 10 10 h300 q10 0 10 -10" fill="none" stroke="{ink}" stroke-width="1.2"/>')
    s.append(f'<text x="396" y="{y+50}" class="lbl" fill="{ink}" text-anchor="middle">지침 전체가 사후에 몰려 있다</text>')
    return '<svg viewBox="0 0 600 420">' + ''.join(s) + '</svg>'




def art_conceptmap(c):
    # concept map: nodes all present, one link missing (판별식 ↔ 교점)
    ink, acc, bg, a2 = c['ink'], c['acc'], c['bg'], c['acc2']
    nodes = {'판별식': (100, 92, 40), '실근': (318, 112, 38), '이차방정식': (104, 300, 46),
             'y = 0': (300, 318, 36), 'x축 교점': (500, 214, 48)}
    edges = [('판별식', '실근', '부호로 개수 구분'), ('이차방정식', '실근', '해'),
             ('실근', 'y = 0', 'y가 0인 x'), ('y = 0', 'x축 교점', 'x축 위의 점')]
    s = []
    s.append(f'<circle cx="300" cy="210" r="196" fill="none" stroke="{ink}" stroke-width="1" stroke-dasharray="2 6" opacity=".35"/>')
    for a, b, t in edges:
        x1, y1, _ = nodes[a]; x2, y2, _ = nodes[b]
        s.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{ink}" stroke-width="2.2"/>')
    # the missing link
    x1, y1, _ = nodes['판별식']; x2, y2, _ = nodes['x축 교점']
    s.append(f'<path d="M{x1+38} {y1-14} C 260 10, 470 40, {x2-6} {y2-48}" fill="none" stroke="{acc}" stroke-width="2.6" stroke-dasharray="7 7"/>')
    s.append(f'<circle cx="360" cy="40" r="20" fill="{acc}"/>')
    s.append(f'<text x="360" y="49" font-family="Noto Serif KR" font-weight="900" font-size="24" fill="{bg}" text-anchor="middle">?</text>')
    s.append(f'<text x="390" y="46" class="lbl" fill="{acc}">선 위에 적을 말</text>')
    for a, b, t in edges:
        x1, y1, _ = nodes[a]; x2, y2, _ = nodes[b]
        mx, my = (x1+x2)/2, (y1+y2)/2
        w = len(t)*12 + 18
        s.append(f'<rect x="{mx-w/2:.1f}" y="{my-12:.1f}" width="{w}" height="24" rx="12" fill="{bg}" stroke="{ink}" stroke-width="1.2"/>')
        s.append(f'<text x="{mx:.1f}" y="{my+4.5:.1f}" class="lbl" fill="{ink}" text-anchor="middle">{t}</text>')
    for n, (x, y, r) in nodes.items():
        hl = n == 'x축 교점'
        fill = a2 if hl else (acc if n == '판별식' else bg)
        tc = bg if n in ('x축 교점', '판별식') else ink
        s.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{ink}" stroke-width="2.4"/>')
        fs = 16 if len(n) > 3 else 19
        s.append(f'<text x="{x}" y="{y+fs*0.36:.1f}" font-family="Noto Serif KR" font-weight="900" font-size="{fs}" fill="{tc}" text-anchor="middle">{n}</text>')
    # parabola that never meets the axis (D < 0)
    s.append(f'<line x1="440" y1="372" x2="580" y2="372" stroke="{ink}" stroke-width="1.6"/>')
    s.append(f'<path d="M462 302 Q 510 392, 558 302" fill="none" stroke="{acc}" stroke-width="2.4"/>')
    s.append(f'<text x="580" y="398" class="lbl" fill="{ink}" opacity=".6" text-anchor="end">D &lt; 0</text>')
    s.append(f'<text x="30" y="404" class="lbl" fill="{ink}" opacity=".6">두 지식은 있는데 잇는 선이 없다</text>')
    return '<svg viewBox="0 0 600 420">' + ''.join(s) + '</svg>'


def art_compare(c):
    # ten columns around one slot: an answer card being held against its outline
    ink, acc, bg, a2 = c['ink'], c['acc'], c['bg'], c['acc2']
    M, S, P = '#0F6E68', '#FF5A36', '#2E5C8A'
    items = [('00', M), ('01', M), ('02', M), ('03', M), ('04', M), ('06', M),
             ('S1', S), ('S2', S), ('PL1', P), ('PL2', P)]
    cx, cy, R = 300, 200, 172
    s = []
    s.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{ink}" stroke-width="1" stroke-dasharray="2 6" opacity=".4"/>')
    pos = []
    for k, (t, col) in enumerate(items):
        ang = math.radians(-90 + k * 36)
        x, y = cx + R * math.cos(ang), cy + R * math.sin(ang)
        pos.append((x, y, t, col))
        ex, ey = cx + 104 * math.cos(ang), cy + 88 * math.sin(ang)
        s.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{col}" stroke-width="1.6" opacity=".7"/>')
    # the slot (dashed outline) and the answer card slightly off it
    s.append(f'<rect x="{cx-70}" y="{cy-52}" width="140" height="104" rx="10" fill="{bg}" stroke="{ink}" stroke-width="2.2" stroke-dasharray="7 6"/>')
    s.append(f'<g transform="rotate(-7 {cx+14} {cy-8})"><rect x="{cx-56}" y="{cy-60}" width="140" height="104" rx="10" fill="{acc}" stroke="{ink}" stroke-width="2.4"/>')
    for k, w in enumerate([92, 70, 104]):
        s.append(f'<rect x="{cx-38}" y="{cy-38+k*14}" width="{w}" height="5" rx="2.5" fill="{bg}" opacity=".45"/>')
    s.append(f'<text x="{cx+14}" y="{cy+28}" font-family="Noto Serif KR" font-weight="900" font-size="26" fill="{bg}" text-anchor="middle">답</text></g>')
    for x, y, t, col in pos:
        s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="22" fill="{bg}" stroke="{col}" stroke-width="2.6"/>')
        s.append(f'<text x="{x:.1f}" y="{y+5:.1f}" font-family="JetBrains Mono" font-weight="500" font-size="{14 if len(t) < 3 else 12}" fill="{ink}" text-anchor="middle">{t}</text>')
    s.append(f'<rect x="{cx-50}" y="{cy+66}" width="100" height="26" rx="13" fill="{bg}" stroke="{ink}" stroke-width="1.2"/>')
    s.append(f'<text x="{cx}" y="{cy+84}" class="lbl" fill="{ink}" text-anchor="middle">대조할 자리</text>')
    for k, (lab, col) in enumerate([('연재', M), ('번외편', S), ('Policy Lens', P)]):
        y = 300 + k * 24
        s.append(f'<circle cx="540" cy="{y-4}" r="5" fill="{col}"/>')
        s.append(f'<text x="530" y="{y}" class="lbl" fill="{ink}" text-anchor="end" style="font-size:12px">{lab}</text>')
    return '<svg viewBox="0 0 600 420">' + ''.join(s) + '</svg>'


def art_bus(c):
    # 8.6 buses: the division is right, the answer ignores that buses come whole
    ink, acc, bg, a2 = c['ink'], c['acc'], c['bg'], c['acc2']
    s = []

    def bus(x, y, w, h, fill, frac=1.0):
        if frac < 1:
            s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="none" stroke="{ink}" stroke-width="2" stroke-dasharray="6 5"/>')
            s.append(f'<rect x="{x}" y="{y}" width="{w*frac:.1f}" height="{h}" rx="10" fill="{fill}" stroke="{ink}" stroke-width="2.4"/>')
            s.append(f'<line x1="{x+w*frac:.1f}" y1="{y-8}" x2="{x+w*frac:.1f}" y2="{y+h+8}" stroke="{a2}" stroke-width="2.4"/>')
        else:
            s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{fill}" stroke="{ink}" stroke-width="2.4"/>')
        for k in range(4):
            wx = x + 12 + k * 22
            if wx + 16 <= x + w * frac:
                s.append(f'<rect x="{wx}" y="{y+9}" width="16" height="14" rx="3" fill="{bg}" opacity=".85"/>')
        for wx in (x + 24, x + w - 24):
            if wx <= x + w * frac:
                s.append(f'<circle cx="{wx}" cy="{y+h}" r="8" fill="{ink}"/><circle cx="{wx}" cy="{y+h}" r="3" fill="{bg}"/>')

    W, H = 110, 52
    for k in range(9):
        x, y = 222 + (k % 3) * 126, 40 + (k // 3) * 92
        if k < 8:
            bus(x, y, W, H, acc)
        else:
            bus(x, y, W, H, a2, frac=0.6)
    s.append(f'<text x="{222+2*126+W*0.6:.0f}" y="{40+2*92-14}" class="lbl" fill="{a2}" text-anchor="middle">0.6대?</text>')
    # calculator readout
    s.append(f'<rect x="24" y="52" width="164" height="108" rx="14" fill="{ink}"/>')
    s.append(f'<text x="44" y="84" class="lbl" fill="{bg}" opacity=".7">학생 ÷ 정원</text>')
    s.append(f'<text x="172" y="140" font-family="Playfair Display" font-weight="900" font-size="54" fill="{bg}" text-anchor="end">8.6</text>')
    s.append(f'<line x1="84" y1="146" x2="180" y2="96" stroke="{a2}" stroke-width="4" stroke-linecap="round"/>')
    s.append(f'<path d="M106 176 v40" stroke="{ink}" stroke-width="2"/><path d="M98 208 l8 10 l8 -10" fill="none" stroke="{ink}" stroke-width="2"/>')
    s.append(f'<text x="106" y="282" font-family="Playfair Display" font-weight="900" font-size="64" fill="{acc}" text-anchor="middle">9</text>')
    s.append(f'<text x="106" y="308" class="lbl" fill="{ink}" text-anchor="middle">왜 올리지?</text>')
    # the constraint, outside the problem
    s.append(f'<path d="M222 340 q0 12 12 12 h334 q12 0 12 -12" fill="none" stroke="{ink}" stroke-width="1.4"/>')
    s.append(f'<text x="400" y="378" class="lbl" fill="{ink}" text-anchor="middle">조건 · 버스는 자연수로만 센다</text>')
    s.append(f'<text x="24" y="404" class="lbl" fill="{ink}" opacity=".6">계산은 맞고 상황은 보지 않았다</text>')
    return '<svg viewBox="0 0 600 420">' + ''.join(s) + '</svg>'


def art_memory(c):
    # a head with organized chunks and one seat waiting for the incoming answer
    ink, acc, bg, a2 = c['ink'], c['acc'], c['bg'], c['acc2']
    s = []
    s.append(f'<path d="M150 400 L150 330 C 88 306, 62 240, 72 178 C 84 96, 156 40, 240 40 C 326 40, 386 102, 388 176 L 410 232 '
             f'L 388 244 C 390 276, 384 306, 352 312 L 318 314 L 318 400" fill="none" stroke="{ink}" stroke-width="2.6" stroke-linejoin="round"/>')
    cell, gap, x0, y0 = 36, 9, 108, 128
    for i in range(4):
        for j in range(4):
            x, y = x0 + i * (cell + gap), y0 + j * (cell + gap)
            if (i, j) == (3, 2):
                s.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="6" fill="none" stroke="{a2}" stroke-width="2.4" stroke-dasharray="5 4"/>')
            elif (i, j) in ((0, 3), (3, 0)):
                s.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="6" fill="{ink}" opacity=".12"/>')
            else:
                s.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="6" fill="{acc if i < 3 and j == 0 else bg}" stroke="{ink}" stroke-width="2"/>')
    # chunk outline around the row of three
    s.append(f'<rect x="{x0-6}" y="{y0-6}" width="{3*cell+2*gap+12}" height="{cell+12}" rx="10" fill="none" stroke="{acc}" stroke-width="2.4"/>')
    s.append(f'<text x="{x0+24}" y="{y0-16}" class="lbl" fill="{acc}">덩어리</text>')
    # incoming answer card
    sx, sy = x0 + 3 * (cell + gap), y0 + 2 * (cell + gap)
    s.append(f'<rect x="470" y="230" width="110" height="78" rx="10" fill="{a2}" stroke="{ink}" stroke-width="2.4"/>')
    for k, w in enumerate([70, 52]):
        s.append(f'<rect x="486" y="{248+k*13}" width="{w}" height="5" rx="2.5" fill="{bg}" opacity=".55"/>')
    s.append(f'<text x="525" y="296" class="lbl" fill="{bg}" text-anchor="middle">AI의 답</text>')
    s.append(f'<path d="M466 262 C 400 262, 330 300, {sx+cell+8} {sy+cell/2+6}" fill="none" stroke="{a2}" stroke-width="2.2" stroke-dasharray="6 6"/>')
    s.append(f'<path d="M{sx+cell+18} {sy+cell/2-2} l-10 8 l12 4" fill="none" stroke="{a2}" stroke-width="2.2" stroke-linejoin="round"/>')
    s.append(f'<text x="525" y="334" class="lbl" fill="{a2}" text-anchor="middle">앉을 자리를 찾는다</text>')
    # retrieval arrow out of the head
    s.append(f'<path d="M{x0+2*cell+gap} {y0-6} C 250 40, 380 20, 470 70" fill="none" stroke="{ink}" stroke-width="2.2"/>')
    s.append(f'<path d="M458 58 l14 13 l-18 4" fill="none" stroke="{ink}" stroke-width="2.2" stroke-linejoin="round"/>')
    s.append(f'<text x="482" y="98" class="lbl" fill="{ink}">꺼내기</text>')
    s.append(f'<text x="580" y="404" class="lbl" fill="{ink}" opacity=".6" text-anchor="end">꺼낼 수 있어야 맞대어 볼 수 있다</text>')
    return '<svg viewBox="0 0 600 420">' + ''.join(s) + '</svg>'


def art_confidence(c):
    # calibration chart + the two-slot confidence card (AI answer vs my own judgment)
    ink, acc, bg, a2, mute = c['ink'], c['acc'], c['bg'], c['acc2'], c['mute']
    s = []
    # calibration chart
    X0, Y0, L = 40, 330, 230
    s.append(f'<line x1="{X0}" y1="{Y0}" x2="{X0+L}" y2="{Y0}" stroke="{ink}" stroke-width="2"/>')
    s.append(f'<line x1="{X0}" y1="{Y0}" x2="{X0}" y2="{Y0-L}" stroke="{ink}" stroke-width="2"/>')
    s.append(f'<line x1="{X0}" y1="{Y0}" x2="{X0+L}" y2="{Y0-L}" stroke="{ink}" stroke-width="1.6" stroke-dasharray="5 6" opacity=".6"/>')
    s.append(f'<path d="M{X0} {Y0-30} C {X0+90} {Y0-70}, {X0+150} {Y0-100}, {X0+L} {Y0-130}" fill="none" stroke="{a2}" stroke-width="3"/>')
    for k in range(5):
        x = X0 + 20 + k * 50
        y = Y0 - 30 - (k * 25) - (8 if k % 2 else 0)
        s.append(f'<circle cx="{x}" cy="{y:.0f}" r="5" fill="{a2}"/>')
    s.append(f'<text x="{X0+L}" y="{Y0+24}" class="lbl" fill="{ink}" text-anchor="end">확신</text>')
    s.append(f'<text x="{X0+8}" y="{Y0-L+4}" class="lbl" fill="{ink}">정답률</text>')
    s.append(f'<text x="{X0+L-50}" y="{Y0-L+24}" class="lbl" fill="{mute}" text-anchor="end" style="font-size:12px">보정</text>')
    s.append(f'<text x="{X0+L-4}" y="{Y0-140}" class="lbl" fill="{a2}" text-anchor="end" style="font-size:12px">과신</text>')
    # two-slot card
    cx, cy, W, H = 320, 70, 250, 230
    s.append(f'<rect x="{cx}" y="{cy}" width="{W}" height="{H}" rx="14" fill="{bg}" stroke="{ink}" stroke-width="2.4"/>')
    s.append(f'<text x="{cx+20}" y="{cy+34}" font-family="Noto Serif KR" font-weight="900" font-size="17" fill="{ink}">맞는 것 같아요</text>')
    s.append(f'<line x1="{cx+20}" y1="{cy+50}" x2="{cx+W-20}" y2="{cy+50}" stroke="{ink}" stroke-width="1" opacity=".4"/>')
    rows = [('ⓐ AI의 답', 4, a2, cy + 96), ('ⓑ 내 생각', 2, acc, cy + 164)]
    for lab, v, col, y in rows:
        s.append(f'<text x="{cx+20}" y="{y-14}" class="lbl" fill="{ink}">{lab}</text>')
        for k in range(4):
            x = cx + 40 + k * 46
            s.append(f'<circle cx="{x}" cy="{y+12}" r="14" fill="{col if k < v else bg}" stroke="{col}" stroke-width="2.4"/>')
            s.append(f'<text x="{x}" y="{y+17}" font-family="JetBrains Mono" font-weight="500" font-size="13" fill="{bg if k < v else col}" text-anchor="middle">{k+1}</text>')
    # gap bracket
    gx = cx + 40 + 3 * 46 + 30
    s.append(f'<path d="M{gx} {cy+108} h10 v68 h-10" fill="none" stroke="{ink}" stroke-width="1.8"/>')
    s.append(f'<text x="{cx+W-10}" y="{cy+H+28}" class="lbl" fill="{ink}" text-anchor="end">ⓐ − ⓑ 판단이 어디로 기울었나</text>')
    s.append(f'<text x="40" y="404" class="lbl" fill="{ink}" opacity=".6">확신은 하나가 아니라 둘이다</text>')
    return '<svg viewBox="0 0 600 420">' + ''.join(s) + '</svg>'


def art_verify(c):
    # a check that always passes (stuck thermometer) vs a check fixed in advance that can catch a wrong answer
    ink, acc, bg, a2, mute = c['ink'], c['acc'], c['bg'], c['acc2'], c['mute']
    s = []
    # stuck thermometer
    tx = 70
    s.append(f'<rect x="{tx-14}" y="40" width="28" height="220" rx="14" fill="{bg}" stroke="{ink}" stroke-width="2.4"/>')
    s.append(f'<circle cx="{tx}" cy="276" r="26" fill="{mute}" stroke="{ink}" stroke-width="2.4"/>')
    s.append(f'<rect x="{tx-6}" y="150" width="12" height="120" fill="{mute}"/>')
    for k in range(7):
        y = 70 + k * 26
        s.append(f'<line x1="{tx+14}" y1="{y}" x2="{tx+24}" y2="{y}" stroke="{ink}" stroke-width="1.4"/>')
    s.append(f'<line x1="{tx+14}" y1="150" x2="{tx+34}" y2="150" stroke="{ink}" stroke-width="2"/>')
    s.append(f'<text x="{tx+40}" y="157" font-family="Playfair Display" font-weight="900" font-size="22" fill="{ink}">36.5</text>')
    s.append(f'<text x="{tx-30}" y="336" class="lbl" fill="{ink}">늘 같은 눈금</text>')
    # what students call checking
    for k, t in enumerate(['읽어 봤다', '이해가 된다', '같은 답이 나왔다']):
        y = 214 + k * 34
        s.append(f'<rect x="132" y="{y-18}" width="{len(t)*13+44}" height="26" rx="13" fill="{bg}" stroke="{ink}" stroke-width="1.4"/>')
        s.append(f'<text x="146" y="{y}" class="lbl" fill="{ink}">{t}</text>')
        s.append(f'<path d="M{len(t)*13+150} {y-6} l5 6 l9 -11" fill="none" stroke="{mute}" stroke-width="2.4" stroke-linecap="round"/>')
    s.append(f'<line x1="300" y1="40" x2="300" y2="330" stroke="{ink}" stroke-width="1" stroke-dasharray="3 6" opacity=".4"/>')
    # check fixed in advance: a gate
    gx = 470
    s.append(f'<rect x="{gx-60}" y="60" width="120" height="34" rx="8" fill="{acc}"/>')
    s.append(f'<text x="{gx}" y="82" class="lbl" fill="{bg}" text-anchor="middle">미리 정한 확인</text>')
    s.append(f'<rect x="{gx-60}" y="94" width="14" height="190" fill="{ink}"/><rect x="{gx+46}" y="94" width="14" height="190" fill="{ink}"/>')
    s.append(f'<line x1="{gx-46}" y1="180" x2="{gx+46}" y2="180" stroke="{a2}" stroke-width="3"/>')
    # answers approaching
    s.append(f'<rect x="330" y="150" width="70" height="56" rx="8" fill="{a2}" stroke="{ink}" stroke-width="2.2"/>')
    s.append(f'<text x="365" y="186" font-family="Noto Serif KR" font-weight="900" font-size="20" fill="{bg}" text-anchor="middle">답</text>')
    s.append(f'<path d="M{gx-14} 166 l28 28 M{gx+14} 166 l-28 28" stroke="{a2}" stroke-width="4" stroke-linecap="round"/>')
    s.append(f'<text x="{gx}" y="232" class="lbl" fill="{a2}" text-anchor="middle">걸린다</text>')
    # restructure loop
    s.append(f'<path d="M365 214 C 360 300, 470 330, 540 290 C 580 260, 580 160, 540 120" fill="none" stroke="{ink}" stroke-width="2.2"/>')
    s.append(f'<path d="M532 132 l8 -14 l10 14" fill="none" stroke="{ink}" stroke-width="2.2" stroke-linejoin="round"/>')
    s.append(f'<text x="470" y="336" class="lbl" fill="{ink}" text-anchor="middle">어긋난 자리에서 다시 짓기</text>')
    s.append(f'<text x="580" y="404" class="lbl" fill="{ink}" opacity=".6" text-anchor="end">틀린 답도 통과하는 확인은 확인이 아니다</text>')
    return '<svg viewBox="0 0 600 420">' + ''.join(s) + '</svg>'


def art_itinerary(c):
    # one itinerary sheet, six requirements passing work to each other
    ink, acc, bg, a2, mute = c['ink'], c['acc'], c['bg'], c['acc2'], c['mute']
    s = []
    # itinerary sheet
    s.append(f'<g transform="rotate(-4 140 200)">')
    s.append(f'<rect x="30" y="50" width="220" height="290" rx="6" fill="#FFFDF8" stroke="{ink}" stroke-width="2"/>')
    s.append(f'<text x="50" y="84" font-family="Noto Serif KR" font-weight="900" font-size="16" fill="{ink}">1박 2일 일정표</text>')
    rows = [('1일', '전망대', 0), ('', '해안 산책로', 2), ('', '수산시장', 0),
            ('2일', '미술관', 1), ('', '케이블카', 0), ('', '이름난 식당', 0)]
    for k, (d, t, flag) in enumerate(rows):
        y = 118 + k * 34 + (10 if k >= 3 else 0)
        if d:
            s.append(f'<text x="50" y="{y}" class="lbl" fill="{acc}" style="font-size:12px">{d}</text>')
        s.append(f'<text x="86" y="{y}" class="lbl" fill="{ink}">{t}</text>')
        s.append(f'<line x1="50" y1="{y+10}" x2="230" y2="{y+10}" stroke="{ink}" stroke-width="1" opacity=".2"/>')
        if flag == 1:
            s.append(f'<line x1="82" y1="{y-5}" x2="{86+len(t)*13+4}" y2="{y-5}" stroke="{a2}" stroke-width="2.4"/>')
            s.append(f'<text x="{86+len(t)*13+12}" y="{y}" class="lbl" fill="{a2}" style="font-size:11px">월 휴관</text>')
        if flag == 2:
            s.append(f'<text x="{86+len(t)*13+10}" y="{y}" class="lbl" fill="{a2}" style="font-size:11px">계단?</text>')
    s.append('</g>')
    # six requirements, a winding path
    pts = [(330, 80), (460, 80), (560, 170), (460, 250), (330, 250), (390, 350)]
    names = [('05', '목표'), ('06', '구조'), ('07', '제약'), ('08', '기억'), ('09', '확신도'), ('10', '결과')]
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        s.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{ink}" stroke-width="2.2"/>')
    x1, y1 = pts[-1]; x2, y2 = pts[0]
    s.append(f'<path d="M{x1-36} {y1-8} C 270 330, 250 140, {x2-34} {y2+14}" fill="none" stroke="{acc}" stroke-width="2.2" stroke-dasharray="6 6"/>')
    s.append(f'<path d="M{x2-46} {y2+6} l12 8 l-2 -14" fill="none" stroke="{acc}" stroke-width="2.2" stroke-linejoin="round"/>')
    for (x, y), (n, t) in zip(pts, names):
        hl = t == '결과'
        s.append(f'<circle cx="{x}" cy="{y}" r="34" fill="{acc if hl else bg}" stroke="{ink}" stroke-width="2.4"/>')
        s.append(f'<text x="{x}" y="{y-8}" font-family="JetBrains Mono" font-weight="500" font-size="11" fill="{bg if hl else mute}" text-anchor="middle">{n}</text>')
        s.append(f'<text x="{x}" y="{y+13}" font-family="Noto Serif KR" font-weight="900" font-size="{15 if len(t) > 2 else 17}" fill="{bg if hl else ink}" text-anchor="middle">{t}</text>')
    s.append(f'<text x="580" y="404" class="lbl" fill="{ink}" opacity=".6" text-anchor="end">요건과 요건이 서로 건네주는 것</text>')
    return '<svg viewBox="0 0 600 420">' + ''.join(s) + '</svg>'


def art_sixfour(c):
    # six requirements regrouped into four classroom components
    ink, acc, bg, a2, mute = c['ink'], c['acc'], c['bg'], c['acc2'], c['mute']
    s = []
    six = ['목표', '구조', '기억', '제약', '확신도', '결과']
    four = [('①', '의도 정립'), ('②', '구조적 근거화'), ('③', '위임 판단'), ('④', '확신도 보정·검증')]
    to = [0, 1, 1, 2, 3, 3]
    lx, ys = 70, [48 + k * 58 for k in range(6)]
    rx, rw, rh = 330, 240, 64
    ry = [42 + k * 86 for k in range(4)]
    for k, t in enumerate(six):
        j = to[k]
        y1, y2 = ys[k], ry[j] + rh / 2 + (-10 if k in (1, 4) else 10 if k in (2, 5) else 0)
        col = a2 if j == 2 else acc
        s.append(f'<path d="M{lx+34} {y1} C 220 {y1}, 230 {y2}, {rx} {y2}" fill="none" stroke="{col}" stroke-width="2.4" opacity=".75"/>')
    for k, t in enumerate(six):
        s.append(f'<circle cx="{lx}" cy="{ys[k]}" r="26" fill="{bg}" stroke="{ink}" stroke-width="2.2"/>')
        s.append(f'<text x="{lx}" y="{ys[k]+5}" font-family="Noto Serif KR" font-weight="900" font-size="{12 if len(t) > 2 else 14}" fill="{ink}" text-anchor="middle">{t}</text>')
    for j, (n, t) in enumerate(four):
        y = ry[j]
        hl = j == 2
        s.append(f'<rect x="{rx}" y="{y}" width="{rw}" height="{rh}" rx="10" fill="{a2 if hl else bg}" stroke="{ink}" stroke-width="2.4"/>')
        s.append(f'<text x="{rx+20}" y="{y+41}" font-family="Noto Serif KR" font-weight="900" font-size="24" fill="{bg if hl else acc}">{n}</text>')
        s.append(f'<text x="{rx+56}" y="{y+40}" font-family="Noto Serif KR" font-weight="900" font-size="18" fill="{bg if hl else ink}">{t}</text>')
    s.append(f'<text x="{lx}" y="404" class="lbl" fill="{ink}" opacity=".6" text-anchor="middle">여섯 요건</text>')
    s.append(f'<text x="{rx+rw}" y="404" class="lbl" fill="{ink}" opacity=".6" text-anchor="end">교사가 볼 수 있는 네 가지 행동</text>')
    return '<svg viewBox="0 0 600 420">' + ''.join(s) + '</svg>'


def art_order(c):
    # order before speed: five steps to climb before full rollout, and the shortcut that skips them
    ink, acc, bg, a2, mute = c['ink'], c['acc'], c['bg'], c['acc2'], c['mute']
    s = []
    steps = ['교과별 검증', '책임과 이의 제기', '독립된 효과 검증', '교사의 시간', '데이터 보호와 비용']
    x0, y0, w, h = 60, 360, 96, 52
    for k, t in enumerate(steps):
        x, y = x0 + k * w, y0 - (k + 1) * h
        s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{(k+1)*h}" fill="{bg}" stroke="{ink}" stroke-width="2.2"/>')
        s.append(f'<text x="{x+12}" y="{y+24}" font-family="Playfair Display" font-weight="900" font-size="20" fill="{acc}">{k+1}</text>')
        s.append(f'<text x="{x+w/2}" y="{y0+24 if k % 2 == 0 else y0+44}" class="lbl" fill="{ink}" text-anchor="middle" style="font-size:12px">{t}</text>')
        s.append(f'<line x1="{x+w/2}" y1="{y0+4}" x2="{x+w/2}" y2="{y0+(10 if k % 2 == 0 else 30)}" stroke="{ink}" stroke-width="1" opacity=".5"/>')
    # top: rollout
    tx, ty = x0 + 5 * w, y0 - 5 * h
    s.append(f'<rect x="{tx-4}" y="{ty-44}" width="72" height="34" rx="17" fill="{acc}"/>')
    s.append(f'<text x="{tx+32}" y="{ty-22}" class="lbl" fill="{bg}" text-anchor="middle">확대</text>')
    s.append(f'<path d="M{x0+5*w-20} {ty+6} l14 -14" stroke="{acc}" stroke-width="2.2"/>')
    # shortcut
    s.append(f'<path d="M{x0-10} {y0-20} C 120 40, 360 20, {tx-14} {ty-40}" fill="none" stroke="{a2}" stroke-width="2.6" stroke-dasharray="8 7"/>')
    s.append(f'<path d="M{tx-30} {ty-50} l18 10 l-16 12" fill="none" stroke="{a2}" stroke-width="2.6" stroke-linejoin="round"/>')
    s.append(f'<text x="300" y="32" class="lbl" fill="{a2}" text-anchor="middle">2029 · 일정표대로 서두르면</text>')
    s.append(f'<circle cx="{x0-10}" cy="{y0-20}" r="6" fill="{a2}"/>')
    return '<svg viewBox="0 0 600 420">' + ''.join(s) + '</svg>'


def art_understand(c):
    # correct? x explainable? : the rule asks who wrote it, the question is whether it was understood
    ink, acc, bg, a2, mute = c['ink'], c['acc'], c['bg'], c['acc2'], c['mute']
    s = []
    X0, Y0, S = 150, 40, 150
    cells = [  # (col, row, label, fill, text colour)
        (0, 0, '설명하는 오답', bg, ink), (1, 0, '이해한 정답', acc, bg),
        (0, 1, '모르는 오답', bg, ink), (1, 1, '이해 없는 정답', a2, bg)]
    for col, row, t, f, tc in cells:
        x, y = X0 + col * S, Y0 + row * S
        s.append(f'<rect x="{x}" y="{y}" width="{S}" height="{S}" fill="{f}" stroke="{ink}" stroke-width="2.2"/>')
        s.append(f'<text x="{x+S/2}" y="{y+S/2+6}" font-family="Noto Serif KR" font-weight="900" font-size="16" fill="{tc}" text-anchor="middle">{t}</text>')
    # proof check mark and question mark
    s.append(f'<path d="M{X0+S+20} {Y0+2*S-26} l10 10 l20 -22" fill="none" stroke="{bg}" stroke-width="4" stroke-linecap="round"/>')
    s.append(f'<text x="{X0+2*S-24}" y="{Y0+2*S-16}" font-family="Noto Serif KR" font-weight="900" font-size="26" fill="{bg}" text-anchor="middle">?</text>')
    # axes
    s.append(f'<path d="M{X0} {Y0+2*S+20} h{2*S}" stroke="{ink}" stroke-width="2"/><path d="M{X0+2*S-8} {Y0+2*S+14} l8 6 l-8 6" fill="none" stroke="{ink}" stroke-width="2"/>')
    s.append(f'<text x="{X0+S}" y="{Y0+2*S+46}" class="lbl" fill="{ink}" text-anchor="middle">답이 옳은가</text>')
    s.append(f'<path d="M{X0-20} {Y0+2*S} v{-2*S}" stroke="{ink}" stroke-width="2"/><path d="M{X0-26} {Y0+8} l6 -8 l6 8" fill="none" stroke="{ink}" stroke-width="2"/>')
    s.append(f'<text x="{X0-34}" y="{Y0+S}" class="lbl" fill="{ink}" text-anchor="middle" transform="rotate(-90 {X0-34} {Y0+S})">설명할 수 있는가</text>')
    # what rules ask vs what should be asked
    s.append(f'<text x="{X0+2*S+24}" y="{Y0+2*S-60}" class="lbl" fill="{a2}">규정이 묻는 것</text>')
    s.append(f'<text x="{X0+2*S+24}" y="{Y0+2*S-40}" class="lbl" fill="{a2}" style="font-size:12px">누가 썼는가</text>')
    s.append(f'<text x="{X0+2*S+24}" y="{Y0+48}" class="lbl" fill="{acc}">물어야 할 것</text>')
    s.append(f'<text x="{X0+2*S+24}" y="{Y0+68}" class="lbl" fill="{acc}" style="font-size:12px">이해했는가</text>')
    s.append(f'<path d="M{X0+2*S+60} {Y0+2*S-80} C {X0+2*S+80} 200, {X0+2*S+80} 140, {X0+2*S+60} {Y0+84}" fill="none" stroke="{ink}" stroke-width="2" stroke-dasharray="5 5"/>')
    s.append(f'<path d="M{X0+2*S+54} {Y0+94} l6 -10 l8 9" fill="none" stroke="{ink}" stroke-width="2"/>')
    return '<svg viewBox="0 0 600 420">' + ''.join(s) + '</svg>'


def art_gap(c):
    # same AI to two students, the gap widening through access, use, learning
    ink, acc, bg, a2, mute = c['ink'], c['acc'], c['bg'], c['acc2'], c['mute']
    s = []
    cols = [(220, '1차 격차', '접근'), (360, '2차 격차', '활용 역량'), (500, '3차 격차', '배움의 결과')]
    for x, a, b in cols:
        s.append(f'<line x1="{x}" y1="60" x2="{x}" y2="330" stroke="{ink}" stroke-width="1" stroke-dasharray="3 6" opacity=".35"/>')
        s.append(f'<text x="{x}" y="356" class="lbl" fill="{mute}" text-anchor="middle" style="font-size:12px">{a}</text>')
        s.append(f'<text x="{x}" y="378" class="lbl" fill="{ink}" text-anchor="middle">{b}</text>')
    # shared AI source
    s.append(f'<rect x="40" y="160" width="96" height="76" rx="14" fill="{bg}" stroke="{ink}" stroke-width="2.4"/>')
    s.append(f'<text x="88" y="208" font-family="JetBrains Mono" font-weight="500" font-size="22" fill="{ink}" text-anchor="middle">AI</text>')
    s.append(f'<text x="88" y="262" class="lbl" fill="{ink}" text-anchor="middle">같은 AI</text>')
    # two paths diverging
    s.append(f'<path d="M136 190 C 220 186, 300 150, 360 120 S 470 70, 560 62" fill="none" stroke="{acc}" stroke-width="4"/>')
    s.append(f'<path d="M136 206 C 220 210, 300 236, 360 260 S 470 304, 560 312" fill="none" stroke="{a2}" stroke-width="4" stroke-dasharray="10 7"/>')
    for x, y1, y2 in [(220, 178, 216), (360, 120, 260), (500, 70, 300)]:
        s.append(f'<circle cx="{x}" cy="{y1}" r="6" fill="{acc}"/><circle cx="{x}" cy="{y2}" r="6" fill="{a2}"/>')
    s.append(f'<path d="M574 62 h10 v250 h-10" fill="none" stroke="{ink}" stroke-width="1.8"/>')
    s.append(f'<text x="560" y="44" class="lbl" fill="{acc}" text-anchor="end">묻고 확인하고 다시 푼다</text>')
    s.append(f'<text x="250" y="300" class="lbl" fill="{a2}" text-anchor="middle">찍어 올리고 옮겨 적는다</text>')
    s.append(f'<text x="40" y="410" class="lbl" fill="{ink}" opacity=".6">기회는 같았는데 남은 배움은 같을까</text>')
    return '<svg viewBox="0 0 600 420">' + ''.join(s) + '</svg>'


def art_target(c):
    # draw the target before the answer, then go back to the first sheet and update its structure
    ink, acc, bg, a2, mute = c['ink'], c['acc'], c['bg'], c['acc2'], c['mute']
    s = []
    # 1. target drawn first
    tx, ty = 110, 170
    for r, f in [(70, bg), (50, bg), (30, bg), (12, acc)]:
        s.append(f'<circle cx="{tx}" cy="{ty}" r="{r}" fill="{f}" stroke="{ink}" stroke-width="2.2"/>')
    s.append(f'<text x="{tx}" y="{ty+104}" class="lbl" fill="{ink}" text-anchor="middle">확인 방법을</text>')
    s.append(f'<text x="{tx}" y="{ty+124}" class="lbl" fill="{ink}" text-anchor="middle">답보다 먼저</text>')
    # 2. the answer arrives
    s.append(f'<rect x="232" y="132" width="96" height="70" rx="10" fill="{a2}" stroke="{ink}" stroke-width="2.4"/>')
    s.append(f'<text x="280" y="176" font-family="Noto Serif KR" font-weight="900" font-size="20" fill="{bg}" text-anchor="middle">AI 답</text>')
    s.append(f'<path d="M226 168 L{tx+22} {ty}" stroke="{ink}" stroke-width="2.4"/>')
    s.append(f'<path d="M{tx+36} {ty-8} l-14 8 l14 8" fill="none" stroke="{ink}" stroke-width="2.4" stroke-linejoin="round"/>')
    s.append(f'<text x="280" y="232" class="lbl" fill="{ink}" text-anchor="middle">과녁에 대어 본다</text>')
    # 3. back to the first sheet, structure updated
    sx, sy = 400, 70
    s.append(f'<rect x="{sx}" y="{sy}" width="170" height="210" rx="6" fill="#FFFDF8" stroke="{ink}" stroke-width="2"/>')
    s.append(f'<text x="{sx+16}" y="{sy+30}" class="lbl" fill="{ink}" style="font-size:12px">처음 종이</text>')
    nodes = [(sx+45, sy+80), (sx+125, sy+80), (sx+45, sy+165), (sx+125, sy+165)]
    for a, b in [(0, 1), (0, 2), (2, 3)]:
        s.append(f'<line x1="{nodes[a][0]}" y1="{nodes[a][1]}" x2="{nodes[b][0]}" y2="{nodes[b][1]}" stroke="{ink}" stroke-width="2"/>')
    s.append(f'<line x1="{nodes[1][0]}" y1="{nodes[1][1]}" x2="{nodes[3][0]}" y2="{nodes[3][1]}" stroke="{acc}" stroke-width="3.4"/>')
    s.append(f'<line x1="{nodes[0][0]+10}" y1="{nodes[0][1]+10}" x2="{nodes[3][0]-10}" y2="{nodes[3][1]-10}" stroke="{a2}" stroke-width="2" stroke-dasharray="4 5"/>')
    s.append(f'<path d="M{sx+74} {sy+112} l20 20 M{sx+94} {sy+112} l-20 20" stroke="{a2}" stroke-width="2.4"/>')
    for x, y in nodes:
        s.append(f'<circle cx="{x}" cy="{y}" r="13" fill="{bg}" stroke="{ink}" stroke-width="2.2"/>')
    s.append(f'<text x="{sx+125}" y="{sy+56}" class="lbl" fill="{acc}" text-anchor="middle" style="font-size:12px">고친 선</text>')
    s.append(f'<text x="{sx+85}" y="{sy+240}" class="lbl" fill="{ink}" text-anchor="middle">마지막에 구조를 갱신</text>')
    # loop from answer to sheet and back to target
    s.append(f'<path d="M332 150 C 360 120, 370 110, 394 110" fill="none" stroke="{ink}" stroke-width="2"/>')
    s.append(f'<path d="M386 102 l10 8 l-10 8" fill="none" stroke="{ink}" stroke-width="2"/>')
    s.append(f'<path d="M485 326 C 470 390, 160 390, {tx} {ty+138}" fill="none" stroke="{acc}" stroke-width="2.2" stroke-dasharray="6 6"/>')
    s.append(f'<path d="M{tx-8} {ty+150} l8 -12 l8 12" fill="none" stroke="{acc}" stroke-width="2.2"/>')
    s.append(f'<text x="300" y="404" class="lbl" fill="{ink}" opacity=".6" text-anchor="middle">상자를 싣기 전에 몇 개인지 적어 둔다</text>')
    return '<svg viewBox="0 0 600 420">' + ''.join(s) + '</svg>'


def art_agree(c):
    # one word, two meanings: the student's and the teacher's '증가한다', and the shared place they must meet
    ink, acc, bg, a2, mute = c['ink'], c['acc'], c['bg'], c['acc2'], c['mute']
    s = []
    # center word card
    s.append(f'<rect x="228" y="30" width="144" height="58" rx="10" fill="{ink}"/>')
    s.append(f'<text x="300" y="68" font-family="Noto Serif KR" font-weight="900" font-size="22" fill="{bg}" text-anchor="middle">증가한다</text>')
    # two panels
    for x0, col, who in [(40, a2, '학생이 걸어 둔 뜻'), (340, acc, '교사가 걸어 둔 뜻')]:
        s.append(f'<rect x="{x0}" y="130" width="220" height="170" rx="8" fill="#FFFDF8" stroke="{ink}" stroke-width="2"/>')
        s.append(f'<line x1="{x0+20}" y1="276" x2="{x0+200}" y2="276" stroke="{mute}" stroke-width="1.4"/>')
        s.append(f'<text x="{x0+110}" y="326" class="lbl" fill="{col}" text-anchor="middle">{who}</text>')
        cx = x0 + 110
        s.append(f'<path d="M300 88 C 300 110, {cx} 104, {cx} 126" fill="none" stroke="{col}" stroke-width="2.4"/>')
        s.append(f'<path d="M{cx-7} 118 l7 10 l7 -10" fill="none" stroke="{col}" stroke-width="2.4"/>')
    # student: wobbly curve that goes up overall
    s.append(f'<path d="M62 262 C 90 250, 100 210, 122 226 S 160 190, 182 204 S 220 160, 240 150" fill="none" stroke="{a2}" stroke-width="3.2"/>')
    s.append(f'<text x="150" y="168" class="lbl" fill="{ink}" text-anchor="middle" style="font-size:12px">대체로 올라간다</text>')
    # teacher: parabola, increasing only on an interval
    s.append(f'<path d="M362 160 Q 450 330, 538 160" fill="none" stroke="{mute}" stroke-width="2.4" stroke-dasharray="5 5"/>')
    s.append(f'<path d="M450 245 Q 495 245, 538 160" fill="none" stroke="{acc}" stroke-width="3.6"/>')
    s.append(f'<line x1="450" y1="252" x2="450" y2="276" stroke="{acc}" stroke-width="1.6"/>')
    s.append(f'<text x="536" y="266" class="lbl" fill="{acc}" text-anchor="end" style="font-size:12px">이 구간에서만</text>')
    # shared place below
    s.append(f'<rect x="150" y="352" width="300" height="44" rx="22" fill="none" stroke="{ink}" stroke-width="2" stroke-dasharray="6 6"/>')
    s.append(f'<text x="300" y="380" class="lbl" fill="{ink}" text-anchor="middle">공유된 개념화 · 합의할 자리</text>')
    return '<svg viewBox="0 0 600 420">' + ''.join(s) + '</svg>'
