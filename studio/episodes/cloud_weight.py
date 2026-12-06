import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from engine import *

SKY, GOLD, RED, CLOUDC = "#7cc4ff", "#f2b84b", "#ff6b6b", "#eef4fa"
v = Video("cloud_weight", ["구름은 500톤인데", "**왜 안 떨어질까?**"], SKY, bg=("#1d3b5c", "#070c14"))
rnd = random.Random(7)
DOTS = [(rnd.uniform(-1, 1), rnd.uniform(-1, 1)) for _ in range(260)]

def cloud(x, y, s, col=CLOUDC, op=1.0, wob=0.0):
    puffs = [(-150, 30, 95), (-70, -40, 120), (40, -70, 135), (150, -10, 105), (210, 50, 75), (-220, 60, 65), (0, 40, 120)]
    g = [f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.3f})" opacity="{op:.2f}">']
    g.append(f'<ellipse cx="0" cy="95" rx="250" ry="40" fill="#9fb3c6" opacity=".35"/>')
    for i, (px, py, r) in enumerate(puffs):
        rr = r * (1 + 0.03 * math.sin(wob * 2 + i))
        g.append(f'<circle cx="{px}" cy="{py}" r="{rr:.1f}" fill="{col}"/>')
    g.append(f'<rect x="-230" y="40" width="460" height="70" rx="35" fill="{col}"/>')
    g.append('</g>')
    return "".join(g)

def label(x, y, s, col=None, size=36, op=1.0):
    return txt(x, y, s, size, fill=col or "#c9d8e3", weight=700, op=op)

def elephant(x, y, s, col="#8d9aa8"):
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.3f})"><ellipse cx="0" cy="0" rx="40" ry="26" fill="{col}"/>'
            f'<circle cx="38" cy="-12" r="18" fill="{col}"/><path d="M 52 -6 Q 64 14 56 30" stroke="{col}" stroke-width="8" fill="none" stroke-linecap="round"/>'
            f'<rect x="-30" y="14" width="12" height="22" fill="{col}"/><rect x="18" y="14" width="12" height="22" fill="{col}"/></g>')

def drop(x, y, r, col=SKY, op=1.0):
    return (f'<path d="M {x:.1f} {y - r * 1.5:.1f} C {x + r * .3:.1f} {y - r * .6:.1f} {x + r:.1f} {y - r * .1:.1f} {x + r:.1f} {y + r * .3:.1f} '
            f'A {r:.1f} {r:.1f} 0 0 1 {x - r:.1f} {y + r * .3:.1f} C {x - r:.1f} {y - r * .1:.1f} {x - r * .3:.1f} {y - r * .6:.1f} {x:.1f} {y - r * 1.5:.1f} Z" fill="{col}" opacity="{op:.2f}"/>')

def arrow(x1, y1, x2, y2, col, w=12, op=1.0):
    ang = math.atan2(y2 - y1, x2 - x1); h = w * 2.4
    p1 = (x2 - h * math.cos(ang - 0.5), y2 - h * math.sin(ang - 0.5)); p2 = (x2 - h * math.cos(ang + 0.5), y2 - h * math.sin(ang + 0.5))
    return (f'<g opacity="{op:.2f}"><line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2 - (h * .6) * math.cos(ang):.1f}" y2="{y2 - (h * .6) * math.sin(ang):.1f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
            f'<polygon points="{x2:.1f},{y2:.1f} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{col}"/></g>')

# 1. 뭉게구름 + 500톤 추
def s1(t, d):
    a = back(prog(t, 0.6, 1.3))
    s = cloud(540, 760, 1.3, wob=t)
    s += f'<g transform="translate(540 1040) scale({a:.3f})"><path d="M -150 -60 L 150 -60 L 190 90 L -190 90 Z" fill="#3a4654"/><circle cx="0" cy="-80" r="34" fill="none" stroke="#3a4654" stroke-width="14"/>' + txt(0, 50, "500톤", 84, fill=GOLD, weight=900) + '</g>'
    return s

# 2. 머리 위 구름, 왜 안 떨어지지?
def s2(t, d):
    bob = 10 * math.sin(t * 2)
    s = cloud(540, 640 + bob, 1.0, wob=t)
    for k, hx in enumerate([380, 540, 700]):
        s += f'<circle cx="{hx}" cy="1000" r="34" fill="#5f6f80"/><rect x="{hx - 40}" y="1040" width="80" height="110" rx="34" fill="#5f6f80"/>'
    s += arrow(540, 780, 540, 930, RED, 14, op=0.35 + 0.25 * math.sin(t * 4))
    s += txt(860, 620, "?", 170, fill=SKY, weight=900, op=eo(prog(t, 0.6, 1.2)))
    return s

