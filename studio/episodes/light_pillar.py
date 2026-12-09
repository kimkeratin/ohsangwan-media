"""2026-12-10 18:30 — 가로등 위 빛기둥은 위로 쏜 빛이 아니라, 수평으로 누운 판 모양 얼음 결정(작은 거울)들의 반사.
출처: Alaska Science Forum(UAF Geophysical Institute, T. Neil Davis) 'Vertical light shafts, take II'(판 결정 약 -9~-20℃, 아랫면 반사),
Atmospheric Optics(L. Cowley) 'Light Pillars'(결정은 관찰자와 불빛 사이 중간쯤, 작은 기울기)."""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from engine import *

AMB, GOLD, ICE, DARK, EDGE, GREY = "#ffb547", "#f2b84b", "#bfe6ff", "#141821", "#3a4a66", "#9aa3b8"
v = Video("light_pillar", ["가로등 위 빛기둥,", "빛은 **위로 안 간다**"], AMB, bg=("#1a2a4a", "#04060a"))
_HOOK = os.path.join(os.path.dirname(__file__), "..", "..", "media", "20261210_pillar_A_thumb.png")
if os.path.exists(_HOOK):
    v.hook_art = image_art(_HOOK)
rnd = random.Random(11)
STARS = [(rnd.uniform(20, 1060), rnd.uniform(480, 1100), rnd.uniform(1.2, 3.0)) for _ in range(60)]


def stars(op=1.0):
    return "".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="#fff" opacity="{op * r / 7:.2f}"/>' for x, y, r in STARS)


def label(x, y, s, col="#cfd6e6", size=40, op=1.0, weight=900, anchor="middle"):
    return txt(x, y, s, size, fill=col, weight=weight, op=op, anchor=anchor)


def cross(x, y, r, col="#ff5a5a", op=1.0, w=12):
    return (f'<g opacity="{op:.2f}"><line x1="{x - r}" y1="{y - r}" x2="{x + r}" y2="{y + r}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
            f'<line x1="{x + r}" y1="{y - r}" x2="{x - r}" y2="{y + r}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/></g>')


def lamp(x, base, h=300, s=1.0, light=1.0):
    top = base - h * s
    return (f'<rect x="{x - 7 * s:.0f}" y="{top:.0f}" width="{14 * s:.0f}" height="{h * s:.0f}" fill="{DARK}" stroke="{EDGE}" stroke-width="3"/>'
            f'<path d="M {x - 34 * s:.0f} {top + 4:.0f} L {x + 34 * s:.0f} {top + 4:.0f} L {x + 20 * s:.0f} {top - 22 * s:.0f} L {x - 20 * s:.0f} {top - 22 * s:.0f} Z" fill="{DARK}" stroke="{EDGE}" stroke-width="3"/>'
            f'<circle cx="{x}" cy="{top + 12:.0f}" r="{40 * s:.0f}" fill="{AMB}" opacity="{.55 * light:.2f}" filter="url(#glow)"/>'
            f'<circle cx="{x}" cy="{top + 10:.0f}" r="{11 * s:.0f}" fill="#fff3d6" opacity="{light:.2f}"/>')


def pillar(x, y_top, y_bot, w=34, op=1.0):
    gid = f"pg{int(x)}"
    return (f'<defs><linearGradient id="{gid}" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="{AMB}" stop-opacity="{op:.2f}"/>'
            f'<stop offset="1" stop-color="{AMB}" stop-opacity="0"/></linearGradient></defs>'
            f'<rect x="{x - w:.0f}" y="{y_top:.0f}" width="{2 * w:.0f}" height="{y_bot - y_top:.0f}" fill="url(#{gid})" filter="url(#soft)"/>'
            f'<rect x="{x - w * .35:.0f}" y="{y_top:.0f}" width="{w * .7:.0f}" height="{y_bot - y_top:.0f}" fill="url(#{gid})"/>')


def ground(y=1180):
    return f'<rect x="0" y="{y}" width="1080" height="80" fill="#0b0f18"/>'


