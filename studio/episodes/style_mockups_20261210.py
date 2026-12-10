"""2026-12-10 '보기 편한 컨셉' 상의용 스타일 시안 — 같은 장면(난원공으로 폐를 건너뜀)을 3가지 방향으로."""
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from engine import measure, esc
F = "Noto Sans CJK KR"
OUT = sys.argv[1] if len(sys.argv) > 1 else "out/mock"


def T(x, y, s, size, fill, w=900, anchor="middle", extra=""):
    return f'<text x="{x}" y="{y}" font-family="{F}" font-weight="{w}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" {extra}>{s}</text>'


def svg(body, defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920"><defs>{defs}'
            '<filter id="glow" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="24"/></filter>'
            '<filter id="sh" x="-20%" y="-20%" width="140%" height="160%"><feDropShadow dx="0" dy="10" stdDeviation="14" flood-opacity=".18"/></filter>'
            f'</defs>{body}</svg>')


def save(name, s):
    open(f"{OUT}/{name}.png", "wb").write(subprocess.run(["rsvg-convert", "-f", "png"], input=s.encode(), capture_output=True, check=True).stdout)


# ── A. 큰 그림 단순형: 지금 색감 유지, 장면마다 큰 그림 1개 + 핵심어 1개 + 큰 한 줄 자막 ──
RED, BLUE, GOLD = "#ff5a5a", "#5b9bff", "#f2b84b"
a = ['<rect width="1080" height="1920" fill="#0d1526"/>',
     T(540, 250, "아기 심장은 <tspan fill='#ff5a5a'>첫 숨</tspan>에 바뀐다", 64, "#fff"),
     T(540, 520, "작은 문", 130, GOLD),
     # 두 방(크게)
     '<rect x="120" y="640" width="400" height="520" rx="110" fill="#1b2540" stroke="#5b9bff" stroke-width="12"/>',
     '<rect x="560" y="640" width="400" height="520" rx="110" fill="#1b2540" stroke="#ff5a5a" stroke-width="12"/>',
     f'<rect x="490" y="800" width="100" height="200" rx="20" fill="{GOLD}" opacity=".7" filter="url(#glow)"/>',
     f'<rect x="510" y="820" width="60" height="160" rx="12" fill="{GOLD}"/>',
     # 피 화살표가 문을 통과
     '<path d="M 250 900 L 800 900" stroke="#c8a0ff" stroke-width="34" stroke-linecap="round" stroke-dasharray="2 60"/>',
     '<path d="M 770 860 L 830 900 L 770 940" stroke="#c8a0ff" stroke-width="22" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
     # 큰 자막 한 줄
     '<rect x="70" y="1290" width="940" height="150" rx="40" fill="#000" fill-opacity=".55"/>',
     T(540, 1390, "작은 문으로 <tspan fill='#f2b84b'>폐를 건너뛰어요</tspan>", 66, "#fff")]
save("A_big_simple", svg("".join(a)))

# ── B. 밝은 파스텔형: 크림색 배경, 둥근 플랫 그림, 어두운 글자, 흰 카드 자막 ──
CR, INK, CORAL, SKY, BUT = "#fbf4e8", "#2b2a33", "#ff7a6b", "#8cc7ff", "#ffcf5a"
b = [f'<rect width="1080" height="1920" fill="{CR}"/>',
     '<circle cx="980" cy="420" r="220" fill="#ffe3d6"/><circle cx="80" cy="1500" r="260" fill="#e3f0ff"/>',
     T(540, 250, "아기 심장은", 72, INK), T(540, 345, f"<tspan fill='{CORAL}'>첫 숨</tspan>에 바뀐다", 80, INK),
     # 폐(흐리게, 안 씀)
     f'<g opacity=".45"><ellipse cx="250" cy="600" rx="90" ry="110" fill="{SKY}"/><ellipse cx="400" cy="600" rx="90" ry="110" fill="{SKY}"/></g>',
     T(325, 760, "폐는 쉬는 중", 40, "#7b8494", 700),
     # 하트 모양 두 방
     f'<path d="M 540 1300 C 200 1100 160 820 360 780 C 460 760 520 820 540 860 C 560 820 620 760 720 780 C 920 820 880 1100 540 1300 Z" fill="#ffd2cc" stroke="{CORAL}" stroke-width="10" filter="url(#sh)"/>',
     f'<line x1="540" y1="870" x2="540" y2="1280" stroke="{CORAL}" stroke-width="8"/>',
     f'<rect x="512" y="960" width="56" height="130" rx="16" fill="{BUT}" stroke="{INK}" stroke-width="5"/><circle cx="555" cy="1028" r="6" fill="{INK}"/>',
     f'<path d="M 360 1025 L 720 1025" stroke="{CORAL}" stroke-width="22" stroke-linecap="round" stroke-dasharray="1 44"/>',
     f'<path d="M 700 995 L 740 1025 L 700 1055" stroke="{CORAL}" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
     T(540, 940, "작은 문", 48, INK),
     # 흰 카드 자막
     '<rect x="80" y="1420" width="920" height="200" rx="44" fill="#fff" filter="url(#sh)"/>',
     T(540, 1505, "나머지 피는 <tspan fill='#ff7a6b'>작은 문</tspan>으로", 56, INK, 800),
     T(540, 1580, "폐를 건너뛰어요", 56, INK, 800)]