# 3. 1㎦ 상자 속 물방울 0.5g/㎥ → 50만 kg
def s3(t, d):
    a = eo(prog(t, 0.2, 1.0)); n = eio(prog(t, 1.2, 3.6))
    s = [f'<g opacity="{a:.2f}"><polygon points="300,620 700,620 820,520 420,520" fill="#2a4866"/><polygon points="700,620 820,520 820,920 700,1020" fill="#1c3550"/>'
         f'<rect x="300" y="620" width="400" height="400" fill="#244260" stroke="{SKY}" stroke-width="4"/></g>']
    for i, (dx, dy) in enumerate(DOTS[:120]):
        s.append(f'<circle cx="{500 + dx * 185:.0f}" cy="{820 + dy * 185:.0f}" r="4" fill="#dff1ff" opacity="{a * 0.8:.2f}"/>')
    s.append(label(500, 1080, "1㎦ · 1㎥마다 물 약 0.5g", op=a))
    s.append(txt(540, 490, f"{n * 500000:,.0f} kg", 76, fill=GOLD, weight=900, op=eo(prog(t, 1.0, 1.5))))
    return "".join(s)

# 4. 코끼리 100마리
def s4(t, d):
    s = [cloud(540, 560, 0.75, wob=t)]
    shown = int(100 * eio(prog(t, 0.2, 2.8)))
    for i in range(shown):
        r, c = divmod(i, 10)
        s.append(elephant(150 + c * 86, 730 + r * 36, 0.58))
    s.append(txt(540, 1150, f"코끼리 × {shown}", 58, fill=GOLD, weight=900))
    return "".join(s)

# 5. 물방울 지름 0.02mm
def s5(t, d):
    a = eo(prog(t, 0.2, 0.9)); z = eo(prog(t, 1.0, 2.4))
    s = [cloud(300, 640, 0.55, wob=t)]
    s.append(f'<circle cx="300" cy="640" r="60" fill="none" stroke="#fff" stroke-width="8" opacity="{a:.2f}"/><line x1="345" y1="685" x2="400" y2="740" stroke="#fff" stroke-width="12" opacity="{a:.2f}"/>')
    s.append(f'<circle cx="720" cy="820" r="{80 + 160 * z:.1f}" fill="#11263a" stroke="#fff" stroke-width="6" opacity="{a:.2f}"/>')
    s.append(f'<circle cx="720" cy="820" r="{60 * z:.1f}" fill="{SKY}" opacity="{z:.2f}"/>')
    s.append(f'<line x1="{660}" y1="{900}" x2="{780}" y2="{900}" stroke="{GOLD}" stroke-width="6" opacity="{z:.2f}"/>')
    s.append(label(720, 1110, "지름 0.02mm", GOLD, 52, op=z))
    return "".join(s)

# 6. 공기 저항 vs 무게 → 초속 1cm
def s6(t, d):
    y = 620 + 40 * t / d
    s = [drop(540, y + 120, 70)]
    s.append(arrow(540, y + 230, 540, y + 380, RED, 14))
    s.append(label(640, y + 330, "무게", RED, 38))
    s.append(arrow(540, y - 60, 540, y - 200, SKY, 14, op=eo(prog(t, 0.6, 1.2))))
    s.append(label(660, y - 120, "공기 저항", SKY, 38, op=eo(prog(t, 0.6, 1.2))))
    s.append(txt(540, 1170, "초속 약 1.2cm", 60, fill=GOLD, weight=900, op=eo(prog(t, 1.4, 2.0))))
    return "".join(s)

# 7. 상승기류
def s7(t, d):
    s = [cloud(540, 690, 1.15, op=0.35, wob=t)]
    for k in range(6):
        x = 250 + k * 116; ph = (t * 0.5 + k * 0.17) % 1.0
        s.append(arrow(x, 1150 - ph * 300, x, 1000 - ph * 300, GOLD, 10, op=min(1, (1 - ph) * 2) * eo(prog(t, 0.2, 0.8))))
    s.append(label(540, 1190, "상승기류: 초속 몇 cm ~ 몇 m", GOLD, 40, op=eo(prog(t, 0.5, 1.0))))
    return "".join(s)

