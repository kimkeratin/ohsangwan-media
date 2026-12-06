import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from engine import *

SUN, GOLD, RED, BLUE, WHITE = "#ffb347", "#f2b84b", "#ff6b6b", "#7cc4ff", "#fff4dc"
v = Video("sun_fusion", ["태양은", "**불타는 게 아니다**"], SUN, bg=("#3a2212", "#0a0604"))
rnd = random.Random(5)
STARS = [(rnd.uniform(0, 1080), rnd.uniform(420, 1250), rnd.uniform(1, 3)) for _ in range(60)]

def stars(op=0.5):
    return "".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="#fff" opacity="{op * r / 3:.2f}"/>' for x, y, r in STARS)

def sun(x, y, r, t, glow=1.0, core=0.0):
    g = [f'<circle cx="{x}" cy="{y}" r="{r * 1.25:.0f}" fill="{SUN}" opacity="{0.35 * glow:.2f}" filter="url(#glow)"/>',
         f'<circle cx="{x}" cy="{y}" r="{r:.0f}" fill="#ff9a2e"/>',
         f'<circle cx="{x - r * .15:.0f}" cy="{y - r * .15:.0f}" r="{r * .75:.0f}" fill="#ffc35c" opacity=".7"/>']
    for k in range(7):
        a = k * 0.9 + t * 0.2
        g.append(f'<circle cx="{x + r * .55 * math.cos(a):.0f}" cy="{y + r * .55 * math.sin(a):.0f}" r="{r * .12:.0f}" fill="#ffd27a" opacity=".45"/>')
    if core > 0:
        g.append(f'<circle cx="{x}" cy="{y}" r="{r * .3:.0f}" fill="{WHITE}" opacity="{core:.2f}"/>')
    return "".join(g)

def flame(x, y, s, t, col="#ff7a2e"):
    f = 1 + 0.08 * math.sin(t * 9 + x)
    return (f'<g transform="translate({x:.0f} {y:.0f}) scale({s:.2f} {s * f:.2f})"><path d="M 0 -90 C 40 -40 55 -10 40 25 C 30 50 -30 50 -40 25 C -55 -10 -30 -30 0 -90 Z" fill="{col}"/>'
            f'<path d="M 0 -35 C 20 -10 25 10 15 25 C 8 35 -8 35 -15 25 C -25 10 -15 -10 0 -35 Z" fill="#ffd27a"/></g>')

def label(x, y, s, col=None, size=36, op=1.0):
    return txt(x, y, s, size, fill=col or "#e3d3c3", weight=700, op=op)

def arrow(x1, y1, x2, y2, col, w=12, op=1.0):
    ang = math.atan2(y2 - y1, x2 - x1); h = w * 2.4
    p1 = (x2 - h * math.cos(ang - 0.5), y2 - h * math.sin(ang - 0.5)); p2 = (x2 - h * math.cos(ang + 0.5), y2 - h * math.sin(ang + 0.5))
    return (f'<g opacity="{op:.2f}"><line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2 - (h * .6) * math.cos(ang):.1f}" y2="{y2 - (h * .6) * math.sin(ang):.1f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
            f'<polygon points="{x2:.1f},{y2:.1f} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{col}"/></g>')

def particle(x, y, r, kind):
    col = RED if kind == "p" else "#9aa7b4"
    s = f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{col}"/>'
    if kind == "p": s += txt(x, y + r * .38, "+", r * 1.1, weight=900)
    return s

# 1. 불덩이? → X
def s1(t, d):
    x = eo(prog(t, 1.6, 2.2))
    s = stars() + sun(540, 800, 260, t)
    for k in range(8):
        a = k * math.pi / 4
        s += flame(540 + 300 * math.cos(a), 800 + 300 * math.sin(a), 0.8, t)
    s += f'<g opacity="{x:.2f}"><line x1="300" y1="560" x2="780" y2="1040" stroke="{RED}" stroke-width="34" stroke-linecap="round"/><line x1="780" y1="560" x2="300" y2="1040" stroke="{RED}" stroke-width="34" stroke-linecap="round"/></g>'
    return s

# 2. 석탄 태양 → 몇천 년
def s2(t, d):
    burn = eio(prog(t, 0.8, 4.2)); r = 260 * (1 - 0.85 * burn)
    s = [stars(), f'<circle cx="540" cy="780" r="{r:.0f}" fill="#2a2522" stroke="#4a3f38" stroke-width="8"/>']
    for k in range(10):
        a = k * 0.63 + 0.3
        s.append(f'<polygon points="{540 + r * .6 * math.cos(a):.0f},{780 + r * .6 * math.sin(a):.0f} {540 + r * .8 * math.cos(a + .2):.0f},{780 + r * .8 * math.sin(a + .2):.0f} {540 + r * .5 * math.cos(a + .3):.0f},{780 + r * .5 * math.sin(a + .3):.0f}" fill="#4a3f38"/>')
    for k in range(6):
        a = k * math.pi / 3 + 0.4
        s.append(flame(540 + (r + 20) * math.cos(a), 780 + (r + 20) * math.sin(a), 0.6 * (1 - burn), t))
    s.append(label(540, 1110, "석탄 태양의 수명", op=eo(prog(t, 0.2, 0.8))))
    s.append(txt(540, 1190, "몇천 년", 72, fill=RED, weight=900, op=eo(prog(t, 1.0, 1.6))))
    return "".join(s)

