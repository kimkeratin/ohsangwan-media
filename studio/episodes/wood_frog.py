import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from engine import *

ICE, GOLD, RED = "#7fd8ff", "#f2b84b", "#ff6b6b"
v = Video("wood_frog", ["얼었다 녹아도", "**살아나는 개구리?**"], ICE, bg=("#13283a", "#05090d"))
CX, CY = 540, 800
rnd = random.Random(11)
FLAKES = [(rnd.uniform(0, 1080), rnd.uniform(0, 1920), rnd.uniform(2, 5), rnd.uniform(25, 70)) for _ in range(70)]
FROST = [(rnd.uniform(-170, 170), rnd.uniform(-170, 160), rnd.uniform(3, 8)) for _ in range(40)]

def snow(t, op=0.45):
    return "".join(f'<circle cx="{x + 14 * math.sin(t + y):.1f}" cy="{(y + t * sp) % 1920:.1f}" r="{r:.1f}" fill="#fff" opacity="{op * r / 5:.2f}"/>' for x, y, r, sp in FLAKES)

def frog(x, y, s, frozen=0.0, squash=1.0):
    body, belly, mask = mix("#a77b4f", "#b9dcf2", frozen), mix("#dcbc8c", "#e8f6ff", frozen), mix("#4a3424", "#7d9db3", frozen)
    pupil = mix("#14100c", "#e9f4fb", frozen)
    g = [f'<g transform="translate({x:.1f} {y:.1f}) scale({s * (2 - squash):.3f} {s * squash:.3f})">']
    for sx in (1, -1):
        g.append(f'<ellipse cx="{150 * sx}" cy="90" rx="95" ry="58" transform="rotate({-25 * sx} {150 * sx} 90)" fill="{body}"/>')
        g.append(f'<ellipse cx="{205 * sx}" cy="150" rx="60" ry="20" fill="{body}"/>')
        g.append(f'<ellipse cx="{85 * sx}" cy="150" rx="28" ry="42" fill="{body}"/>')
    g.append(f'<ellipse cx="0" cy="40" rx="150" ry="125" fill="{body}"/>')
    g.append(f'<ellipse cx="0" cy="75" rx="95" ry="80" fill="{belly}"/>')
    g.append(f'<ellipse cx="0" cy="-55" rx="125" ry="88" fill="{body}"/>')
    for sx in (1, -1):
        g.append(f'<path d="M {40 * sx} -80 Q {120 * sx} -70 {135 * sx} -20 Q {95 * sx} -40 {40 * sx} -55 Z" fill="{mask}"/>')
        g.append(f'<circle cx="{68 * sx}" cy="-118" r="38" fill="{body}"/><circle cx="{68 * sx}" cy="-120" r="26" fill="#f4efe2"/>')
        g.append(f'<circle cx="{68 * sx}" cy="-120" r="15" fill="{pupil}"/>')
    g.append(f'<path d="M -70 -25 Q 0 10 70 -25" stroke="{mask}" stroke-width="6" fill="none" stroke-linecap="round"/>')
    if frozen > 0:
        g.append(f'<g opacity="{frozen:.2f}">' + "".join(f'<path d="M {fx:.0f} {fy - fr:.0f} L {fx + fr * .3:.0f} {fy:.0f} L {fx:.0f} {fy + fr:.0f} L {fx - fr * .3:.0f} {fy:.0f} Z" fill="#fff"/>' for fx, fy, fr in FROST) + '</g>')
    g.append('</g>')
    return "".join(g)

def leaf(x, y, w, col="#6b5a2e"):
    return (f'<path d="M {x - w} {y} Q {x} {y - w * .45} {x + w} {y} Q {x} {y + w * .45} {x - w} {y} Z" fill="{col}"/>'
            f'<path d="M {x - w + 30} {y} L {x + w - 30} {y}" stroke="#4d4020" stroke-width="5"/>')

