import subprocess, reindeer as R, ice as I
from engine import txt
def defs(a,b): return (f'<defs><radialGradient id="bg" cx=".5" cy=".45" r=".8"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></radialGradient>'
 '<filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="26"/></filter>'
 '<filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="8"/></filter></defs>')
def wrap(body,a,b): return f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920">{defs(a,b)}<rect width="1080" height="1920" fill="url(#bg)"/>{body}</svg>'
# 순록
r = R.snow(3,0.5) + R.reindeer(540, 1180, 1.3, R.BLUE, 1.6, nose="#d8433a")
r += txt(540, 330, '루돌프 눈이', 120, weight=900)
r += txt(540, 470, f'<tspan fill="{R.BLUE}">파랗게</tspan> 변한다?', 130, weight=900)
r += f'<rect x="300" y="1640" width="480" height="110" rx="55" fill="{R.BLUE}"/>' + txt(540, 1718, '겨울엔 파랑', 66, weight=900)
# 얼음
i = I.snow(2,0.4) + I.slab(1180, 220, 1.0) + I.shoe(520, 1160, -10, 2.2)
i += ''.join(f'<line x1="{200-60*k}" y1="{1010+40*k}" x2="{60-60*k}" y2="{1010+40*k}" stroke="#bfefff" stroke-width="12" stroke-linecap="round" opacity=".6"/>' for k in range(3))
i += txt(540, 330, '얼음이 미끄러운 건', 104, weight=900)
i += txt(540, 470, f'<tspan fill="{I.RED}">압력 때문</tspan>이 아니다', 112, weight=900)
i += f'<g transform="rotate(-8 540 1620)"><rect x="250" y="1550" width="580" height="140" rx="24" fill="none" stroke="{I.RED}" stroke-width="12"/>' + txt(540, 1645, '교과서 오류', 80, fill=I.RED, weight=900) + '</g>'
for name, body, a, b in [("thumb_reindeer", r, "#1a2a4a", "#04060a"), ("thumb_ice", i, "#163447", "#04080b")]:
    open(f"out/{name}.svg","w").write(wrap(body,a,b))
    subprocess.run(["rsvg-convert", f"out/{name}.svg", "-o", f"out/{name}.png"], check=True)
