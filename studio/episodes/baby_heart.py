"""2026-12-10 12:30 — 아기 심장은 첫 숨에 피가 다니는 길이 바뀐다(난원공·동맥관 닫힘, 성인 약 4명 중 1명은 난원공이 남음).
출처: UTMB 소아과 신생아 전환 강의(폐 혈류 10~15%, 동맥관 12시간 내 기능적 폐쇄), CHOP 태아·신생아 순환,
American Heart Association PFO(약 4명 중 1명), Koutroulou et al. 2016 PubMed 27188965(성인 약 25%)."""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from engine import *

RED, BLUE, GOLD, DARK, EDGE, GREY = "#ff5a5a", "#5b9bff", "#f2b84b", "#262c3f", "#5c6680", "#9aa3b8"
v = Video("baby_heart", ["아기 심장은", "**첫 숨**에 바뀐다"], RED, bg=("#1a2a4a", "#04060a"))
_HOOK = os.path.join(os.path.dirname(__file__), "..", "..", "media", "20261210_baby_A_thumb.png")
if os.path.exists(_HOOK):
    v.hook_art = image_art(_HOOK)


def label(x, y, s, col="#cfd6e6", size=40, op=1.0, weight=900, anchor="middle"):
    return txt(x, y, s, size, fill=col, weight=weight, op=op, anchor=anchor)


def cross(x, y, r, col=RED, op=1.0, w=12):
    return (f'<g opacity="{op:.2f}"><line x1="{x - r}" y1="{y - r}" x2="{x + r}" y2="{y + r}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
            f'<line x1="{x + r}" y1="{y - r}" x2="{x - r}" y2="{y + r}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/></g>')


def baby(x, y, s=1.0, col=DARK, edge=EDGE, heart=0.0):
    """웅크린 아기 실루엣(단순 도형). heart>0 이면 가슴에 빛나는 하트."""
    g = [f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.3f})">',
         f'<ellipse cx="0" cy="40" rx="120" ry="150" fill="{col}" stroke="{edge}" stroke-width="5"/>',
         f'<circle cx="-10" cy="-150" r="92" fill="{col}" stroke="{edge}" stroke-width="5"/>',
         f'<ellipse cx="70" cy="150" rx="70" ry="44" fill="{col}" stroke="{edge}" stroke-width="5" transform="rotate(-25 70 150)"/>',
         f'<ellipse cx="-60" cy="-10" rx="34" ry="70" fill="{col}" stroke="{edge}" stroke-width="5" transform="rotate(30 -60 -10)"/>']
    if heart > 0:
        hp = "M 0 18 C -40 -10 -30 -46 0 -28 C 30 -46 40 -10 0 18 Z"
        g.append(f'<g transform="translate(20 10) scale(1.4)"><path d="{hp}" fill="{RED}" opacity="{.8 * heart:.2f}" filter="url(#glow)"/>'
                 f'<path d="{hp}" fill="{RED}" opacity="{heart:.2f}"/></g>')
    g.append('</g>')
    return "".join(g)


