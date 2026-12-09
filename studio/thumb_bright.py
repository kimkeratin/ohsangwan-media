"""밝은 버전 시안: 글씨 규격(L1/L2/PILL)은 thumb_simple과 동일, 배경만 밝은 생활 장면 + 노란 동그라미 하나."""
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from thumb_simple import L1, L2, PILL, MAXW, FONT, _rich
from engine import measure, esc
YEL = "#ffd23f"

def ring(x, y, r):  # '여기 봐' 노란 동그라미
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#000" stroke-opacity=".35" stroke-width="22"/>'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{YEL}" stroke-width="12"/>')

def build(lines, scene, pill=None, accent=YEL):
    for l, (size, _) in zip(lines, (L1, L2)):
        w = measure(l.replace("**", ""), size, "black")
        if w > MAXW: raise SystemExit(f"제목이 너무 김({w:.0f}px): {l}")
    s = ['<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920"><defs>'
         '<filter id="glow" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="26"/></filter>'
         '<filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="8"/></filter>'
         '<filter id="sh" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="8" stdDeviation="10" flood-opacity=".45"/></filter>'
         '<linearGradient id="top" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity=".45"/><stop offset="1" stop-color="#000" stop-opacity="0"/></linearGradient></defs>',
         scene, '<rect width="1080" height="620" fill="url(#top)"/>']
    for l, (size, y) in zip(lines, (L1, L2)):
        s.append(f'<text x="540" y="{y}" font-family="{FONT}" font-weight="900" font-size="{size}" fill="#fff" text-anchor="middle" '
                 f'stroke="#101318" stroke-width="16" stroke-linejoin="round" paint-order="stroke" filter="url(#sh)">{_rich(l, accent)}</text>')
    if pill:
        y, h, fs = PILL
        w = max(480, measure(pill, fs, "black") + 140)
        s.append(f'<rect x="{540 - w/2:.0f}" y="{y}" width="{w:.0f}" height="{h}" rx="{h//2}" fill="#101318" filter="url(#sh)"/>'
                 f'<text x="540" y="{y + 78}" font-family="{FONT}" font-weight="900" font-size="{fs}" fill="{accent}" text-anchor="middle">{esc(pill)}</text>')
    s.append('</svg>')
    return "".join(s)

def make(path, *a, **k):
    open(path, "wb").write(subprocess.run(["rsvg-convert", "-f", "png"], input=build(*a, **k).encode(), capture_output=True, check=True).stdout)
