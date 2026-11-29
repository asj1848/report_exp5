"""요약본에 들어가는 도식(SVG)을 만든다."""
import math

FONT = 'font-family="P,sans-serif"'


def svg(w, h, body, width_mm=None):
    wm = f' style="width:{width_mm}mm"' if width_mm else ''
    return f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg"{wm} {FONT}>{body}</svg>'


def text(x, y, s, size=10, fill='#1f2937', anchor='middle', weight=400):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}">{s}</text>'


# ---------- 실험 1 ----------
def targets():
    sets = [
        ('정확도 ↓ · 정밀도 ↓', [(-22, -15), (18, 20), (25, -22), (-10, 26), (4, -30)]),
        ('정확도 ↑ · 정밀도 ↓', [(-16, -12), (15, 14), (17, -14), (-15, 15), (0, 2)]),
        ('정확도 ↓ · 정밀도 ↑', [(18, -20), (22, -17), (20, -24), (25, -21), (21, -15)]),
        ('정확도 ↑ · 정밀도 ↑', [(-2, -2), (3, 1), (0, 4), (-3, 2), (2, -3)]),
    ]
    b = ''
    for i, (lab, pts) in enumerate(sets):
        cx = 45 + i * 90
        for r, c in ((36, '#dbeafe'), (24, '#bfdbfe'), (12, '#93c5fd')):
            b += f'<circle cx="{cx}" cy="42" r="{r}" fill="{c}" stroke="#60a5fa" stroke-width=".6"/>'
        b += f'<circle cx="{cx}" cy="42" r="2.4" fill="#dc2626"/>'
        for dx, dy in pts:
            b += f'<circle cx="{cx+dx}" cy="{42+dy}" r="2.6" fill="#1e3a8a"/>'
        b += text(cx, 92, lab, 8.5, weight=600)
    return svg(360, 98, b)


def meniscus():
    b = ''
    for i, (lab, kind, col) in enumerate((('물 · 오목', 'c', '#93c5fd'), ('수은 · 볼록', 'v', '#cbd5e1'))):
        x = 30 + i * 120
        if kind == 'c':
            path = f'M{x},40 Q{x+25},62 {x+50},40 L{x+50},110 L{x},110 Z'
            ry, note = 51, '가장 낮은 곳'
        else:
            path = f'M{x},56 Q{x+25},34 {x+50},56 L{x+50},110 L{x},110 Z'
            ry, note = 45, '가장 높은 곳'
        b += f'<path d="{path}" fill="{col}"/>'
        b += f'<path d="M{x},8 L{x},110 M{x+50},8 L{x+50},110" stroke="#475569" stroke-width="1.6" fill="none"/>'
        for k in range(6):
            b += f'<line x1="{x+50}" x2="{x+44}" y1="{20+k*16}" y2="{20+k*16}" stroke="#475569" stroke-width=".8"/>'
        b += f'<line x1="{x-22}" x2="{x+50}" y1="{ry}" y2="{ry}" stroke="#dc2626" stroke-width="1" stroke-dasharray="3 2"/>'
        b += f'<ellipse cx="{x-25}" cy="{ry}" rx="6" ry="3.6" fill="#fff" stroke="#111" stroke-width="1"/><circle cx="{x-24}" cy="{ry}" r="1.8" fill="#111"/>'
        b += text(x + 25, 124, lab, 9, weight=600)
        b += text(x + 25, 135, note + '을 읽음', 8, '#dc2626')
    return svg(240, 140, b, 70)


def filler():
    b = '<circle cx="60" cy="40" r="26" fill="#fca5a5" stroke="#b91c1c" stroke-width="1.2"/>'
    b += '<rect x="54" y="4" width="12" height="12" rx="3" fill="#fecaca" stroke="#b91c1c"/>'
    b += '<rect x="54" y="64" width="12" height="46" fill="#fecaca" stroke="#b91c1c"/>'
    b += '<rect x="66" y="88" width="26" height="10" fill="#fecaca" stroke="#b91c1c"/>'
    b += '<rect x="57" y="110" width="6" height="26" fill="#e5e7eb" stroke="#6b7280"/>'
    for cx, cy, l in ((60, 10, 'A'), (60, 74, 'S'), (80, 93, 'E')):
        b += f'<circle cx="{cx}" cy="{cy}" r="6.5" fill="#fff" stroke="#b91c1c"/>' + text(cx, cy + 3, l, 8.5, '#b91c1c', weight=800)
    b += text(104, 13, 'A (Air) 공기 빼기', 11, anchor='start')
    b += text(104, 77, 'S (Suction) 흡입', 11, anchor='start')
    b += text(104, 97, 'E (Expel) 배출', 11, anchor='start')
    b += text(104, 128, '← 피펫 연결', 9.5, '#6b7280', anchor='start')
    return svg(200, 140, b, 62)