def hexplate(x, y, r, tilt=0.0, col=ICE, op=1.0, glow=0.0, flat=False):
    """육각 판. flat=True면 옆에서 본 모습(납작한 막대)을 tilt 각도로."""
    if flat:
        g = f'<g transform="translate({x:.1f} {y:.1f}) rotate({tilt:.1f})" opacity="{op:.2f}">'
        if glow > 0:
            g += f'<rect x="{-r}" y="-4" width="{2 * r}" height="8" fill="{AMB}" opacity="{glow:.2f}" filter="url(#soft)"/>'
        return g + f'<rect x="{-r}" y="{-r * .12:.1f}" width="{2 * r}" height="{r * .24:.1f}" rx="3" fill="{col}" fill-opacity=".55" stroke="#fff" stroke-width="2"/></g>'
    pts = " ".join(f"{x + r * math.cos(math.radians(60 * k + tilt)):.1f},{y + r * math.sin(math.radians(60 * k + tilt)):.1f}" for k in range(6))
    g = ""
    if glow > 0:
        g += f'<polygon points="{pts}" fill="{AMB}" opacity="{glow * .6:.2f}" filter="url(#soft)"/>'
    return g + f'<polygon points="{pts}" fill="{col}" fill-opacity=".35" stroke="#fff" stroke-width="3" opacity="{op:.2f}"/>'


def eye(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M -50 0 Q 0 -40 50 0 Q 0 40 -50 0 Z" fill="#e8ecf4"/>'
            f'<circle cx="6" cy="0" r="18" fill="#2a3a5a"/><circle cx="10" cy="-5" r="6" fill="#fff"/></g>')


# 1. 밤 가로등 위 빛기둥 → "빛 ↑ X"
def s1(t, d):
    a = eo(prog(t, 0.2, 1.2))
    s = [stars(), ground()]
    for x, h in ((220, 260), (540, 330), (860, 260)):
        top = 1180 - h
        s.append(pillar(x, lerp(top, 520, a), top + 10, op=.9 * a))
        s.append(lamp(x, 1180, h, light=1.0))
    b = eo(prog(t, 1.8, 2.4))
    s.append(f'<g opacity="{b:.2f}"><line x1="540" y1="760" x2="540" y2="620" stroke="#fff" stroke-width="12" stroke-linecap="round"/>'
             f'<path d="M 505 650 L 540 610 L 575 650" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round"/></g>')
    s.append(cross(540, 690, 80, op=eo(prog(t, 2.4, 2.8))))
    return "".join(s)


# 2. 그럼 저 기둥은 어디서?
def s2(t, d):
    s = [stars(0.6), ground(), pillar(420, 520, 860, op=.9), lamp(420, 1180, 330)]
    s.append(txt(760, 900, "?", 240, fill=AMB, weight=900, op=eo(prog(t, 0.4, 1.0))))
    return "".join(s)


# 3. 정체: 공기 중 납작한 육각형 얼음 결정 (확대)
def s3(t, d):
    z = eio(prog(t, 0.2, 1.6))
    s = [stars(0.3)]
    s.append(f'<g opacity="{1 - z:.2f}">' + pillar(540, 520, 1180, w=60) + '</g>')
    rr = random.Random(3)
    for k in range(26):
        x = 540 + rr.uniform(-1, 1) * lerp(40, 420, z); y = 830 + rr.uniform(-1, 1) * lerp(300, 250, z)
        r = lerp(6, rr.uniform(26, 52), z)
        s.append(hexplate(x, y, r, tilt=rr.uniform(0, 60) + t * 10, glow=.5 * z, op=z))
    s.append(label(540, 1215, "납작한 육각형 얼음 결정", ICE, 46, op=eo(prog(t, 1.4, 2.0))))
    return "".join(s)


# 4. 판 결정은 영하 9~20도에서
def s4(t, d):
    g = eio(prog(t, 0.2, 1.8))
    s = [hexplate(400, 860, lerp(40, 200, g), tilt=0)]
    for k in range(6):
        ang = math.radians(60 * k)
        r = lerp(40, 200, g)
        s.append(f'<line x1="400" y1="860" x2="{400 + r * .8 * math.cos(ang):.0f}" y2="{860 + r * .8 * math.sin(ang):.0f}" stroke="#fff" stroke-width="3" opacity=".4"/>')
    # 온도계
    s.append(f'<rect x="830" y="560" width="70" height="560" rx="35" fill="#141a2a" stroke="#5c6680" stroke-width="4"/>')
    lo, hi = 560 + 560 * 0.25, 560 + 560 * 0.6
    s.append(f'<rect x="842" y="{lo:.0f}" width="46" height="{(hi - lo) * eo(prog(t, 1.0, 1.8)):.0f}" rx="12" fill="{ICE}"/>')
    s.append(label(800, lo + 10, "-20℃", ICE, 40, anchor="end", op=eo(prog(t, 1.0, 1.6))))
    s.append(label(800, hi + 10, "-9℃", ICE, 40, anchor="end", op=eo(prog(t, 1.0, 1.6))))
    s.append(label(400, 1160, "판 결정이 잘 자라는 온도", "#cfd6e6", 38, op=eo(prog(t, 1.6, 2.2))))
    return "".join(s)


