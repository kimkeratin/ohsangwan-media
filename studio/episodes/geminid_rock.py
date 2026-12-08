"""2026-12-09 12:30 — 쌍둥이자리 유성우는 혜성이 아니라 돌덩이(소행성 3200 파에톤)가 흘린 부스러기.
출처: NASA(2023) 'Asteroid's Comet-Like Tail Is Not Made of Dust', EarthSky Geminid 2026 가이드, Jewitt & Li(UCLA)."""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from engine import *

AMB, GOLD, ICE, ROCK, EDGE, SUN = "#ffb547", "#f2b84b", "#9fd8ff", "#3a3440", "#6b6070", "#ffd36b"
v = Video("geminid_rock", ["12월 별똥별의 정체", "**혜성 아닌 돌덩이**"], AMB, bg=("#1a2a4a", "#04060a"))
_HOOK = os.path.join(os.path.dirname(__file__), "..", "..", "media", "20261209_geminid_A_thumb.png")
if os.path.exists(_HOOK):
    v.hook_art = image_art(_HOOK)
rnd = random.Random(5)
STARS = [(rnd.uniform(20, 1060), rnd.uniform(480, 1240), rnd.uniform(1.2, 3.2)) for _ in range(80)]


def stars(op=1.0):
    return "".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="#fff" opacity="{op * r / 7:.2f}"/>' for x, y, r in STARS)


def rock_pts(seed=3, n=14, r=100):
    rr = random.Random(seed)
    return [(math.cos(2 * math.pi * k / n) * r * rr.uniform(.78, 1.12), math.sin(2 * math.pi * k / n) * r * rr.uniform(.72, 1.05)) for k in range(n)]


def rock(x, y, s=1.0, rot=0.0, glow=0.0, cracks=0.0, col=ROCK, seed=3):
    pts = rock_pts(seed)
    d = "M " + " L ".join(f"{px:.1f} {py:.1f}" for px, py in pts) + " Z"
    g = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.3f})">']
    if glow > 0:
        g.append(f'<path d="{d}" fill="{AMB}" opacity="{.55 * glow:.2f}" filter="url(#glow)"/>')
    g.append(f'<path d="{d}" fill="{col}" stroke="{EDGE}" stroke-width="4"/>')
    g.append(f'<ellipse cx="-30" cy="-34" rx="26" ry="16" fill="#fff" opacity=".08"/><circle cx="34" cy="20" r="14" fill="#000" opacity=".25"/>')
    if cracks > 0:
        for path in ["M -70 -20 L -30 -10 L -10 18 L 30 10 L 70 34", "M -20 -60 L -8 -30 L -30 -10", "M 30 10 L 40 -30 L 66 -48"]:
            g.append(f'<path d="{path}" stroke="{AMB}" stroke-width="7" fill="none" stroke-linecap="round" opacity="{cracks:.2f}" filter="url(#soft)"/>'
                     f'<path d="{path}" stroke="#fff3d6" stroke-width="3" fill="none" stroke-linecap="round" opacity="{cracks:.2f}"/>')
    g.append('</g>')
    return "".join(g)