# ---------- 실험 2 ----------
def zigzag(x, y, n, step, amp, vertical=False):
    pts = []
    for i in range(n + 1):
        if vertical:
            pts.append((x + (amp if i % 2 else -amp), y - i * step))
        else:
            pts.append((x + i * step, y + (amp if i % 2 else -amp)))
    return ' '.join(f'{a:.1f},{b:.1f}' for a, b in pts)


def stearic():
    b = f'<polyline points="{zigzag(20, 30, 17, 13, 5)}" fill="none" stroke="#374151" stroke-width="2.2"/>'
    for i in range(18):
        b += f'<circle cx="{20+i*13}" cy="{30+(5 if i%2 else -5)}" r="2.6" fill="#374151"/>'
    b += '<circle cx="252" cy="30" r="11" fill="#38bdf8" stroke="#0369a1"/>' + text(252, 33, 'COOH', 6.5, '#fff', weight=800)
    b += '<path d="M18,48 L18,53 L234,53 L234,48" fill="none" stroke="#b91c1c"/>'
    b += text(126, 65, '소수성 꼬리 CH₃(CH₂)₁₆– (비극성 탄화수소 사슬)', 8.5, '#b91c1c', weight=600)
    b += text(252, 57, '친수성 머리', 8.5, '#0369a1', weight=600)
    b += text(252, 67, '–COOH (극성)', 7.5, '#0369a1')
    b += text(140, 12, '스테아르산 C₁₈H₃₆O₂ — 한 분자 안에 친수성 + 소수성 = 양친매성', 9, weight=800)
    return svg(290, 72, b)


def monolayer():
    b = '<rect x="10" y="62" width="280" height="40" fill="#bae6fd"/>'
    b += text(30, 92, '물', 9, '#0369a1', weight=600) + text(30, 20, '공기', 9, '#6b7280', weight=600)
    for i in range(14):
        x = 82 + i * 10.5
        b += f'<polyline points="{zigzag(x, 56, 6, 6, 2.2, True)}" fill="none" stroke="#374151" stroke-width="1.3"/>'
        b += f'<circle cx="{x}" cy="62" r="3.6" fill="#38bdf8" stroke="#0369a1" stroke-width=".7"/>'
    import random
    random.seed(3)
    for _ in range(26):
        x = random.choice([random.uniform(14, 70), random.uniform(232, 286)])
        b += f'<circle cx="{x:.0f}" cy="{random.uniform(58,61):.0f}" r="1.8" fill="#eab308"/>'
    b += '<path d="M78,112 L222,112 M78,108 L78,116 M222,108 L222,116" stroke="#dc2626" stroke-width="1.2" fill="none"/>'
    b += text(150, 124, '지름 D (송화가루가 밀려난 경계)', 8.5, '#dc2626', weight=600)
    b += '<path d="M236,20 L236,62 M232,20 L240,20" stroke="#111" stroke-width="1" fill="none"/>'
    b += text(243, 40, '두께 t', 8.5, anchor='start', weight=600)
    b += text(243, 50, '= 분자 1개 길이', 7.5, '#6b7280', anchor='start')
    b += text(40, 52, '송화가루', 8, '#a16207')
    b += text(150, 12, '꼬리(소수성)는 공기 쪽, 머리(–COOH)는 물 쪽', 8.5, weight=600)
    return svg(300, 128, b)