# 5. 떨어질 때 공기 저항 → 넓은 면이 땅과 나란히
def s5(t, d):
    k = eio(prog(t, 0.3, 2.2))
    tilt = lerp(65, 0, k) + 6 * math.sin(t * 4) * k
    y = lerp(620, 900, prog(t, 0, d))
    s = [hexplate(540, y, 150, tilt=tilt, flat=True)]
    for dx in (-110, -40, 40, 110):
        s.append(f'<g opacity="{.7 * eo(prog(t, 0.5, 1.0)):.2f}"><line x1="{540 + dx}" y1="{y + 170:.0f}" x2="{540 + dx}" y2="{y + 60:.0f}" stroke="{GREY}" stroke-width="6" stroke-linecap="round"/>'
                 f'<path d="M {530 + dx} {y + 80:.0f} L {540 + dx} {y + 60:.0f} L {550 + dx} {y + 80:.0f}" stroke="{GREY}" stroke-width="6" fill="none"/></g>')
    s.append(label(540, 560, "공기 저항", GREY, 40, op=eo(prog(t, 0.5, 1.0))))
    s.append(f'<line x1="200" y1="1180" x2="880" y2="1180" stroke="#5c6680" stroke-width="6"/>')
    s.append(label(540, 1225, "넓은 면이 땅과 나란히", ICE, 42, op=eo(prog(t, 2.0, 2.6))))
    return "".join(s)


# 6. 결정 아랫면 = 작은 거울 → 가로등 빛 반사해 내 눈으로
def s6(t, d):
    s = [ground(), lamp(880, 1180, 260), eye(150, 1060, 1.1)]
    px, py = 520, 640
    s.append(hexplate(px, py, 120, tilt=0, flat=True, glow=eo(prog(t, 1.4, 2.0))))
    a = prog(t, 0.4, 1.4); b = prog(t, 1.4, 2.4)
    lx, ly = 880, 1180 - 260 + 10
    s.append(f'<line x1="{lx}" y1="{ly}" x2="{lerp(lx, px + 60, a):.0f}" y2="{lerp(ly, py + 10, a):.0f}" stroke="{AMB}" stroke-width="7" stroke-linecap="round"/>')
    if b > 0:
        s.append(f'<line x1="{px + 60}" y1="{py + 10}" x2="{lerp(px + 60, 190, b):.0f}" y2="{lerp(py + 10, 1050, b):.0f}" stroke="{AMB}" stroke-width="7" stroke-linecap="round"/>')
    s.append(label(px, py - 60, "아랫면 = 작은 거울", ICE, 44, op=eo(prog(t, 1.6, 2.2))))
    return "".join(s)


# 7. 낙엽처럼 흔들려서 높이가 다른 결정도 빛을 내 눈으로
def s7(t, d):
    s = [ground(), lamp(880, 1180, 260), eye(150, 1060, 1.1)]
    lx, ly = 880, 930
    ex, ey = 190, 1050
    for k, py in enumerate((520, 620, 720, 820)):
        # 반사 조건: 입사·반사 각의 이등분선에 수직인 기울기
        px = 520
        a1 = math.atan2(ly - py, lx - px); a2 = math.atan2(ey - py, ex - px)
        tilt = math.degrees((a1 + a2) / 2) - 90
        on = eo(prog(t, 0.4 + 0.45 * k, 1.0 + 0.45 * k))
        s.append(hexplate(px, py, 70, tilt=tilt + 3 * math.sin(t * 5 + k), flat=True, glow=on))
        s.append(f'<g opacity="{on * .8:.2f}"><line x1="{lx}" y1="{ly}" x2="{px}" y2="{py}" stroke="{AMB}" stroke-width="4"/>'
                 f'<line x1="{px}" y1="{py}" x2="{ex}" y2="{ey}" stroke="{AMB}" stroke-width="4"/></g>')
    s.append(label(760, 560, "살짝씩 기울기 다름", ICE, 38, op=eo(prog(t, 2.2, 2.8))))
    return "".join(s)


