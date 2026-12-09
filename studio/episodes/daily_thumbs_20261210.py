"""2026-12-10 썸네일 시안 A/B/C (아기 심장 첫 숨·가로등 빛기둥) — thumb_simple 통일 규격."""
import sys, os, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE)); sys.path.insert(0, HERE)
from thumb_simple import make, PALETTE
import baby_heart as B
import light_pillar as L
OUT = sys.argv[1] if len(sys.argv) > 1 else "media"
DARK, EDGE = "#141821", "#3a4a66"
R, A = PALETTE["red"], PALETTE["amber"]
HP = "M 0 18 C -40 -10 -30 -46 0 -28 C 30 -46 40 -10 0 18 Z"


def glow_heart(x, y, s):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-60" y="-60" width="120" height="100" fill="none"/>'
            f'<path d="{HP}" fill="{R}" opacity=".9" filter="url(#glow)"/><path d="{HP}" fill="{R}"/>'
            f'<path d="M -14 -22 q 8 -6 14 2" stroke="#ffd0d0" stroke-width="3" fill="none" stroke-linecap="round"/></g>')


# ---------- 아기 심장 ----------
# A: 웅크린 아기 실루엣 + 가슴의 빛나는 하트(발광 한 곳)
ba = B.baby(540, 1180, 2.3, col=DARK, edge=EDGE) + glow_heart(540 + 20 * 2.3, 1180 + 10 * 2.3, 3.4)
make(f"{OUT}/20261210_baby_A_thumb.png", ["첫 숨 쉬면", "**심장**이 바뀐다?"], "red", ba, pill="4명 중 1명")

# B: 숫자 대비 — 4명 중 1명만 가슴에 빛나는 점
bb = "".join(B.person(195 + 230 * k, 1180, 1.6, col=DARK) for k in range(4))
bb += (f'<g transform="translate({195 + 230 * 2 + 18 * 1.6:.0f} {1180 - 10 * 1.6:.0f})"><circle r="60" fill="{R}" opacity=".9" filter="url(#glow)"/>'
       f'<circle r="22" fill="#ffd0d0"/></g>')
make(f"{OUT}/20261210_baby_B_thumb.png", ["4명 중 1명은", "심장에 **문**이?"], "red", bb, pill="난원공")

# C: 미스터리 클로즈업 — 어두운 두 방 사이 벽에 살짝 열린 빛나는 문
bc = (f'<rect x="110" y="760" width="400" height="560" rx="90" fill="{DARK}" stroke="{EDGE}" stroke-width="8"/>'
      f'<rect x="570" y="760" width="400" height="560" rx="90" fill="{DARK}" stroke="{EDGE}" stroke-width="8"/>'
      f'<rect x="510" y="740" width="60" height="600" fill="#0b0e15"/>'
      f'<g filter="url(#glow)"><rect x="470" y="930" width="140" height="220" fill="{R}" opacity=".9"/></g>'
      f'<rect x="515" y="960" width="50" height="160" fill="#ffd0d0"/>'
      f'<g transform="translate(565 960) rotate(-28)"><rect x="0" y="0" width="16" height="170" rx="8" fill="{DARK}" stroke="{EDGE}" stroke-width="4"/></g>')
make(f"{OUT}/20261210_baby_C_thumb.png", ["심장 속", "**작은 문**의 정체"], "red", bc, pill="첫 숨")


# ---------- 빛기둥 ----------
def dark_lamp(x, base, h, s=1.0):
    top = base - h
    return (f'<rect x="{x - 14 * s:.0f}" y="{top:.0f}" width="{28 * s:.0f}" height="{h:.0f}" fill="{DARK}" stroke="{EDGE}" stroke-width="4"/>'
            f'<path d="M {x - 70 * s:.0f} {top + 8:.0f} L {x + 70 * s:.0f} {top + 8:.0f} L {x + 40 * s:.0f} {top - 44 * s:.0f} L {x - 40 * s:.0f} {top - 44 * s:.0f} Z" fill="{DARK}" stroke="{EDGE}" stroke-width="4"/>')


def glow_pillar(x, top, bot, w):
    return (f'<defs><linearGradient id="gp" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="{A}"/><stop offset="1" stop-color="{A}" stop-opacity="0"/></linearGradient>'
            f'<linearGradient id="gp2" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#fff3d6"/><stop offset="1" stop-color="#fff3d6" stop-opacity="0"/></linearGradient></defs>'
            f'<rect x="{x - w * 1.8:.0f}" y="{top}" width="{w * 3.6:.0f}" height="{bot - top}" fill="url(#gp)" opacity=".6" filter="url(#glow)"/>'
            f'<rect x="{x - w / 2:.0f}" y="{top}" width="{w:.0f}" height="{bot - top}" fill="url(#gp)"/>'
            f'<rect x="{x - w / 6:.0f}" y="{top}" width="{w / 3:.0f}" height="{bot - top}" fill="url(#gp2)"/>'
            f'<circle cx="{x}" cy="{bot}" r="{w * 1.1:.0f}" fill="{A}" filter="url(#glow)"/><circle cx="{x}" cy="{bot}" r="{w * .45:.0f}" fill="#fff3d6"/>')


# A: 어두운 가로등 + 하늘로 솟은 빛기둥(발광 한 곳)
pa = f'<rect x="0" y="1540" width="1080" height="380" fill="#080b12"/>' + glow_pillar(540, 560, 1150, 110) + dark_lamp(540, 1560, 420, 2.2)
make(f"{OUT}/20261210_pillar_A_thumb.png", ["가로등 빛이", "**하늘로** 솟는다?"], "amber", pa, pill="얼음 거울")

# B: 스케일 대비 — 아주 작은 육각 결정 vs 거대한 빛기둥
hexs = " ".join(f"{250 + 46 * math.cos(math.radians(60 * k)):.1f},{1300 + 46 * math.sin(math.radians(60 * k)):.1f}" for k in range(6))
pb = (f'<rect x="0" y="1540" width="1080" height="380" fill="#080b12"/>' + glow_pillar(760, 560, 1300, 70) + dark_lamp(760, 1560, 260, 1.4)
      + f'<polygon points="{hexs}" fill="{DARK}" stroke="#bfe6ff" stroke-width="5"/>'
)
make(f"{OUT}/20261210_pillar_B_thumb.png", ["작은 얼음 거울", "**수백만 개**"], "amber", pb, pill="영하 9℃↓")

# C: 미스터리 클로즈업 — 화면 가득 육각 판 결정, 아랫면 가장자리만 빛남
hexc = " ".join(f"{540 + 380 * math.cos(math.radians(60 * k)):.1f},{1080 + 380 * 0.42 * math.sin(math.radians(60 * k)):.1f}" for k in range(6))
pc = (f'<g filter="url(#glow)"><rect x="140" y="1120" width="800" height="120" fill="{A}" opacity=".9"/></g>'
      f'<polygon points="{hexc}" fill="{DARK}" stroke="{EDGE}" stroke-width="8"/>'
      f'<polygon points="{hexc}" transform="translate(0 40)" fill="none" stroke="{A}" stroke-width="10"/>'
      f'<line x1="540" y1="1600" x2="540" y2="1250" stroke="{A}" stroke-width="10" opacity=".0"/>')
make(f"{OUT}/20261210_pillar_C_thumb.png", ["빛기둥의 정체", "**이 결정** 하나"], "amber", pc, pill="판 결정")
