"""2026-12-08 썸네일 시안 A/B/C (거미 전기 비행)."""
import subprocess, sys, os, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import spider_balloon as P
from engine import txt

def defs(a, b): return (f'<defs><radialGradient id="bg" cx=".5" cy=".45" r=".8"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></radialGradient>'
                        '<filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="26"/></filter></defs>')
def wrap(body, a, b): return f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920">{defs(a, b)}<rect width="1080" height="1920" fill="url(#bg)"/>{body}</svg>'
ST = 'stroke="#000" stroke-width="7" paint-order="stroke"'
def two(l1, l2, size=124, y=330):
    return txt(540, y, l1, size, weight=900, extra=ST) + txt(540, y + size * 1.15, l2, size, weight=900, extra=ST)

def bolt(x, y, s, col=P.ELEC):
    return (f'<g transform="translate({x} {y}) scale({s})"><polygon points="10,-60 -26,8 -2,8 -14,60 26,-10 2,-10" fill="{col}"/></g>')

bg = ("#2e2a58", "#07070f")
out = {}
# A. 질문형 큰 글자 + 거미 크게
a = P.stars(0.8) + P.silk(500, 1000, 7, 560, 260, 0.6, op=0.9)
a += f'<circle cx="540" cy="1080" r="330" fill="{P.ELEC}" opacity=".18" filter="url(#glow)"/>'
a += P.spider(560, 1100, 3.0, tiptoe=0.8, leg_t=0.3)
a += two("거미가", f'<tspan fill="{P.ELEC}">전기</tspan>로 난다?', 130)
out["spider_A"] = (a, bg)
# B. 숫자·대비형: 날개 0 vs 4km
b = two(f'<tspan fill="{P.GOLD}">날개 0개</tspan>로', f'<tspan fill="{P.ELEC}">4km</tspan> 비행', 134)
b += f'<line x1="200" y1="1320" x2="200" y2="700" stroke="#8a93b0" stroke-width="10"/>'
for k in range(5):
    y = 1320 - k * 155
    b += f'<line x1="185" y1="{y}" x2="230" y2="{y}" stroke="#8a93b0" stroke-width="8"/>' + txt(250, y + 16, f"{k}km", 48, fill="#cfd6e6", weight=900, anchor="start")
b += P.arrow(420, 1300, 760, 780, P.ELEC, 20)
b += P.silk(780, 740, 5, 200, 110, 0.3) + P.spider(800, 760, 1.3, tiptoe=0.6)
out["spider_B"] = (b, bg)
# C. 미스터리 클로즈업: 다리 감각털 + 번개 + ?
c = f'<path d="M -40 1250 L 1120 900" stroke="{P.BODY}" stroke-width="230" stroke-linecap="round"/>'
for k in range(9):
    bx = 60 + k * 120; by = 1210 - k * 36
    c += f'<line x1="{bx}" y1="{by - 70}" x2="{bx + 70}" y2="{by - 330}" stroke="{P.GOLD}" stroke-width="12" stroke-linecap="round"/>'
c += bolt(240, 720, 2.6) + bolt(860, 640, 2.0)
c += txt(560, 820, "?", 300, fill=P.ELEC, weight=900, extra=ST)
c += two("이 털이", f'<tspan fill="{P.ELEC}">전기</tspan>를 느낀다', 124, 300)
out["spider_C"] = (c, ("#241f45", "#050509"))

os.makedirs("out", exist_ok=True)
for name, (body, (x, y)) in out.items():
    open(f"out/{name}.svg", "w").write(wrap(body, x, y))
    subprocess.run(["rsvg-convert", f"out/{name}.svg", "-o", f"out/20261208_{name}.png"], check=True)
