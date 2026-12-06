import math, random, sys
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from engine import *

BLUE, GOLD = "#5b9bff", "#f2b84b"
v = Video("reindeer", ["순록 눈은 왜 겨울에", "**파랗게 변할까요?**"], BLUE, bg=("#162033", "#06080c"))
CX, CY = 540, 800

rnd = random.Random(7)
FLAKES = [(rnd.uniform(0, 1080), rnd.uniform(0, 1920), rnd.uniform(2, 5), rnd.uniform(20, 60)) for _ in range(70)]
STARS = [(rnd.uniform(60, 1020), rnd.uniform(430, 1150), rnd.uniform(1, 2.6), rnd.uniform(0, 6)) for _ in range(60)]

def snow(t, op=0.5):
    s = []
    for x, y, r, sp in FLAKES:
        yy = (y + t * sp) % 1920
        xx = x + 14 * math.sin(t * 0.8 + y)
        s.append(f'<circle cx="{xx:.1f}" cy="{yy:.1f}" r="{r:.1f}" fill="#fff" opacity="{op * (r / 5):.2f}"/>')
    return "".join(s)

def stars(t, op=1.0):
    return "".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="#fff" opacity="{op * (0.35 + 0.35 * math.sin(t * 2 + p)):.2f}"/>' for x, y, r, p in STARS)

def eye_glow(x, y, r, color, k=1.0):
    return (f'<circle cx="{x}" cy="{y}" r="{r * 1.9 * k:.1f}" fill="{color}" opacity="{0.55 * k:.2f}" filter="url(#glow)"/>'
            f'<circle cx="{x}" cy="{y}" r="{r:.1f}" fill="{color}"/>'
            f'<circle cx="{x}" cy="{y}" r="{r * 0.45:.1f}" fill="#fff" opacity=".85"/>')

ANTLER = ("M -70 -180 C -110 -260 -150 -330 -210 -420 M -110 -255 C -170 -265 -215 -250 -250 -290 "
          "M -140 -310 C -120 -360 -110 -400 -120 -450 M -180 -370 C -230 -380 -270 -370 -300 -400 "
          "M -88 -215 C -60 -260 -50 -290 -60 -330")

def reindeer(x, y, s, eye_col, eye_k=1.0, body="#141821", rim="#3a4a66", nose=None):
    g = [f'<g transform="translate({x} {y}) scale({s})">']
    for sx in (1, -1):
        g.append(f'<path d="{ANTLER}" transform="scale({sx} 1)" fill="none" stroke="{rim}" stroke-width="20" stroke-linecap="round"/>')
        g.append(f'<ellipse cx="{150 * sx}" cy="-125" rx="62" ry="26" transform="rotate({-28 * sx} {150 * sx} -125)" fill="{body}" stroke="{rim}" stroke-width="4"/>')
    g.append(f'<path d="M -120 -170 C -170 -60 -110 120 -62 235 C -30 300 30 300 62 235 C 110 120 170 -60 120 -170 C 70 -225 -70 -225 -120 -170 Z" fill="{body}" stroke="{rim}" stroke-width="5"/>')
    g.append(f'<ellipse cx="0" cy="262" rx="54" ry="34" fill="{nose or "#0a0c10"}"/>')
    if nose: g.append(f'<ellipse cx="0" cy="262" rx="70" ry="48" fill="{nose}" opacity=".45" filter="url(#soft)"/>')
    g.append(eye_glow(-70, -40, 26, eye_col, eye_k) + eye_glow(70, -40, 26, eye_col, eye_k))
    g.append('</g>')
    return "".join(g)

# 1. 훅 — 어둠 속 순록, 눈이 금색→파랑
def s1(t, d):
    rise = eo(prog(t, 0, 0.9))
    sw = eio(prog(t, 1.4, 2.1))
    col = mix(GOLD, BLUE, sw)
    burst = math.exp(-((t - 1.8) ** 2) / 0.08)
    return snow(t, 0.35) + reindeer(CX, CY + 110 + 80 * (1 - rise), 1.0, col, 1 + 0.6 * burst)