# 3. 46억 년
def s3(t, d):
    k = eio(prog(t, 0.3, 2.6))
    s = [stars(), sun(540, 700, 150, t), txt(540, 1000, f"{46 * k:.0f}억 년", 130, fill=GOLD, weight=900)]
    s.append('<rect x="180" y="1060" width="720" height="30" rx="15" fill="#3a2a1f"/>')
    s.append(f'<rect x="180" y="1060" width="{720 * k:.1f}" height="30" rx="15" fill="{SUN}"/>')
    return "".join(s)

# 4. 중력이 중심을 누름 → 1500만 도
def s4(t, d):
    c = eio(prog(t, 0.8, 3.0))
    s = [sun(540, 760, 250, t, core=c)]
    for k in range(8):
        a = k * math.pi / 4 + 0.2; p = (t * 0.6 + k * 0.1) % 1
        r1 = 370 - 120 * p
        s.append(arrow(540 + r1 * math.cos(a), 760 + r1 * math.sin(a), 540 + (r1 - 80) * math.cos(a), 760 + (r1 - 80) * math.sin(a), WHITE, 10, op=0.8))
    s.append(f'<rect x="780" y="480" width="200" height="74" rx="37" fill="#000" fill-opacity=".5" opacity="{eo(prog(t, 0.4, 0.9)):.2f}"/>' + label(880, 530, "중력", WHITE, 40, op=eo(prog(t, 0.4, 0.9))))
    s.append(txt(540, 1215, f"약 {1500 * c:.0f}만 ℃", 72, fill=GOLD, weight=900, op=eo(prog(t, 0.8, 1.3))))
    return "".join(s)

# 5. 양성자가 밀어내다 → 헬륨
def s5(t, d):
    m = eio(prog(t, 0.6, 2.6)); fused = prog(t, 2.6, 2.7)
    s = []
    if fused < 1:
        for sx in (-1, 1):
            x = 540 + sx * lerp(300, 46, m)
            s.append(particle(x, 800, 70, "p"))
        rep = 1 - m
        s.append(arrow(420, 680, 300, 680, RED, 10, op=rep)); s.append(arrow(660, 680, 780, 680, RED, 10, op=rep))
        s.append(label(540, 640, "서로 밀어내는 힘", RED, 36, op=rep))
    else:
        a = back(prog(t, 2.7, 3.3))
        s.append(f'<g transform="translate(540 800) scale({a:.2f})">' + particle(-40, -40, 52, "p") + particle(40, 40, 52, "p") + particle(40, -40, 52, "n") + particle(-40, 40, 52, "n") + '</g>')
        s.append(f'<circle cx="540" cy="800" r="{150 + 200 * prog(t, 2.6, 3.6):.0f}" fill="none" stroke="{WHITE}" stroke-width="8" opacity="{1 - prog(t, 2.6, 3.6):.2f}"/>')
        s.append(label(540, 1120, "헬륨", GOLD, 64, op=a))
    return "".join(s)

# 6. 사라진 질량 → 에너지
def s6(t, d):
    a = eo(prog(t, 0.2, 0.8)); e = eo(prog(t, 2.0, 2.8))
    s = [f'<g opacity="{a:.2f}"><line x1="240" y1="700" x2="840" y2="740" stroke="#c9b8a8" stroke-width="10"/><polygon points="540,720 500,900 580,900" fill="#6e5a48"/>']
    for k in range(4): s.append(particle(260 + 50 * k, 650, 26, "p"))
    s.append(label(330, 790, "수소 4개", op=1));
    s.append(particle(760, 680, 26, "p") + particle(800, 680, 26, "n") + particle(760, 640, 26, "n") + particle(800, 640, 26, "p"))
    s.append(label(780, 800, "헬륨 1개", op=1) + '</g>')
    s.append(txt(540, 1000, "질량 약 0.7%가 사라짐", 46, fill="#fff", weight=900, op=eo(prog(t, 0.9, 1.4))))
    s.append(f'<circle cx="540" cy="560" r="{40 + 100 * e:.0f}" fill="{WHITE}" opacity="{0.6 * e:.2f}" filter="url(#glow)"/>' + txt(540, 585, "E = mc²", 70, fill=GOLD, weight=900, op=e))
    return "".join(s)

