"""픽셀아트 견본 3장(해마·손가락·별똥별): 도형 자동 외곽선·명암 + 한글 픽셀 글꼴."""
import sys, os, random, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pixel import Canvas, INK
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
rnd = random.Random(3)

def caption(c, l1, l2, hl="#ffe14d"):
    c.rect(8, 304, 200, 52, "#14122a", shading=False); c.rect(10, 306, 196, 48, "#14122a", outline=False, shading=False)
    c.px[305, 9:207] = (255, 255, 255); c.px[355, 9:207] = (255, 255, 255); c.px[305:356, 9] = (255, 255, 255); c.px[305:356, 206] = (255, 255, 255)
    c.text(108, 312, l1, "#ffffff", center=True); c.text(108, 332, l2, hl, center=True)
    c.text(196, 342, "▼", "#ffffff", outline=False)

def title(c, l1, l2, hl):
    c.text(108, 18, l1, "#ffffff", size=1, center=True)
    c.text(108, 38, l2, hl, size=2, center=True)

def seahorse(c, x, y, col="#ff9a3c", s=1.0, face=True):
    S = lambda v: int(v * s)
    c.line([(x + S(4), y + S(40)), (x + S(14), y + S(62)), (x + S(6), y + S(74)), (x - S(6), y + S(70)), (x - S(4), y + S(62)), (x + S(2), y + S(64))], col, width=max(2, S(7)))
    c.ellipse(x, y + S(14), S(22), S(32), col)
    c.ellipse(x - S(8), y + S(22), S(13), S(16), "#ffe2b8", shading=False)
    c.poly([(x + S(20), y + S(4)), (x + S(32), y - S(2)), (x + S(30), y + S(16)), (x + S(20), y + S(16))], "#ffd08a")
    c.poly([(x - S(6), y - S(26)), (x - S(38), y - S(24)), (x - S(38), y - S(18)), (x - S(6), y - S(14))], col)
    c.ellipse(x, y - S(22), S(16), S(13), col)
    c.poly([(x + S(2), y - S(34)), (x + S(6), y - S(44)), (x + S(10), y - S(33))], col)
    if face:
        c.rect(x - S(3), y - S(26), max(2, S(4)), max(2, S(4)), "#ffffff", outline=False, shading=False)
        c.dot(x - S(2), y - S(25), INK, max(1, S(2)))
        c.rect(x - S(10), y - S(16), max(2, S(5)), 2, "#ff7a9a", outline=False, shading=False)