def ecg(x, y, w, t, beat=0.0, col=RED):
    pts = []
    for i in range(0, w + 1, 6):
        u = i / w; yy = 0
        if beat > 0 and 0.45 < u < 0.6:
            yy = -beat * 70 * math.sin((u - 0.45) / 0.15 * math.pi * 2)
        pts.append(f"{x + i},{y + yy:.1f}")
    return f'<polyline points="{" ".join(pts)}" fill="none" stroke="{col}" stroke-width="6" stroke-linejoin="round"/>'

def label(x, y, s, col=None, size=36, op=1.0):
    return txt(x, y, s, size, fill=col or "#c9d8e3", weight=700, op=op)

# 1. 꽁꽁 언 개구리, 심장 정지
def s1(t, d):
    a = eo(prog(t, 0, 0.6))
    s = snow(t, 0.4) + leaf(CX, 990, 330) + frog(CX, 900 + 40 * (1 - a), 0.95, 1.0)
    s += f'<g opacity="{eo(prog(t, 0.8, 1.4)):.2f}"><rect x="640" y="460" width="330" height="150" rx="24" fill="#0b1620" stroke="#2a4256" stroke-width="3"/>' + ecg(665, 545, 280, t) + label(805, 500, "심박 0", RED, 30) + '</g>'
    return s

# 2. 녹아서 다시 폴짝
def s2(t, d):
    fz = 1 - eio(prog(t, 0.2, 2.0))
    j = prog(t, 2.2, 3.4); hop = math.sin(j * math.pi) * 230 if 0 < j < 1 else 0
    sq = 1.0 - 0.12 * math.exp(-((t - 2.15) ** 2) / 0.01)
    s = f'<circle cx="540" cy="830" r="350" fill="#2f6b3a" opacity="{0.25 * (1 - fz):.2f}"/>' + leaf(CX, 990, 330, mix("#6b5a2e", "#5c8a3a", 1 - fz))
    s += frog(CX, 900 - hop, 0.95, fz, sq)
    s += "".join(f'<circle cx="{CX + 260 * math.cos(k):.0f}" cy="{830 + 260 * math.sin(k):.0f}" r="10" fill="#c8f04d" opacity="{(1 - fz) * 0.8:.2f}"/>' for k in [0.3, 1.3, 2.4, 3.6, 4.6, 5.6])
    return s

# 3. 몸속 물의 2/3가 얼음
def s3(t, d):
    lvl = eio(prog(t, 0.4, 2.6)) * (2 / 3)
    top, bot = 520, 1080; yl = bot - (bot - top) * lvl
    s = ['<defs><clipPath id="fb"><ellipse cx="540" cy="830" rx="250" ry="290"/></clipPath></defs>']
    s.append('<ellipse cx="540" cy="830" rx="250" ry="290" fill="#2b2016" stroke="#a77b4f" stroke-width="8"/>')
    s.append(f'<g clip-path="url(#fb)"><rect x="280" y="{yl:.1f}" width="520" height="{bot - yl + 60:.1f}" fill="{ICE}" opacity=".85"/>'
             + "".join(f'<path d="M {300 + 60 * k} {yl + 30 + (k % 3) * 40:.0f} l 18 -18 l 18 18 l -18 18 Z" fill="#fff" opacity=".7"/>' for k in range(8)) + '</g>')
    s.append(f'<path d="M 790 {yl:.1f} h 40" stroke="{ICE}" stroke-width="5"/>')
    s.append(txt(840, yl + 16, f"{lvl * 100:.0f}%", 54, fill=ICE, weight=900, anchor="start"))
    s.append(label(540, 1170, "몸속 물 중 얼음이 되는 비율", op=eo(prog(t, 0.5, 1.0))))
    return "".join(s)

# 4. 세포 속이 얼면 찢어진다
def crystal(x, y, r, col="#e8f7ff"):
    return "".join(f'<line x1="{x}" y1="{y}" x2="{x + r * math.cos(a):.1f}" y2="{y + r * math.sin(a):.1f}" stroke="{col}" stroke-width="7" stroke-linecap="round"/>' for a in [k * math.pi / 3 for k in range(6)])