# ---------- 실험 3 ----------
def apparatus():
    b = ''
    # 스탠드
    b += '<rect x="14" y="150" width="60" height="6" fill="#6b7280"/><rect x="24" y="20" width="4" height="130" fill="#6b7280"/>'
    b += '<rect x="26" y="74" width="40" height="4" fill="#ef4444"/>'
    # 시험관(30° 기울임)
    b += '<g transform="rotate(-30 70 78)"><rect x="50" y="68" width="74" height="18" rx="9" fill="#f8fafc" stroke="#334155" stroke-width="1.4"/>'
    b += '<rect x="56" y="78" width="26" height="7" rx="3" fill="#525252"/><rect x="118" y="66" width="9" height="22" rx="2" fill="#f59e0b"/></g>'
    # 알코올램프
    b += '<path d="M40,150 q0,-22 16,-22 q16,0 16,22 z" fill="#e0f2fe" stroke="#334155"/><rect x="52" y="122" width="8" height="7" fill="#334155"/>'
    b += '<path d="M56,121 q-6,-10 0,-18 q6,8 0,18z" fill="#f97316"/>'
    # 고무관 1
    b += '<path d="M131,42 C165,10 196,20 196,70" fill="none" stroke="#eab308" stroke-width="3"/>'
    # 시약병
    b += '<path d="M176,74 h40 v8 q14,6 14,22 v52 h-68 v-52 q0,-16 14,-22 z" fill="#f8fafc" stroke="#334155" stroke-width="1.4"/>'
    b += '<path d="M163.5,104 h65 v51 h-65 z" fill="#bae6fd"/>'
    b += '<rect x="182" y="68" width="28" height="9" rx="2" fill="#f59e0b"/>'
    b += '<line x1="196" y1="68" x2="196" y2="96" stroke="#eab308" stroke-width="3"/>'
    # 고무관 2 (병 바닥 -> 비커)
    b += '<path d="M204,150 L204,58 C204,28 268,28 268,64 L268,146" fill="none" stroke="#eab308" stroke-width="3"/>'
    b += '<rect x="262" y="78" width="12" height="9" fill="#fff" stroke="#111"/>'
    # 비커
    b += '<path d="M248,112 v44 h44 v-44" fill="none" stroke="#334155" stroke-width="1.4"/><rect x="249" y="136" width="42" height="19" fill="#bae6fd"/>'
    # 라벨
    L = [
        (84, 118, '시험관(약 30°)', 'start'), (84, 130, 'KClO₃ + MnO₂', 'start'),
        (56, 170, '알코올램프', 'middle'), (120, 12, '고무관 ①: O₂ 이동', 'middle'),
        (196, 170, '시약병: 물 가득', 'middle'),
        (280, 86, '나사클램프', 'start'), (286, 170, '비커: 밀려나온 물', 'middle'),
        (262, 24, '고무관 ②: 물 이동', 'middle'), (174, 64, '연결부: 파라필름', 'end'),
    ]
    for x, y, s, a in L:
        b += text(x, y, s, 9.5, anchor=a, weight=600 if '시험관' in s or '시약병' in s or s == '비커' else 400)
    return svg(340, 178, b)


def energy():
    b = '<path d="M26,8 V100 H190" fill="none" stroke="#111" stroke-width="1.2"/>'
    b += '<path d="M30,62 H58 C78,62 82,12 100,12 C118,12 122,84 146,84 H186" fill="none" stroke="#ef4444" stroke-width="1.6"/>'
    b += '<path d="M30,62 H58 C78,62 82,28 100,28 C118,28 122,84 146,84 H186" fill="none" stroke="#84cc16" stroke-width="1.6"/>'
    b += '<path d="M30,62 H58 C78,62 84,44 100,44 C116,44 122,84 146,84 H186" fill="none" stroke="#2563eb" stroke-width="1.6"/>'
    b += text(40, 72, '반응물', 7.5) + text(168, 95, '생성물', 7.5) + text(108, 110, '반응 경로', 8) + text(12, 54, 'E', 9)
    b += text(124, 14, '부촉매 (Ea ↑, 느려짐)', 7.5, '#ef4444', 'start')
    b += text(124, 30, '촉매 없음', 7.5, '#4d7c0f', 'start')
    b += text(124, 46, '정촉매 (Ea ↓, 빨라짐)', 7.5, '#2563eb', 'start')
    return svg(230, 114, b, 62)