# 8. 반짝임이 위아래로 이어져 하나의 기둥
def s8(t, d):
    k = eio(prog(t, 0.4, 2.4))
    s = [stars(0.4), ground()]
    rr = random.Random(8)
    for i in range(40):
        y = 520 + i * 15
        x = 540 + rr.uniform(-60, 60) * (1 - k)
        s.append(hexplate(x, y, lerp(14, 6, k), tilt=rr.uniform(-6, 6), flat=True, glow=1.0, op=1 - k * .6))
    s.append(f'<g opacity="{k:.2f}">' + pillar(540, 520, 870, w=40) + '</g>')
    s.append(lamp(540, 1180, 320))
    s.append(label(820, 700, "하나의 기둥처럼", AMB, 40, op=eo(prog(t, 2.2, 2.8))))
    return "".join(s)


# 9. 빛기둥 = 나와 가로등 사이에 뜬 거울들
def s9(t, d):
    s = [ground(), lamp(900, 1180, 240), eye(130, 1080, 1.0)]
    a = eo(prog(t, 0.3, 1.2))
    rr = random.Random(5)
    for i in range(18):
        x = 520 + rr.uniform(-70, 70); y = 580 + rr.uniform(0, 420)
        s.append(hexplate(x, y, 22, tilt=rr.uniform(-5, 5), flat=True, op=a, glow=.6 * a))
    s.append(f'<g opacity="{a:.2f}"><line x1="130" y1="1140" x2="900" y2="1140" stroke="#5c6680" stroke-width="4" stroke-dasharray="12 10"/>'
             f'<line x1="520" y1="1125" x2="520" y2="1155" stroke="{GOLD}" stroke-width="6"/></g>')
    s.append(label(520, 1215, "결정은 대략 중간쯤", GOLD, 40, op=eo(prog(t, 1.0, 1.6))))
    s.append(label(520, 545, "거울 떼", ICE, 44, op=a))
    return "".join(s)


# 10. 빛기둥이 보이면 하늘은 영하로 한참
def s10(t, d):
    a = eo(prog(t, 0.2, 1.0))
    s = [stars(), ground()]
    for x, h in ((200, 240), (420, 300), (660, 300), (880, 240)):
        top = 1180 - h
        s.append(pillar(x, 520, top + 10, op=.85 * a))
        s.append(lamp(x, 1180, h))
    s.append(label(540, 1225, "출처: Alaska Science Forum(UAF) · Atmospheric Optics", 24, op=a, weight=500).replace('font-size="24"', 'font-size="24"') if False else
             txt(540, 1225, "출처: Alaska Science Forum(UAF) · Atmospheric Optics", 24, fill=GREY, weight=500, op=a))
    s.append(label(540, 600, "하늘은 영하로 한참 ↓", ICE, 48, op=eo(prog(t, 1.0, 1.6))))
    return "".join(s)


FNS = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10]
for fn in FNS:
    v.scene(5.0, fn)
CAPS = ["가로등 위로 솟는 빛기둥, 사실 빛은\n**위로 한 줄기도 안 나가요.**",
        "그럼 저 기둥은\n**어디서 생긴 걸까요?**",
        "정체는 공기 중에 떠 있는\n**납작한 육각형 얼음 결정**이에요.",
        "이런 판 결정은 대략\n~~영하 9도에서 20도~~ 사이에서 잘 자라요.",
        "그런데 떨어질 때 공기 저항 때문에\n넓은 면이 **땅과 나란히 눕죠.**",
        "그러다 보니 결정 아랫면이 **작은 거울**이 되어\n가로등 빛을 반사해요.",
        "게다가 낙엽처럼 흔들려서, 높이가 다른\n결정도 **빛을 내 눈으로** 보내요.",
        "그 반짝임이 위아래로 이어져\n**하나의 기둥**처럼 보이는 거예요.",
        "그러니까 빛기둥은 나와 가로등 사이에\n뜬 **거울들이 만든** 거예요.",
        "그래서 빛기둥이 보이면, 그 하늘은\n**영하로 한참** 내려가 있다는 뜻이에요."]
for k, c in enumerate(CAPS):
    v.cap(0.1 if k == 0 else 5.0 * k, 5.0 * (k + 1), c)

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    for k in range(len(FNS)):
        still(v, 5.0 * k + 3.2, f"out/lp_{k}.png")
