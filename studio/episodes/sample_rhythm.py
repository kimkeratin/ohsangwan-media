"""리듬게임풍 시안: 단색 배경 + 굵은 검정 외곽선 + 단순한 표정 캐릭터 + 박자에 맞춰 터지는 동작. (특정 게임 캐릭터·UI는 쓰지 않음)"""
import sys, os, math, random, subprocess
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
K = "Noto Sans CJK KR"; INK = "#1a1a1a"
def T(x, y, s, size, fill="#fff", w=900, extra=""):
    return f'<text x="{x}" y="{y}" font-family="{K}" font-weight="{w}" font-size="{size}" fill="{fill}" text-anchor="middle" {extra}>{s}</text>'
def save(name, body):
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920">{body}</svg>'
    open(f"{OUT}/{name}.png", "wb").write(subprocess.run(["rsvg-convert", "-f", "png"], input=svg.encode(), capture_output=True, check=True).stdout)

def horse(x, y, s=1.0, col="#ff9a3c", face="calm", squash=1.0, belly=1.0):
    st = f'stroke="{INK}" stroke-width="{14/s:.1f}" stroke-linejoin="round" stroke-linecap="round"'
    g = f'<g transform="translate({x} {y}) scale({s/squash**.5:.3f} {s*squash:.3f})">'
    g += f'<path d="M 20 150 C 50 250 110 300 60 360 C 20 400 -40 380 -35 335 C -30 300 15 300 18 330" fill="none" stroke="{INK}" stroke-width="{52/s:.0f}" stroke-linecap="round"/>'
    g += f'<path d="M 20 150 C 50 250 110 300 60 360 C 20 400 -40 380 -35 335 C -30 300 15 300 18 330" fill="none" stroke="{col}" stroke-width="{30/s:.0f}" stroke-linecap="round"/>'
    g += f'<path d="M 0 -150 C 100 -150 120 -50 110 30 C 100 110 70 160 20 165 C -30 160 -70 100 -75 30 C -80 -50 -70 -140 0 -150 Z" fill="{col}" {st}/>'
    g += f'<ellipse cx="-40" cy="70" rx="{58*belly:.0f}" ry="{70*belly:.0f}" fill="#ffe2b8" {st}/>'
    g += f'<path d="M 110 -10 L 165 -40 L 160 50 L 108 60" fill="#ffd08a" {st}/>'
    g += f'<path d="M -40 -205 L -175 -190 Q -190 -180 -175 -168 L -40 -155 Z" fill="{col}" {st}/>'
    g += f'<ellipse cx="0" cy="-185" rx="80" ry="64" fill="{col}" {st}/>'
    g += f'<path d="M 10 -245 L 25 -290 L 45 -250" fill="{col}" {st}/>'
    if face == "calm": g += f'<circle cx="-10" cy="-195" r="13" fill="{INK}"/>'
    elif face == "wow": g += f'<circle cx="-10" cy="-198" r="22" fill="#fff" {st}/><circle cx="-12" cy="-198" r="9" fill="{INK}"/>'
    elif face == "happy": g += f'<path d="M -30 -195 q 20 -24 40 0" fill="none" {st}/>'
    g += '<ellipse cx="-38" cy="-160" rx="18" ry="10" fill="#ff7a9a" opacity=".7"/>'
    return g + '</g>'

def baby(x, y, s=.28, rot=0): return f'<g transform="rotate({rot} {x} {y})">{horse(x, y, s, "#ffcf7a", "calm")}</g>'

def beats(n, hit=None):
    o = ""
    for i in range(4):
        x = 330 + i * 140; on = i <= n
        r = 34 if i != hit else 50
        o += f'<circle cx="{x}" cy="1510" r="{r}" fill="{"#ffffff" if on else "none"}" stroke="{INK}" stroke-width="10"/>'
    return o

def frame(bg, body, cap, n, hit=None):
    o = f'<rect width="1080" height="1920" fill="{bg}"/>' + body + beats(n, hit)
    o += f'<rect x="110" y="1580" width="860" height="170" rx="40" fill="#fff" stroke="{INK}" stroke-width="10"/>' + T(540, 1690, cap, 60, INK)
    return o

# 1 준비: 아빠 해마가 박자에 맞춰 통통
b = horse(600, 820, 1.6, face="calm", squash=.92, belly=1.15)
b += T(540, 330, "하나, 둘…", 110, INK, extra='stroke="#fff" stroke-width="16" paint-order="stroke"')
save("r1", frame("#8fe3ff", b, "아빠 해마가 배에 힘을 주면", 1))
# 2 박자 hit: 새끼들 뿅!
b = horse(600, 820, 1.6, face="wow", squash=1.08, belly=.95)
for k, (bx, by) in enumerate([(230, 760), (150, 980), (300, 1120), (120, 1230), (360, 640), (230, 1380)]):
    b += baby(bx, by, .36, -15 + k * 7)
b += "".join(f'<line x1="{536 + 130*math.cos(a):.0f}" y1="{932 + 130*math.sin(a):.0f}" x2="{536 + 200*math.cos(a):.0f}" y2="{932 + 200*math.sin(a):.0f}" stroke="{INK}" stroke-width="14" stroke-linecap="round"/>' for a in [math.radians(d) for d in (150, 190, 230, 120)])
b += T(760, 470, "뿅!", 200, "#ff5a8a", extra=f'stroke="{INK}" stroke-width="18" paint-order="stroke" transform="rotate(10 760 470)"')
save("r2", frame("#8fe3ff", b, "새끼들이 박자 맞춰 뿅!", 2, hit=2))
# 3 판정: 완벽!
b = horse(600, 820, 1.6, face="happy", belly=.85)
for k in range(7):
    b += baby(130 + k * 135, 1330 - (k % 2) * 50, .3, (k % 3 - 1) * 10)
rnd = random.Random(1)
b += "".join(f'<rect x="{rnd.uniform(60,1020):.0f}" y="{rnd.uniform(420,1200):.0f}" width="24" height="40" fill="{rnd.choice(["#ff5a8a","#ffe14d","#5fd8ff","#7dff8a"])}" stroke="{INK}" stroke-width="5" transform="rotate({rnd.uniform(-40,40):.0f} 540 800)"/>' for _ in range(26))
b += f'<g transform="rotate(-8 540 280)"><rect x="250" y="170" width="580" height="210" rx="30" fill="#ffe14d" stroke="{INK}" stroke-width="14"/>' + T(540, 325, "완벽!", 150, INK) + '</g>'
save("r3", frame("#ffd1e8", b, "최대 1000마리 출산 완료", 3))