def meteor(x, y, ang, L, op=1.0, col="#fff"):
    dx, dy = math.cos(math.radians(ang)) * L, math.sin(math.radians(ang)) * L
    return (f'<line x1="{x - dx:.1f}" y1="{y - dy:.1f}" x2="{x:.1f}" y2="{y:.1f}" stroke="{col}" stroke-width="5" stroke-linecap="round" opacity="{op * .35:.2f}"/>'
            f'<line x1="{x - dx * .4:.1f}" y1="{y - dy * .4:.1f}" x2="{x:.1f}" y2="{y:.1f}" stroke="{col}" stroke-width="5" stroke-linecap="round" opacity="{op:.2f}"/>'
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="#fff" opacity="{op:.2f}"/>')


def label(x, y, s, col="#cfd6e6", size=40, op=1.0, weight=900, anchor="middle"):
    return txt(x, y, s, size, fill=col, weight=weight, op=op, anchor=anchor)


def cross(x, y, r, col="#ff5a5a", op=1.0, w=12):
    return f'<g opacity="{op:.2f}"><line x1="{x - r}" y1="{y - r}" x2="{x + r}" y2="{y + r}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/><line x1="{x + r}" y1="{y - r}" x2="{x - r}" y2="{y + r}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/></g>'


def ground():
    return ('<path d="M 0 1180 Q 200 1140 380 1170 T 760 1160 T 1080 1150 L 1080 1240 L 0 1240 Z" fill="#0b0f18"/>'
            '<path d="M 140 1170 l 30 -60 l 30 60 Z M 880 1160 l 24 -48 l 24 48 Z" fill="#0b0f18"/>')


# 1. 밤하늘 별똥별 → 궤적을 거꾸로 따라가면 돌덩이
def s1(t, d):
    s = [stars(), ground()]
    for i in range(7):
        ph = (t * 0.55 + i * 0.17) % 1.0
        x = 900 - 140 * i * 0.5 - ph * 520; y = 560 + i * 60 + ph * 380
        s.append(meteor(x, y, 140 - 180, 160, op=min(1, (1 - ph) * 2.5) * .9))
    a = eo(prog(t, 1.6, 2.6))
    s.append(f'<line x1="900" y1="560" x2="660" y2="760" stroke="{AMB}" stroke-width="3" stroke-dasharray="10 10" opacity="{a * .7:.2f}"/>')
    s.append(rock(910, 560, 0.7 * a + 0.01, rot=t * 8, glow=a, cracks=a))
    s.append(label(540, 1225, "쌍둥이자리 유성우 · 13~14일 밤 절정", GOLD, 40, op=eo(prog(t, 0.3, 0.9))))
    return "".join(s)


# 2. 얼음도 없는 돌이?
def s2(t, d):
    a = eo(prog(t, 0.1, 0.7))
    s = [stars(0.5), rock(400, 850, 1.7, rot=t * 6, cracks=0.0)]
    s.append(f'<g opacity="{eo(prog(t, 0.5, 1.0)):.2f}"><rect x="690" y="640" width="170" height="170" rx="22" fill="{ICE}" opacity=".55"/>'
             f'<rect x="710" y="660" width="60" height="30" rx="10" fill="#fff" opacity=".5"/></g>')
    s.append(cross(775, 725, 100, op=eo(prog(t, 1.0, 1.4))))
    s.append(label(775, 900, "얼음 0", "#ff8a8a", 48, op=eo(prog(t, 1.0, 1.4))))
    s.append(txt(820, 1130, "?", 200, fill=AMB, weight=900, op=eo(prog(t, 1.6, 2.1))))
    return "".join(s)


# 3. 보통 유성우: 혜성이 녹아 남긴 먼지 띠를 지구가 통과
def s3(t, d):
    s = [stars(0.4)]
    a = eo(prog(t, 0.1, 0.8))
    s.append(f'<path d="M 60 1000 Q 540 560 1020 760" stroke="#8090b0" stroke-width="3" stroke-dasharray="10 12" fill="none" opacity="{a * .6:.2f}"/>')
    rr = random.Random(9)
    for k in range(70):
        u = k / 70; x = 60 + 960 * u; y = (1 - u) ** 2 * 1000 + 2 * (1 - u) * u * 560 + u * u * 760
        s.append(f'<circle cx="{x + rr.uniform(-20, 20):.0f}" cy="{y + rr.uniform(-22, 22):.0f}" r="{rr.uniform(2, 4.5):.1f}" fill="#d8d0c0" opacity="{a * eo(prog(t, 0.4 + u, 0.9 + u)) * .8:.2f}"/>')
    cx, cy = 860, 700
    s.append(f'<g opacity="{a:.2f}"><path d="M {cx} {cy} L {cx - 260} {cy + 70} L {cx - 250} {cy - 20} Z" fill="{ICE}" opacity=".35"/>'
             f'<circle cx="{cx}" cy="{cy}" r="38" fill="{ICE}"/><circle cx="{cx - 10}" cy="{cy - 10}" r="14" fill="#fff" opacity=".7"/></g>')
    s.append(label(cx, cy - 70, "혜성 (얼음 + 먼지)", ICE, 38, op=a))
    ex = lerp(380, 520, eio(prog(t, 1.2, d)))
    s.append(f'<circle cx="{ex:.0f}" cy="1090" r="70" fill="#2f6fb0"/><path d="M {ex - 40:.0f} 1070 q 30 -30 60 0 q 10 30 -30 40 Z" fill="#3f9a5a"/>')
    s.append(label(ex, 1205, "지구", "#cfd6e6", 36))
    return "".join(s)


# 4. 이번 엄마는 소행성 파에톤 (지름 약 6km)
def s4(t, d):
    a = eo(prog(t, 0.1, 0.7))
    s = [stars(0.5), rock(540, 820, 2.4 * lerp(.85, 1, a), rot=t * 5)]
    s.append(f'<line x1="300" y1="1110" x2="780" y2="1110" stroke="{AMB}" stroke-width="6" opacity="{eo(prog(t, 0.8, 1.3)):.2f}"/>'
             f'<line x1="300" y1="1090" x2="300" y2="1130" stroke="{AMB}" stroke-width="6" opacity="{eo(prog(t, 0.8, 1.3)):.2f}"/>'
             f'<line x1="780" y1="1090" x2="780" y2="1130" stroke="{AMB}" stroke-width="6" opacity="{eo(prog(t, 0.8, 1.3)):.2f}"/>')
    s.append(label(540, 1180, "지름 약 6km", AMB, 46, op=eo(prog(t, 0.8, 1.3))))
    s.append(label(540, 560, "소행성 3200 파에톤", "#ffffff", 52, op=a))
    return "".join(s)


# 5. 태양에 수성 거리의 절반까지 접근
def s5(t, d):
    cx, cy = 400, 860
    a = eo(prog(t, 0.1, 0.7))
    s = [stars(0.3)]
    s.append(f'<circle cx="{cx}" cy="{cy}" r="60" fill="{SUN}" opacity=".5" filter="url(#glow)"/><circle cx="{cx}" cy="{cy}" r="36" fill="{SUN}"/>')
    s.append(f'<circle cx="{cx}" cy="{cy}" r="120" fill="none" stroke="#9aa3b8" stroke-width="3" opacity="{a:.2f}"/>')
    s.append(f'<circle cx="{cx}" cy="{cy}" r="300" fill="none" stroke="#5b9bff" stroke-width="3" opacity="{a * .8:.2f}"/>')
    s.append(label(cx, cy - 130, "수성", "#9aa3b8", 30, op=a))
    s.append(label(cx + 300, cy - 20, "지구", "#5b9bff", 32, op=a, anchor="start"))
    # 파에톤: 근일점 0.14AU(태양 쪽 60px), 원일점 2.4AU → 화면 밖까지 길쭉한 타원
    b = eo(prog(t, 0.6, 1.4))
    rx, ry = 385, 174          # 지구궤도 300px = 1AU 기준: 근일점 0.14AU ≈ 50px(태양 왼쪽), 원일점 2.4AU ≈ 720px, 단반경 0.58AU
    ecx = cx - 50 + rx
    s.append(f'<ellipse cx="{ecx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{AMB}" stroke-width="4" stroke-dasharray="14 10" opacity="{b:.2f}"/>')
    ang = math.pi + (t / d) * 0.9 * math.pi * 0.25 - 0.35
    px, py = ecx + rx * math.cos(ang), cy + ry * math.sin(ang)
    s.append(rock(px, py, 0.32, rot=t * 30, glow=1.0 - prog(t, 2.5, d)))
    s.append(label(540, 1200, "수성 거리의 절반 (약 2,100만 km)", AMB, 42, op=eo(prog(t, 1.4, 2.0))))
    return "".join(s)


# 6. 750도로 달궈졌다 식으며 갈라진다
def s6(t, d):
    heat = eio(prog(t, 0.3, 2.2))
    s = [stars(0.3), rock(470, 860, 2.4, rot=0, glow=heat, cracks=eo(prog(t, 1.8, 2.8)), col=mix(ROCK, "#6a3a2a", heat))]
    # 온도 게이지
    s.append(f'<rect x="850" y="560" width="60" height="520" rx="30" fill="#141a2a" stroke="#5c6680" stroke-width="4"/>')
    h = 480 * heat
    s.append(f'<rect x="862" y="{1062 - h:.0f}" width="36" height="{h:.0f}" rx="18" fill="{mix("#5b9bff", "#ff6a3a", heat)}"/>')
    s.append(label(880, 530, f"{int(750 * heat)}°C", AMB, 52))
    s.append(label(470, 1200, "가열 ↔ 냉각 반복 → 균열 (추정)", "#cfd6e6", 38, op=eo(prog(t, 2.0, 2.6))))
    return "".join(s)


# 7. 2022 관측: 꼬리는 먼지가 아니라 나트륨 가스
def s7(t, d):
    a = eo(prog(t, 0.2, 1.0))
    s = [f'<circle cx="980" cy="560" r="260" fill="{SUN}" opacity=".35" filter="url(#glow)"/><circle cx="1020" cy="520" r="140" fill="{SUN}" opacity=".8"/>']
    s.append(f'<path d="M 560 860 L 80 700 L 70 1000 Z" fill="#ffd84a" opacity="{a * .55:.2f}" filter="url(#soft)"/>')
    s.append(rock(560, 860, 0.9, rot=t * 10))
    s.append(label(250, 640, "나트륨 가스 (Na)", "#ffd84a", 46, op=a))
    b = eo(prog(t, 1.2, 1.8))
    s.append(f'<g opacity="{b:.2f}">' + "".join(f'<circle cx="{200 + k * 26}" cy="{1110 + (k % 3) * 10}" r="6" fill="#bbb"/>' for k in range(8)) + '</g>')
    s.append(label(300, 1190, "먼지", "#9aa3b8", 40, op=b))
    s.append(cross(300, 1120, 70, op=b))
    s.append(label(760, 1150, "2022 · 태양 관측 위성", GOLD, 36, op=eo(prog(t, 0.6, 1.2))))
    return "".join(s)


# 8. 지금 흘리는 양 ≪ 유성우 먼지 띠
def s8(t, d):
    a = eo(prog(t, 0.2, 0.8)); b = eio(prog(t, 0.8, 2.2))
    s = [stars(0.3)]
    s.append(f'<rect x="230" y="{1100 - 30 * a:.0f}" width="200" height="{30 * a:.0f}" rx="8" fill="#ffd84a"/>')
    s.append(label(330, 1170, "지금 흘리는 양", "#cfd6e6", 36, op=a))
    hh = 520 * b
    s.append(f'<rect x="650" y="{1100 - hh:.0f}" width="200" height="{hh:.0f}" rx="8" fill="{AMB}"/>')
    s.append(label(750, 1170, "유성우 먼지 띠", AMB, 36, op=a))
    s.append(f'<line x1="180" y1="1100" x2="900" y2="1100" stroke="#5c6680" stroke-width="4"/>')
    s.append(txt(540, 760, "≪", 150, fill="#fff", weight=900, op=eo(prog(t, 2.0, 2.5))))
    return "".join(s)


# 9. 수천 년 전 10억 톤이 깨져 나갔다(가설)
def s9(t, d):
    sp = eio(prog(t, 0.6, 2.4))
    s = [stars(0.5), rock(450 - 60 * sp, 860, 2.0, rot=-6 * sp)]
    s.append(f'<g transform="translate({650 + 260 * sp:.0f} {820 - 160 * sp:.0f}) rotate({40 * sp:.0f})"><path d="M -60 -50 L 50 -70 L 80 10 L 20 70 L -70 40 Z" fill="{ROCK}" stroke="{EDGE}" stroke-width="4"/></g>')
    rr = random.Random(4)
    for k in range(40):
        ang = rr.uniform(-1.2, 0.6); dist = rr.uniform(40, 420) * sp
        s.append(f'<circle cx="{600 + math.cos(ang) * dist:.0f}" cy="{840 + math.sin(ang) * dist:.0f}" r="{rr.uniform(3, 7):.1f}" fill="{AMB}" opacity="{.8 * sp:.2f}"/>')
    s.append(label(540, 1140, "약 10억 톤", AMB, 64, op=eo(prog(t, 1.6, 2.2))))
    s.append(label(540, 1210, "수천 년 전 · 가설 (NASA 2023 연구팀)", "#9aa3b8", 32, op=eo(prog(t, 1.8, 2.4)), weight=700))
    return "".join(s)


# 10. 결론: 지구가 그 부스러기 띠를 지나며 별똥별
def s10(t, d):
    a = eo(prog(t, 0.2, 1.0))
    s = [stars(), ground()]
    for i in range(8):
        ph = (t * 0.6 + i * 0.13) % 1.0
        x = 980 - (i * 70) % 400 - ph * 520; y = 520 + (i * 53) % 300 + ph * 380
        s.append(meteor(x, y, -40, 150, op=min(1, (1 - ph) * 2.5), col="#ffe6b0"))
    s.append(label(540, 1060, "별똥별 = 부서진 바위 부스러기", AMB, 54, op=a))
    s.append(txt(540, 1225, "출처: NASA(2023) · EarthSky · Jewitt &amp; Li(UCLA)", 26, fill="#9aa3b8", weight=500, op=a))
    return "".join(s)


FNS = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10]
for fn in FNS:
    v.scene(5.0, fn)
