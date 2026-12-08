"""'순록 공식' 견본: 어두운 거미 실루엣 + 하늘로 빛나는 전기 실(이상한 디테일 하나)."""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from thumb_simple import make
E = "#5fd8ff"
cx, cy = 540, 1130
sub = []
# 빛나는 실(위로 부채꼴) — 유일한 발광 요소
sub.append(f'<g filter="url(#glow)" opacity=".9">' + "".join(
    f'<line x1="{cx}" y1="{cy-200}" x2="{cx + (k-6)*70}" y2="600" stroke="{E}" stroke-width="16"/>' for k in range(13)) + '</g>')
sub.append("".join(f'<line x1="{cx}" y1="{cy-200}" x2="{cx + (k-6)*70}" y2="600" stroke="#dff7ff" stroke-width="4"/>' for k in range(13)))
for k in range(5):  # 작은 스파크
    x = cx + (k-2)*150; y = 700 + (k % 2)*70
    sub.append(f'<path d="M {x} {y-30} l -16 34 h 18 l -12 34 l 34 -44 h -18 l 12 -24 z" fill="#eaffff"/>')
# 거미 실루엣(둥글고 단순하게)
legs = ""
for side in (-1, 1):
    for k in range(4):
        bx, by = cx + side*55, cy - 10 + k*22
        kx, ky = cx + side*(200 + k*18), cy - 150 + k*85
        fx, fy = cx + side*(300 + k*10), cy + 40 + k*95
        legs += (f'<path d="M {bx} {by} L {kx} {ky} L {fx} {fy}" stroke="#0a0d18" stroke-width="15" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
                 f'<path d="M {bx} {by} L {kx} {ky}" stroke="{E}" stroke-width="2" fill="none" opacity=".35" transform="translate(0 -6)"/>')
sub.append(legs)
sub.append(f'<ellipse cx="{cx}" cy="{cy-110}" rx="150" ry="140" fill="#0a0d18"/>')
sub.append(f'<circle cx="{cx}" cy="{cy+40}" r="96" fill="#0a0d18"/>')
sub.append(f'<ellipse cx="{cx}" cy="{cy-110}" rx="154" ry="144" fill="none" stroke="{E}" stroke-width="3" opacity=".5"/>')
for dx in (-32, 32):  # 눈(작게 빛남)
    sub.append(f'<circle cx="{cx+dx}" cy="{cy+40}" r="20" fill="{E}" filter="url(#soft)"/><circle cx="{cx+dx}" cy="{cy+40}" r="11" fill="#eaffff"/>')
make(sys.argv[1], ["날개 없는 거미가", "**전기**로 난다?"], E, "".join(sub), pill="바람 0", bg=("#1c2350", "#04050c"))
