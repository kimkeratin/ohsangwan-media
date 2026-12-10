"""채널 프로필(800x800)·배너(2560x1440) — 직접 찍는 픽셀아트(12/10 감독 결정)."""
import sys, os, math, random
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.dirname(HERE))
import px
from critters import critter, KINDS, ALL
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.join(ROOT, "media/brand_pixel"); os.makedirs(OUT, exist_ok=True)
AMB, CORE = "#ffcf7a", "#fff2c4"


def canvas(w, h, s):
    px.W, px.H, px.S = w, h, s
    return px.Px()


def lamp_pillar(p, x, base, top):
    for y in range(0, top - 4):
        t = y / max(1, top - 4)
        for dx in range(-3, 4):
            if t * (1 - abs(dx) / 4) > px.BAYER[y % 4, (x + dx) % 4] * .9: p.dot(x + dx, y, CORE if dx == 0 and t > .4 else AMB)
    p.glow(x, top, 7, AMB, 1.2)
    p.rect(x - 1, top + 3, 2, base - top - 3, "#2b2b3d", outline="#14122a")
    p.poly([(x - 4, top + 3), (x + 4, top + 3), (x + 3, top - 3), (x - 3, top - 3)], "#ffd27a", outline="#14122a")
    p.ell(x, top, 2, 2, CORE, outline=None)


# ── 프로필: 원형으로 잘려도 보이게 가운데 토끼 + 돋보기 속 빛나는 별 ──
p = canvas(100, 100, 8)
p.vgrad(["#0b1030", "#1f2560", "#46397f"], 0, 100); p.stars(60, 70, 3)
p.glow(50, 50, 40, "#6a5acd", .6)
p.vgrad(["#eef3ff", "#c9d4f2"], 78, 100)
for k in range(3):                                  # 큰 토끼(2배 크기로 찍기 위해 직접 확대)
    pass
q = canvas(80, 80, 10)                              # 원형으로 잘려도 보이게: 큰 돋보기 안에 동물 얼굴들
q.vgrad(["#0b1030", "#1f2560", "#46397f"], 0, 80); q.stars(40, 80, 4)
q.glow(37, 36, 34, "#ffe680", .6)
q.line([(55, 55), (68, 69)], "#8a5a3a", 6, outline=px.OUT)           # 손잡이
q.ell(37, 36, 27, 27, "#e0c48a", outline=px.OUT, shade="#b89a60")     # 테
q.ell(37, 36, 24, 24, "#cfeaff", outline=px.OUT)
for (fx, fy, k) in [(29, 25, "bunny"), (45, 26, "cat"), (24, 41, "panda"), (37, 40, "hamster"), (50, 41, "fox"), (37, 53, "penguin")]:
    critter(q, fx, fy, k, full=False)
for (x, y) in [(22, 18), (23, 17), (21, 19), (24, 16)]: q.dot(x, y, "#ffffff")   # 유리 반짝임
q.snow(25, 5)
q.image().save(os.path.join(OUT, "profile_800.png"))

# ── 배너: 겨울밤 마을 파노라마 + 동물 다섯 + 채널 이름 ──
p = canvas(320, 180, 8)
p.vgrad(["#070b22", "#141a45", "#2e2f73", "#46397f"], 0, 140); p.stars(160, 110, 9)
p.ell(268, 26, 9, 9, "#fff4cf", outline=None); p.ell(264, 23, 9, 9, "#141a45", outline=None)
for x in range(320):
    h = 104 + 8 * math.sin(x * .05) + 4 * math.sin(x * .17)
    for y in range(int(h), 140): p.dot(x, y, "#e8eeff" if y < h + 2 else "#3a4580")
r = random.Random(3); x = -4
while x < 320:
    w = r.randint(12, 18); h = r.randint(10, 18); top = 140 - h
    p.rect(x, top, w, h, r.choice(["#2b2a4a", "#33305a"]), outline="#14122a")
    p.poly([(x - 1, top), (x + w // 2, top - 6), (x + w, top)], "#eef3ff", outline="#14122a")
    for wx in range(x + 2, x + w - 2, 4):
        if r.random() < .7: p.rect(wx, top + 4, 2, 3, r.choice([AMB, "#ffb35c"]), outline=None)
    x += w + r.randint(1, 5)
p.vgrad(["#eef3ff", "#c9d4f2"], 140, 180)
for lx in (40, 120, 200, 280): lamp_pillar(p, lx, 150, 120)
for i, k in enumerate(ALL):
    critter(p, 34 + i * 28, 138, k)
p.snow(220, 7)
img = p.image()
d = ImageDraw.Draw(img)
F = "/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc"
f1, f2 = ImageFont.truetype(F, 150, index=1), ImageFont.truetype(F, 64, index=1)
for s, f, y, c in (("오늘 상식 완료", f1, 470, (255, 255, 255)), ("몰라도 되는데, 들으면 재밌는 과학이야기", f2, 660, (255, 210, 63))):
    w = d.textlength(s, font=f); d.text((1280 - w / 2, y), s, font=f, fill=c, stroke_width=12, stroke_fill=(10, 12, 30))
img.save(os.path.join(OUT, "banner_2560x1440.png"))
# 안전 영역(1546x423) 확인용
chk = img.copy(); ImageDraw.Draw(chk).rectangle([507, 508, 2053, 931], outline=(255, 0, 0), width=6); chk.resize((1280, 720)).save(os.path.join(ROOT, "out/banner_check.png"))