CAPS = ["13일 밤 쏟아질 쌍둥이자리 별똥별,\n사실 **돌덩이가 흘린** 거예요.",
        "그런데 얼음도 없는 돌이\n어떻게 **부스러기를 흘릴까요?**",
        "보통 유성우는 **혜성이 녹으며 남긴 먼지 띠**를\n지구가 지날 때 생겨요.",
        "그런데 이번 엄마는 지름 약 ~~6킬로미터~~\n**소행성 파에톤**이에요.",
        "이 돌은 태양에 **수성의 절반 거리**까지\n다가가요.",
        "그러다 보니 ~~750도~~로 달궈졌다 식으며\n**바위가 갈라진다**고 봐요.",
        "그런데 2022년 관측해 보니 꼬리는\n먼지가 아닌 **나트륨 가스**였어요.",
        "지금 흘리는 양으론\n**유성우를 설명 못 한다**는 뜻이죠.",
        "그래서 수천 년 전 ~~10억 톤~~이 한 번에\n깨져 나갔다는 **가설**이 나왔어요.",
        "결국 이번 별똥별은 그때 부서진\n**바위 부스러기**인 셈이에요."]
for k, c in enumerate(CAPS):
    v.cap(0.1 if k == 0 else 5.0 * k, 5.0 * (k + 1), c)

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    for k in range(len(FNS)):
        still(v, 5.0 * k + 3.2, f"out/gm_{k}.png")
