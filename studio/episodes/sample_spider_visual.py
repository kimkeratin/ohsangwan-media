"""이미지 중심 자극형 썸네일 견본: 번개 구름으로 끌려 올라가는 거미(정면 클로즈업)."""
import math, random, subprocess, sys, os
rnd = random.Random(3)
E, E2 = "#8be9fd", "#e6fbff"

def zig(x1, y1, x2, y2, n=9, amp=26, w=4, col=E, op=1.0):
    pts = []
    for i in range(n + 1):
        t = i / n; x = x1 + (x2 - x1) * t; y = y1 + (y2 - y1) * t
        if 0 < i < n: x += rnd.uniform(-amp, amp); y += rnd.uniform(-amp * .4, amp * .4)
        pts.append(f"{x:.0f},{y:.0f}")
    p = " ".join(pts)
    return (f'<polyline points="{p}" fill="none" stroke="{col}" stroke-width="{w * 4}" opacity="{op * .25:.2f}" filter="url(#g1)"/>'
            f'<polyline points="{p}" fill="none" stroke="{E2}" stroke-width="{w}" stroke-linejoin="round" opacity="{op:.2f}"/>')

def leg(side, k):
    # 정면 거미 다리: 몸통에서 위로 꺾였다가 바깥 아래로
    bx, by = side * 70, -30 + k * 34
    kx = side * (250 + k * 25); ky = -260 + k * 120
    fx = side * (420 - k * 10); fy = -120 + k * 230
    return (f'<path d="M {bx} {by} Q {(bx+kx)/2:.0f} {ky-40:.0f} {kx} {ky} L {fx} {fy}" stroke="#1b1410" stroke-width="44" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M {bx} {by} Q {(bx+kx)/2:.0f} {ky-40:.0f} {kx} {ky} L {fx} {fy}" stroke="#6b4a33" stroke-width="30" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M {bx} {by} Q {(bx+kx)/2:.0f} {ky-40:.0f} {kx} {ky}" stroke="{E}" stroke-width="5" fill="none" opacity=".55" transform="translate({-side*6} -10)"/>'
            + "".join(f'<line x1="{kx + (fx-kx)*t:.0f}" y1="{ky + (fy-ky)*t:.0f}" x2="{kx + (fx-kx)*t + side*16:.0f}" y2="{ky + (fy-ky)*t - 14:.0f}" stroke="#3a281c" stroke-width="5"/>' for t in (.25,.45,.65,.85)))

def spider():
    g = ['<g transform="translate(540 1060)">']
    # 배(뒤쪽, 위) + 실 출사돌기
    g.append('<ellipse cx="0" cy="-250" rx="190" ry="170" fill="#4a3424"/><ellipse cx="-50" cy="-320" rx="70" ry="38" fill="#fff" opacity=".08"/>')
    g.append(f'<ellipse cx="0" cy="-250" rx="196" ry="176" fill="none" stroke="{E}" stroke-width="6" opacity=".5"/>')
    for side in (-1, 1):
        for k in range(4): g.append(leg(side, k))
    # 머리가슴
    g.append('<ellipse cx="0" cy="0" rx="150" ry="130" fill="#5a3f2b"/>')
    g.append(f'<ellipse cx="0" cy="0" rx="154" ry="134" fill="none" stroke="{E}" stroke-width="5" opacity=".45"/>')
    # 눈 8개(가운데 큰 2개)
    eyes = [(-46, -10, 34), (46, -10, 34), (-104, -36, 16), (104, -36, 16), (-58, -70, 14), (58, -70, 14), (-20, -84, 11), (20, -84, 11)]
    for x, y, r in eyes:
        g.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#05080c"/><circle cx="{x - r*.3:.0f}" cy="{y - r*.35:.0f}" r="{r*.32:.1f}" fill="{E2}"/>'
                 f'<circle cx="{x + r*.35:.0f}" cy="{y + r*.3:.0f}" r="{r*.14:.1f}" fill="{E}"/>')
    # 엄니
    for side in (-1, 1):
        g.append(f'<path d="M {side*30} 70 Q {side*44} 140 {side*16} 170 Q {side*26} 120 {side*10} 76 Z" fill="#2a1d14"/>')
    g.append('</g>')
    return "".join(g)

def build():
    s = ['<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920">',
         '<defs><radialGradient id="bg" cx=".5" cy=".18" r=".95"><stop offset="0" stop-color="#3b3f8f"/><stop offset=".45" stop-color="#151735"/><stop offset="1" stop-color="#04040a"/></radialGradient>',
         '<filter id="g1" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="10"/></filter>',
         '<filter id="g2" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="40"/></filter></defs>',
         '<rect width="1080" height="1920" fill="url(#bg)"/>']
    # 폭풍 구름
    for i in range(14):
        x = rnd.uniform(-60, 1140); y = rnd.uniform(40, 330); r = rnd.uniform(110, 210)
        s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" fill="#1f2148" opacity=".9"/>')
    s.append(f'<ellipse cx="540" cy="300" rx="420" ry="140" fill="{E}" opacity=".35" filter="url(#g2)"/>')
    # 번개
    s.append(zig(300, 120, 120, 700, 10, 40, 6)); s.append(zig(820, 150, 990, 620, 9, 36, 5))
    # 실(정전기 띤) 수십 가닥: 배 끝에서 구름으로
    ox, oy = 540, 690
    for k in range(26):
        ex = 540 + (k - 12.5) * 46 + rnd.uniform(-20, 20); ey = 300 + rnd.uniform(-30, 40)
        s.append(f'<path d="M {ox} {oy} Q {(ox+ex)/2 + rnd.uniform(-60,60):.0f} {(oy+ey)/2:.0f} {ex:.0f} {ey:.0f}" stroke="{E2}" stroke-width="2.5" fill="none" opacity=".75"/>')
    for k in range(6):
        ex = 540 + (k - 2.5) * 150; s.append(zig(ox, oy, ex, 330, 7, 18, 3, op=.9))
    s.append(f'<circle cx="540" cy="1000" r="420" fill="{E}" opacity=".12" filter="url(#g2)"/>')
    s.append(spider())
    # 아래: 아득한 지면(높이감)
    s.append('<path d="M -200 1960 Q 540 1560 1280 1960 Z" fill="#0b1a24"/>')
    s.append(f'<path d="M -200 1960 Q 540 1560 1280 1960" fill="none" stroke="{E}" stroke-width="4" opacity=".35"/>')
    for i in range(70):
        x = rnd.uniform(140, 940); y = 1700 + rnd.uniform(20, 200) + abs(x - 540) * .2
        s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rnd.uniform(1.5,3.5):.1f}" fill="#ffd27a" opacity=".7"/>')
    s.append('</svg>')
    return "".join(s)

if __name__ == "__main__":
    out = sys.argv[1]
    open(out, "wb").write(subprocess.run(["rsvg-convert", "-f", "png"], input=build().encode(), capture_output=True, check=True).stdout)
