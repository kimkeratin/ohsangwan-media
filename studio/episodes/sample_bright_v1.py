"""밝은 버전 견본 3장: 해마(기존 주제), 유성우(기존 주제), 손가락 주름(생활 주제 예)."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from thumb_bright import make, ring, YEL
import seahorse_dad as SH
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
rnd = random.Random(4)

# 1 해마 — 밝은 청록 바다, 배에서 새끼들이 쏟아짐, 육아낭에 동그라미
sea = ('<defs><linearGradient id="sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3fd0e0"/><stop offset=".55" stop-color="#1a8fb8"/><stop offset="1" stop-color="#0b4f7a"/></linearGradient>'
       '<radialGradient id="ray" cx=".5" cy="0" r=".9"><stop offset="0" stop-color="#fff" stop-opacity=".55"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient></defs>'
       '<rect width="1080" height="1920" fill="url(#sea)"/><rect width="1080" height="1920" fill="url(#ray)"/>')
sea += "".join(f'<polygon points="{x},0 {x+90},0 {x+260},1500 {x+150},1500" fill="#fff" opacity=".07"/>' for x in (80, 420, 760))
sea += "".join(f'<circle cx="{rnd.uniform(60,1020):.0f}" cy="{rnd.uniform(600,1500):.0f}" r="{rnd.uniform(5,14):.0f}" fill="none" stroke="#e8fbff" stroke-width="3" opacity=".6"/>' for _ in range(22))
sea += '<path d="M 0 1560 Q 300 1500 540 1540 T 1080 1530 V 1920 H 0 Z" fill="#e8cf9a"/>'
sea += "".join(f'<path d="M {x} 1560 Q {x+30} 1300 {x-10} 1150" stroke="#2e9a6a" stroke-width="30" fill="none" stroke-linecap="round"/>' for x in (90, 160, 990))
sea += SH.seahorse(600, 1060, 1.45, col="#ff9a3c", belly=1.1)
for k in range(14):
    a = -2.6 + k * 0.17; d = 160 + (k % 4) * 70
    sea += f'<g opacity=".95">{SH.seahorse(600 - 70*1.45 + math.cos(a)*d, 1060 + 80*1.45 + math.sin(a)*d*.8, .16, col="#ffcf7a", eye=False)}</g>'
sea += ring(600 - 48*1.45, 1060 + 80*1.45, 135)
make(f"{OUT}/b1_seahorse.png", ["새끼를 낳는 건", "**아빠** 해마?"], sea, "엄마는 낳지 않음")

# 2 유성우 — 보랏빛 겨울밤 + 지붕 위 별똥별, 별똥별 끝의 모래알에 동그라미
sky = ('<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2b2a7a"/><stop offset=".6" stop-color="#6a4bb0"/><stop offset="1" stop-color="#f08aa0"/></linearGradient></defs>'
       '<rect width="1080" height="1920" fill="url(#sky)"/>')
sky += "".join(f'<circle cx="{rnd.uniform(0,1080):.0f}" cy="{rnd.uniform(0,1300):.0f}" r="{rnd.uniform(1.5,4):.1f}" fill="#fff" opacity=".8"/>' for _ in range(90))
for x, y, L in [(980, 640, 520), (760, 860, 360), (420, 700, 300), (300, 1000, 260)]:
    sky += (f'<line x1="{x}" y1="{y}" x2="{x-L}" y2="{y+L*.55:.0f}" stroke="#fff" stroke-width="10" stroke-linecap="round" opacity=".35" filter="url(#soft)"/>'
            f'<line x1="{x}" y1="{y}" x2="{x-L}" y2="{y+L*.55:.0f}" stroke="#fff" stroke-width="5" stroke-linecap="round"/>')
sky += '<circle cx="460" cy="926" r="14" fill="#fff6d0" filter="url(#soft)"/><circle cx="460" cy="926" r="8" fill="#c9a46a"/>'
sky += ring(460, 926, 70)
sky += '<path d="M 0 1500 L 0 1300 L 180 1200 L 360 1300 L 360 1240 L 560 1120 L 760 1240 L 760 1180 L 1080 1320 L 1080 1920 Z" fill="#1c1535"/>'
sky += "".join(f'<rect x="{x}" y="{y}" width="34" height="40" rx="4" fill="#ffd27a"/>' for x, y in [(120, 1380), (210, 1380), (500, 1300), (600, 1300), (880, 1400)])
make(f"{OUT}/b2_meteor.png", ["오늘 밤 별똥별", "**모래알**이라고?"], sky, "쌍둥이자리 유성우")

# 3 손가락 주름 — 밝은 욕실 타일 + 물방울 맺힌 손, 쭈글한 손끝에 동그라미
bath = '<rect width="1080" height="1920" fill="#cfeef5"/>'
bath += "".join(f'<rect x="{x}" y="{y}" width="176" height="176" rx="10" fill="#e9f8fb" stroke="#b5dde6" stroke-width="6"/>' for x in range(-20, 1080, 182) for y in range(0, 1920, 182))
bath += '<path d="M 0 1480 Q 540 1440 1080 1480 V 1920 H 0 Z" fill="#ffffff" stroke="#b5dde6" stroke-width="8"/>'
bath += '<path d="M 0 1500 Q 540 1470 1080 1500" stroke="#7fd0e6" stroke-width="18" fill="none" opacity=".6"/>'
SK, SKD = "#f6c7a4", "#d99a76"
hand = f'<g transform="translate(540 1180)">'
hand += f'<path d="M -170 300 L -190 -10 Q -190 -60 -150 -70 L 150 -70 Q 200 -60 200 -10 L 180 300 Z" fill="{SK}"/>'
for i, (dx, L) in enumerate([(-135, 330), (-50, 380), (40, 360), (125, 300)]):
    hand += f'<rect x="{dx-38}" y="{-70-L}" width="76" height="{L+20}" rx="38" fill="{SK}"/>'
    top = -70 - L
    for k in range(4):  # 손끝 주름
        hand += f'<path d="M {dx-26} {top+30+k*16} q 13 -10 26 0 q 13 10 26 0" stroke="{SKD}" stroke-width="5" fill="none"/>'
hand += f'<path d="M 190 40 Q 300 -10 330 -120 Q 340 -160 300 -165 Q 260 -160 250 -110 L 200 -30 Z" fill="{SK}"/>'
hand += "".join(f'<ellipse cx="{x}" cy="{y}" rx="12" ry="16" fill="#ffffff" opacity=".8"/>' for x, y in [(-120, -120), (60, -200), (150, 20), (-30, 60), (100, -330)])
hand += '</g>'
bath += hand + ring(540 - 50, 1180 - 70 - 380 + 50, 105)
make(f"{OUT}/b3_fingers.png", ["목욕하면 손가락", "**왜** 쭈글쭈글?"], bath, "신경이 시킨 일")
