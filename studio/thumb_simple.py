"""'순록 파란 눈' 공식 썸네일: 어두운 단색 배경 + 큰 질문 2줄 + 실루엣 주인공 + 빛나는 이상한 디테일 하나 + 작은 알약 태그.
make(path, lines, accent, subject, pill=None, bg=("#1a2a4a", "#04060a"))
- lines: 2줄, 강조 단어는 **단어** (accent 색)
- subject: 주인공 SVG 조각(화면 y 650~1450 안, 어두운 실루엣 + 빛나는 디테일 1개)"""
import random, re, subprocess, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import measure, esc

FONT = "Noto Sans CJK KR"

def _rich(s, acc):
    return re.sub(r"\*\*(.+?)\*\*", lambda m: f'<tspan fill="{acc}">{esc(m.group(1))}</tspan>', esc(s).replace("&amp;", "&"))

def build(lines, accent, subject, pill=None, bg=("#1a2a4a", "#04060a"), seed=7, pill_y=1620):
    rnd = random.Random(seed)
    size = 132
    while max(measure(l.replace("**", ""), size, "black") for l in lines) > 960: size -= 4
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920"><defs>'
         f'<radialGradient id="bg" cx=".5" cy=".48" r=".8"><stop offset="0" stop-color="{bg[0]}"/><stop offset="1" stop-color="{bg[1]}"/></radialGradient>'
         '<filter id="glow" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="26"/></filter>'
         '<filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="8"/></filter></defs>'
         '<rect width="1080" height="1920" fill="url(#bg)"/>']
    for _ in range(46):
        r = rnd.uniform(2, 5)
        s.append(f'<circle cx="{rnd.uniform(0,1080):.0f}" cy="{rnd.uniform(0,1920):.0f}" r="{r:.1f}" fill="#fff" opacity="{r/10:.2f}"/>')
    s.append(subject)
    for i, l in enumerate(lines):
        s.append(f'<text x="540" y="{300 + i * size * 1.16:.0f}" font-family="{FONT}" font-weight="900" font-size="{size}" fill="#fff" '
                 f'text-anchor="middle" stroke="#03050a" stroke-width="12" stroke-linejoin="round" paint-order="stroke">{_rich(l, accent)}</text>')
    if pill:
        w = measure(pill, 52) + 90
        s.append(f'<rect x="{540 - w/2:.0f}" y="{pill_y}" width="{w:.0f}" height="92" rx="46" fill="{accent}" opacity=".9"/>'
                 f'<text x="540" y="{pill_y + 63}" font-family="{FONT}" font-weight="900" font-size="52" fill="#06101c" text-anchor="middle">{esc(pill)}</text>')
    s.append('</svg>')
    return "".join(s)

def make(path, *a, **k):
    open(path, "wb").write(subprocess.run(["rsvg-convert", "-f", "png"], input=build(*a, **k).encode(), capture_output=True, check=True).stdout)
