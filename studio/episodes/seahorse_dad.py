"""2026-12-09 18:30 — 해마는 아빠가 새끼를 낳는다.
출처: University of Sydney(2021, Placenta 논문 소개), National Geographic 'Seahorse Fathers Take Reins in Childbirth'."""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from engine import *

CY, GOLD, EGG, BODY, FEM, RED = "#5fd8ff", "#f2b84b", "#ffb547", "#d98a3a", "#c77dbb", "#ff6b6b"
v = Video("seahorse_dad", ["해마는", "**아빠가 새끼를 낳는다**"], CY, bg=("#123048", "#030a12"))
_HOOK = os.path.join(os.path.dirname(__file__), "..", "..", "media", "20261209_seahorse_A_thumb.png")
if os.path.exists(_HOOK):
    v.hook_art = image_art(_HOOK)
rnd = random.Random(21)
BUB = [(rnd.uniform(40, 1040), rnd.uniform(0, 1), rnd.uniform(4, 12)) for _ in range(26)]


def bubbles(t, op=1.0):
    out = []
    for x, ph, r in BUB:
        y = 1240 - ((ph + t * 0.08 * (12 / r)) % 1.0) * 760
        out.append(f'<circle cx="{x + 8 * math.sin(t + ph * 9):.0f}" cy="{y:.0f}" r="{r:.1f}" fill="none" stroke="#9fe3ff" stroke-width="2" opacity="{op * .35:.2f}"/>')
    return "".join(out)


def seaweed(x, h, t, col="#1f5a4a"):
    sw = 26 * math.sin(t * 1.2 + x)
    return f'<path d="M {x} 1240 Q {x + sw:.0f} {1240 - h * .5:.0f} {x - sw * .6:.0f} {1240 - h:.0f}" stroke="{col}" stroke-width="22" fill="none" stroke-linecap="round"/>'


def seahorse(x, y, s=1.0, col=BODY, flip=False, pouch=0.0, belly=1.0, rot=0.0, glow=None, babies=0, t=0.0, eye=True, belly_col=None):
    """옆모습 해마(왼쪽을 봄). pouch=육아낭 강조(0~1), belly=배 부풀기, glow=육아낭 발광색."""
    fx = -1 if flip else 1
    g = [f'<g transform="translate({x:.1f} {y:.1f}) scale({s * fx:.3f} {s:.3f}) rotate({rot:.1f})">']
    # 꼬리(말린 띠)
    g.append(f'<path d="M 30 150 C 60 260 120 320 70 390 C 30 440 -40 420 -40 370 C -40 330 10 320 18 360" stroke="{col}" stroke-width="38" fill="none" stroke-linecap="round"/>')
    # 몸통
    g.append(f'<path d="M 10 -170 C 110 -160 130 -60 120 20 C 110 110 80 160 30 170 C -20 160 -60 110 -70 40 C -80 -40 -60 -120 10 -170 Z" fill="{col}"/>')
    # 배(육아낭)
    bx, by, brx, bry = -48, 80, 62 * belly, 78 * belly
    if glow:
        g.append(f'<ellipse cx="{bx}" cy="{by}" rx="{brx + 30:.0f}" ry="{bry + 30:.0f}" fill="{glow}" opacity=".7" filter="url(#glow)"/>')
        g.append(f'<ellipse cx="{bx}" cy="{by}" rx="{brx:.0f}" ry="{bry:.0f}" fill="{glow}" opacity=".9"/>')
        g.append(f'<ellipse cx="{bx}" cy="{by}" rx="{brx * .7:.0f}" ry="{bry * .7:.0f}" fill="#eaffff" opacity=".6"/>')
    else:
        g.append(f'<ellipse cx="{bx}" cy="{by}" rx="{brx:.0f}" ry="{bry:.0f}" fill="{belly_col or mix(col, "#ffe2b8", .35)}"/>')
        if pouch > 0:
            g.append(f'<ellipse cx="{bx}" cy="{by}" rx="{brx + 8:.0f}" ry="{bry + 8:.0f}" fill="none" stroke="{CY}" stroke-width="7" opacity="{pouch:.2f}"/>')
    rr = random.Random(2)
    for k in range(babies):
        a = rr.uniform(0, 2 * math.pi); d = rr.uniform(0, .75)
        g.append(f'<circle cx="{bx + math.cos(a) * brx * d:.0f}" cy="{by + math.sin(a) * bry * d:.0f}" r="7" fill="{EGG if not glow else "#fff"}"/>')
    # 몸 마디
    for k in range(5):
        yy = -110 + k * 50
        g.append(f'<path d="M {60 + k * 6} {yy} q 30 6 50 24" stroke="#000" stroke-opacity=".18" stroke-width="6" fill="none"/>')
    # 등지느러미
    g.append(f'<path d="M 118 0 L 175 -30 L 170 50 L 118 60 Z" fill="{mix(col, "#ffffff", .3)}" opacity=".8"/>')
    # 머리 + 주둥이 + 왕관
    g.append(f'<ellipse cx="0" cy="-200" rx="78" ry="62" fill="{col}"/>')
    g.append(f'<path d="M -40 -222 L -190 -205 Q -205 -195 -190 -184 L -40 -170 Z" fill="{col}"/>')
    g.append(f'<path d="M 0 -258 L 18 -300 L 34 -262 L 50 -290 L 58 -246 Z" fill="{col}"/>')
    if eye:
        g.append(f'<circle cx="-6" cy="-212" r="16" fill="#fff"/><circle cx="-10" cy="-212" r="8" fill="#111"/>')
    g.append('</g>')
    return "".join(g)


