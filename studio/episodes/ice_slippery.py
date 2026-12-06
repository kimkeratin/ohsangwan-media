import math, random, sys
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from engine import *

CYAN, RED = "#6fd3ff", "#ff5a5f"
v = Video("ice", ["얼음은 왜", "**미끄러울까요?**"], CYAN, bg=("#122431", "#05090c"))
CX = 540
rnd = random.Random(3)
FLAKES = [(rnd.uniform(0, 1080), rnd.uniform(0, 1920), rnd.uniform(2, 5), rnd.uniform(30, 90)) for _ in range(80)]

def snow(t, op=0.5):
    return "".join(f'<circle cx="{x + 18 * math.sin(t + y):.1f}" cy="{(y + t * sp) % 1920:.1f}" r="{r:.1f}" fill="#fff" opacity="{op * r / 5:.2f}"/>' for x, y, r, sp in FLAKES)

ICE_DEFS = ('<defs><linearGradient id="ice" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e6f7ff"/>'
            '<stop offset=".25" stop-color="#9fdcf7"/><stop offset="1" stop-color="#2f7fae"/></linearGradient></defs>')

def slab(y=980, h=150, layer=0.0):
    s = [ICE_DEFS, f'<rect x="80" y="{y}" width="920" height="{h}" rx="22" fill="url(#ice)"/>',
         f'<path d="M 120 {y + 8} H 960" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".8"/>',
         f'<path d="M 300 {y + 40} l 40 30 l -20 40 M 700 {y + 30} l -30 50 l 30 30" stroke="#ffffff" stroke-width="3" fill="none" opacity=".35"/>']
    if layer > 0:
        s.append(f'<rect x="80" y="{y - 14}" width="920" height="22" rx="11" fill="{CYAN}" opacity="{0.5 * layer:.2f}" filter="url(#soft)"/>'
                 f'<rect x="80" y="{y - 6}" width="920" height="10" rx="5" fill="#bff0ff" opacity="{0.9 * layer:.2f}"/>')
    return "".join(s)

def shoe(x, y, rot=0, sc=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sc})">'
            '<path d="M -130 0 C -134 -70 -70 -96 -24 -96 L 8 -64 C 54 -54 110 -42 134 -14 C 142 -4 138 4 128 4 Z" fill="#eef2f7"/>'
            '<path d="M -36 -84 L -8 -56 M -52 -76 L -22 -48 M -66 -66 L -38 -40" stroke="#9aa6b8" stroke-width="6" stroke-linecap="round"/>'
            '<path d="M -130 -40 C -100 -46 -80 -46 -60 -38" stroke="#6fd3ff" stroke-width="8" fill="none" stroke-linecap="round"/>'
            '<rect x="-138" y="0" width="282" height="26" rx="13" fill="#2c3647"/></g>')

def stamp_x(t, a, cx, cy, label):
    k = back(prog(t, a, a + 0.35))
    if k <= 0: return ""
    sc = lerp(1.8, 1.0, k); op = clamp(k)
    return (f'<g opacity="{op:.2f}" transform="translate({cx} {cy}) scale({sc:.3f}) rotate(-8)">'
            f'<rect x="-210" y="-62" width="420" height="124" rx="18" fill="none" stroke="{RED}" stroke-width="10"/>'
            + txt(0, 22, label, 60, fill=RED, weight=900) + '</g>')

# 1. 훅 — 미끄러지는 신발
def s1(t, d):
    p = eio(prog(t, 0.2, 2.2))
    x = lerp(220, 720, p)
    rot = -18 * eo(prog(t, 1.5, 2.4))
    lines = "".join(f'<line x1="{x - 170 - 50 * i:.1f}" y1="{930 + 22 * i}" x2="{x - 260 - 50 * i:.1f}" y2="{930 + 22 * i}" stroke="#bfefff" stroke-width="6" stroke-linecap="round" opacity="{0.6 * (1 - prog(t, 2.2, 2.8)):.2f}"/>' for i in range(3))
    return snow(t, 0.3) + slab() + lines + shoe(x, 972 - 4, rot, 1.15)

