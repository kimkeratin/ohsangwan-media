"""눈 내리는 밤, 목도리를 두른 햄돌이 — 90x160 픽셀아트를 12배로 키워 1080x1920."""
import random, math
from PIL import Image
W, H, S = 90, 160, 12
img = Image.new("RGB", (W, H)); px = img.load()
hx = lambda h: tuple(int(h[i:i+2], 16) for i in (1, 3, 5))
rnd = random.Random(3)
BAYER = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]
sky = [hx(c) for c in ("#0b1030", "#141a45", "#1f2560", "#2e2f73", "#46397f")]
for y in range(H):
    for x in range(W):
        t = min(1, y / 120) * (len(sky) - 1)
        i = int(t); f = t - i
        i2 = min(i + 1, len(sky) - 1)
        px[x, y] = sky[i2] if f * 16 > BAYER[y % 4][x % 4] else sky[i]
def put(x, y, c):
    if 0 <= x < W and 0 <= y < H: px[x, y] = hx(c) if isinstance(c, str) else c
def disc(cx, cy, rx, ry, c, cond=None):
    for y in range(int(cy - ry) - 1, int(cy + ry) + 2):
        for x in range(int(cx - rx) - 1, int(cx + rx) + 2):
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1 and (cond is None or cond(x, y)): put(x, y, c)
# 별·달
for _ in range(40): put(rnd.randrange(W), rnd.randrange(0, 70), rnd.choice(["#cfd6ff", "#ffffff", "#8f97d6"]))
disc(70, 20, 8, 8, "#fff4cf"); disc(67, 18, 8, 8, "#141a45", lambda x, y: x < 71)   # 초승달
for (x, y) in [(72, 16), (74, 22), (69, 25)]: put(x, y, "#ffe9a8")
# 먼 눈 덮인 산·소나무
for x in range(W):
    h = 92 + 6 * math.sin(x * .09) + 3 * math.sin(x * .23)
    for y in range(int(h), 130): put(x, y, "#2a3470" if y > h + 2 else "#5d6aa8")
def pine(cx, base, h, dark="#16203f", snow="#d8e2ff"):
    for k in range(h):
        y = base - k; w = int((h - k) * 0.42)
        for x in range(cx - w, cx + w + 1): put(x, y, dark)
        if k % 5 == 4:
            for x in range(cx - w, cx + w + 1): put(x, y, snow)
    for y in range(base, base + 3): put(cx, y, "#3a2a2a")
for cx, b, h in [(8, 124, 26), (18, 128, 20), (78, 124, 28), (88, 127, 18)]: pine(cx, b, h)
# 가로등(따뜻한 빛)
for y in range(84, 132): put(82, y, "#2b2b3d")
for x in range(79, 86): put(x, 83, "#2b2b3d")
glow = hx("#ffcf7a")
for y in range(70, 110):
    for x in range(68, 90):
        d = math.hypot(x - 82, y - 86)
        if d < 12 and (12 - d) * 1.6 > BAYER[y % 4][x % 4]:
            r, g, b = px[x, y]; px[x, y] = (min(255, r + 40), min(255, g + 30), min(255, b + 8))
disc(82, 86, 2.2, 2.2, "#fff2c4")
# 눈 덮인 땅
for y in range(128, H):
    for x in range(W):
        n = (y - 128) / 32
        c = "#eef3ff" if (n * 16 + (x * 7 % 5)) < 9 + BAYER[y % 4][x % 4] * .3 else "#c9d4f2"
        put(x, y, c)
for x in range(W):
    if rnd.random() < .25: put(x, 128, "#ffffff")
disc(45, 138, 25, 4, "#aab6dd")     # 그림자
# ── 햄돌이(오리지널 디자인: 크림색 몸, 연갈색 등 무늬, 빨강·흰 줄무늬 목도리) ──
OUT, FUR, TAN, BELLY, PINK = "#4a3426", "#f3d9a8", "#dcae74", "#fff6e6", "#f4a3b4"
mask = set()
def bodyfn(x, y):
    return ((x - 45) / 25) ** 2 + ((y - 112) / 22) ** 2 <= 1 or ((x - 45) / 22) ** 2 + ((y - 96) / 18) ** 2 <= 1 \
        or (x - 26) ** 2 + (y - 82) ** 2 <= 30 or (x - 64) ** 2 + (y - 82) ** 2 <= 30
for y in range(70, 136):
    for x in range(15, 76):
        if bodyfn(x, y): mask.add((x, y))
for (x, y) in mask: put(x, y, FUR)
for (x, y) in mask:      # 외곽선
    if any((x + dx, y + dy) not in mask for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))): put(x, y, OUT)
disc(26, 82, 3, 3, PINK); disc(64, 82, 3, 3, PINK)                        # 귀 안쪽
disc(45, 79, 9, 3, "#ffffff", lambda x, y: (x, y) in mask and y <= 80)   # 머리 위 눈
disc(45, 120, 14, 11, BELLY, lambda x, y: (x, y) in mask and y > 112)    # 배
for (x, y) in mask:                                                       # 등쪽 연갈색 무늬
    if y < 92 and abs(x - 45) > 13 and px[x, y] == hx(FUR): put(x, y, TAN)
# 눈(하이라이트), 볼, 코, 입
for ex in (37, 53):
    disc(ex, 95.5, 1.9, 2.6, "#2a1a14")
    put(ex - 1, 94, "#ffffff"); put(ex, 94, "#ffffff"); put(ex + 1, 97, "#8a6a5a")
for bx in (31, 59): disc(bx, 101, 3, 1.6, "#f7a6a6")
put(45, 99, PINK); put(44, 99, PINK)
put(43, 101, OUT); put(44, 102, OUT); put(46, 102, OUT); put(47, 101, OUT)
# 목도리(빨강+흰 줄), 늘어진 끝
for y in range(105, 111):
    for x in range(20, 71):
        if (x, y) in mask or y in (105, 110) and 20 < x < 70:
            put(x, y, "#ffffff" if (x // 3) % 3 == 0 else ("#b82830" if y == 110 else "#e0403f"))
for y in range(110, 127):
    for x in range(55, 62):
        put(x, y, "#ffffff" if (y // 3) % 3 == 0 else ("#b82830" if x == 61 else "#e0403f"))
for x in range(55, 62): put(x, 127, "#ffffff" if x % 2 else "#e0403f")    # 술
for y in range(104, 112): put(19, y, OUT); put(71, y, OUT)
# 앞발·뒷발
for cx in (38, 50):
    disc(cx, 114, 3, 2.2, "#ffd9c4")
for cx in (35, 55): disc(cx, 133, 4, 2, "#f7c6b8")
# 내리는 눈
for _ in range(120):
    x, y = rnd.randrange(W), rnd.randrange(H)
    if (x, y) in mask and rnd.random() < .7: continue
    put(x, y, "#ffffff")
    if rnd.random() < .25: put(x + 1, y, "#dfe6ff"); put(x, y + 1, "#dfe6ff")
import sys; img.resize((W * S, H * S), Image.NEAREST).save(sys.argv[1] if len(sys.argv) > 1 else "media/sample_pixel_hamdori.png")