# 2. 여름 vs 겨울
def panel_eye(x, label, sub, col, sky_top, sky_bot, t, delay, icon):
    a = eo(prog(t, delay, delay + 0.6))
    gid = "sk" + label
    return (f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{sky_top}"/><stop offset="1" stop-color="{sky_bot}"/></linearGradient></defs>'
            f'<g opacity="{a:.3f}" transform="translate(0 {30 * (1 - a):.1f})">'
            f'<rect x="{x - 230}" y="470" width="460" height="640" rx="36" fill="url(#{gid})"/>{icon}'
            f'<circle cx="{x}" cy="840" r="128" fill="#0c0f15"/>' + eye_glow(x, 840, 70, col) +
            txt(x, 1040, label, 54, weight=900) + txt(x, 1082, sub, 28, fill="#c9d2e3", weight=500) + '</g>')

def s2(t, d):
    sun = '<circle cx="390" cy="560" r="38" fill="#ffd27a"/><circle cx="390" cy="560" r="64" fill="#ffd27a" opacity=".25"/>'
    moon = '<circle cx="870" cy="560" r="34" fill="#e8eefc"/><circle cx="884" cy="550" r="30" fill="#243558"/>'
    return (panel_eye(290, "여름", "백야 · 하루 종일 밝음", GOLD, "#7a5a2a", "#2a1f12", t, 0.0, sun) +
            panel_eye(790, "겨울", "극야 · 몇 달째 어둠", BLUE, "#243558", "#0b1222", t, 0.35, moon))

