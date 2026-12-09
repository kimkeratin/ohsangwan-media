"""10대 겨냥 시안: ①과학 도감(게임 UI) ②낙서·스티커 콜라주 ③말랑 젤리 3D ④리듬 연출(프레임 3장)."""
import sys, os, math, random, subprocess
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import seahorse_dad as SH
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
K, PX = "Noto Sans CJK KR", "Unifont"
rnd = random.Random(9)

def T(x, y, s, size, fill="#fff", w=900, font=K, anchor="middle", extra=""):
    return f'<text x="{x}" y="{y}" font-family="{font}" font-weight="{w}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" {extra}>{s}</text>'
def OL(c="#15161c", w=12): return f'stroke="{c}" stroke-width="{w}" stroke-linejoin="round" paint-order="stroke"'
def save(name, body, defs=""):
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920"><defs>{FILT}{defs}</defs>{body}</svg>'
    open(f"{OUT}/{name}.png", "wb").write(subprocess.run(["rsvg-convert", "-f", "png"], input=svg.encode(), capture_output=True, check=True).stdout)

FILT = '''<filter id="ol" x="-10%" y="-10%" width="120%" height="120%"><feMorphology in="SourceAlpha" operator="dilate" radius="8" result="d"/>
<feFlood flood-color="#15161c"/><feComposite in2="d" operator="in" result="o"/><feMerge><feMergeNode in="o"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="stk" x="-15%" y="-15%" width="130%" height="130%"><feMorphology in="SourceAlpha" operator="dilate" radius="18" result="d2"/>
<feFlood flood-color="#fff"/><feComposite in2="d2" operator="in" result="w"/><feDropShadow in="w" dx="4" dy="10" stdDeviation="6" flood-opacity=".3" result="ws"/>
<feMorphology in="SourceAlpha" operator="dilate" radius="6" result="d1"/><feFlood flood-color="#15161c"/><feComposite in2="d1" operator="in" result="b"/>
<feMerge><feMergeNode in="ws"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="jelly" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur in="SourceAlpha" stdDeviation="14" result="b"/>
<feSpecularLighting in="b" surfaceScale="9" specularConstant="1.1" specularExponent="28" lighting-color="#ffffff" result="s"><fePointLight x="300" y="300" z="420"/></feSpecularLighting>
<feComposite in="s" in2="SourceAlpha" operator="in" result="s2"/>
<feDiffuseLighting in="b" surfaceScale="7" diffuseConstant="1" lighting-color="#ffffff" result="dl"><feDistantLight azimuth="235" elevation="55"/></feDiffuseLighting>
<feComposite in="SourceGraphic" in2="dl" operator="arithmetic" k1="1.15" k2="0" k3="0" k4="0" result="lit"/>
<feComposite in="lit" in2="SourceAlpha" operator="in" result="lit2"/>
<feDropShadow in="lit2" dx="0" dy="26" stdDeviation="18" flood-color="#7a4bb0" flood-opacity=".35" result="sh"/>
<feMerge><feMergeNode in="sh"/><feMergeNode in="s2"/></feMerge></filter>
<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="2" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="10"/></filter>'''

def horse(x=600, y=1000, s=1.35, col="#ff9a3c", baby="#ffcf7a", n=10):
    o = SH.seahorse(x, y, s, col=col, belly=1.1)
    for k in range(n):
        a = -2.6 + k * 0.2; d = (150 + (k % 3) * 70) * s / 1.35
        o += SH.seahorse(x - 48*s + math.cos(a) * d, y + 80*s + math.sin(a) * d * .8, .16 * s / 1.35, col=baby, eye=False)
    return o

