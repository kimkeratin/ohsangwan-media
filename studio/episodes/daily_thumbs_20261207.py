"""2026-12-07 썸네일 시안 A/B/C (구름 무게, 태양 핵융합)."""
import subprocess, sys, os, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cloud_weight as C, sun_fusion as S
from engine import txt

def defs(a, b): return (f'<defs><radialGradient id="bg" cx=".5" cy=".45" r=".8"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></radialGradient>'
                        '<filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="26"/></filter>'
                        '<filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="8"/></filter></defs>')
def wrap(body, a, b): return f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920">{defs(a, b)}<rect width="1080" height="1920" fill="url(#bg)"/>{body}</svg>'
def two(l1, l2, size=124, y=330, col2=None):
    return txt(540, y, l1, size, weight=900, extra='stroke="#000" stroke-width="6" paint-order="stroke"') + txt(540, y + size * 1.15, l2, size, weight=900, extra='stroke="#000" stroke-width="6" paint-order="stroke"')

out = {}
# ---- 구름 ----
cb = ("#2a5580", "#081322")
out["cloud_A"] = (two("구름 한 덩이", f'<tspan fill="{C.GOLD}">몇 톤</tspan>일까?') + C.cloud(540, 1050, 1.65) + C.txt(540, 1000, "?", 260, fill="#2a5580", weight=900), cb)
b = two(f'<tspan fill="{C.GOLD}">500톤</tspan>이', f'<tspan fill="{C.SKY}">0.02mm</tspan>로', 130)
b += C.cloud(300, 950, 0.95) + txt(300, 1240, "500,000kg", 64, fill=C.GOLD, weight=900)
b += C.arrow(560, 950, 720, 950, "#fff", 18)
b += f'<circle cx="860" cy="950" r="120" fill="none" stroke="#fff" stroke-width="8"/>' + C.drop(860, 965, 40) + txt(860, 1240, "물방울 1개", 56, weight=900)
out["cloud_B"] = (b, cb)
c = C.drop(540, 1180, 380, op=0.95) + f'<circle cx="430" cy="1010" r="60" fill="#fff" opacity=".5"/>'
c += C.arrow(880, 1100, 880, 820, C.GOLD, 26) + C.arrow(200, 1100, 200, 820, C.GOLD, 26)
c += two("왜 안", f'<tspan fill="{C.GOLD}">떨어져?</tspan>', 150, 320)
out["cloud_C"] = (c, ("#1d3b5c", "#05090f"))
# ---- 태양 ----
sb = ("#4a2810", "#0a0604")
a = S.stars(0.6) + S.sun(540, 1080, 380, 1.0)
for k in range(8):
    ang = k * math.pi / 4
    a += S.flame(540 + 430 * math.cos(ang), 1080 + 430 * math.sin(ang), 1.0, 0.5)
a += two("이게 불이", f'<tspan fill="{S.SUN}">아니라고?</tspan>', 130)
out["sun_A"] = (a, sb)
b = two(f'<tspan fill="{S.GOLD}">4만 년</tspan> 걸린', "햇빛", 140)
b += f'<circle cx="540" cy="1080" r="380" fill="#ff9a2e"/><circle cx="540" cy="1080" r="120" fill="{S.WHITE}"/>'
b += S.arrow(600, 1080, 880, 1080, "#fff", 22) + txt(760, 1020, "중심→표면", 54, fill="#2a1406", weight=900)
out["sun_B"] = (b, sb)
c = f'<circle cx="540" cy="1500" r="900" fill="#ff9a2e"/><circle cx="540" cy="1500" r="900" fill="{S.SUN}" opacity=".4" filter="url(#glow)"/>'
c += S.flame(540, 700, 2.2, 0.3) + f'<line x1="400" y1="520" x2="680" y2="800" stroke="{S.RED}" stroke-width="30" stroke-linecap="round"/><line x1="680" y1="520" x2="400" y2="800" stroke="{S.RED}" stroke-width="30" stroke-linecap="round"/>'
c += txt(540, 1150, "?", 300, fill="#2a1406", weight=900)
c += two("진짜", f'<tspan fill="{S.SUN}">정체는?</tspan>', 140, 260)
out["sun_C"] = (c, ("#2a160a", "#060302"))

os.makedirs("out", exist_ok=True)
for name, (body, (x, y)) in out.items():
    open(f"out/{name}.svg", "w").write(wrap(body, x, y))
    subprocess.run(["rsvg-convert", f"out/{name}.svg", "-o", f"out/20261207_{name}.png"], check=True)