def label(x, y, s, col="#cfd6e6", size=40, op=1.0, weight=900, anchor="middle"):
    return txt(x, y, s, size, fill=col, weight=weight, op=op, anchor=anchor)


def sea(t):
    return bubbles(t) + seaweed(110, 300, t) + seaweed(170, 220, t + 1) + seaweed(950, 340, t + 2) + '<rect x="0" y="1225" width="1080" height="20" fill="#0c2230"/>'


def fry(x, y, s, op):
    return f'<g opacity="{op:.2f}">{seahorse(x, y, s, col="#e0a060", eye=False)}</g>'


# 1. 배를 부풀린 아빠 해마 → 새끼가 쏟아져 나옴
def s1(t, d):
    s = [sea(t), seahorse(560, 820, 1.2, belly=1.25, rot=4 * math.sin(t), pouch=1.0)]
    rr = random.Random(3)
    for k in range(14):
        ph = prog(t, 1.4 + k * 0.08, 3.8 + k * 0.08)
        if ph <= 0: continue
        ang = rr.uniform(2.4, 4.0)
        s.append(fry(480 + math.cos(ang) * 420 * eo(ph), 920 + math.sin(ang) * 300 * eo(ph) - 120 * ph, 0.12, min(1, (1 - ph) * 3)))
    s.append(label(820, 560, "♂ 아빠", CY, 54, op=eo(prog(t, 0.3, 0.8))))
    return "".join(s)


# 2. 왜 하필 수컷?
def s2(t, d):
    s = [sea(t)]
    s.append(seahorse(330, 860, 0.9, col=FEM, flip=True, belly=.8))
    s.append(seahorse(760, 860, 0.9, belly=1.15, pouch=.8))
    s.append(label(300, 560, "♀ 엄마", FEM, 50))
    s.append(label(760, 560, "♂ 아빠", CY, 50))
    s.append(txt(560, 1180, "왜?", 120, fill=GOLD, weight=900, op=eo(prog(t, 0.8, 1.3))))
    return "".join(s)


# 3. 짝짓기 춤 → 암컷이 알을 주머니에
def s3(t, d):
    near = eio(prog(t, 0.2, 1.6))
    s = [sea(t)]
    fx = lerp(280, 430, near); mx = lerp(800, 650, near)
    s.append(seahorse(fx, 860 + 10 * math.sin(t * 2), 0.85, col=FEM, flip=True, belly=.8, rot=6 * math.sin(t * 2)))
    s.append(seahorse(mx, 860 - 10 * math.sin(t * 2), 0.85, belly=1.0, pouch=1.0, rot=-6 * math.sin(t * 2)))
    for k in range(9):
        ph = prog(t, 1.8 + k * 0.12, 2.6 + k * 0.12)
        if 0 < ph < 1:
            x = lerp(fx + 50, mx - 40, ph); y = 920 + 20 * math.sin(ph * math.pi)
            s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="10" fill="{EGG}"/>')
    s.append(label(540, 560, "짝짓기 춤 → 알 전달", GOLD, 46, op=eo(prog(t, 0.4, 1.0))))
    return "".join(s)