def s4(t, d):
    g = eo(prog(t, 0.3, 2.2)); crack = eo(prog(t, 2.4, 3.0))
    s = [f'<circle cx="540" cy="820" r="260" fill="#1d3a4a" stroke="#9fd0e8" stroke-width="10"/>']
    for (dx, dy) in [(-80, -60), (90, -20), (-20, 90), (60, 120), (-110, 60)]:
        s.append(crystal(540 + dx, 820 + dy, 30 + 120 * g))
    if crack > 0:
        s.append(f'<path d="M 700 620 l 40 50 l -30 30 l 50 45" stroke="{RED}" stroke-width="12" fill="none" opacity="{crack:.2f}" stroke-linejoin="round"/>')
        s.append(f'<path d="M 330 960 l -40 30 l 30 30 l -45 40" stroke="{RED}" stroke-width="12" fill="none" opacity="{crack:.2f}" stroke-linejoin="round"/>')
    s.append(label(540, 1150, "세포 안에서 얼면 → 찢어짐", RED if crack > .5 else None, op=eo(prog(t, 0.4, 0.9))))
    return "".join(s)

# 5. 간에서 포도당
def hexa(x, y, r, col=GOLD, op=1.0):
    return f'<polygon points="{" ".join(f"{x + r * math.cos(a):.1f},{y + r * math.sin(a):.1f}" for a in [k * math.pi / 3 for k in range(6)])}" fill="{col}" opacity="{op:.2f}"/>'

def s5(t, d):
    s = ['<path d="M 150 700 C 150 600 330 560 420 640 C 470 690 430 820 330 860 C 230 900 150 820 150 700 Z" fill="#8a3b33"/>', label(290, 940, "간")]
    for k, cy in enumerate([620, 820, 1020]):
        s.append(f'<circle cx="850" cy="{cy}" r="85" fill="#1d3a4a" stroke="#9fd0e8" stroke-width="6"/>')
    for i in range(26):
        p = (t * 0.45 + i / 26) % 1.0
        cy = [620, 820, 1020][i % 3]
        x = lerp(380, 850, p); y = lerp(730, cy, eio(p)) + 20 * math.sin(i + t * 3)
        s.append(hexa(x, y, 14, op=min(1, p * 4) * eo(prog(t, 0.2, 0.8))))
    s.append(label(600, 1170, "포도당을 세포마다 꽉꽉", GOLD, op=eo(prog(t, 0.5, 1.0))))
    return "".join(s)

# 6. 시럽 세포, 얼음은 바깥에만
def s6(t, d):
    a = eo(prog(t, 0.2, 1.2)); g = eo(prog(t, 1.0, 2.8))
    s = [f'<circle cx="540" cy="820" r="230" fill="#c9862f" opacity="{0.25 + 0.55 * a:.2f}" stroke="#9fd0e8" stroke-width="10"/>']
    for i in range(14):
        ang = i * 2.4; rr = 60 + (i * 37) % 140
        s.append(hexa(540 + rr * math.cos(ang), 820 + rr * math.sin(ang), 16, op=a))
    for k in range(10):
        ang = k * math.pi / 5 + 0.3
        if abs(math.sin(ang) - 1) < 0.25: continue
        s.append(crystal(540 + 330 * math.cos(ang), 820 + 330 * math.sin(ang), 20 + 45 * g))
    s.append(f'<rect x="400" y="770" width="280" height="64" rx="32" fill="#000" fill-opacity=".45" opacity="{a:.2f}"/>' + label(540, 815, "안: 안 얼어요", "#fff4dc", 38, op=a))
    s.append(label(540, 1215, "얼음은 세포 바깥에만", ICE, op=g))
    return "".join(s)