# 2. 교과서 설명 + X
def s2(t, d):
    press = eio(prog(t, 0.4, 1.4))
    water = eo(prog(t, 1.4, 2.2))
    s = [f'<rect x="110" y="470" width="860" height="680" rx="36" fill="#0d1820" stroke="#243b4a" stroke-width="3"/>',
         txt(CX, 540, "흔한 교과서 설명", 34, fill="#9fb8c8", weight=700)]
    s.append(slab(900, 120, 0))
    s.append(f'<rect x="300" y="900" width="480" height="{14 * water:.1f}" fill="#3aa8ff" opacity=".85"/>')
    s.append(shoe(CX, 896 - 30 * (1 - press), 0, 1.2))
    for i in (-1, 0, 1):
        ay = 640 + 40 * press
        s.append(f'<path d="M {CX + 120 * i} {ay - 60:.1f} v 60 m -22 -22 l 22 22 l 22 -22" stroke="{CYAN}" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    s.append(txt(CX, 1095, "압력 → 녹음 → 물 한 겹", 36, weight=700, op=water))
    s.append(stamp_x(t, 3.6, CX, 760, "정말일까?"))
    return "".join(s)

# 3·4. 온도계
def thermo(x, temp, label_top, t):
    y0 = 600; scale = 19  # 0℃ 위치, ℃당 픽셀
    level = y0 - temp * scale
    s = [f'<rect x="{x - 34}" y="520" width="68" height="560" rx="34" fill="#16232d" stroke="#d7e3ec" stroke-width="5"/>',
         f'<circle cx="{x}" cy="1110" r="62" fill="#16232d" stroke="#d7e3ec" stroke-width="5"/>',
         f'<rect x="{x - 18}" y="{level:.1f}" width="36" height="{1110 - level:.1f}" rx="18" fill="{CYAN}"/>',
         f'<circle cx="{x}" cy="1110" r="46" fill="{CYAN}"/>']
    for tt in range(0, -25, -5):
        yy = y0 - tt * scale
        s.append(f'<line x1="{x + 40}" y1="{yy}" x2="{x + 66}" y2="{yy}" stroke="#d7e3ec" stroke-width="4"/>')
        s.append(txt(x + 80, yy + 11, f"{tt}℃", 28, fill="#9fb8c8", weight=500, anchor="start"))
    return "".join(s)

def s3(t, d):
    k = eio(prog(t, 0.6, 2.4))
    temp = lerp(0, -3.5, k)
    s = [thermo(330, temp, "", t)]
    s.append(txt(740, 720, "스케이트 날 압력으로", 36, fill="#c9d8e3", weight=700))
    s.append(txt(740, 768, "낮아지는 녹는점", 36, fill="#c9d8e3", weight=700))
    s.append(txt(740, 900, f"{temp:.1f}℃", 120, fill=CYAN, weight=900))
    s.append(txt(740, 960, "1886년 졸리(J. Joly)의 계산", 28, fill="#7f97a8", weight=500, op=prog(t, 2.4, 3.0)))
    return "".join(s)

def s4(t, d):
    k = eio(prog(t, 0.3, 2.2))
    temp = lerp(-3.5, -20, k)
    s = [snow(t, 0.4), thermo(250, temp, "", t)]
    # 스키 슬로프와 스키어
    s.append(f'<path d="M 420 640 L 1000 1060 L 1000 1130 L 420 1130 Z" fill="#e8f4fb" opacity=".9"/>')
    p = eio(prog(t, 1.0, 4.6)); sx = lerp(470, 900, p); sy = lerp(640, 952, p) - 6
    ang = math.degrees(math.atan2(420, 580))
    s.append(f'<g transform="translate({sx:.1f} {sy:.1f}) rotate({ang:.1f})">'
             f'<rect x="-70" y="-6" width="150" height="10" rx="5" fill="{CYAN}"/>'
             f'<path d="M -10 -8 L 0 -70 L 20 -110" stroke="#1d2a35" stroke-width="20" stroke-linecap="round" fill="none"/>'
             f'<circle cx="26" cy="-136" r="20" fill="#1d2a35"/><path d="M 4 -96 L 50 -70" stroke="#1d2a35" stroke-width="12" stroke-linecap="round"/></g>')
    s.append(txt(740, 590, f"{temp:.0f}℃", 96, fill=CYAN, weight=900, op=eo(prog(t, 0, 0.5))))
    s.append(txt(740, 640, "스키장", 34, fill="#c9d8e3", weight=700))
    return "".join(s)

# 5·6. 분자 격자
def lattice(t, top_glow=0.0, zoom=1.0):
    s = [f'<g transform="translate({CX} 860) scale({zoom:.3f}) translate({-CX} -860)">']
    pts = {}
    for i in range(6):
        amp = [16, 6, 1.5, 0, 0, 0][i]
        for j in range(9):
            x = 160 + j * 95 + (47 if i % 2 else 0)
            y = 640 + i * 88
            if x > 940: continue
            ph = i * 1.7 + j * 2.3
            x += amp * math.sin(t * 9 + ph); y += amp * math.cos(t * 7.3 + ph * 1.3)
            pts[(i, j)] = (x, y)
    for (i, j), (x, y) in pts.items():
        for n in [(i, j + 1), (i + 1, j), (i + 1, j + (1 if i % 2 else -1))]:
            if n in pts:
                x2, y2 = pts[n]
                op = 0.25 + 0.15 * math.sin(t * 6 + j) if i == 0 else 0.75
                s.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#4f8fb3" stroke-width="5" opacity="{op:.2f}"/>')
    for (i, j), (x, y) in pts.items():
        a = (t * (3 if i == 0 else 0.3) + j) if i < 2 else j * 0.7
        for da in (-0.9, 0.9):
            s.append(f'<circle cx="{x + 24 * math.cos(a + da):.1f}" cy="{y + 24 * math.sin(a + da):.1f}" r="9" fill="#ffffff" opacity=".85"/>')
        col = "#bff0ff" if i == 0 else "#e8f7ff"
        s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="19" fill="{col}"/>')
    if top_glow > 0:
        s.append(f'<rect x="110" y="600" width="860" height="80" rx="40" fill="{CYAN}" opacity="{0.22 * top_glow:.2f}"/>'
                 f'<rect x="110" y="600" width="860" height="80" rx="40" fill="none" stroke="{CYAN}" stroke-width="4" opacity="{top_glow:.2f}" stroke-dasharray="14 10"/>')
    s.append('</g>')
    return "".join(s)

def s5(t, d):
    z = lerp(1.35, 1.0, eio(prog(t, 0, 1.4)))
    lab = eo(prog(t, 3.8, 4.4))
    return (lattice(t, 0, z) +
            f'<g opacity="{lab:.2f}">' + txt(1000, 560, "표면: 흔들흔들", 34, fill=CYAN, weight=900, anchor="end") +
            txt(1000, 1170, "안쪽: 꽉 붙잡힘", 34, fill="#c9d8e3", weight=700, anchor="end") + '</g>')

def s6(t, d):
    g = eo(prog(t, 0.2, 0.9))
    s = lattice(t, g)
    s += f'<g opacity="{g:.2f}">' + txt(CX, 570, "예비 융해층 — 영하에서도 물처럼", 38, fill=CYAN, weight=900) + '</g>'
    k = back(prog(t, 3.0, 3.5))
    if k > 0:
        s += (f'<g opacity="{clamp(k):.2f}" transform="translate({CX} 1150) scale({lerp(.7, 1, clamp(k)):.3f})">'
              f'<rect x="-250" y="-46" width="500" height="80" rx="40" fill="#f2b84b"/>' + txt(0, 8, "1859 · 패러데이", 38, fill="#1a1408", weight=900) + '</g>')
    return s

# 7. 아직 연구 중
def s7(t, d):
    s = []
    for i, (lab, yr) in enumerate([("압력 융해설", "1800년대"), ("마찰열 설", "1939"), ("표면 분자 시뮬레이션", "2025")]):
        k = eo(prog(t, 0.2 + 0.45 * i, 0.8 + 0.45 * i))
        y = 600 + i * 170
        s.append(f'<g opacity="{k:.2f}" transform="translate({60 * (1 - k):.1f} 0)">'
                 f'<rect x="150" y="{y}" width="780" height="130" rx="26" fill="#0f1e28" stroke="#28495c" stroke-width="3"/>'
                 + txt(200, y + 80, yr, 34, fill="#7f97a8", weight=700, anchor="start")
                 + txt(420, y + 82, lab, 40, weight=900, anchor="start") + '</g>')
    q = eo(prog(t, 2.0, 2.6))
    s.append(f'<g opacity="{q:.2f}"><rect x="{CX - 160}" y="1110" width="320" height="70" rx="35" fill="{CYAN}"/>' + txt(CX, 1158, "아직 논쟁 중", 36, fill="#05202c", weight=900) + '</g>')
    return "".join(s)

# 8. 결론
def s8(t, d):
    a = eo(prog(t, 0, 0.8))
    return (snow(t, 0.3) + slab(980, 150, a) + shoe(CX, 940, 0, 1.15) +
            f'<g opacity="{eo(prog(t, 0.6, 1.2)):.2f}"><path d="M 820 960 C 860 860 880 820 900 780" stroke="{CYAN}" stroke-width="5" fill="none"/>' +
            txt(900, 750, "원래 있던 물 한 겹", 38, fill=CYAN, weight=900, anchor="end") + '</g>' +
            txt(CX, 1190, "참고: Physics Today(2005), Quanta Magazine(2025)", 24, fill="#7f97a8", weight=500, op=a))

for dur, fn in [(3.4, s1), (5.2, s2), (5.4, s3), (5.0, s4), (7.5, s5), (5.5, s6), (4.5, s7), (4.5, s8)]:
    v.scene(dur, fn)
v.cap(0.1, 3.4, '얼음이 왜 미끄러운지\n학교에서 배운 설명은 **사실 틀렸어요.**')
v.cap(3.4, 8.6, '보통은 밟을 때 **압력** 때문에\n살짝 녹아서 미끄럽다고 배우잖아요.')
v.cap(8.6, 14.0, '근데 계산해 보면, 스케이트 날로 눌러도\n녹는점은 고작 **몇 도**밖에 안 내려가요.')
v.cap(14.0, 19.0, '그럼 **영하 20도** 스키장에서는\n왜 미끄러울까요?')
v.cap(19.0, 22.6, '비밀은 얼음 **표면**에 있어요.')
v.cap(22.6, 26.5, '안쪽 분자들은 서로 꽉 붙잡고 있지만\n맨 위 분자는 **이웃이 적어서** 계속 흔들려요.')
v.cap(26.5, 29.5, '그래서 표면에는 영하에서도\n**물처럼 움직이는 얇은 층**이 생겨요.')
v.cap(29.5, 32.0, '이걸 처음 떠올린 사람이\n1859년의 ~~패러데이~~였죠.')
v.cap(32.0, 36.5, '정확히 어떻게 미끄러지는지는\n지금도 **연구 중**이에요.')
v.cap(36.5, 41.0, '결론! 얼음은 밟기 전부터\n**이미 미끄럽다.**')

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "stills":
        for s in [1.5, 6.5, 12.0, 17.5, 21.0, 25.0, 31.0, 35.0, 39.5]:
            still(v, s, f"out/i_{s:04.1f}.png")
    else:
        render(v, "out/ice.mp4")