# 4. 주머니 안에서 수정, 입구를 닫음
def s4(t, d):
    a = eo(prog(t, 0.2, 0.9)); close = eio(prog(t, 1.6, 2.6))
    s = [sea(t), seahorse(330, 880, 0.9, belly=1.1, babies=10)]
    s.append(f'<line x1="330" y1="960" x2="560" y2="880" stroke="#fff" stroke-width="5" opacity="{a:.2f}"/>')
    s.append(f'<g opacity="{a:.2f}"><circle cx="760" cy="850" r="230" fill="#0e2232" stroke="#fff" stroke-width="6"/>'
             f'<ellipse cx="760" cy="880" rx="180" ry="190" fill="{mix(BODY, "#ffe2b8", .35)}"/>')
    rr = random.Random(8)
    for k in range(18):
        ang = rr.uniform(0, 6.28); dd = rr.uniform(0, 120)
        s.append(f'<circle cx="{760 + math.cos(ang) * dd:.0f}" cy="{900 + math.sin(ang) * dd:.0f}" r="16" fill="{EGG}"/><circle cx="{756 + math.cos(ang) * dd:.0f}" cy="{895 + math.sin(ang) * dd:.0f}" r="5" fill="#fff" opacity=".7"/>')
    gap = 70 * (1 - close)
    s.append(f'<path d="M {760 - gap:.0f} 690 L 760 700 L {760 + gap:.0f} 690" stroke="#7a4a20" stroke-width="12" fill="none" stroke-linecap="round"/></g>')
    s.append(label(760, 1150, "주머니 안 수정 → 입구 닫힘", GOLD, 40, op=eo(prog(t, 0.8, 1.4))))
    return "".join(s)


# 5. 주머니가 사람 태반처럼 변한다
def s5(t, d):
    a = eo(prog(t, 0.2, 0.8)); b = eo(prog(t, 1.2, 1.8))
    s = [sea(t)]
    s.append(seahorse(300, 880, 0.85, belly=1.2, pouch=1.0))
    s.append(txt(560, 900, "≈", 120, fill="#fff", weight=900, op=b))
    s.append(f'<g opacity="{b:.2f}"><circle cx="820" cy="880" r="160" fill="#4a1a2a" stroke="{RED}" stroke-width="6"/>')
    for k in range(10):
        ang = k * 0.628
        s.append(f'<path d="M 820 880 q {math.cos(ang) * 60:.0f} {math.sin(ang) * 30:.0f} {math.cos(ang) * 140:.0f} {math.sin(ang) * 140:.0f}" stroke="{RED}" stroke-width="5" fill="none"/>')
    s.append('</g>')
    s.append(label(300, 560, "해마 육아낭", CY, 44, op=a))
    s.append(label(820, 560, "사람 태반", RED, 44, op=b))
    s.append(label(540, 1180, "혈관이 자라는 태반 같은 구조", GOLD, 40, op=eo(prog(t, 2.0, 2.6))))
    return "".join(s)