# 3·4. 눈 단면 — 휘판
def eye_section(t, draw_k=1.0, tap_col=GOLD, label_k=1.0, ray=None):
    R = 270; c = 2 * math.pi * R
    s = [f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="#0f141d" stroke="#d7deea" stroke-width="6" stroke-dasharray="{c * draw_k:.1f} {c}" transform="rotate(180 {CX} {CY})"/>']
    k = eo(prog(draw_k, 0.6, 1.0))
    s.append(f'<g opacity="{k:.3f}">')
    s.append(f'<path d="M {CX - 250} {CY - 105} Q {CX - 330} {CY} {CX - 250} {CY + 105}" fill="none" stroke="#9fb2cc" stroke-width="5"/>')  # 각막
    s.append(f'<ellipse cx="{CX - 185}" cy="{CY}" rx="34" ry="78" fill="#b9d3f5" fill-opacity=".35" stroke="#b9d3f5" stroke-width="4"/>')  # 수정체
    s.append(f'<path d="M {CX + 120} {CY - 225} A 255 255 0 0 1 {CX + 120} {CY + 225}" fill="none" stroke="#e46a7a" stroke-width="10" stroke-linecap="round"/>')  # 망막
    s.append(f'<path d="M {CX + 150} {CY - 205} A 240 240 0 0 1 {CX + 150} {CY + 205}" fill="none" stroke="{tap_col}" stroke-width="22" stroke-linecap="round" transform="translate(22 0)"/>')
    s.append('</g>')
    if ray is not None: s.append(ray)
    lk = eo(label_k)
    s.append(f'<g opacity="{lk:.3f}">'
             f'<line x1="{CX + 300}" y1="{CY - 150}" x2="{CX + 360}" y2="{CY - 280}" stroke="{tap_col}" stroke-width="4"/>'
             + txt(CX + 300, CY - 300, f'<tspan fill="{tap_col}">휘판</tspan> (반사판)', 40, weight=900) +
             f'<line x1="{CX + 250}" y1="{CY + 150}" x2="{CX + 300}" y2="{CY + 290}" stroke="#e46a7a" stroke-width="4"/>'
             + txt(CX + 280, CY + 336, "망막", 34, fill="#e46a7a", weight=700) +
             f'<line x1="{CX - 185}" y1="{CY - 80}" x2="{CX - 220}" y2="{CY - 280}" stroke="#b9d3f5" stroke-width="4"/>'
             + txt(CX - 220, CY - 300, "수정체", 34, fill="#b9d3f5", weight=700) + '</g>')
    return "".join(s)

def s3(t, d):
    dk = eio(prog(t, 0, 1.4))
    pulse = 0.5 + 0.5 * math.sin(t * 5)
    col = mix(GOLD, "#ffe3a3", pulse * prog(t, 1.6, 2.0))
    return eye_section(t, dk, col, prog(t, 1.5, 2.1))

def s4(t, d):
    p1 = eio(prog(t, 0.3, 1.8)); p2 = eio(prog(t, 1.8, 3.2))
    x0, y0 = CX - 470, CY - 60; xm, ym = CX + 205, CY - 10; x2, y2 = CX - 470, CY + 120
    r = []
    ax, ay = lerp(x0, xm, p1), lerp(y0, ym, p1)
    r.append(f'<line x1="{x0}" y1="{y0}" x2="{ax:.1f}" y2="{ay:.1f}" stroke="#fff6dc" stroke-width="9" stroke-linecap="round"/>')
    if p2 > 0:
        bx, by = lerp(xm, x2, p2), lerp(ym, y2, p2)
        r.append(f'<line x1="{xm}" y1="{ym}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{GOLD}" stroke-width="9" stroke-linecap="round"/>')
        r.append(f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="16" fill="{GOLD}" filter="url(#soft)"/>')
        hit = math.exp(-((t - 1.8) ** 2) / 0.05)
        r.append(f'<circle cx="{xm}" cy="{ym}" r="{30 + 50 * hit:.1f}" fill="{GOLD}" opacity="{0.7 * hit:.2f}" filter="url(#glow)"/>')
    else:
        r.append(f'<circle cx="{ax:.1f}" cy="{ay:.1f}" r="16" fill="#fff6dc" filter="url(#soft)"/>')
    return eye_section(t, 1.0, GOLD, 1.0, "".join(r))

# 5. 극야 → 동공 확장 → 안압
def s5(t, d):
    dil = eio(prog(t, 0.6, 2.6))
    pr = eo(prog(t, 3.0, 4.0))
    s = [stars(t, 0.9)]
    s.append(f'<circle cx="{CX}" cy="{CY}" r="250" fill="#e9edf3"/>')
    s.append(f'<circle cx="{CX}" cy="{CY}" r="170" fill="#6b4a2e"/><circle cx="{CX}" cy="{CY}" r="170" fill="none" stroke="#3b2717" stroke-width="10"/>')
    rp = lerp(52, 150, dil)
    s.append(f'<ellipse cx="{CX}" cy="{CY}" rx="{rp * (0.5 + 0.5 * dil):.1f}" ry="{rp:.1f}" fill="#06080b"/>')
    s.append(f'<circle cx="{CX - 60}" cy="{CY - 70}" r="22" fill="#fff" opacity=".8"/>')
    s.append(txt(CX, CY + 380, "동공 활짝", 40, fill="#c9d2e3", weight=700, op=eo(prog(t, 0.8, 1.4)) * (1 - pr)))
    if pr > 0:
        for k in range(8):
            a = k * math.pi / 4 + math.pi / 8
            r0 = 270 + 12 * math.sin(t * 7)
            x1, y1 = CX + r0 * math.cos(a), CY + r0 * math.sin(a)
            x2, y2 = CX + (r0 + 55 * pr) * math.cos(a), CY + (r0 + 55 * pr) * math.sin(a)
            s.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{BLUE}" stroke-width="10" stroke-linecap="round"/>')
            hx, hy = math.cos(a), math.sin(a); px, py = -hy, hx
            s.append(f'<path d="M {x2 + 22 * hx:.1f} {y2 + 22 * hy:.1f} L {x2 + 16 * px:.1f} {y2 + 16 * py:.1f} L {x2 - 16 * px:.1f} {y2 - 16 * py:.1f} Z" fill="{BLUE}"/>')
        s.append(f'<g opacity="{pr:.2f}"><rect x="{CX - 120}" y="{CY + 336}" width="240" height="64" rx="32" fill="{BLUE}"/>' + txt(CX, CY + 380, "안압 ↑", 38, weight=900) + '</g>')
    return "".join(s)

# 6. 섬유 간격 → 반사색
def s6(t, d):
    k = eio(prog(t, 1.0, 3.4))
    gap = lerp(46, 22, k)
    col = mix(GOLD, BLUE, k)
    s = [f'<rect x="90" y="470" width="900" height="640" rx="36" fill="#0d1219" stroke="#253042" stroke-width="3"/>']
    s.append(txt(300, 540, "휘판 속 콜라겐 섬유", 32, fill="#9fb0c8", weight=700))
    top = 790 - gap * 4
    for i in range(9):
        y = top + i * gap
        s.append(f'<rect x="150" y="{y - 8:.1f}" width="300" height="16" rx="8" fill="#d6c9b4"/>')
    s.append(f'<path d="M 480 {top:.1f} h 18 v {gap * 8:.1f} h -18" fill="none" stroke="#9fb0c8" stroke-width="3"/>')
    s.append(txt(520, 798, "간격", 30, fill="#9fb0c8", weight=700, anchor="start"))
    # 반사되는 빛의 파동
    lam = lerp(150, 92, k)
    pts = " ".join(f"{x},{720 + 46 * math.sin((x - 620) / lam * 2 * math.pi - t * 6):.1f}" for x in range(620, 951, 6))
    s.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>')
    s.append(f'<circle cx="785" cy="900" r="62" fill="{col}" opacity=".5" filter="url(#glow)"/><circle cx="785" cy="900" r="46" fill="{col}"/>')
    s.append(txt(785, 1010, "파랑" if k > .5 else "황금빛", 40, fill=col, weight=900))
    s.append(txt(300, 1060, "넓음 → 황금빛  ·  촘촘 → 파랑", 30, fill="#c9d2e3", weight=500))
    return "".join(s)

# 7. 감도 ↑ / 선명도 ↓
def bar(y, label, val, col, t):
    return (txt(140, y - 22, label, 40, weight=700, anchor="start") +
            f'<rect x="140" y="{y}" width="800" height="44" rx="22" fill="#1b2230"/>'
            f'<rect x="140" y="{y}" width="{800 * val:.1f}" height="44" rx="22" fill="{col}"/>')

def s7(t, d):
    k = eio(prog(t, 0.4, 2.2))
    blur = lerp(0, 9, k)
    return (bar(600, "어둠 속 감도", lerp(0.35, 0.92, k), BLUE, t) +
            bar(800, "선명도", lerp(0.85, 0.55, k), "#8a94a6", t) +
            f'<g filter="url(#b7)"><defs><filter id="b7"><feGaussianBlur stdDeviation="{blur:.2f}"/></filter></defs>'
            f'<circle cx="540" cy="1000" r="56" fill="none" stroke="#fff" stroke-width="10"/><circle cx="540" cy="1000" r="14" fill="#fff"/></g>')

# 8. 마무리
def s8(t, d):
    a = eo(prog(t, 0, 0.7))
    out = snow(t, 0.4) + reindeer(CX, 870 + 30 * (1 - a), 0.82, BLUE, 1.2, nose="#d8433a")
    out += txt(540, 1150, "출처: Stokkan et al. (2013), Proc. R. Soc. B", 24, fill="#8a94a6", weight=500, op=a)
    return out

# 장면 길이와 자막
for dur, fn in [(3.4, s1), (5.0, s2), (5.0, s3), (5.2, s4), (6.0, s5), (6.0, s6), (4.8, s7), (5.0, s8)]:
    v.scene(dur, fn)
v.cap(0.1, 3.4, '순록 눈은 크리스마스쯤 되면\n**파랗게 변해요.** 진짜로요.')
v.cap(3.4, 8.4, '여름엔 ~~황금빛~~이던 눈이\n겨울만 되면 **짙은 파란색**이 되거든요.')
v.cap(8.4, 13.4, '색이 바뀌는 건 눈동자가 아니라\n눈 안쪽의 ~~거울 같은 반사판~~이에요.')
v.cap(13.4, 18.6, '밤에 동물 눈이 빛나는 것도 이 반사판 덕분\n빛을 ~~한 번 더~~ 튕겨서 더 잘 보이게 해요.')
v.cap(18.6, 21.6, '북극은 겨울 내내 깜깜해서\n동공을 몇 달씩 **활짝 연 채**로 지내요.')
v.cap(21.6, 24.6, '그러다 보니 눈 속 **압력**이 올라가고\n반사판 섬유가 촘촘하게 눌려요.')
v.cap(24.6, 30.6, '섬유 사이가 좁아지면 반사되는 빛이\n~~황금빛~~에서 **파란빛**으로 바뀌는 거예요.')
v.cap(30.6, 35.4, '덕분에 어둠 속에선 훨씬 **예민하게**\n대신 선명함은 조금 포기하고요.')
v.cap(35.4, 40.4, '산타 썰매의 진짜 길잡이는\n루돌프 코가 아니라 **순록 눈**이었던 거죠.')
v.src = "출처: Stokkan et al. (2013) Proc. R. Soc. B"

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "stills":
        for s in [1.2, 2.6, 6.5, 11.5, 16.4, 23.5, 29.5, 33.5, 38.5]:
            still(v, s, f"out/r_{s:04.1f}.png")
    else:
        render(v, "out/reindeer.mp4")