# ① 과학 도감 — 게임 카드 UI
b = '<rect width="1080" height="1920" fill="#1b1340"/>'
b += "".join(f'<rect x="{x}" y="{y}" width="6" height="6" fill="#6b5bd6" opacity=".5"/>' for x, y in [(rnd.randrange(0,1080), rnd.randrange(0,1920)) for _ in range(80)])
b += T(540, 170, "새로운 과학 발견!", 64, "#ffe14d", font=PX, extra=OL("#000", 10))
b += '<rect x="90" y="230" width="900" height="1240" rx="44" fill="#ffcf3a"/><rect x="112" y="252" width="856" height="1196" rx="32" fill="#2a1f5c"/>'
b += '<rect x="112" y="252" width="856" height="96" rx="32" fill="#3b2c85"/>'
b += T(150, 318, "No.007", 52, "#ffe14d", font=PX, anchor="start") + T(930, 318, "★★★★☆", 52, "#ffe14d", font=PX, anchor="end")
b += '<rect x="150" y="370" width="780" height="640" rx="24" fill="#3fd0e0"/><rect x="150" y="370" width="780" height="640" rx="24" fill="url(#rays)"/>'
b += f'<g filter="url(#ol)">{horse(560, 690, 0.95)}</g>'
b += T(540, 1090, "해마 (수컷)", 76, "#fff", extra=OL("#000", 10))
b += T(540, 1140, "타입: 바다 · 육아", 36, "#bfb3ff", w=700, font=PX)
stats = [("출산 능력", 1.0, "#ff6b8b"), ("육아낭 크기", .8, "#5fd8ff"), ("새끼 수", .95, "#7dff8a")]
for i, (nm, v, c) in enumerate(stats):
    y = 1205 + i * 78
    b += T(160, y + 34, nm, 40, "#fff", w=700, font=PX, anchor="start")
    b += f'<rect x="440" y="{y}" width="460" height="44" rx="8" fill="#140e30"/><rect x="446" y="{y+6}" width="{448*v:.0f}" height="32" rx="6" fill="{c}"/>'
b += T(900, 1270 + 78*2 - 60, "1000+", 30, "#140e30", font=PX, anchor="end")
b += '<rect x="70" y="1520" width="940" height="200" rx="20" fill="#000" fill-opacity=".75" stroke="#fff" stroke-width="6"/>'
b += T(540, 1600, "엄마가 아니라 아빠가", 50, "#fff", font=PX) + T(540, 1670, "새끼를 낳는다고?!", 50, "#ffe14d", font=PX)
save("1_dex", b, '<radialGradient id="rays" cx=".5" cy=".5" r=".7"><stop offset="0" stop-color="#fff" stop-opacity=".5"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>')

# ② 낙서·스티커 콜라주 — 공책 + 마커 낙서
b = '<rect width="1080" height="1920" fill="#fffdf5"/>' + "".join(f'<line x1="0" y1="{y}" x2="1080" y2="{y}" stroke="#bcd7f2" stroke-width="3"/>' for y in range(300, 1920, 64))
b += '<line x1="120" y1="0" x2="120" y2="1920" stroke="#f3a0a8" stroke-width="4"/>'
b += T(560, 250, "해마는 <tspan fill='#ff4d6d'>아빠</tspan>가 낳음", 92, "#15161c", extra='transform="rotate(-3 560 250)"')
b += f'<path d="M 250 280 q 300 -30 640 -10" stroke="#ffd23f" stroke-width="34" opacity=".55" fill="none" stroke-linecap="round"/>'
b += f'<g filter="url(#stk)" transform="rotate(4 560 1000)">{horse(600, 1020, 1.2)}</g>'
b += '<g filter="url(#rough)"><ellipse cx="540" cy="1120" rx="170" ry="150" fill="none" stroke="#ff4d6d" stroke-width="14" transform="rotate(-12 540 1120)"/>'
b += '<path d="M 230 1350 Q 300 1260 400 1210" stroke="#ff4d6d" stroke-width="12" fill="none" stroke-linecap="round"/><path d="M 380 1185 L 410 1210 L 372 1228" stroke="#ff4d6d" stroke-width="12" fill="none" stroke-linecap="round"/></g>'
b += T(220, 1420, "여기서 나옴 ㄷㄷ", 58, "#ff4d6d", extra='transform="rotate(-6 220 1420)"')
b += '<g transform="rotate(12 880 560)"><rect x="770" y="490" width="230" height="130" rx="65" fill="#7dff8a" stroke="#15161c" stroke-width="8"/>' + T(885, 578, "ㄹㅇ?!", 64, "#15161c") + '</g>'
b += '<rect x="130" y="560" width="170" height="54" fill="#ffd23f" opacity=".7" transform="rotate(-20 215 587)"/><rect x="800" y="1380" width="190" height="54" fill="#9ad7ff" opacity=".7" transform="rotate(15 895 1407)"/>'
b += '<g transform="translate(850 1180) rotate(10)"><polygon points="0,-60 18,-18 62,-18 26,8 40,52 0,26 -40,52 -26,8 -62,-18 -18,-18" fill="#ffd23f" stroke="#15161c" stroke-width="7"/></g>'
b += '<rect x="90" y="1560" width="900" height="170" rx="16" fill="#15161c"/>' + T(540, 1632, "짝짓기 때 엄마가 알을", 50, "#fff", w=700) + T(540, 1700, "<tspan fill='#ffd23f'>아빠 배 주머니</tspan>에 쏙!", 50, "#fff", w=700)
save("2_doodle", b)