# 6. 혈관이 촘촘해져 산소·영양 공급, CO2 제거
def s6(t, d):
    grow = eio(prog(t, 0.2, 2.2))
    s = [f'<ellipse cx="540" cy="860" rx="360" ry="330" fill="{mix(BODY, "#ffe2b8", .35)}" opacity=".95"/>']
    rr = random.Random(12)
    for k in range(int(24 * grow)):
        x0, y0 = rr.uniform(220, 860), rr.uniform(560, 1160)
        s.append(f'<path d="M {x0:.0f} {y0:.0f} q {rr.uniform(-60, 60):.0f} {rr.uniform(-60, 60):.0f} {rr.uniform(-110, 110):.0f} {rr.uniform(-110, 110):.0f}" stroke="{RED}" stroke-width="5" fill="none" opacity=".85"/>')
    for x, y in [(430, 800), (640, 760), (520, 960), (700, 960)]:
        s.append(seahorse(x, y, 0.16, col="#e0a060", eye=False))
    ph = (t * 0.7) % 1.0
    for k, (txt_, col, dirn) in enumerate([("O₂", "#7fe0ff", 1), ("영양", GOLD, 1), ("CO₂", "#aab", -1)]):
        y = 620 + k * 240
        x = 120 + ph * 160 if dirn > 0 else 280 - ph * 160
        s.append(label(x, y, txt_ + (" →" if dirn > 0 else " ←"), col, 46, op=eo(prog(t, 1.0, 1.5))))
    s.append(label(540, 1220, "임신 막바지일수록 혈관 ↑", "#cfd6e6", 38, op=eo(prog(t, 2.0, 2.6))))
    return "".join(s)


# 7. 종에 따라 열흘~한 달
def s7(t, d):
    a = eio(prog(t, 0.3, 2.4))
    s = [sea(t)]
    for k in range(30):
        x = 140 + (k % 10) * 82; y = 620 + (k // 10) * 110
        on = k < 10 + 20 * a
        s.append(f'<rect x="{x}" y="{y}" width="70" height="92" rx="12" fill="{CY if k < 10 else (GOLD if on else "#1c2c3c")}" opacity="{1 if on else .7:.2f}"/>')
        s.append(txt(x + 35, y + 60, str(k + 1), 34, fill="#08121c" if on else "#5c6680", weight=900))
    s.append(label(540, 1020, "10일 ~ 약 30일", GOLD, 70, op=eo(prog(t, 1.8, 2.4))))
    s.append(label(540, 1100, "종마다 다름", "#9aa3b8", 38, op=eo(prog(t, 1.8, 2.4)), weight=700))
    return "".join(s)


# 8. 배를 수축시켜 많게는 천 마리 넘게
def s8(t, d):
    pulse = 1.15 + 0.1 * math.sin(t * 8) * (1 - prog(t, 1.2, 1.6))
    s = [sea(t), seahorse(300, 850, 1.0, belly=pulse, pouch=1.0, rot=-8)]
    rr = random.Random(5)
    n = 60
    for k in range(n):
        ph = prog(t, 1.2 + k * 0.03, 3.6 + k * 0.03)
        if ph <= 0: continue
        ang = rr.uniform(-1.3, 0.5); dist = rr.uniform(150, 650) * eo(ph)
        s.append(fry(250 + math.cos(ang) * dist + 60, 900 + math.sin(ang) * dist * .7 - 200 * ph, 0.08, .9))
    cnt = int(1000 * eio(prog(t, 1.4, 3.6)))
    lo = eo(prog(t, 1.2, 1.6))
    s.append(f'<rect x="560" y="1100" width="400" height="120" rx="24" fill="#000" fill-opacity="{.55 * lo:.2f}"/>')
    s.append(label(760, 1140, "많게는", "#cfd6e6", 30, op=lo, weight=700))
    s.append(label(760, 1200, f"{cnt:,}+ 마리", GOLD, 60, op=lo))
    return "".join(s)


# 9. 수컷이 품는 동안 암컷은 다음 알을 만든다
def s9(t, d):
    a = eio(prog(t, 0.3, 2.4))
    s = [sea(t)]
    s.append(seahorse(300, 830, 0.75, belly=1.2, babies=10))
    s.append(seahorse(780, 830, 0.75, col=FEM, flip=True, belly=.85))
    for i, (x, col, txt_) in enumerate([(300, CY, "♂ 새끼 품기"), (780, FEM, "♀ 다음 알 준비")]):
        s.append(f'<rect x="{x - 180}" y="1130" width="360" height="26" rx="13" fill="#1c2c3c"/>'
                 f'<rect x="{x - 180}" y="1130" width="{360 * a:.0f}" height="26" rx="13" fill="{col}"/>')
        s.append(label(x, 1200, txt_, col, 38))
    for k in range(int(8 * a)):
        s.append(f'<circle cx="{740 + (k % 4) * 22}" cy="{900 + (k // 4) * 22}" r="9" fill="{EGG}"/>')
    s.append(label(540, 560, "동시에 진행", GOLD, 48, op=eo(prog(t, 0.6, 1.2))))
    return "".join(s)


# 10. 번식 간격이 짧아진다(가설)
def s10(t, d):
    a = eo(prog(t, 0.2, 0.9)); b = eio(prog(t, 1.2, 2.6))
    s = [sea(t)]
    s.append(label(140, 690, "혼자 다 하면", "#9aa3b8", 36, anchor="start", op=a))
    s.append(f'<rect x="140" y="720" width="800" height="50" rx="25" fill="#5c6680" opacity="{a:.2f}"/>')
    s.append(label(140, 900, "나눠서 하면", CY, 36, anchor="start", op=a))
    w = lerp(800, 440, b)
    s.append(f'<rect x="140" y="930" width="{w:.0f}" height="50" rx="25" fill="{CY}" opacity="{a:.2f}"/>')
    s.append(label(540, 1110, "번식 간격 ↓", GOLD, 70, op=eo(prog(t, 2.0, 2.6))))
    s.append(label(540, 1190, "유력한 가설 (확정 아님)", "#9aa3b8", 34, op=eo(prog(t, 2.0, 2.6)), weight=700))
    return "".join(s)


# 11. 아침 출산, 저녁 또 임신
def s11(t, d):
    k = eio(prog(t, 0.6, 2.4))
    s = [f'<rect x="0" y="470" width="1080" height="780" fill="{mix("#3a6a9a", "#0a1830", k)}" opacity=".5"/>', sea(t)]
    s.append(f'<circle cx="{lerp(200, 880, k):.0f}" cy="{620 + 120 * math.sin(k * math.pi) * -1 + 120:.0f}" r="50" fill="{mix("#ffd36b", "#e8eefc", k)}"/>')
    s.append(seahorse(540, 860, 0.95, belly=lerp(.95, 1.25, prog(t, 2.0, 3.0)), pouch=1.0))
    s.append(label(220, 1200, "아침 출산", GOLD, 44, op=eo(prog(t, 0.2, 0.7))))
    s.append(label(860, 1200, "저녁 또 임신", CY, 44, op=eo(prog(t, 2.0, 2.6))))
    s.append(txt(540, 1240, "출처: Univ. of Sydney(2021, Placenta) · National Geographic", 24, fill="#9aa3b8", weight=500, op=eo(prog(t, 1.0, 1.6))))
    return "".join(s)


FNS = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11]
for fn in FNS:
    v.scene(5.0, fn)