def heart_diagram(x, y, s=1.0, fo=1.0, da=1.0, flow=None, t=0.0, fo_glow=0.0, da_glow=0.0):
    """정면 단순 심장 도식. 화면 왼쪽=우심(정맥혈 파랑), 오른쪽=좌심(빨강).
    fo: 난원공 열림 0~1, da: 동맥관 굵기 0~1, flow: 'fetal'|'newborn' 화살 흐름."""
    g = [f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.3f})">']
    # 대동맥(오른쪽 위 아치), 폐동맥(왼쪽 위)
    g.append(f'<path d="M 90 -60 L 90 -230 Q 90 -300 20 -300 L -140 -300" stroke="{RED}" stroke-width="44" fill="none" stroke-linecap="round" opacity=".85"/>')
    g.append(f'<path d="M -70 -60 L -70 -200" stroke="{BLUE}" stroke-width="40" fill="none" stroke-linecap="round" opacity=".85"/>')
    # 폐로 가는 가지
    g.append(f'<path d="M -70 -200 L -230 -200" stroke="{BLUE}" stroke-width="26" fill="none" stroke-linecap="round" opacity=".7"/>')
    g.append(label(-300, -190, "폐", GREY, 36, anchor="middle"))
    # 동맥관: 폐동맥 → 대동맥
    if da > 0.02:
        w = 30 * da
        if da_glow > 0:
            g.append(f'<path d="M -70 -200 Q -20 -270 20 -300" stroke="{GOLD}" stroke-width="{w + 30:.0f}" fill="none" opacity="{.6 * da_glow:.2f}" filter="url(#soft)"/>')
        g.append(f'<path d="M -70 -200 Q -20 -270 20 -300" stroke="#b07cff" stroke-width="{w:.1f}" fill="none" stroke-linecap="round"/>')
    # 네 방
    g.append(f'<rect x="-190" y="-80" width="170" height="150" rx="40" fill="{DARK}" stroke="{BLUE}" stroke-width="6"/>')   # 우심방
    g.append(f'<rect x="20" y="-80" width="170" height="150" rx="40" fill="{DARK}" stroke="{RED}" stroke-width="6"/>')      # 좌심방
    g.append(f'<path d="M -190 90 L -20 90 L -20 240 Q -60 300 -120 280 Q -190 240 -190 160 Z" fill="{DARK}" stroke="{BLUE}" stroke-width="6"/>')
    g.append(f'<path d="M 20 90 L 190 90 L 190 160 Q 190 260 100 300 Q 40 310 20 260 Z" fill="{DARK}" stroke="{RED}" stroke-width="6"/>')
    g.append(label(-105, 10, "우심방", BLUE, 30)); g.append(label(105, 10, "좌심방", RED, 30))
    g.append(label(-105, 190, "우심실", BLUE, 30)); g.append(label(105, 190, "좌심실", RED, 30))
    # 난원공: 두 심방 사이 벽의 덮개(문)
    if fo_glow > 0:
        g.append(f'<circle cx="0" cy="-5" r="46" fill="{GOLD}" opacity="{.7 * fo_glow:.2f}" filter="url(#soft)"/>')
    ang = -70 * fo
    g.append(f'<rect x="-6" y="-70" width="12" height="130" fill="{EDGE}"/>')
    g.append(f'<g transform="translate(0 -40) rotate({ang:.1f})"><rect x="-6" y="0" width="12" height="70" rx="6" fill="{GOLD}"/></g>')
    # 흐름 점
    if flow:
        if flow == "fetal":
            paths = [((-150, -20), (-20, -10), (60, 0)), ((-70, -80), (-70, -200), (-20, -270), (20, -300), (90, -260))]
            col = "#c8a0ff"
        else:
            paths = [((-150, -20), (-105, 120), (-70, -60), (-70, -200), (-230, -200))]
            col = BLUE
        for pts in paths:
            segs = list(zip(pts[:-1], pts[1:]))
            for k in range(6):
                u = (t * 0.5 + k / 6) % 1.0
                f = u * len(segs); i = min(int(f), len(segs) - 1); w = f - i
                (ax, ay), (bx, by) = segs[i]
                g.append(f'<circle cx="{lerp(ax, bx, w):.1f}" cy="{lerp(ay, by, w):.1f}" r="11" fill="{col}"/>')
    g.append('</g>')
    return "".join(g)


def lungs(x, y, s=1.0, water=1.0, inflate=0.0):
    col = mix("#2f6fb0", "#c9d6ee", 1 - water)
    sc = lerp(0.82, 1.0, inflate)
    g = [f'<g transform="translate({x:.1f} {y:.1f}) scale({s * sc:.3f})">',
         f'<path d="M -30 -170 Q -200 -170 -210 40 Q -210 170 -60 150 Q -30 140 -30 60 Z" fill="{col}" stroke="{EDGE}" stroke-width="6"/>',
         f'<path d="M 30 -170 Q 200 -170 210 40 Q 210 170 60 150 Q 30 140 30 60 Z" fill="{col}" stroke="{EDGE}" stroke-width="6"/>',
         f'<rect x="-14" y="-260" width="28" height="100" rx="12" fill="{EDGE}"/>']
    if water > 0.05:
        rr = random.Random(2)
        for _ in range(16):
            bx, by = rr.uniform(-180, 180), rr.uniform(-120, 120)
            if abs(bx) > 50:
                g.append(f'<circle cx="{bx:.0f}" cy="{by:.0f}" r="{rr.uniform(6, 12):.0f}" fill="#9fd8ff" opacity="{.5 * water:.2f}"/>')
    g.append('</g>')
    return "".join(g)