# ③ 말랑 젤리 3D — 파스텔 + 광택
b = '<rect width="1080" height="1920" fill="url(#pastel)"/>'
b += "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity=".35"/>' for x, y, r in [(160, 620, 70), (930, 760, 110), (880, 1420, 60), (200, 1300, 40)])
b += f'<g filter="url(#jelly)">{horse(600, 1000, 1.35, "#ff8fb1", "#ffd1e0")}</g>'
b += T(540, 300, "새끼를 낳는 건", 110, "#fff", extra=OL("#7a4bb0", 16)) + T(540, 440, "<tspan fill='#ffe14d'>아빠</tspan> 해마?!", 130, "#fff", extra=OL("#7a4bb0", 16))
b += '<rect x="170" y="1560" width="740" height="150" rx="75" fill="#fff" opacity=".9"/>' + T(540, 1658, "말랑말랑 육아낭 속에 1000마리", 48, "#7a4bb0", w=800)
save("3_jelly", b, '<linearGradient id="pastel" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#bfe9ff"/><stop offset=".5" stop-color="#e3d1ff"/><stop offset="1" stop-color="#ffd6ea"/></linearGradient>')

# ④ 리듬 연출 — 단어 터질 때 줌·흔들림·팝 (같은 장면 3프레임)
def punch(i):
    z = [1.0, 1.18, 1.06][i]; rot = [0, -3, 1.5][i]
    o = '<rect width="1080" height="1920" fill="#3fd0e0"/>'
    if i >= 1:
        o += "".join(f'<polygon points="540,1000 {540+1400*math.cos(a):.0f},{1000+1400*math.sin(a):.0f} {540+1400*math.cos(a+.12):.0f},{1000+1400*math.sin(a+.12):.0f}" fill="#fff" opacity=".22"/>' for a in [k*0.42 for k in range(15)])
    o += f'<g transform="translate(540 1000) scale({z}) rotate({rot}) translate(-540 -1000)"><g filter="url(#stk)">{horse(600, 1000, 1.35)}</g></g>'
    word = ["", "아빠가?!", "낳는다!"][i]
    if word:
        sz = [0, 210, 170][i]
        o += T(540, 620 if i == 1 else 1500, word, sz, "#ffe14d", extra=OL("#15161c", 22) + f' transform="rotate({[0,-6,4][i]} 540 {620 if i==1 else 1500})"')
    o += '<rect x="90" y="1620" width="900" height="130" rx="20" fill="#15161c" opacity=".85"/>' + T(540, 1702, ["해마는", "해마는 아빠가", "새끼를 낳는다!"][i], 54, "#fff", w=800)
    return o
for i in range(3): save(f"4_punch_{i}", punch(i))
