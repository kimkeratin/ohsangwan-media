import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from engine import *

ELEC, GOLD, RED, SILK, BODY = "#8be9fd", "#f2b84b", "#ff6b6b", "#e9eef5", "#a9774f"
v = Video("spider_balloon", ["날개 없는 거미가", "**전기를 타고 난다**"], ELEC, bg=("#262246", "#07070f"))
rnd = random.Random(11)
STARS = [(rnd.uniform(60, 1020), rnd.uniform(480, 1250), rnd.uniform(1.5, 3.5)) for _ in range(60)]


def spider(x, y, s=1.0, tiptoe=0.0, rot=0.0, col=BODY, leg_t=0.0):
    """측면에서 본 단순한 거미. tiptoe=1이면 다리를 펴고 배를 치켜든다."""
    lift = 22 * tiptoe
    g = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.3f})">']
    # 다리 8개(양쪽 4개씩, 측면이라 앞뒤로 펼침)
    for side in (-1, 1):
        for k in range(4):
            bx = side * (8 + k * 9); by = -lift
            kx = side * (40 + k * 16); ky = -lift - 34 + 6 * math.sin(leg_t * 6 + k)
            fx = side * (52 + k * 20); fy = 30
            g.append(f'<path d="M {bx} {by} L {kx:.1f} {ky:.1f} L {fx:.1f} {fy}" stroke="{col}" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    ab_ang = -35 * tiptoe
    g.append(f'<g transform="translate(-18 {-lift - 8:.1f}) rotate({ab_ang:.1f})"><ellipse cx="-38" cy="-6" rx="46" ry="34" fill="{col}"/>'
             f'<ellipse cx="-44" cy="-16" rx="18" ry="9" fill="#fff" opacity=".12"/></g>')
    g.append(f'<circle cx="18" cy="{-lift - 6:.1f}" r="24" fill="{col}"/>')
    g.append(f'<circle cx="32" cy="{-lift - 14:.1f}" r="5" fill="#fff"/><circle cx="33" cy="{-lift - 14:.1f}" r="2.4" fill="#111"/>')
    g.append('</g>')
    return "".join(g)


def silk(x, y, n=5, length=420, spread=120, t=0.0, op=0.85):
    """거미 배 끝에서 위로 퍼지는 실 여러 가닥."""
    s = []
    for k in range(n):
        a = (k - (n - 1) / 2) / max(1, (n - 1) / 2)
        ex = x + a * spread + 14 * math.sin(t * 2 + k); ey = y - length
        cx = x + a * spread * 0.3 + 30 * math.sin(t * 1.5 + k * 1.7)
        s.append(f'<path d="M {x:.1f} {y:.1f} Q {cx:.1f} {y - length * .5:.1f} {ex:.1f} {ey:.1f}" stroke="{SILK}" stroke-width="2.6" fill="none" opacity="{op:.2f}"/>')
    return "".join(s)


def arrow(x1, y1, x2, y2, col, w=12, op=1.0):
    ang = math.atan2(y2 - y1, x2 - x1); h = w * 2.4
    p1 = (x2 - h * math.cos(ang - 0.5), y2 - h * math.sin(ang - 0.5)); p2 = (x2 - h * math.cos(ang + 0.5), y2 - h * math.sin(ang + 0.5))
    return (f'<g opacity="{op:.2f}"><line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2 - (h * .6) * math.cos(ang):.1f}" y2="{y2 - (h * .6) * math.sin(ang):.1f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
            f'<polygon points="{x2:.1f},{y2:.1f} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{col}"/></g>')


def label(x, y, s, col=None, size=38, op=1.0, weight=700):
    return txt(x, y, s, size, fill=col or "#cfd6e6", weight=weight, op=op)


def grass(x, y, h=260, col="#3f6b45"):
    return (f'<path d="M {x - 14} {y} Q {x - 6} {y - h * .6} {x} {y - h} Q {x + 4} {y - h * .6} {x + 16} {y} Z" fill="{col}"/>')


def stars(op=1.0):
    return "".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="#fff" opacity="{op * .35:.2f}"/>' for x, y, r in STARS)


# 1. 풀잎 끝에서 거미가 실을 뿜고 떠오른다
def s1(t, d):
    up = eio(prog(t, 1.4, d)) * 170
    s = [stars(0.6)]
    for gx, gh in [(330, 280), (420, 200), (560, 330), (690, 240), (780, 300)]:
        s.append(grass(gx, 1180, gh))
    s.append(f'<rect x="0" y="1175" width="1080" height="45" fill="#203a26"/>')
    sx, sy = 560, 880 - up
    s.append(silk(sx - 40, sy - 20, 5, 260, 130, t, op=eo(prog(t, 0.4, 1.2))))
    s.append(spider(sx, sy, 1.15, tiptoe=eo(prog(t, 0.1, 0.8)), leg_t=t))
    return "".join(s)


# 2. 바람 0인데 왜?
def s2(t, d):
    bob = 14 * math.sin(t * 2)
    s = [stars(0.6)]
    s.append(silk(540, 820 + bob, 5, 330, 120, t))
    s.append(spider(580, 850 + bob, 1.0, tiptoe=0.6, rot=-10, leg_t=t))
    # 늘어진 바람자루
    a = eo(prog(t, 0.3, 0.9))
    s.append(f'<g opacity="{a:.2f}"><line x1="210" y1="1190" x2="210" y2="950" stroke="#aab" stroke-width="10"/>'
             f'<path d="M 210 955 L 240 960 L 236 1060 L 214 1055 Z" fill="{RED}"/></g>')
    s.append(label(210, 920, "바람 0", RED, 44, op=a, weight=900))
    s.append(txt(860, 760, "?", 190, fill=ELEC, weight=900, op=eo(prog(t, 0.8, 1.3))))
    return "".join(s)


# 3. 바다 위 배에 내려앉는 거미들
def s3(t, d):
    s = [f'<rect x="0" y="1080" width="1080" height="260" fill="#163049"/>']
    for k in range(6):
        s.append(f'<path d="M {k * 200 - 40} {1100 + 8 * math.sin(t * 2 + k)} q 50 -14 100 0 t 100 0" stroke="#3d6688" stroke-width="5" fill="none"/>')
    rock = 6 * math.sin(t * 1.6)
    s.append(f'<g transform="rotate({rock * .3:.2f} 540 1060)"><path d="M 300 1020 L 780 1020 L 720 1100 L 360 1100 Z" fill="#5a3b28"/>'
             f'<rect x="530" y="700" width="12" height="330" fill="#8a6a50"/><path d="M 548 720 L 720 980 L 548 980 Z" fill="#e8e1d2"/>'
             f'<path d="M 524 740 L 380 980 L 524 980 Z" fill="#d9d1c0"/></g>')
    for i in range(18):
        ph = (t * 0.35 + i * 0.13) % 1.0
        x = 160 + (i * 97) % 780 + 20 * math.sin(i)
        y = 420 + ph * 560
        op = min(1, (1 - ph) * 3) * eo(prog(t, 0.1, 0.6))
        s.append(f'<line x1="{x:.0f}" y1="{y - 90:.0f}" x2="{x:.0f}" y2="{y:.0f}" stroke="{SILK}" stroke-width="1.6" opacity="{op * .7:.2f}"/>')
        s.append(f'<g opacity="{op:.2f}">{spider(x, y + 8, 0.22, tiptoe=0, col="#d8cfc4")}</g>')
    s.append(label(540, 1205, "1830년대, 다윈이 본 장면", GOLD, 44, op=eo(prog(t, 0.5, 1.0)), weight=900))
    return "".join(s)


# 4. 대기 전기장: 높이 1m마다 약 120V
def s4(t, d):
    a = eo(prog(t, 0.2, 0.8))
    s = [f'<rect x="0" y="1110" width="1080" height="70" fill="#2c2433"/>']
    s.append(txt(540, 1160, "땅  ( − )", 40, fill="#b9a9d6", weight=900))
    s.append(txt(540, 500, "하늘  ( + )", 40, fill=GOLD, weight=900, op=a))
    for k in range(4):
        y = 1110 - (k + 1) * 140
        op = eo(prog(t, 0.6 + k * 0.45, 1.0 + k * 0.45))
        s.append(f'<line x1="140" y1="{y}" x2="940" y2="{y}" stroke="{ELEC}" stroke-width="3" stroke-dasharray="14 12" opacity="{op * .8:.2f}"/>')
        s.append(txt(880, y - 16, f"+{(k + 1) * 120}V", 44, fill=ELEC, weight=900, anchor="end", op=op))
        s.append(txt(200, y - 16, f"{k + 1}m", 36, fill="#cfd6e6", weight=700, anchor="start", op=op))
    for k in range(5):
        x = 330 + k * 105; ph = (t * 0.6 + k * 0.2) % 1.0
        s.append(arrow(x, 1090 - ph * 480, x, 1000 - ph * 480, ELEC, 9, op=0.5 * min(1, (1 - ph) * 2) * a))
    s.append(label(540, 1215, "맑은 날 기준 · 비·안개 땐 훨씬 세짐", "#9aa3b8", 30, op=eo(prog(t, 2.2, 2.8))))
    return "".join(s)


def plates(on, t):
    glow = 0.55 * on
    s = [f'<rect x="230" y="560" width="620" height="560" rx="18" fill="#141a2a" stroke="#5c6680" stroke-width="5"/>']
    s.append(f'<rect x="250" y="580" width="580" height="22" rx="6" fill="{GOLD}" opacity="{0.4 + 0.6 * on:.2f}"/>')
    s.append(f'<rect x="250" y="1078" width="580" height="22" rx="6" fill="#8a93b0"/>')
    for k in range(7):
        x = 300 + k * 80
        s.append(f'<line x1="{x}" y1="612" x2="{x}" y2="1068" stroke="{ELEC}" stroke-width="3" stroke-dasharray="10 10" stroke-dashoffset="{-t * 40:.1f}" opacity="{glow:.2f}"/>')
    return "".join(s)


# 5. 바람을 막은 상자 + 전기장
def s5(t, d):
    on = eo(prog(t, 1.6, 2.0))
    s = [plates(on, t)]
    s.append(spider(540, 1048, 0.8, tiptoe=0, leg_t=0))
    s.append(label(540, 520, "바람 차단 상자", "#cfd6e6", 40, weight=900))
    s.append(f'<g opacity="{1 - on:.2f}">' + txt(540, 820, "OFF", 80, fill="#5c6680", weight=900) + '</g>')
    s.append(f'<g opacity="{on:.2f}">' + txt(540, 820, "전기장 ON", 70, fill=ELEC, weight=900) + '</g>')
    s.append(label(540, 1180, "2018 · 영국 브리스톨대", GOLD, 38, op=eo(prog(t, 0.4, 1.0))))
    return "".join(s)


# 6. 발끝으로 서서 실을 뿜고 떠오름
def s6(t, d):
    tip = eo(prog(t, 0.2, 1.0)); rise = eio(prog(t, 2.0, d)) * 300
    s = [plates(1, t)]
    s.append(silk(500, 1010 - rise, 6, 330 - rise * .4, 140, t, op=eo(prog(t, 0.9, 1.6))))
    s.append(spider(540, 1048 - rise, 0.8, tiptoe=tip, leg_t=t))
    s.append(label(820, 760, "발끝 서기", GOLD, 38, op=tip * (1 - prog(t, 1.8, 2.2))))
    return "".join(s)


# 7. 끄면 내려오고 켜면 올라감
def s7(t, d):
    ph = (t / 1.6) % 2.0
    on = 1.0 if ph < 1.0 else 0.0
    y = 760 + 220 * (1 - eio(ph)) if ph < 1.0 else 760 + 220 * eio(ph - 1.0)
    s = [plates(on, t)]
    s.append(silk(500, y - 30, 5, 140, 90, t))
    s.append(spider(540, y, 0.8, tiptoe=0.7, leg_t=t))
    s.append(txt(540, 1190, "ON ↑" if on else "OFF ↓", 72, fill=ELEC if on else "#8a93b0", weight=900))
    return "".join(s)


# 8. 다리 감각털 확대
def s8(t, d):
    a = eo(prog(t, 0.2, 0.9)); on = (math.sin(t * 2.4) + 1) / 2
    s = [spider(250, 760, 0.6, tiptoe=0.5)]
    s.append(f'<circle cx="300" cy="790" r="50" fill="none" stroke="#fff" stroke-width="6" opacity="{a:.2f}"/>')
    s.append(f'<line x1="340" y1="820" x2="420" y2="880" stroke="#fff" stroke-width="5" opacity="{a:.2f}"/>')
    s.append(f'<g opacity="{a:.2f}"><circle cx="680" cy="930" r="250" fill="#141a2a" stroke="#fff" stroke-width="6"/>'
             f'<path d="M 450 1000 L 910 880" stroke="{BODY}" stroke-width="70" stroke-linecap="round"/>')
    for k in range(6):
        bx = 520 + k * 70; by = 990 - k * 18.5
        ang = -80 + 28 * on * (1 if k % 2 else 0.8)
        ex = bx + 120 * math.cos(math.radians(ang)); ey = by + 120 * math.sin(math.radians(ang))
        s.append(f'<line x1="{bx:.0f}" y1="{by:.0f}" x2="{ex:.0f}" y2="{ey:.0f}" stroke="{GOLD}" stroke-width="4" stroke-linecap="round"/>')
    for k in range(4):
        x = 540 + k * 80
        s.append(f'<line x1="{x}" y1="700" x2="{x}" y2="760" stroke="{ELEC}" stroke-width="3" stroke-dasharray="8 8" opacity="{.3 + .5 * on:.2f}"/>')
    s.append('</g>')
    s.append(label(680, 1215, "감각털(트리코보트리아)", GOLD, 40, op=eo(prog(t, 0.8, 1.4)), weight=900))
    return "".join(s)


# 9. 4km 높이, 수백 km
def s9(t, d):
    h = eio(prog(t, 0.2, 2.6))
    s = [stars(0.8)]
    s.append(f'<line x1="150" y1="1150" x2="150" y2="590" stroke="#5c6680" stroke-width="6"/>')
    for k in range(5):
        y = 1150 - k * 140
        s.append(f'<line x1="140" y1="{y}" x2="175" y2="{y}" stroke="#5c6680" stroke-width="5"/>' + txt(190, y + 12, f"{k}km", 32, fill="#9aa3b8", weight=700, anchor="start"))
    y = 1150 - h * 500; x = 380 + h * 420
    s.append(f'<path d="M 300 1150 Q {300 + 80 * h:.0f} {1150 - 330 * h:.0f} {x:.0f} {y:.0f}" stroke="{ELEC}" stroke-width="4" stroke-dasharray="12 10" fill="none" opacity=".6"/>')
    s.append(silk(x - 12, y - 10, 5, 140, 90, t))
    s.append(spider(x, y, 0.55, tiptoe=0.6, leg_t=t))
    s.append(txt(600, 1215, "4km 높이 · 수백 km 이동", 54, fill=GOLD, weight=900, op=eo(prog(t, 2.0, 2.6))))
    return "".join(s)


# 10. 결론
def s10(t, d):
    a = eo(prog(t, 0.2, 1.0))
    s = [stars(0.8)]
    s.append(f'<circle cx="540" cy="1500" r="620" fill="#1d4a6b"/><circle cx="540" cy="1500" r="620" fill="none" stroke="{ELEC}" stroke-width="5" opacity=".6"/>')
    for k in range(5):
        r = 680 + k * 70
        s.append(f'<circle cx="540" cy="1500" r="{r}" fill="none" stroke="{ELEC}" stroke-width="2" stroke-dasharray="10 14" opacity="{.25 * a:.2f}"/>')
    for i, (x, yy) in enumerate([(260, 760), (540, 640), (820, 740)]):
        b = 12 * math.sin(t * 2 + i)
        s.append(silk(x - 10, yy - 10 + b, 4, 160, 70, t + i))
        s.append(spider(x, yy + b, 0.5, tiptoe=0.6, leg_t=t + i))
    s.append(txt(540, 1000, "바람 + 지구의 전기", 62, fill=GOLD, weight=900, op=eo(prog(t, 1.0, 1.6))))
    s.append(txt(540, 1160, "출처: Morley &amp; Robert (2018) Current Biology · 영국 브리스톨대", 24, fill="#9aa3b8", weight=500, op=eo(prog(t, 1.0, 1.6))))
    return "".join(s)


FNS = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10]
for fn in FNS:
    v.scene(5.0, fn)