# ① 해마 도감 카드
c = Canvas("#1b1340")
for _ in range(60): c.dot(rnd.randrange(W := 216), rnd.randrange(384), "#5a4bc0")
c.text(108, 8, "새로운 과학 발견!", "#ffe14d", center=True)
c.rect(14, 30, 188, 260, "#ffcf3a", shading=False); c.rect(19, 35, 178, 250, "#2a1f5c", outline=False, shading=False)
c.text(24, 40, "No.007", "#ffe14d"); c.text(122, 40, "★★★★☆", "#ffe14d")
c.fill_rows = None
for yy in range(60, 166):
    c.px[yy, 24:192] = (63 + (yy - 60) // 3, 200 - (yy - 60) // 2, 224 - (yy - 60) // 3)
for _ in range(10):
    bx, by = rnd.randrange(30, 185), rnd.randrange(64, 160); c.px[by, bx] = (230, 250, 255)
seahorse(c, 112, 112, s=1.15)
for k, (bx, by) in enumerate([(64, 96), (56, 124), (72, 140), (154, 80)]):
    seahorse(c, bx, by, "#ffcf7a", s=.38, face=False)
c.text(108, 172, "해마 (수컷)", "#ffffff", center=True)
c.text(108, 192, "타입: 바다·육아", "#bfb3ff", center=True)
for i, (nm, v, col) in enumerate([("출산력", 1.0, "#ff6b8b"), ("주머니", .8, "#5fd8ff"), ("새끼 수", .95, "#7dff8a")]):
    y = 214 + i * 22
    c.text(26, y, nm, "#ffffff", outline=False)
    c.rect(92, y + 2, 98, 12, "#140e30", outline=False, shading=False); c.rect(94, y + 4, int(94 * v), 8, col, outline=False)
caption(c, "엄마가 아니라 아빠가", "새끼를 낳는다고?!")
c.save(f"{OUT}/p1_dex.png")

# ② 손가락 주름 — 욕실
c = Canvas("#cfeef5")
for ty in range(0, 384, 24):
    for tx in range(0, 216, 24):
        c.rect(tx + 1, ty + 1, 22, 22, "#e9f8fb", outline=False, shading=False)
title(c, "목욕하면 손가락", "왜 쭈글?", "#ff5a8a")
c.rect(0, 270, 216, 114, "#ffffff", outline=True)
SK = "#f6c7a4"
c.rect(62, 170, 92, 110, SK)
for i, (fx, L) in enumerate([(66, 70), (88, 82), (110, 78), (132, 64)]):
    c.rect(fx, 180 - L, 18, L + 8, SK)
    for k in range(3):
        y = 180 - L + 6 + k * 5
        c.px[y, fx + 3:fx + 15:2] = (205, 140, 110); c.px[y + 1, fx + 4:fx + 15:2] = (205, 140, 110)
c.poly([(152, 200), (176, 168), (184, 150), (176, 146), (166, 162), (150, 184)], SK)
for x, y in [(72, 150), (114, 120), (140, 200), (90, 230)]: c.rect(x, y, 3, 4, "#ffffff", outline=False, shading=False)
for a in range(0, 360, 8):  # 노란 픽셀 동그라미
    x = int(97 + 24 * math.cos(math.radians(a))); y = int(110 + 24 * math.sin(math.radians(a)))
    c.rect(x, y, 2, 2, "#ffd23f", outline=False, shading=False)
c.text(30, 74, "신경?!", "#ff5a8a", size=2)
caption(c, "물에 오래 있으면 손끝이", "쭈글쭈글해지죠?")
c.save(f"{OUT}/p2_finger.png")

# ③ 별똥별 — 겨울밤 지붕
c = Canvas("#2b2a7a")
c.fill([(0, "#1d1b55"), (90, "#2b2a7a"), (170, "#4a3a9a"), (230, "#6a4bb0"), (270, "#c06aa0")])
for _ in range(70): c.dot(rnd.randrange(216), rnd.randrange(250), "#ffffff")
title(c, "오늘 밤 별똥별", "모래알?!", "#ffd23f")
for x, y, L in [(200, 92, 70), (150, 140, 40), (80, 110, 30)]:
    c.line([(x, y), (x - L, y + int(L * .55))], "#fff6d8", width=2, outline=False, shading=False)
c.line([(196, 120), (120, 168)], "#ffe9a8", width=5, shading=False)
c.ellipse(116, 171, 7, 6, "#a07850")
for a in range(0, 360, 10):
    x = int(116 + 16 * math.cos(math.radians(a))); y = int(171 + 16 * math.sin(math.radians(a)))
    c.rect(x, y, 2, 2, "#ffd23f", outline=False, shading=False)
c.poly([(0, 300), (0, 250), (40, 228), (80, 250), (80, 238), (124, 212), (168, 238), (168, 226), (216, 252), (216, 300)], "#1c1535", shading=False)
for x, y in [(20, 262), (40, 262), (112, 244), (130, 244), (190, 270)]: c.rect(x, y, 8, 9, "#ffd27a", outline=False, shading=False)
c.rect(0, 296, 216, 88, "#1c1535", outline=False, shading=False)
caption(c, "모래알만 한 돌이 초속 35km로", "공기와 부딪혀 빛나요")
c.save(f"{OUT}/p3_meteor.png")