# 1. 훅: 아기 실루엣, 가슴 하트가 켜지고 "길이 바뀐다"
def s1(t, d):
    a = eo(prog(t, 0.2, 1.2))
    s = [baby(540, 900, 1.6, heart=a)]
    b = eo(prog(t, 1.4, 2.2))
    s.append(f'<g opacity="{b:.2f}"><path d="M 260 640 Q 160 760 260 880" stroke="{BLUE}" stroke-width="10" fill="none" stroke-dasharray="18 14"/>'
             f'<path d="M 820 640 Q 920 760 820 880" stroke="{RED}" stroke-width="10" fill="none"/>'
             f'<path d="M 805 875 l 20 22 l 12 -30" stroke="{RED}" stroke-width="10" fill="none" stroke-linecap="round"/></g>')
    s.append(label(540, 1215, "첫 숨 → 피가 다니는 길 교체", GOLD, 46, op=eo(prog(t, 1.6, 2.3))))
    return "".join(s)


# 2. 배 속에서는 뭐가 달랐을까?
def s2(t, d):
    a = eo(prog(t, 0.1, 0.8))
    s = [f'<circle cx="540" cy="880" r="330" fill="#2a1e2e" opacity="{a:.2f}" stroke="#6a4a66" stroke-width="6"/>',
         f'<circle cx="540" cy="880" r="300" fill="#3a2436" opacity="{a * .5:.2f}"/>',
         baby(520, 900, 1.05)]
    s.append(txt(820, 700, "?", 190, fill=RED, weight=900, op=eo(prog(t, 0.9, 1.4))))
    s.append(label(540, 540, "배 속 = 물 속", "#cfd6e6", 40, op=eo(prog(t, 1.2, 1.8))))
    return "".join(s)


# 3. 탯줄로 엄마 피에서 산소
def s3(t, d):
    a = eo(prog(t, 0.1, 0.7))
    s = [f'<ellipse cx="230" cy="640" rx="150" ry="110" fill="#5a2a3a" stroke="{RED}" stroke-width="6" opacity="{a:.2f}"/>',
         label(230, 655, "태반", "#ffb0b0", 44, op=a)]
    cord = "M 330 700 C 420 760 360 860 450 900 S 560 960 600 1000"
    s.append(f'<path d="{cord}" stroke="#d98aa0" stroke-width="22" fill="none" stroke-linecap="round" opacity="{a:.2f}"/>')
    s.append(baby(720, 980, 0.95))
    # 산소 방울이 탯줄 따라 이동
    pts = [(330, 700), (400, 790), (450, 900), (540, 950), (600, 1000)]
    for k in range(5):
        u = (t * 0.45 + k / 5) % 1.0
        f = u * 4; i = min(int(f), 3); w = f - i
        x = lerp(pts[i][0], pts[i + 1][0], w); y = lerp(pts[i][1], pts[i + 1][1], w)
        s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="22" fill="{RED}" opacity="{a:.2f}"/>'
                 f'<text x="{x:.0f}" y="{y + 9:.0f}" font-family="{FONT}" font-weight="900" font-size="22" fill="#fff" text-anchor="middle" opacity="{a:.2f}">O₂</text>')
    s.append(label(540, 560, "산소는 탯줄로", RED, 52, op=eo(prog(t, 0.6, 1.2))))
    return "".join(s)