# ---------- 실험 4 ----------
def phscale():
    cols = ['#dc2626', '#e11d48', '#ea580c', '#f59e0b', '#eab308', '#a3e635', '#4ade80', '#22c55e', '#14b8a6', '#06b6d4', '#3b82f6', '#4f46e5', '#6d28d9', '#7e22ce', '#581c87']
    b = ''
    for i, c in enumerate(cols):
        b += f'<rect x="{20+i*24}" y="34" width="24" height="16" fill="{c}"/>' + text(32 + i * 24, 45.5, str(i), 8.5, '#fff', weight=800)
    b += text(104, 62, '산성 · [H⁺] &gt; 10⁻⁷ M · pH &lt; 7', 8.5, '#b91c1c', weight=600)
    b += text(200, 62, '중성 7', 8.5, '#15803d', weight=600)
    b += text(296, 62, '염기성 · [H⁺] &lt; 10⁻⁷ M · pH &gt; 7', 8.5, '#5b21b6', weight=600)
    for ph, lab in ((1.0, '0.1 M HCl 1.0'), (2.9, '0.1 M CH₃COOH 2.9'), (11.1, '0.1 M NH₃ 11.1'), (13.0, '0.1 M NaOH 13.0')):
        x = 32 + ph * 24
        up = lab.startswith('0.1 M HCl') or lab.startswith('0.1 M NaOH')
        b += f'<path d="M{x},32 l-3.5,-6 h7 z" fill="#111"/>'
        if up:
            b += f'<line x1="{x}" x2="{x}" y1="26" y2="16" stroke="#111" stroke-width=".7"/>'
        b += text(x, 13 if up else 23, lab, 8, weight=600)
    return svg(400, 68, b)


def cabbage():
    b = ''
    for i, (c, lab, sub) in enumerate((('#e11d48', '산성', '붉은색 계열'), ('#7c3aed', '중성 부근', '보라색'), ('#16a34a', '염기성', '녹색 계열'))):
        x = 34 + i * 66
        b += f'<path d="M{x},8 v52 a11,11 0 0 0 22,0 v-52" fill="none" stroke="#334155" stroke-width="1.3"/>'
        b += f'<path d="M{x+1},28 v32 a10,10 0 0 0 20,0 v-32 z" fill="{c}" opacity=".85"/>'
        b += text(x + 11, 84, lab, 9, weight=800) + text(x + 11, 95, sub, 8, c, weight=600)
    return svg(230, 100, b, 62)


# ---------- 실험 5 ----------
def shape(bonds, lps, size=64):
    """bonds: [(각도, 길이배율)], lps: [각도]. 2차원 투영 모식도."""
    c = size / 2
    L = size * 0.33
    b = ''
    for a in lps:
        r = math.radians(a)
        x, y = c + math.cos(r) * L * .62, c - math.sin(r) * L * .62
        b += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{L*.5:.1f}" ry="{L*.27:.1f}" transform="rotate({-a} {x:.1f} {y:.1f})" fill="#bfdbfe" stroke="#3b82f6" stroke-width=".7"/>'
        for s in (-1, 1):
            px = x + math.cos(r) * L * .12 + math.cos(r + math.pi / 2) * s * 2.2
            py = y - math.sin(r) * L * .12 - math.sin(r + math.pi / 2) * s * 2.2
            b += f'<circle cx="{px:.1f}" cy="{py:.1f}" r="1.1" fill="#1e3a8a"/>'
    for a, k in bonds:
        r = math.radians(a)
        x, y = c + math.cos(r) * L * k, c - math.sin(r) * L * k
        b += f'<line x1="{c}" y1="{c}" x2="{x:.1f}" y2="{y:.1f}" stroke="#374151" stroke-width="2"/>'
        b += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{4.6 if k >= 1 else 4}" fill="#f1f5f9" stroke="#374151" stroke-width="1.1"/>'
    b += f'<circle cx="{c}" cy="{c}" r="6" fill="#e11d48"/>'
    return svg(size, size, b, 12)


SH = {
    'AX2': ([(0, 1), (180, 1)], []),
    'AX3': ([(90, 1), (210, 1), (330, 1)], []),
    'AX2E': ([(215, 1), (325, 1)], [90]),
    'AX4': ([(90, 1), (205, 1), (335, 1), (280, .78)], []),
    'AX3E': ([(205, 1), (335, 1), (280, .78)], [90]),
    'AX2E2': ([(218, 1), (322, 1)], [55, 125]),
    'AX5': ([(90, 1), (270, 1), (180, 1), (25, .85), (335, .85)], []),
    'AX4E': ([(90, 1), (270, 1), (25, .85), (335, .85)], [180]),
    'AX3E2': ([(90, 1), (270, 1), (0, 1)], [150, 210]),
    'AX2E3': ([(90, 1), (270, 1)], [180, 25, 335]),
    'AX6': ([(90, 1), (270, 1), (0, 1), (180, 1), (40, .75), (220, .75)], []),
    'AX5E': ([(90, 1), (0, 1), (180, 1), (40, .75), (220, .75)], [270]),
    'AX4E2': ([(0, 1), (180, 1), (40, .75), (220, .75)], [90, 270]),
}

