"""2026-12-09 썸네일 시안 A/B/C (쌍둥이자리 유성우·해마 아빠) — thumb_simple 통일 규격."""
import sys, os, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE)); sys.path.insert(0, HERE)
from thumb_simple import make, PALETTE
import geminid_rock as G
import seahorse_dad as S
OUT = sys.argv[1] if len(sys.argv) > 1 else "media"
DARK, EDGE = "#141821", "#3a4a66"
A, C = PALETTE["amber"], PALETTE["cyan"]


def dark_rock(x, y, s, seed=3):
    pts = G.rock_pts(seed)
    d = "M " + " L ".join(f"{px:.1f} {py:.1f}" for px, py in pts) + " Z"
    return f'<g transform="translate({x} {y}) scale({s})"><path d="{d}" fill="{DARK}" stroke="{EDGE}" stroke-width="{6 / s:.1f}"/></g>'


def glow_crack(x, y, s, w=9):
    paths = ["M -70 -20 L -30 -10 L -10 18 L 30 10 L 70 34", "M -20 -60 L -8 -30 L -30 -10", "M 30 10 L 40 -30 L 66 -48"]
    big = '<rect x="-160" y="-160" width="320" height="320" fill="none"/>'   # 필터 영역을 넓혀 사각형 잘림 방지
    return (f'<g transform="translate({x} {y}) scale({s})"><g filter="url(#glow)" opacity=".95">{big}' + "".join(
        f'<path d="{p}" stroke="{A}" stroke-width="{w * 2.2}" fill="none" stroke-linecap="round"/>' for p in paths) + '</g>' + "".join(
        f'<path d="{p}" stroke="{A}" stroke-width="{w}" fill="none" stroke-linecap="round"/>'
        f'<path d="{p}" stroke="#fff3d6" stroke-width="{w * .35}" fill="none" stroke-linecap="round"/>' for p in paths) + '</g>')


# ---------- 유성우 ----------
# A: 어두운 바위 + 빛나는 균열에서 흘러나오는 불씨 꼬리(발광 한 곳)
rr = random.Random(4)
trail = "".join(f'<circle cx="{540 - k * 26 + rr.uniform(-14, 14):.0f}" cy="{1040 + k * 26 + rr.uniform(-14, 14):.0f}" r="{max(3, 13 - k * .4):.1f}" fill="{A}" opacity="{max(.15, 1 - k / 26):.2f}"/>' for k in range(24))
ga = dark_rock(600, 960, 3.3) + glow_crack(600, 960, 3.3) + f'<g filter="url(#soft)">{trail}</g>' + trail
make(f"{OUT}/20261209_geminid_A_thumb.png", ["별똥별 엄마가", "**돌덩이**라고?"], "amber", ga, pill="바위 혜성")

# B: 숫자·스케일 대비 — 작은 바위 vs 거대한 태양 가장자리(발광 = 태양 열)
gb = (f'<circle cx="1120" cy="1180" r="560" fill="{A}" opacity=".55" filter="url(#glow)"/><circle cx="1120" cy="1180" r="500" fill="{A}"/>'
      f'<circle cx="1120" cy="1180" r="420" fill="#ffe2a8" opacity=".6"/>' + dark_rock(330, 860, 1.3, seed=6)
      + f'<text x="330" y="1080" font-family="Noto Sans CJK KR" font-weight="900" font-size="110" fill="#fff" text-anchor="middle">750°C</text>')
make(f"{OUT}/20261209_geminid_B_thumb.png", ["태양에 구워진", "**바위** 부스러기"], "amber", gb, pill="10억 톤")

# C: 미스터리 클로즈업 — 화면을 꽉 채운 바위 표면, 빛나는 균열 하나
gc = dark_rock(540, 1080, 6.0, seed=3) + glow_crack(540, 1080, 6.0, w=7)
make(f"{OUT}/20261209_geminid_C_thumb.png", ["이 틈에서", "**별똥별**이?"], "amber", gc, pill="파에톤")

# ---------- 해마 ----------
# A: 어두운 해마 실루엣 + 빛나는 배 주머니(새끼가 비침)
sa = S.seahorse(600, 1060, 2.0, col=DARK, belly=1.25, glow=C, babies=12, eye=False)
sa += f'<circle cx="582" cy="636" r="18" fill="{EDGE}"/>'
make(f"{OUT}/20261209_seahorse_A_thumb.png", ["임신한 쪽이", "**아빠**라고?"], "cyan", sa, pill="천 마리")

# B: 숫자·스케일 — 작은 아빠 해마 옆에 쏟아지는 새끼 떼(발광 = 새끼들)
sb = S.seahorse(330, 1080, 1.35, col=DARK, belly=1.2, eye=False, belly_col=DARK)
rr = random.Random(9)
fry = ""
for k in range(70):
    x = 560 + rr.uniform(0, 430); y = 760 + rr.uniform(0, 720)
    fry += S.seahorse(x, y, 0.09, col=C, eye=False)
sb += f'<g opacity=".55" filter="url(#soft)">{fry}</g>{fry}'
make(f"{OUT}/20261209_seahorse_B_thumb.png", ["아빠 배에서", "새끼 **천 마리**"], "cyan", sb, pill="출산")

# C: 미스터리 클로즈업 — 어두운 배 주머니에 빛나는 혈관 그물
vein = ""
rv = random.Random(12)
for k in range(26):
    x0, y0 = rv.uniform(300, 780), rv.uniform(760, 1420)
    vein += f'<path d="M {x0:.0f} {y0:.0f} q {rv.uniform(-80, 80):.0f} {rv.uniform(-80, 80):.0f} {rv.uniform(-150, 150):.0f} {rv.uniform(-150, 150):.0f}" stroke="{C}" stroke-width="9" fill="none" stroke-linecap="round"/>'
sc = (f'<ellipse cx="540" cy="1090" rx="380" ry="420" fill="{DARK}" stroke="{EDGE}" stroke-width="6"/>'
      f'<g filter="url(#glow)" opacity=".8"><rect x="200" y="600" width="700" height="950" fill="none"/>{vein}</g>{vein}'
      + "".join(f'<circle cx="{x}" cy="{y}" r="26" fill="#0a0d18" stroke="{EDGE}" stroke-width="4"/>' for x, y in [(450, 1000), (620, 1080), (520, 1210), (660, 1260)]))
make(f"{OUT}/20261209_seahorse_C_thumb.png", ["아빠 배 속이", "**태반**처럼?"], "cyan", sc, pill="혈관")