save("B_bright_pastel", svg("".join(b)))


# ── C. 캐릭터 이야기형: 귀여운 적혈구 '피톨이'가 지름길 문으로 들어가는 장면 ──
def cell(x, y, s=1.0, flip=1):
    return (f'<g transform="translate({x} {y}) scale({s * flip} {s})">'
            '<ellipse cx="0" cy="0" rx="110" ry="100" fill="#ff6b6b" stroke="#c94444" stroke-width="8"/>'
            '<ellipse cx="0" cy="6" rx="58" ry="44" fill="#e85656"/>'
            '<circle cx="-34" cy="-26" r="15" fill="#2b2a33"/><circle cx="34" cy="-26" r="15" fill="#2b2a33"/>'
            '<circle cx="-29" cy="-31" r="5" fill="#fff"/><circle cx="39" cy="-31" r="5" fill="#fff"/>'
            '<path d="M -22 14 Q 0 34 22 14" stroke="#2b2a33" stroke-width="7" fill="none" stroke-linecap="round"/>'
            '<ellipse cx="-60" cy="6" rx="14" ry="9" fill="#ffb0b0"/><ellipse cx="60" cy="6" rx="14" ry="9" fill="#ffb0b0"/>'
            '<path d="M -40 92 L -50 150 M 40 92 L 54 146" stroke="#c94444" stroke-width="12" stroke-linecap="round"/></g>')


c = ['<rect width="1080" height="1920" fill="#fff6ee"/>',
     T(540, 250, "아기 심장은", 72, INK), T(540, 345, f"<tspan fill='{CORAL}'>첫 숨</tspan>에 바뀐다", 80, INK),
     # 오른쪽: 폐 쪽 길은 '공사 중'
     '<rect x="640" y="560" width="300" height="70" rx="14" fill="#ffcf5a" stroke="#2b2a33" stroke-width="5"/>',
     T(790, 610, "폐 쪽 길 · 휴업", 38, INK, 900),
     '<path d="M 660 650 L 920 650" stroke="#2b2a33" stroke-width="8" stroke-dasharray="30 20"/>',
     # 벽과 문
     '<rect x="560" y="740" width="60" height="560" fill="#e8d6c8" stroke="#b9a493" stroke-width="5"/>',
     '<rect x="540" y="960" width="100" height="220" rx="16" fill="#ffe08a" stroke="#2b2a33" stroke-width="6"/>',
     '<path d="M 640 960 L 760 920 L 760 1220 L 640 1180 Z" fill="#ffcf5a" stroke="#2b2a33" stroke-width="6"/>',
     T(590, 930, "난원공", 40, INK),
     cell(330, 1060, 1.15),
     # 말풍선
     '<path d="M 120 700 h 360 a 30 30 0 0 1 30 30 v 110 a 30 30 0 0 1 -30 30 h -180 l -40 50 l 0 -50 h -140 a 30 30 0 0 1 -30 -30 v -110 a 30 30 0 0 1 30 -30 Z" fill="#fff" stroke="#2b2a33" stroke-width="6"/>',
     T(300, 805, "지름길로 가자!", 52, INK),
     '<rect x="80" y="1420" width="920" height="200" rx="44" fill="#fff" filter="url(#sh)"/>',
     T(540, 1505, "배 속에선 피가 <tspan fill='#ff7a6b'>작은 문</tspan>으로", 56, INK, 800),
     T(540, 1580, "폐를 건너뛰어요", 56, INK, 800)]
save("C_character", svg("".join(c)))