# 8. 물방울이 떠 있음
def s8(t, d):
    s = [cloud(540, 700, 1.15, op=0.3, wob=t)]
    for i, (dx, dy) in enumerate(DOTS[:40]):
        x = 540 + dx * 330; y = 760 + dy * 160 - 18 * math.sin(t * 1.5 + i)
        s.append(drop(x, y, 12))
    s.append(arrow(150, 1060, 150, 860, GOLD, 12)); s.append(arrow(930, 1060, 930, 860, GOLD, 12))
    s.append(label(540, 1130, "떨어지는 속도 &lt; 올라가는 속도", "#fff", 40, op=eo(prog(t, 0.6, 1.2))))
    return "".join(s)

# 9. 백만 개가 뭉쳐 빗방울 → 초속 7m
def s9(t, d):
    m = eio(prog(t, 0.2, 2.0)); f = prog(t, 2.3, 4.6)
    s = [cloud(540, 610, 0.9, wob=t)]
    for i, (dx, dy) in enumerate(DOTS[:60]):
        x = lerp(540 + dx * 300, 540, m); y = lerp(800 + dy * 120, 800, m)
        s.append(f'<circle cx="{x:.1f}" cy="{y + 40 + f * 600:.1f}" r="6" fill="{SKY}" opacity="{1 - m:.2f}"/>')
    s.append(drop(540, 840 + (f ** 2) * 300, 18 + 30 * m, op=m))
    s.append(txt(540, 1000, f"{int(1 + 999999 * m):,}개", 60, fill="#fff", weight=900, op=1 - prog(t, 2.0, 2.4)))
    if f > 0:
        for k in range(5):
            s.append(f'<line x1="{560 + 40 * (k - 2)}" y1="{700 + 340 * f ** 2}" x2="{560 + 40 * (k - 2)}" y2="{620 + 340 * f ** 2}" stroke="{SKY}" stroke-width="4" opacity="{0.5 * f:.2f}"/>')
    s.append(txt(840, 1050, "초속 7m", 64, fill=GOLD, weight=900, op=eo(prog(t, 2.4, 2.9))))
    return "".join(s)

# 10. 결론: 잘게 쪼갠 물
def s10(t, d):
    a = eio(prog(t, 0.3, 2.2))
    s = [cloud(540, 760, 1.2, op=1 - 0.75 * a, wob=t)]
    for dx, dy in DOTS:
        s.append(f'<circle cx="{540 + dx * 300:.0f}" cy="{740 + dy * 150:.0f}" r="5" fill="{SKY}" opacity="{a:.2f}"/>')
    s.append(txt(540, 1040, "무거운 물 ÷ 백만 조각", 52, fill=GOLD, weight=900, op=eo(prog(t, 1.2, 1.8))))
    s.append(txt(540, 1150, "출처: 미국 지질조사국(USGS) · Scientific American · 하와이대 대기과학 교재", 22, fill="#7f97a8", weight=500, op=eo(prog(t, 1.0, 1.6))))
    return "".join(s)

FNS = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10]
for fn in FNS:
    v.scene(5.0, fn)
CAPS = ["뭉게구름 한 덩이는\n사실 무게가 **500톤**이 넘어요.",
        "그런데 그 무거운 게\n왜 **안 떨어질까요?**",
        "미국 지질조사국 계산으론 구름 1㎦에\n물방울만 약 **50만 킬로그램**이에요.",
        "**코끼리 백 마리**쯤 되는 무게죠.",
        "비밀은 크기인데, 구름 물방울은\n지름이 **0.02밀리미터**밖에 안 돼요.",
        "이렇게 작으면 공기 저항 때문에\n1초에 **1센티미터 남짓**만 떨어져요.",
        "그런데 구름 속엔 그보다 빠른\n~~상승기류~~가 계속 올라와요.",
        "그러다 보니 물방울은\n떨어지기는커녕 **떠 있게** 되죠.",
        "그러다 물방울 **백만 개쯤**이 뭉쳐 빗방울이 되면\n초속 **7미터**로 떨어져 비가 돼요.",
        "결국 구름은 가벼워서가 아니라,\n물을 **잘게 쪼개 놓아서** 떠 있는 거예요."]
for k, c in enumerate(CAPS):
    v.cap(0.1 if k == 0 else 5.0 * k, 5.0 * (k + 1), c)

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    for k in range(len(FNS)):
        still(v, 5.0 * k + 3.2, f"out/cw_{k}.png")