CAPS = ["해마는 아빠가 배를 부풀려\n**새끼를 직접 낳아요.**",
        "그런데 왜 하필\n**수컷이 임신**을 하는 걸까요?",
        "짝짓기 춤을 추던 암컷이\n수컷 배 주머니에 **알을 쏙** 넣어요.",
        "그러면 수컷이 주머니 안에서\n알을 **수정시키고 입구를 닫죠.**",
        "놀랍게도 이 주머니는\n**사람 태반처럼** 변해요.",
        "새끼가 클수록 **혈관이 촘촘**해져 산소와 영양을 주고\n이산화탄소도 빼 주죠.",
        "그렇게 종에 따라\n~~열흘에서 한 달~~쯤 품어요.",
        "때가 되면 배를 힘껏 수축시켜\n많게는 ~~천 마리~~ 넘게 **쏟아내요.**",
        "그런데 수컷이 품는 동안\n암컷은 **다음 알을** 미리 만들어 둬요.",
        "그래서 **번식 간격이 짧아진다**는 게\n유력한 가설이에요.",
        "실제로 아침에 출산하고\n**저녁에 또 임신**하는 아빠도 있어요."]
for k, c in enumerate(CAPS):
    v.cap(0.1 if k == 0 else 5.0 * k, 5.0 * (k + 1), c)

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    for k in range(len(FNS)):
        still(v, 5.0 * k + 3.2, f"out/sh_{k}.png")