# 7. 매초 400만 톤, 50억 년 더
def s7(t, d):
    k = eio(prog(t, 0.2, 1.8)); b = eio(prog(t, 2.0, 3.6))
    s = [sun(540, 640, 140, t), txt(540, 930, f"매초 {400 * k:.0f}만 톤", 92, fill=GOLD, weight=900)]
    s.append('<rect x="160" y="1010" width="760" height="40" rx="20" fill="#3a2a1f"/>')
    s.append(f'<rect x="160" y="1010" width="{365 * min(1, k * 2):.0f}" height="40" rx="20" fill="{SUN}"/>')
    s.append(f'<rect x="525" y="1010" width="{395 * b:.0f}" height="40" rx="20" fill="{GOLD}" opacity=".55"/>')
    s.append(label(340, 1100, "지금까지 46억 년", size=30) + label(720, 1100, "앞으로 약 50억 년", GOLD, 30, op=b))
    return "".join(s)

# 8. 중심 → 표면 수만 년 (지그재그)
def s8(t, d):
    p = prog(t, 0.3, 4.2)
    s = [f'<circle cx="540" cy="800" r="330" fill="#ff9a2e" opacity=".85"/>', f'<circle cx="540" cy="800" r="100" fill="{WHITE}" opacity=".85"/>']
    pts, x, y = [], 540.0, 800.0
    r2 = random.Random(3)
    for i in range(140):
        pts.append((x, y))
        a = r2.uniform(0, 2 * math.pi); x += 26 * math.cos(a) + 1.6 * (x - 540) / max(1, math.hypot(x - 540, y - 800)) * 3; y += 26 * math.sin(a) + 1.6 * (y - 800) / max(1, math.hypot(x - 540, y - 800)) * 3
        if math.hypot(x - 540, y - 800) > 325: pts.append((x, y)); break
    n = max(2, int(len(pts) * p))
    s.append(f'<polyline points="{" ".join(f"{a:.0f},{b:.0f}" for a, b in pts[:n])}" fill="none" stroke="#fff" stroke-width="5" stroke-linejoin="round"/>')
    s.append(f'<circle cx="{pts[n - 1][0]:.0f}" cy="{pts[n - 1][1]:.0f}" r="12" fill="{BLUE}"/>')
    s.append(txt(540, 1220, "수만 년", 72, fill=GOLD, weight=900, op=eo(prog(t, 1.0, 1.5))))
    return "".join(s)

# 9. 4만 년 전 출발 → 오늘 도착
def s9(t, d):
    p = eio(prog(t, 0.3, 2.6)); a = eo(prog(t, 0, 0.6))
    s = [sun(170, 760, 110, t)]
    s.append(f'<line x1="300" y1="760" x2="{300 + 470 * p:.0f}" y2="760" stroke="{GOLD}" stroke-width="10" stroke-dasharray="24 16" opacity="{a:.2f}"/>')
    s.append(f'<circle cx="880" cy="700" r="70" fill="#d9a77f"/><path d="M 790 900 Q 880 760 970 900 Z" fill="#5c6f84"/><circle cx="855" cy="690" r="8" fill="#2a1d14"/>')
    s.append(f'<circle cx="880" cy="700" r="{90 + 20 * math.sin(t * 4):.0f}" fill="{GOLD}" opacity="{0.35 * p:.2f}" filter="url(#soft)"/>')
    s.append(label(300, 640, "약 4만 년 전 출발", GOLD, 38, op=a) + label(880, 960, "오늘 도착", WHITE, 38, op=p))
    s.append(txt(540, 1150, "출처: NASA · UCAR · OpenStax 천문학 · BBC Sky at Night", 24, fill="#a08a78", weight=500, op=a))
    return "".join(s)

FNS = [s1, s2, s3, s4, s5, s6, s7, s8, s9]
for fn in FNS:
    v.scene(5.0, fn)
CAPS = ["태양은 불덩이처럼 보여도,\n사실 **불에 타는 게 아니에요.**",
        "태양 전체가 석탄이었다면 지금 밝기로는\n**몇천 년** 만에 다 타 버렸을 거예요.",
        "그런데 태양은\n**46억 년**째 빛나고 있죠.",
        "진짜 정체는 ~~핵융합~~인데, 엄청난 중력이\n중심을 눌러 약 **1500만 도**까지 달궈요.",
        "그러다 보니 수소 원자핵이 서로 밀어내는 힘을\n이기고 **헬륨**으로 합쳐져요.",
        "이때 사라진 아주 작은 질량이\n엄청난 **에너지**가 돼요.",
        "그렇게 매초 약 **400만 톤**이 빛이 되는데도\n**50억 년**은 더 버텨요.",
        "더 놀라운 건, 그 에너지가 표면까지\n나오는 데만 **수만 년**이 걸린다는 거죠.",
        "그러니까 오늘 얼굴에 닿은 햇빛은\n약 **4만 년 전** 태양 중심에서 출발한 셈이에요."]
for k, c in enumerate(CAPS):
    v.cap(0.1 if k == 0 else 5.0 * k, 5.0 * (k + 1), c)

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    for k in range(len(FNS)):
        still(v, 5.0 * k + 3.2, f"out/sf_{k}.png")
