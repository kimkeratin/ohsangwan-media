"""10대 시안을 다른 주제로: 손가락 주름(생활), 유성우(우주). 각 주제마다 ①도감 ②낙서 ④리듬."""
import sys, os, math, random, runpy
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
OUT = sys.argv[1]
sys.argv = [sys.argv[0], OUT]
g = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "sample_teen.py"))
T, OL, save, PX = g["T"], g["OL"], g["save"], g["PX"]
rnd = random.Random(12)

SK, SKD = "#f6c7a4", "#d99a76"
def hand(cx=540, cy=1100, s=1.0):
    h = f'<g transform="translate({cx} {cy}) scale({s})">'
    h += f'<path d="M -170 300 L -190 -10 Q -190 -60 -150 -70 L 150 -70 Q 200 -60 200 -10 L 180 300 Z" fill="{SK}"/>'
    for dx, L in [(-135, 330), (-50, 380), (40, 360), (125, 300)]:
        h += f'<rect x="{dx-38}" y="{-70-L}" width="76" height="{L+20}" rx="38" fill="{SK}"/>'
        for k in range(4): h += f'<path d="M {dx-26} {-70-L+30+k*16} q 13 -10 26 0 q 13 10 26 0" stroke="{SKD}" stroke-width="5" fill="none"/>'
    h += f'<path d="M 190 40 Q 300 -10 330 -120 Q 340 -160 300 -165 Q 260 -160 250 -110 L 200 -30 Z" fill="{SK}"/>'
    h += "".join(f'<ellipse cx="{x}" cy="{y}" rx="12" ry="16" fill="#fff" opacity=".85"/>' for x, y in [(-120, -120), (60, -200), (150, 20), (-30, 60), (100, -330)])
    return h + '</g>'

def meteor(cx=540, cy=1000, s=1.0):
    m = f'<g transform="translate({cx} {cy}) scale({s})">'
    m += '<path d="M 60 -40 L 520 -420" stroke="#ffe9a8" stroke-width="70" stroke-linecap="round" opacity=".35"/><path d="M 60 -40 L 520 -420" stroke="#fff6d8" stroke-width="26" stroke-linecap="round"/>'
    m += '<circle cx="40" cy="-20" r="80" fill="#ffb547" opacity=".5"/>'
    m += '<path d="M -10 -70 L 70 -80 L 110 -10 L 70 60 L -20 50 L -60 -10 Z" fill="#8a6a4a"/><circle cx="20" cy="-20" r="14" fill="#6a4e34"/><circle cx="60" cy="20" r="9" fill="#6a4e34"/>'
    return m + '</g>'

def dex(name, no, stars, subject, bg, title, typ, stats, l1, l2):
    b = '<rect width="1080" height="1920" fill="#1b1340"/>'
    b += "".join(f'<rect x="{rnd.randrange(0,1080)}" y="{rnd.randrange(0,1920)}" width="6" height="6" fill="#6b5bd6" opacity=".5"/>' for _ in range(80))
    b += T(540, 170, "새로운 과학 발견!", 64, "#ffe14d", font=PX, extra=OL("#000", 10))
    b += '<rect x="90" y="230" width="900" height="1240" rx="44" fill="#ffcf3a"/><rect x="112" y="252" width="856" height="1196" rx="32" fill="#2a1f5c"/><rect x="112" y="252" width="856" height="96" rx="32" fill="#3b2c85"/>'
    b += T(150, 318, f"No.{no:03d}", 52, "#ffe14d", font=PX, anchor="start") + T(930, 318, "★" * stars + "☆" * (5 - stars), 52, "#ffe14d", font=PX, anchor="end")
    b += f'<rect x="150" y="370" width="780" height="640" rx="24" fill="{bg}"/><rect x="150" y="370" width="780" height="640" rx="24" fill="url(#rays)"/>'
    b += f'<clipPath id="win"><rect x="150" y="370" width="780" height="640" rx="24"/></clipPath><g clip-path="url(#win)"><g filter="url(#ol)">{subject}</g></g>'
    b += T(540, 1090, title, 76, "#fff", extra=OL("#000", 10)) + T(540, 1140, typ, 36, "#bfb3ff", w=700, font=PX)
    for i, (nm, v, c) in enumerate(stats):
        y = 1205 + i * 78
        b += T(160, y + 34, nm, 40, "#fff", w=700, font=PX, anchor="start")
        b += f'<rect x="440" y="{y}" width="460" height="44" rx="8" fill="#140e30"/><rect x="446" y="{y+6}" width="{448*v:.0f}" height="32" rx="6" fill="{c}"/>'
    b += '<rect x="70" y="1520" width="940" height="200" rx="20" fill="#000" fill-opacity=".75" stroke="#fff" stroke-width="6"/>'
    b += T(540, 1600, l1, 50, "#fff", font=PX) + T(540, 1670, l2, 50, "#ffe14d", font=PX)
    save(name, b, '<radialGradient id="rays" cx=".5" cy=".5" r=".7"><stop offset="0" stop-color="#fff" stop-opacity=".5"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>')

