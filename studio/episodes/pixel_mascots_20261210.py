"""2026-12-10 마스코트 후보 4종(오리지널, 픽셀아트): 부엉박사 / 남극이 / 반짝이 / 궁금수달."""
import sys, os, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from px import *
from PIL import Image, ImageDraw, ImageFont

OUTDIR = sys.argv[1] if len(sys.argv) > 1 else "out/pxd"
os.makedirs(OUTDIR, exist_ok=True)


def eyes(p, xs, y, big=False):
    for x in xs:
        p.ell(x, y, 2.6 if big else 2, 3 if big else 2.4, "#2a1a14", outline=None)
        p.dot(x - 1, y - 1, "#ffffff"); p.dot(x, y - 1, "#ffffff")


def magnifier(p, x, y):
    p.line([(x + 4, y + 4), (x + 10, y + 12)], "#8a5a3a", 3, outline=OUT)
    p.ell(x, y, 6, 6, "#bfe8ff", outline=OUT); p.ell(x, y, 4, 4, "#e6f6ff", outline=None); p.dot(x - 2, y - 2, "#ffffff")


# 1. 부엉박사 — 밤하늘, 동그란 안경, 작은 책
p = Px(); p.vgrad(["#0b1030", "#1f2560", "#46397f"], 0, H); p.stars(50, 120)
p.ell(74, 22, 7, 7, "#fff4cf", outline=None)
p.rect(0, 128, W, 32, "#5a3a2a", outline=OUT, shade="#3e281c")          # 나뭇가지
p.poly([(28, 70), (31, 58), (37, 68)], "#8a5a3a"); p.poly([(62, 70), (59, 58), (53, 68)], "#8a5a3a")
p.ell(45, 100, 22, 28, "#9a6a44", shade="#7a5034", light="#b8865a")
p.ell(45, 110, 13, 16, "#f0d8b0", outline=None)
for y in range(100, 124, 4):
    for x in range(36, 56, 5): p.line([(x, y), (x + 2, y + 1), (x + 4, y)], "#c9a27a", 1)
p.ell(45, 84, 17, 13, "#e8c9a0", shade="#d0aa80")
for x in (37, 53): p.ell(x, 84, 6, 6, "#fffbea", outline="#c9922a")
p.line([(43, 84), (47, 84)], "#c9922a", 1)
eyes(p, (37, 53), 84, big=True)
p.poly([(43, 90), (47, 90), (45, 94)], "#ffa83a", outline=OUT)
p.ell(24, 104, 6, 14, "#7a5034"); p.ell(66, 104, 6, 14, "#7a5034")
p.rect(52, 112, 14, 11, "#3f7fd6", outline=OUT, shade="#2c5fa8"); p.line([(59, 112), (59, 122)], "#ffffff", 1)
for x in (38, 52): p.rect(x - 3, 126, 6, 3, "#ffa83a", outline=OUT)
p.snow(0)
m1 = p.image()

# 2. 남극이 — 눈밭, 목도리, 돋보기
p = Px(); p.vgrad(["#9fd0ff", "#cfe6ff", "#eef6ff"], 0, 120); p.vgrad(["#ffffff", "#d6e2f6"], 120, H)
p.ell(16, 122, 18, 6, "#ffffff", outline="#b8c8e6"); p.ell(76, 124, 16, 5, "#ffffff", outline="#b8c8e6")
p.ell(45, 100, 20, 28, "#22305a", shade="#18223f", light="#33467e")
p.ell(45, 106, 14, 20, "#ffffff", outline=None)
p.ell(45, 82, 13, 10, "#ffffff", outline=None)
eyes(p, (40, 50), 81)
p.poly([(42, 86), (48, 86), (45, 90)], "#ffa83a", outline=OUT)
p.ell(36, 88, 2, 1, "#ffb0b8", outline=None); p.ell(54, 88, 2, 1, "#ffb0b8", outline=None)
p.rect(28, 92, 34, 5, "#ff5a5a", outline=OUT); p.rect(52, 96, 6, 12, "#ff5a5a", outline=OUT)
for x in range(30, 62, 6): p.line([(x, 92), (x, 96)], "#ffffff", 1)
p.ell(25, 104, 5, 12, "#22305a"); p.ell(65, 100, 5, 12, "#22305a")
magnifier(p, 70, 90)
for x in (38, 52): p.ell(x, 128, 5, 2, "#ffa83a")
p.snow(60, 5)
m2 = p.image()