CAPS = ["날개 없는 거미가 바람 한 점 없는 날\n**하늘로 떠올라요.**",
        "대체 뭐가 거미를\n**들어 올리는 걸까요?**",
        "다윈도 바다 한가운데서 거미 **수백 마리**가\n배에 내려앉는 걸 봤죠.",
        "비밀은 **공기 속 전기**인데, 맑은 날에도\n높이 1미터마다 약 ~~120볼트~~씩 차이가 나요.",
        "2018년 영국 연구진이 바람을 막은 상자에\n**전기장만** 걸어 봤어요.",
        "그러자 거미가 발끝으로 서서\n실을 뿜더니 **떠올랐어요.**",
        "전기를 끄면 내려오고,\n켜면 **또 올라갔죠.**",
        "알고 보니 다리의 가는 **감각털**이\n전기장을 느끼고 있었어요.",
        "그러니까 전기 띤 실에 매달려\n~~4킬로미터~~ 높이, **수백 킬로미터**까지 가요.",
        "결국 거미는 바람만이 아니라\n**지구의 전기**까지 타고 나는 셈이에요."]
for k, c in enumerate(CAPS):
    v.cap(0.1 if k == 0 else 5.0 * k, 5.0 * (k + 1), c)

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    for k in range(len(FNS)):
        still(v, 5.0 * k + 3.2, f"out/sb_{k}.png")
