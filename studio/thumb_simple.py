"""'순록 파란 눈' 공식 썸네일: 어두운 단색 배경 + 큰 질문 2줄 + 실루엣 주인공 + 빛나는 이상한 디테일 하나 + 작은 알약 태그.
make(path, [줄1, 줄2], 강조색이름, subject, pill)  ※ 글씨 크기·위치·배경·태그 규격은 고정(BG, L1, L2, PILL)
- lines: 2줄, 강조 단어는 **단어** (accent 색)
- subject: 주인공 SVG 조각(화면 y 650~1450 안, 어두운 실루엣 + 빛나는 디테일 1개)"""
import random, re, subprocess, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import measure, esc

FONT = "Noto Sans CJK KR"

def _rich(s, acc):
    return re.sub(r"\*\*(.+?)\*\*", lambda m: f'<tspan fill="{acc}">{esc(m.group(1))}</tspan>', esc(s).replace("&amp;", "&"))

# 고정 규격(순록 썸네일 실측값 그대로 — 바꾸지 않는다)
BG = ("#1a2a4a", "#04060a")          # 배경 고정
L1 = (120, 330)                       # 1줄: 크기, 기준선 y
L2 = (130, 470)                       # 2줄: 크기, 기준선 y (조금 더 크게)
PILL = (1640, 110, 66)                # 태그: y, 높이, 글자 크기
PALETTE = {"blue": "#5b9bff", "cyan": "#5fd8ff", "amber": "#ffb547", "red": "#ff5a5a", "green": "#5fe39a"}
MAXW = 960

def build(lines, accent, subject, pill=None, seed=7):
    """lines는 정확히 2줄. 글자가 폭을 넘으면 줄이지 않고 에러 → 문구를 더 짧게 고쳐 쓴다(크기 통일)."""
    assert len(lines) == 2, "제목은 정확히 2줄"
    accent = PALETTE.get(accent, accent)
    assert accent in PALETTE.values(), "강조색은 PALETTE 안에서만"
    for l, (size, _) in zip(lines, (L1, L2)):
        w = measure(l.replace("**", ""), size, "black")
        if w > MAXW: raise SystemExit(f"제목이 너무 김({w:.0f}px > {MAXW}): '{l}' → 더 짧게")
    rnd = random.Random(seed)
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920"><defs>'
         f'<radialGradient id="bg" cx=".5" cy=".45" r=".8"><stop offset="0" stop-color="{BG[0]}"/><stop offset="1" stop-color="{BG[1]}"/></radialGradient>'
         '<filter id="glow" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="26"/></filter>'
         '<filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="8"/></filter></defs>'
         '<rect width="1080" height="1920" fill="url(#bg)"/>']
    for _ in range(46):
        r = rnd.uniform(2, 5)
        s.append(f'<circle cx="{rnd.uniform(0,1080):.0f}" cy="{rnd.uniform(0,1920):.0f}" r="{r:.1f}" fill="#fff" opacity="{r/10:.2f}"/>')
    s.append(subject)
    for l, (size, y) in zip(lines, (L1, L2)):
        s.append(f'<text x="540" y="{y}" font-family="{FONT}" font-weight="900" font-size="{size}" fill="#fff" text-anchor="middle">{_rich(l, accent)}</text>')
    if pill:
        y, h, fs = PILL
        w = max(480, measure(pill, fs, "black") + 140)
        s.append(f'<rect x="{540 - w/2:.0f}" y="{y}" width="{w:.0f}" height="{h}" rx="{h//2}" fill="{accent}"/>'
                 f'<text x="540" y="{y + 78}" font-family="{FONT}" font-weight="900" font-size="{fs}" fill="#fff" text-anchor="middle">{esc(pill)}</text>')
    s.append('</svg>')
    return "".join(s)

def make(path, *a, **k):
    open(path, "wb").write(subprocess.run(["rsvg-convert", "-f", "png"], input=build(*a, **k).encode(), capture_output=True, check=True).stdout)