FIGS = {
    'targets': targets, 'meniscus': meniscus, 'filler': filler, 'stearic': stearic, 'monolayer': monolayer,
    'apparatus': apparatus, 'energy': energy, 'phscale': phscale, 'cabbage': cabbage,
}


def render(name):
    if name in SH:
        return shape(*SH[name])
    return FIGS[name]()


# ---------- 과제: 탄소 동소체 ----------
def _hex(cx, cy, r):
    return ' '.join(f'{cx+r*math.cos(math.radians(60*i+30)):.1f},{cy+r*math.sin(math.radians(60*i+30)):.1f}' for i in range(6))


def allotropes():
    b = ''
    W = 76
    names = ['그래핀', '다이아몬드', '풀러렌 C₆₀', '흑연', '탄소나노튜브']
    subs = ['1층 벌집 격자', '정사면체 3차원', '오각형+육각형 구', '층이 겹겹이', '그래핀을 원통으로']
    for i in range(5):
        b += text(W * i + W / 2, 70, names[i], 9, weight=800) + text(W * i + W / 2, 81, subs[i], 7.5, '#6b7280')
    st = 'fill="none" stroke="#374151" stroke-width="1.1"'
    # 그래핀
    r = 8
    for row in range(3):
        for col in range(3):
            cx = 18 + col * r * 1.732 + (r * .866 if row % 2 else 0)
            b += f'<polygon points="{_hex(cx, 14 + row * r * 1.5, r)}" {st}/>'
    # 다이아몬드
    ox = W + W / 2
    pts = [(ox, 28), (ox, 8), (ox - 20, 40), (ox + 20, 40), (ox + 4, 50)]
    for x, y in pts[1:]:
        b += f'<line x1="{ox}" y1="28" x2="{x}" y2="{y}" stroke="#374151" stroke-width="1.6"/>'
    for x, y in pts:
        b += f'<circle cx="{x}" cy="{y}" r="4.2" fill="#374151"/>'
    # 풀러렌
    ox = 2 * W + W / 2
    b += f'<circle cx="{ox}" cy="30" r="24" fill="#f1f5f9" stroke="#374151" stroke-width="1.2"/>'
    b += f'<polygon points="{" ".join(f"{ox+8*math.cos(math.radians(72*k-90)):.1f},{30+8*math.sin(math.radians(72*k-90)):.1f}" for k in range(5))}" fill="#374151"/>'
    for k in range(5):
        a = math.radians(72 * k - 90)
        b += f'<line x1="{ox+8*math.cos(a):.1f}" y1="{30+8*math.sin(a):.1f}" x2="{ox+24*math.cos(a):.1f}" y2="{30+24*math.sin(a):.1f}" stroke="#374151" stroke-width="1"/>'
    # 흑연
    ox = 3 * W + 10
    for k in range(3):
        y = 12 + k * 18
        b += f'<polygon points="{ox},{y+8} {ox+16},{y} {ox+58},{y} {ox+42},{y+8}" fill="#e2e8f0" stroke="#374151" stroke-width="1"/>'
        if k < 2:
            b += f'<line x1="{ox+29}" y1="{y+9}" x2="{ox+29}" y2="{y+17}" stroke="#dc2626" stroke-width=".8" stroke-dasharray="2 1.5"/>'
    b += text(ox + 62, 34, '약한 힘', 6.5, '#dc2626', 'start')
    # CNT
    ox = 4 * W + 10
    b += f'<rect x="{ox+6}" y="14" width="46" height="32" fill="#f1f5f9"/>'
    b += f'<ellipse cx="{ox+6}" cy="30" rx="6" ry="16" fill="#e2e8f0" stroke="#374151"/><ellipse cx="{ox+52}" cy="30" rx="6" ry="16" fill="#fff" stroke="#374151"/>'
    b += f'<path d="M{ox+6},14 H{ox+52} M{ox+6},46 H{ox+52}" stroke="#374151" fill="none"/>'
    for k in range(4):
        b += f'<polygon points="{_hex(ox+18+k*9, 26 + (7 if k%2 else 0), 5)}" fill="none" stroke="#374151" stroke-width=".7"/>'
    return svg(W * 5, 86, b)


FIGS['allotropes'] = allotropes