# 7. 최대 7개월
def s7(t, d):
    k = eio(prog(t, 0.4, 2.8)); m = 7 * k
    s = [snow(t, 0.5), txt(540, 790, f"{m:.0f}", 260, fill=ICE, weight=900), txt(540, 880, "개월", 60, weight=900)]
    s.append('<rect x="180" y="960" width="720" height="40" rx="20" fill="#1b2a36"/>')
    s.append(f'<rect x="180" y="960" width="{720 * k:.1f}" height="40" rx="20" fill="{ICE}"/>')
    s.append(label(540, 1080, "알래스카 숲개구리 · 언 채로 버틴 최장 기간", op=eo(prog(t, 0.6, 1.2))))
    s.append(frog(220, 600, 0.38, 1.0))
    return "".join(s)

# 8. 심장은 왜 다시 뛸까
def s8(t, d):
    beat = math.exp(-((t - 2.6) ** 2) / 0.05)
    s = [f'<path d="M 540 760 C 540 640 360 620 360 740 C 360 840 480 900 540 960 C 600 900 720 840 720 740 C 720 620 540 640 540 760 Z" fill="{RED}" opacity="{0.55 + 0.45 * beat:.2f}" transform="translate(540 790) scale({1 + 0.08 * beat:.3f}) translate(-540 -790)"/>']
    s.append('<rect x="200" y="1010" width="680" height="140" rx="24" fill="#0b1620" stroke="#2a4256" stroke-width="3"/>' + ecg(230, 1085, 620, t, beat))
    s.append(txt(800, 660, "?", 150, fill=ICE, weight=900, op=eo(prog(t, 1.0, 1.6))))
    return "".join(s)

# 9. 장기 보존 연구
def s9(t, d):
    a = eo(prog(t, 0, 0.7))
    s = [frog(300, 860, 0.62, 0.6)]
    s.append(f'<g opacity="{a:.2f}"><rect x="620" y="700" width="300" height="260" rx="30" fill="#e8f1f6"/><rect x="620" y="700" width="300" height="70" rx="30" fill="#c5d6e0"/>'
             f'<rect x="745" y="790" width="50" height="140" rx="10" fill="{RED}"/><rect x="700" y="835" width="140" height="50" rx="10" fill="{RED}"/></g>')
    s.append(f'<path d="M 470 830 C 520 780 570 780 600 820" stroke="{ICE}" stroke-width="8" fill="none" stroke-linecap="round" opacity="{a:.2f}"/>')
    s.append(label(770, 1010, "장기 보존 연구", op=a))
    s.append(txt(540, 1150, "출처: 미국 국립공원관리청 · J Exp Biol (2014)", 24, fill="#7f97a8", weight=500, op=a))
    return "".join(s)

for fn in [s1, s2, s3, s4, s5, s6, s7, s8, s9]:
    v.scene(5.0, fn)
CAPS = ["이 개구리는 겨울마다 꽁꽁 얼어서\n**심장까지 멈춰요.**",
        "그런데 봄이 되면 녹아서\n다시 **폴짝** 뛰어다니죠.",
        "북미 숲개구리는 몸속 물의\n**3분의 2 가까이**가 얼음이 돼요.",
        "원래는 세포 속 물이 얼면\n얼음 결정에 **세포가 찢겨** 버려요.",
        "그래서 간에서 ~~포도당~~을 잔뜩 만들어\n세포마다 채워요.",
        "시럽처럼 진해진 세포 속은 안 얼고\n얼음은 **세포 바깥에만** 생기거든요.",
        "알래스카에선 이렇게 언 채로\n길게는 **7개월**까지 버틴대요.",
        "봄에 멈춘 심장이 어떻게 다시 뛰는지는\n**아직 아무도 몰라요.**",
        "그래도 과학자들은 이 개구리에게서\n**장기 보관법**을 배우고 있어요."]
for k, c in enumerate(CAPS):
    v.cap(0.1 if k == 0 else 5.0 * k, 5.0 * (k + 1), c)

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    for k in range(9):
        still(v, 5.0 * k + 3.2, f"out/wf_{k}.png")