# 4. 물이 찬 폐로는 피를 10~15%만
def s4(t, d):
    a = eo(prog(t, 0.1, 0.7))
    s = [lungs(330, 840, 0.95, water=1.0)]
    s.append(label(330, 1060, "물이 찬 폐", "#9fd8ff", 38, op=a))
    b = eio(prog(t, 0.8, 2.2))
    # 막대: 폐 쪽 10~15% vs 나머지
    s.append(f'<rect x="680" y="560" width="120" height="560" rx="14" fill="#141a2a" stroke="{EDGE}" stroke-width="4"/>')
    s.append(f'<rect x="686" y="{1114 - 534 * 0.875 * b:.0f}" width="108" height="{534 * 0.875 * b:.0f}" rx="10" fill="#b07cff" opacity=".9"/>')
    s.append(f'<rect x="686" y="{1114 - 534 * 0.125 * b:.0f}" width="108" height="{534 * 0.125 * b:.0f}" rx="10" fill="{BLUE}"/>')
    s.append(label(870, 1100, "폐로", BLUE, 34, op=b, anchor="start"))
    s.append(label(870, 1150, "10~15%", BLUE, 46, op=b, anchor="start"))
    s.append(label(870, 760, "나머지는", "#c8a0ff", 34, op=b, anchor="start"))
    s.append(label(870, 810, "건너뜀", "#c8a0ff", 46, op=b, anchor="start"))
    return "".join(s)


# 5. 난원공(작은 문)과 동맥관(지름길)으로 폐를 건너뜀
def s5(t, d):
    a = eo(prog(t, 0.1, 0.7))
    s = [f'<g opacity="{a:.2f}">' + heart_diagram(580, 860, 1.0, fo=1.0, da=1.0, flow="fetal", t=t,
                                                      fo_glow=eo(prog(t, 0.8, 1.4)), da_glow=eo(prog(t, 2.0, 2.6))) + '</g>']
    s.append(label(580, 1215, "난원공 = 작은 문", GOLD, 42, op=eo(prog(t, 0.9, 1.5))))
    s.append(label(300, 540, "동맥관 = 지름길", "#c8a0ff", 42, op=eo(prog(t, 2.1, 2.7))))
    return "".join(s)


# 6. 첫 숨: 폐가 부풀고 폐 혈관 저항이 뚝
def s6(t, d):
    inf = eio(prog(t, 0.3, 1.6))
    s = [lungs(360, 860, 1.0, water=1 - inf, inflate=inf)]
    s.append(label(360, 560, "첫 숨!", "#ffffff", 56, op=eo(prog(t, 0.1, 0.6))))
    g = eio(prog(t, 1.4, 2.8))
    s.append(f'<rect x="760" y="600" width="70" height="520" rx="35" fill="#141a2a" stroke="{EDGE}" stroke-width="4"/>')
    h = 480 * (1 - 0.8 * g)
    s.append(f'<rect x="774" y="{1104 - h:.0f}" width="42" height="{h:.0f}" rx="20" fill="{mix(RED, BLUE, g)}"/>')
    s.append(label(795, 1180, "폐 혈관 저항", "#cfd6e6", 34))
    s.append(txt(900, 900, "↓", 140, fill=BLUE, weight=900, op=eo(prog(t, 2.2, 2.7))))
    return "".join(s)


# 7. 좌심방 압력↑ → 난원공 덮개가 탁 닫힘
def s7(t, d):
    c = eio(prog(t, 1.0, 1.8))
    s = [heart_diagram(560, 870, 1.0, fo=1 - c, da=1.0, fo_glow=c)]
    s.append(txt(800, 720, "↑", 110, fill=RED, weight=900, op=eo(prog(t, 0.3, 0.8))))
    s.append(label(820, 540, "좌심방 압력", RED, 40, op=eo(prog(t, 0.3, 0.8))))
    sh = prog(t, 1.8, 2.3)
    s.append(txt(560, 1225, "탁!", 70, fill=GOLD, weight=900, op=eo(sh) * (1 - prog(t, 3.6, 4.2) * .5)))
    return "".join(s)


# 8. 동맥관도 대부분 12시간 안에 조여 닫힘
def s8(t, d):
    sq = eio(prog(t, 0.6, 2.6))
    s = [heart_diagram(640, 880, 1.0, fo=0.0, da=1 - sq * 0.97, flow="newborn", t=t, da_glow=1 - sq)]
    # 시계
    cx, cy, r = 200, 960, 90
    s.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#141a2a" stroke="{GOLD}" stroke-width="6"/>')
    ang = -90 + 360 * sq
    s.append(f'<line x1="{cx}" y1="{cy}" x2="{cx + 70 * math.cos(math.radians(ang)):.0f}" y2="{cy + 70 * math.sin(math.radians(ang)):.0f}" stroke="{GOLD}" stroke-width="8" stroke-linecap="round"/>')
    s.append(label(cx, cy + 160, f"{int(12 * sq)}시간", GOLD, 46))
    s.append(label(540, 1222, "대부분 12시간 안 · 기능적으로 닫힘", "#cfd6e6", 36, op=eo(prog(t, 2.2, 2.8))))
    return "".join(s)


