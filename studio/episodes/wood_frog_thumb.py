import subprocess, sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wood_frog as W
from engine import txt
defs = ('<defs><radialGradient id="bg" cx=".5" cy=".5" r=".8"><stop offset="0" stop-color="#1a3a52"/><stop offset="1" stop-color="#04080c"/></radialGradient>'
        '<filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="26"/></filter></defs>')
b = W.snow(2, 0.5) + '<circle cx="540" cy="1080" r="420" fill="#7fd8ff" opacity=".18" filter="url(#glow)"/>' + W.leaf(540, 1260, 430) + W.frog(540, 1140, 1.35, 1.0)
b += txt(540, 330, '심장이 멈춘 채', 112, weight=900) + txt(540, 470, f'<tspan fill="{W.ICE}">겨울잠</tspan>을 잔다?', 120, weight=900)
b += '<rect x="330" y="1520" width="420" height="110" rx="55" fill="#7fd8ff"/>' + txt(540, 1597, '얼어도 OK', 64, fill="#05202c", weight=900)
svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920">{defs}<rect width="1080" height="1920" fill="url(#bg)"/>{b}</svg>'
os.makedirs("out", exist_ok=True)
subprocess.run(["rsvg-convert", "-o", "out/wood_frog_thumb.png"], input=svg.encode(), check=True)
