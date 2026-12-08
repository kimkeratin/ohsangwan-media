"""업로드된 6편을 통일 규격(순록 공식)으로 다시 그린 썸네일 시안."""
import re, sys, os, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from thumb_simple import make, PALETTE
DARK, EDGE = "#141821", "#3a4a66"
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)

def glow(x, y, r, col, op=.88): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" opacity="{op}" filter="url(#glow)"/>'

# 1 순록 — 원본 그림 그대로
src = open("/home/claude/studio/out/thumb_reindeer.svg").read()
rein = src[src.index('<g transform="translate(540 1180)'):src.index('<text')]
make(f"{OUT}/1_reindeer.png", ["루돌프 눈이", "**파랗게** 변한다?"], "blue", rein, "겨울엔 파랑")

# 2 얼음 — 어두운 운동화 + 얼음 표면의 빛나는 물막 한 줄
C = PALETTE["cyan"]
ice = (f'<rect x="150" y="1180" width="780" height="300" rx="30" fill="#1b2638" stroke="{EDGE}" stroke-width="5"/>'
       + glow(540, 1178, 0, C) +
       f'<rect x="150" y="1166" width="780" height="22" rx="11" fill="{C}" opacity=".9" filter="url(#glow)"/>'
       f'<rect x="170" y="1170" width="740" height="12" rx="6" fill="#e8fbff"/>'
       f'<g transform="translate(540 1040)"><path d="M -300 110 C -300 40 -250 -10 -170 -20 L -60 -40 C -10 -120 60 -160 140 -150 C 230 -140 280 -60 300 40 L 310 110 Z" fill="{DARK}" stroke="{EDGE}" stroke-width="6"/>'
       f'<path d="M -310 110 H 320 V 140 H -310 Z" fill="#0c0f16" stroke="{EDGE}" stroke-width="5"/>'
       + "".join(f'<line x1="{-20 + k*40}" y1="{-100 + k*12}" x2="{40 + k*40}" y2="{-70 + k*12}" stroke="{EDGE}" stroke-width="10" stroke-linecap="round"/>' for k in range(3)) + '</g>')
make(f"{OUT}/2_ice.png", ["얼음은 왜", "**미끄러울까**?"], "cyan", ice, "압력 아님")

# 3 숲개구리 — 얼음 덩어리 속 어두운 개구리 + 빛나는 심장 하나
R = PALETTE["red"]
frog = (f'<rect x="230" y="780" width="620" height="620" rx="60" fill="#1b2638" opacity=".9" stroke="{EDGE}" stroke-width="6"/>'
        f'<path d="M 270 840 L 380 820 M 760 1340 L 820 1250" stroke="#5a6f94" stroke-width="8" stroke-linecap="round"/>'
        f'<g transform="translate(540 1110)"><ellipse cx="0" cy="40" rx="200" ry="150" fill="{DARK}" stroke="{EDGE}" stroke-width="6"/>'
        f'<circle cx="-110" cy="-90" r="62" fill="{DARK}" stroke="{EDGE}" stroke-width="6"/><circle cx="110" cy="-90" r="62" fill="{DARK}" stroke="{EDGE}" stroke-width="6"/>'
        f'<path d="M -95 -95 q 15 -12 30 0 M 95 -95 q -15 -12 -30 0" stroke="#5a6f94" stroke-width="8" fill="none" stroke-linecap="round"/>'
        f'<path d="M -190 120 q -90 40 -40 110 h 80 M 190 120 q 90 40 40 110 h -80" stroke="{DARK}" stroke-width="44" fill="none" stroke-linecap="round"/>'
        + glow(0, 50, 90, R) +
        f'<path d="M 0 95 C -70 50 -60 -10 -25 -10 C -10 -10 0 0 0 12 C 0 0 10 -10 25 -10 C 60 -10 70 50 0 95 Z" fill="{R}"/>'
        f'<path d="M -150 50 h 70 l 20 -40 l 25 80 l 20 -40 h 50" stroke="#ffd6d6" stroke-width="7" fill="none" opacity="0"/></g>')
make(f"{OUT}/3_frog.png", ["얼었다 녹아도", "**살아난다**?"], "red", frog, "7개월 냉동")

# 4 구름 — 어두운 구름 + 아래서 밀어 올리는 빛나는 상승기류
B = PALETTE["amber"]
cloud = f'<g transform="translate(540 960)">' + "".join(
    f'<circle cx="{x}" cy="{y}" r="{r}" fill="{DARK}" stroke="{EDGE}" stroke-width="6"/>' for x, y, r in
    [(-220, 40, 130), (220, 40, 130), (-90, -60, 170), (100, -40, 160), (0, 60, 150)]) + \
    "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{DARK}"/>' for x, y, r in [(-220, 40, 124), (220, 40, 124), (-90, -60, 164), (100, -40, 154), (0, 60, 144)]) + '</g>'
for k, x in enumerate([330, 470, 610, 750]):
    y0 = 1500 - (k % 2) * 60
    cloud += (f'<line x1="{x}" y1="{y0}" x2="{x}" y2="1200" stroke="{B}" stroke-width="26" opacity=".8" filter="url(#glow)"/>'
              f'<line x1="{x}" y1="{y0}" x2="{x}" y2="1215" stroke="{B}" stroke-width="14" stroke-linecap="round"/>'
              f'<path d="M {x-34} 1230 L {x} 1180 L {x+34} 1230 Z" fill="{B}"/>')
make(f"{OUT}/4_cloud.png", ["구름 500톤이", "**왜** 안 떨어져?"], "amber", cloud, "상승기류")

# 5 태양 — 어두운 구 + 한가운데서 빛나는 핵융합 불씨
sun = (f'<circle cx="540" cy="1080" r="400" fill="{DARK}" stroke="{EDGE}" stroke-width="6"/>'
       + "".join(f'<circle cx="540" cy="1080" r="{r}" fill="none" stroke="{EDGE}" stroke-width="3" opacity=".6"/>' for r in (300, 200))
       + glow(540, 1080, 130, B, .95) +
       f'<circle cx="505" cy="1080" r="46" fill="{B}"/><circle cx="575" cy="1080" r="46" fill="{B}"/>'
       f'<circle cx="505" cy="1080" r="20" fill="#fff6e0"/><circle cx="575" cy="1080" r="20" fill="#fff6e0"/>')
make(f"{OUT}/5_sun.png", ["태양은 사실", "**불**이 아니다"], "amber", sun, "핵융합")

# 6 거미 — 견본과 동일
import importlib.util
spec = importlib.util.spec_from_file_location("s", os.path.join(os.path.dirname(os.path.abspath(__file__)), "sample_spider_simple.py"))
sys.argv = [sys.argv[0], f"{OUT}/6_spider.png"]; m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
