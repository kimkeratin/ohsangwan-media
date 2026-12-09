"""그림체 견본: 같은 해마 장면을 6가지 스타일로."""
import sys, os, math, random, subprocess, runpy
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import Video, still
import seahorse_dad as SH
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
rnd = random.Random(3)

def horse(col="#ff9a3c", baby="#ffcf7a"):
    s = SH.seahorse(600, 1000, 1.35, col=col, belly=1.1)
    for k in range(10):
        a = -2.6 + k * 0.2; d = 150 + (k % 3) * 70
        s += SH.seahorse(600 - 65 + math.cos(a) * d, 1108 + math.sin(a) * d * .8, .16, col=baby, eye=False)
    return s

FILT = '''<defs>
<filter id="ol" x="-10%" y="-10%" width="120%" height="120%"><feMorphology in="SourceAlpha" operator="dilate" radius="9" result="d"/>
 <feFlood flood-color="#15161c"/><feComposite in2="d" operator="in" result="o"/><feMerge><feMergeNode in="o"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="stk" x="-10%" y="-10%" width="120%" height="120%"><feMorphology in="SourceAlpha" operator="dilate" radius="7" result="d1"/>
 <feMorphology in="SourceAlpha" operator="dilate" radius="20" result="d2"/>
 <feFlood flood-color="#ffffff"/><feComposite in2="d2" operator="in" result="w"/>
 <feFlood flood-color="#15161c"/><feComposite in2="d1" operator="in" result="b"/>
 <feDropShadow in="w" dx="0" dy="10" stdDeviation="8" flood-opacity=".35" result="ws"/>
 <feMerge><feMergeNode in="ws"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="edge" x="-10%" y="-10%" width="120%" height="120%"><feMorphology in="SourceAlpha" operator="dilate" radius="3" result="a"/>
 <feMorphology in="SourceAlpha" operator="erode" radius="2" result="b"/><feComposite in="a" in2="b" operator="out" result="e"/>
 <feFlood flood-color="#f4f1e6"/><feComposite in2="e" operator="in"/></filter>
<filter id="chalk" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="3" result="n"/>
 <feDisplacementMap in="SourceGraphic" in2="n" scale="9" xChannelSelector="R" yChannelSelector="G" result="w"/>
 <feTurbulence type="fractalNoise" baseFrequency="1.8" numOctaves="1" seed="8" result="n2"/><feColorMatrix in="n2" type="matrix" values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 -1.6 1.25" result="g"/>
 <feComposite in="w" in2="g" operator="in"/></filter>
<filter id="paper" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="3" seed="2" result="n"/>
 <feColorMatrix in="n" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .18 0" result="t"/>
 <feComposite in="t" in2="SourceAlpha" operator="in" result="tt"/><feDropShadow in="SourceGraphic" dx="6" dy="12" stdDeviation="6" flood-opacity=".4" result="s"/>
 <feMerge><feMergeNode in="s"/><feMergeNode in="tt"/></feMerge></filter>
</defs>'''

def scene_cartoon(t, d):  # 웹툰·스티커풍: 두꺼운 검정 외곽선 + 흰 스티커 테두리
    bg = '<rect width="1080" height="1920" fill="#7fd6e6"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#a8e6f0"/>' for x, y, r in [(150, 700, 90), (900, 820, 130), (820, 1350, 70)])
    bg += '<path d="M 0 1520 Q 540 1460 1080 1520 V 1920 H 0 Z" fill="#ffd98a" filter="url(#ol)"/>'
    return FILT + bg + f'<g filter="url(#stk)">{horse()}</g>'

def scene_chalk(t, d):  # 칠판 분필풍
    bg = '<rect width="1080" height="1920" fill="#23352d"/>' + "".join(
        f'<line x1="{rnd.uniform(0,1080):.0f}" y1="{y}" x2="{rnd.uniform(0,1080):.0f}" y2="{y+rnd.uniform(-20,20):.0f}" stroke="#ffffff" stroke-width="40" opacity=".025"/>' for y in range(500, 1600, 60))
    bg += '<g filter="url(#chalk)"><path d="M 140 1500 H 940" stroke="#f4f1e6" stroke-width="8"/>'
    bg += '<text x="830" y="760" font-family="Noto Sans CJK KR" font-weight="700" font-size="46" fill="#ffd36b">♂ 아빠</text>'
    bg += '<path d="M 820 780 Q 760 840 700 880" stroke="#ffd36b" stroke-width="7" fill="none"/></g>'
    return FILT + bg + f'<g filter="url(#chalk)"><g filter="url(#edge)">{horse()}</g></g>' + \
        f'<g filter="url(#chalk)" opacity=".85"><ellipse cx="535" cy="1108" rx="110" ry="125" fill="none" stroke="#ffd36b" stroke-width="9"/></g>'

def scene_blueprint(t, d):  # 청사진·도면풍
    bg = '<rect width="1080" height="1920" fill="#1c4f9c"/>'
    bg += "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="1920" stroke="#ffffff" stroke-width="{2 if x % 120 else 3}" opacity="{.12 if x % 120 else .22}"/>' for x in range(0, 1081, 40))
    bg += "".join(f'<line x1="0" y1="{y}" x2="1080" y2="{y}" stroke="#ffffff" stroke-width="{2 if y % 120 else 3}" opacity="{.12 if y % 120 else .22}"/>' for y in range(0, 1921, 40))
    lab = ('<g stroke="#ffffff" stroke-width="3" fill="none"><path d="M 430 1108 H 230 V 1108"/><circle cx="535" cy="1108" r="120" stroke-dasharray="14 10"/></g>'
           '<text x="120" y="1095" font-family="Noto Sans CJK KR" font-weight="700" font-size="40" fill="#ffffff">육아낭</text>'
           '<text x="120" y="1140" font-family="Noto Sans CJK KR" font-weight="400" font-size="30" fill="#bcd4ff">BROOD POUCH</text>'
           '<g stroke="#ffffff" stroke-width="3"><line x1="960" y1="640" x2="960" y2="1520"/><line x1="940" y1="640" x2="980" y2="640"/><line x1="940" y1="1520" x2="980" y2="1520"/></g>'
           '<text x="990" y="1090" font-family="Noto Sans CJK KR" font-weight="700" font-size="34" fill="#ffffff" transform="rotate(90 990 1090)">약 15cm</text>')
    return FILT + bg + f'<g filter="url(#edge)">{horse()}</g>' + lab

def scene_paper(t, d):  # 종이 오려 붙이기풍
    bg = '<rect width="1080" height="1920" fill="#f3e6cf"/>'
    layers = [("#9ad7d9", 560), ("#6fbfc8", 880), ("#4aa3b3", 1200), ("#e9c98f", 1500)]
    for c, y in layers:
        bg += f'<path d="M 0 {y} Q 270 {y-60} 540 {y} T 1080 {y} V 1920 H 0 Z" fill="{c}" filter="url(#paper)"/>'
    return FILT + bg + f'<g filter="url(#paper)">{horse("#f28a3a", "#ffd08a")}</g>'

STY = [("cartoon", scene_cartoon), ("chalk", scene_chalk), ("blueprint", scene_blueprint), ("paper", scene_paper)]
for name, fn in STY:
    v = Video(name, ["새끼를 낳는 건", "**아빠** 해마?"], "#ffd23f", bg=("#000", "#000"))
    v.scene(5.0, fn); v.cap(0.2, 5.0, "해마는 **아빠**가 배 주머니로\n새끼를 낳아요.")
    still(v, 2.0, f"{OUT}/{name}.png")