def doodle(name, head, subject, circ, arrow_from, scrib, bubble, c1, c2):
    b = '<rect width="1080" height="1920" fill="#fffdf5"/>' + "".join(f'<line x1="0" y1="{y}" x2="1080" y2="{y}" stroke="#bcd7f2" stroke-width="3"/>' for y in range(300, 1920, 64))
    b += '<line x1="120" y1="0" x2="120" y2="1920" stroke="#f3a0a8" stroke-width="4"/>'
    b += T(560, 250, head, 88, "#15161c", extra='transform="rotate(-3 560 250)"')
    b += '<path d="M 230 280 q 320 -30 660 -10" stroke="#ffd23f" stroke-width="34" opacity=".55" fill="none" stroke-linecap="round"/>'
    b += f'<g filter="url(#stk)" transform="rotate(3 540 1000)">{subject}</g>'
    cx, cy, r = circ; ax, ay = arrow_from
    b += f'<g filter="url(#rough)"><ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r*.85:.0f}" fill="none" stroke="#ff4d6d" stroke-width="14" transform="rotate(-12 {cx} {cy})"/>'
    b += f'<path d="M {ax} {ay} Q {(ax+cx)/2} {ay-80} {cx-r*.8:.0f} {cy+r*.5:.0f}" stroke="#ff4d6d" stroke-width="12" fill="none" stroke-linecap="round"/></g>'
    b += T(ax + 40, ay + 70, scrib, 58, "#ff4d6d", extra=f'transform="rotate(-6 {ax+40} {ay+70})"')
    b += '<g transform="rotate(12 880 560)"><rect x="760" y="490" width="250" height="130" rx="65" fill="#7dff8a" stroke="#15161c" stroke-width="8"/>' + T(885, 578, bubble, 60, "#15161c") + '</g>'
    b += '<rect x="130" y="560" width="170" height="54" fill="#ffd23f" opacity=".7" transform="rotate(-20 215 587)"/><rect x="800" y="1380" width="190" height="54" fill="#9ad7ff" opacity=".7" transform="rotate(15 895 1407)"/>'
    b += '<rect x="90" y="1560" width="900" height="170" rx="16" fill="#15161c"/>' + T(540, 1632, c1, 50, "#fff", w=700) + T(540, 1700, c2, 50, "#fff", w=700)
    save(name, b)

def punch(name, bgc, subject, word, wy, cap):
    o = f'<rect width="1080" height="1920" fill="{bgc}"/>'
    o += "".join(f'<polygon points="540,1000 {540+1400*math.cos(a):.0f},{1000+1400*math.sin(a):.0f} {540+1400*math.cos(a+.12):.0f},{1000+1400*math.sin(a+.12):.0f}" fill="#fff" opacity=".2"/>' for a in [k*0.42 for k in range(15)])
    o += f'<g transform="translate(540 1000) scale(1.15) rotate(-3) translate(-540 -1000)"><g filter="url(#stk)">{subject}</g></g>'
    o += T(540, wy, word, 190, "#ffe14d", extra=OL("#15161c", 22) + f' transform="rotate(-6 540 {wy})"')
    o += '<rect x="90" y="1620" width="900" height="130" rx="20" fill="#15161c" opacity=".85"/>' + T(540, 1702, cap, 54, "#fff", w=800)
    save(name, o)

# 손가락 주름
dex("f_dex", 8, 3, hand(540, 1010, .85), "#bfe9f2", "쭈글 손가락", "타입: 인체 · 신경", [("물 흡수", .2, "#5fd8ff"), ("신경 반응", 1.0, "#ff6b8b"), ("미끄럼 방지", .85, "#7dff8a")], "물 먹어서 불은 게", "아니라고?!")
doodle("f_doodle", "손가락 쭈글 = <tspan fill='#ff4d6d'>신경</tspan> 짓", hand(560, 1150, 1.0), (490, 760, 110), (200, 1250), "물 탓 아님!", "ㄹㅇ?!", "신경이 끊긴 손가락은", "<tspan fill='#ffd23f'>안 쭈글해져요</tspan>")
punch("f_punch", "#7fd6e6", hand(540, 1150, 1.0), "신경이?!", 600, "범인은 물이 아니라 신경!")
# 유성우
dex("m_dex", 9, 4, meteor(520, 760, 1.0), "#2b2a7a", "별똥별", "타입: 우주 · 먼지", [("크기", .08, "#ffb547"), ("속도", 1.0, "#ff6b8b"), ("밝기", .9, "#ffe14d")], "저 빛의 정체가", "모래알 하나?!")
doodle("m_doodle", "별똥별 정체 = <tspan fill='#ff4d6d'>모래알</tspan>", meteor(520, 1050, 1.1), (560, 1020, 120), (180, 1300), "이게 다임 ㄷㄷ", "실화?!", "모래알만 한 돌이 초속 35km로", "<tspan fill='#ffd23f'>공기와 부딪혀 빛나요</tspan>")
punch("m_punch", "#3a2f8a", meteor(500, 1050, 1.2), "모래알?!", 560, "별똥별은 모래알 크기!")