# 3. 반짝이 — 우주, 작은 별 캐릭터
p = Px(); p.vgrad(["#0a0a24", "#1a1440", "#2a1a5a"], 0, H); p.stars(80, 160, 9)
p.ell(16, 130, 10, 10, "#6a5acd", shade="#4a3a9d"); p.line([(4, 130), (28, 128)], "#b8a8ff", 1)
p.glow(45, 92, 34, "#ffe680", 1.0)
pts = []
for k in range(10):
    r = 30 if k % 2 == 0 else 13
    a = math.radians(-90 + 36 * k)
    pts.append((45 + r * math.cos(a), 94 + r * math.sin(a)))
p.poly(pts, "#ffd84a", shade="#e0a820", light="#fff2a8")
eyes(p, (39, 51), 92)
p.ell(45, 99, 3, 2, "#c9414f", outline=OUT)
p.ell(33, 98, 2, 1, "#ff9aa0", outline=None); p.ell(57, 98, 2, 1, "#ff9aa0", outline=None)
for (x, y) in [(72, 60), (18, 62), (76, 118)]:
    p.line([(x - 3, y), (x + 3, y)], "#ffffff", 1); p.line([(x, y - 3), (x, y + 3)], "#ffffff", 1)
m3 = p.image()

# 4. 궁금수달 — 강가, 돋보기
p = Px(); p.vgrad(["#ffd9b0", "#ffc4c4", "#c9b4ff"], 0, 104); p.vgrad(["#5fb8e8", "#3a8ac8"], 104, H)
for y in range(108, H, 6):
    for x in range(random.Random(y).randrange(0, 8), W, 12): p.line([(x, y), (x + 4, y)], "#bfe8ff", 1)
p.ell(45, 104, 18, 26, "#8a5a3a", shade="#6a4228", light="#a87048")
p.ell(45, 110, 11, 17, "#f0d0a8", outline=None)
p.ell(45, 80, 15, 13, "#8a5a3a", shade="#6a4228")
p.ell(33, 70, 4, 4, "#8a5a3a"); p.ell(57, 70, 4, 4, "#8a5a3a")
p.ell(45, 85, 9, 6, "#f0d0a8", outline=None)
eyes(p, (39, 78), 78) if False else eyes(p, (39, 51), 78)
p.ell(45, 82, 2, 1.4, "#3a2620", outline=None)
for s in (-1, 1): p.line([(45 + 4 * s, 85), (45 + 11 * s, 83)], "#5a3a2a", 1); p.line([(45 + 4 * s, 86), (45 + 11 * s, 87)], "#5a3a2a", 1)
p.ell(34, 87, 2, 1, "#ff9aa0", outline=None); p.ell(56, 87, 2, 1, "#ff9aa0", outline=None)
magnifier(p, 66, 98)
p.ell(28, 102, 4, 9, "#7a4a30")
p.poly([(56, 124), (78, 132), (60, 130)], "#7a4a30")
m4 = p.image()

names = ["부엉박사", "남극이", "반짝이", "궁금수달"]
desc = ["밤하늘·안경·책", "겨울·목도리·돋보기", "우주·작은 별", "강가·돋보기"]
sheet = Image.new("RGB", (4 * 330 + 10, 700), "white")
f = ImageFont.truetype(FONT, 34, index=1); f2 = ImageFont.truetype(FONT, 24, index=1)
d = ImageDraw.Draw(sheet)
for k, im in enumerate([m1, m2, m3, m4]):
    im.save(f"{OUTDIR}/M{k + 1}.png")
    sheet.paste(im.resize((324, 576), Image.NEAREST), (5 + k * 330, 10))
    d.text((5 + k * 330 + 162, 615), f"{k + 1}. {names[k]}", font=f, fill="#222", anchor="mm")
    d.text((5 + k * 330 + 162, 660), desc[k], font=f2, fill="#666", anchor="mm")
sheet.save(f"{OUTDIR}/mascots.png")