def person(x, y, s=1.0, col=DARK, dot=0.0):
    g = (f'<g transform="translate({x} {y}) scale({s})"><circle cx="0" cy="-130" r="52" fill="{col}" stroke="{EDGE}" stroke-width="5"/>'
         f'<path d="M -80 120 L -80 -10 Q -80 -60 -30 -60 L 30 -60 Q 80 -60 80 -10 L 80 120 Z" fill="{col}" stroke="{EDGE}" stroke-width="5"/>')
    if dot > 0:
        g += (f'<circle cx="18" cy="-10" r="30" fill="{GOLD}" opacity="{.8 * dot:.2f}" filter="url(#soft)"/>'
              f'<circle cx="18" cy="-10" r="13" fill="{GOLD}" opacity="{dot:.2f}"/>')
    return g + '</g>'


# 9. 끝까지 안 붙는 사람 4명 중 1명
def s9(t, d):
    s = []
    for k in range(4):
        a = eo(prog(t, 0.1 + 0.15 * k, 0.6 + 0.15 * k))
        s.append(f'<g opacity="{a:.2f}">' + person(195 + 230 * k, 900, 1.1, dot=eo(prog(t, 1.4, 2.0)) if k == 2 else 0) + '</g>')
    s.append(label(540, 600, "4명 중 1명", GOLD, 80, op=eo(prog(t, 1.4, 2.0))))
    s.append(label(540, 1130, "난원공이 남은 사람 (PFO)", "#cfd6e6", 40, op=eo(prog(t, 2.0, 2.6))))
    return "".join(s)


# 10. 대부분 문제없음 — 내 심장에도 남아 있을지
def s10(t, d):
    a = eo(prog(t, 0.2, 1.0))
    s = [person(540, 940, 2.0, dot=a)]
    s.append(label(540, 560, "대부분 치료 필요 없음", "#cfd6e6", 44, op=eo(prog(t, 0.8, 1.4))))
    s.append(txt(540, 1225, "출처: UTMB 소아과 · CHOP · 미국심장협회(AHA) · PubMed 27188965", 24, fill=GREY, weight=500, op=a))
    return "".join(s)


FNS = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10]
for fn in FNS:
    v.scene(5.0, fn)
CAPS = ["아기 심장은 **첫 숨**을 쉬는 순간,\n피가 다니는 **길이 바뀌어요.**",
        "그런데 배 속에서는\n**뭐가 달랐던 걸까요?**",
        "배 속 아기는 **탯줄**로\n엄마 피에서 산소를 받아요.",
        "그러니까 물이 찬 폐로는\n피를 ~~10에서 15퍼센트~~만 보내요.",
        "나머지는 **난원공**이라는 작은 문과\n**동맥관**이라는 지름길로 폐를 건너뛰죠.",
        "그런데 첫 숨에 폐가 부풀면\n**폐 혈관 저항**이 확 떨어져요.",
        "그러다 보니 왼쪽 심방 압력이 세져서\n**난원공 덮개가 탁 닫혀요.**",
        "동맥관도 산소가 늘면서 대부분\n~~12시간~~ 안에 **조여 닫히고요.**",
        "그런데 이 문이 끝까지 안 붙는 사람이\n~~네 명 중 한 명~~이에요.",
        "대부분 문제없으니, 내 심장에도\n**배 속 시절의 문**이 남아 있을지 몰라요."]
for k, c in enumerate(CAPS):
    v.cap(0.1 if k == 0 else 5.0 * k, 5.0 * (k + 1), c)

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    for k in range(len(FNS)):
        still(v, 5.0 * k + 3.2, f"out/bh_{k}.png")
