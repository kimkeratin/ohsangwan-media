"""2026-12-10 빛기둥 — Claude가 직접 찍은 픽셀아트 10장 + 표지, 무음 영상(감독 요청: 챗지피티판과 비교용)."""
import sys, os, json, math, random
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.dirname(HERE)); sys.path.insert(0, HERE)
_argv = sys.argv; sys.argv = [_argv[0], os.path.join(ROOT, "out/pxd")]
import pixel_drafts_20261210 as PD          # night_street, person, plate, hexa 재사용
sys.argv = _argv
from px import *
from img_render import Ep
from critters import critter, pick
KIND = pick('20261210_light_pillar')
PD.person = lambda p, x, y, look_up=True: critter(p, x, y - 1, KIND)
import light_pillar as L

D = os.path.join(ROOT, "media/20261210_pillar_mypx"); os.makedirs(D, exist_ok=True)
AMB, CORE = PD.AMB, PD.CORE


def sky(p, seed=5):
    p.vgrad(["#0b1030", "#141a45", "#1f2560", "#2e2f73", "#46397f"], 0, 130); p.stars(55, 110, seed)


def big_lamp(p, x, base, top, head=6, pillar=True, ptop=4):
    if pillar:
        for y in range(ptop, top - head):
            t = (y - ptop) / max(1, top - head - ptop)
            for dx in range(-6, 7):
                k = t * (1 - abs(dx) / 7) ** 1.2
                if k > BAYER[y % 4, (x + dx) % 4] * 0.85: p.dot(x + dx, y, CORE if abs(dx) <= 1 and t > .3 else AMB)
    p.glow(x, top, head * 3, AMB, 1.3)
    p.rect(x - 2, top + head, 4, base - top - head, "#2b2b3d", outline="#14122a", light="#4a4a66")
    p.poly([(x - head - 2, top + head), (x + head + 2, top + head), (x + head, top - head), (x - head, top - head)], "#ffd27a", outline="#14122a")
    p.ell(x, top, head - 2, head - 1, CORE, outline=None)
    p.poly([(x - head - 3, top - head), (x + head + 3, top - head), (x, top - head - 6)], "#2b2b3d", outline="#14122a")
    p.line([(x - head - 2, top - head - 1), (x + head + 2, top - head - 1)], "#e8eeff", 1)   # 모자 위 눈


def ground(p, y0=128):
    p.vgrad(["#eef3ff", "#c9d4f2"], y0, H)
    r = random.Random(y0)
    for x in range(W):
        if r.random() < .3: p.dot(x, y0, "#ffffff")


def houses(p, y=128, seed=2, dark=False):
    r = random.Random(seed); x = -3
    while x < W:
        w = r.randint(10, 15); h = r.randint(8, 14); top = y - h
        p.rect(x, top, w, h, "#1c1b38" if dark else "#2b2a4a", outline="#14122a")
        p.poly([(x - 1, top), (x + w // 2, top - 5), (x + w, top)], "#e8eeff", outline="#14122a")
        for wx in range(x + 2, x + w - 2, 4):
            if r.random() < .6: p.rect(wx, top + 3, 2, 2, "#ffcf7a", outline=None)
        x += w + r.randint(2, 8)


imgs = []
# s01 — 거리, 빛기둥 셋
p = Px(); PD.night_street(p); PD.person(p, 30, 136); p.snow(120, 3); imgs.append(p)

# s02 — 가로등 하나를 올려다봄
p = Px(); sky(p, 8); houses(p, 132, 5, dark=True); ground(p, 132)
big_lamp(p, 50, 150, 70, head=7, ptop=2)
PD.person(p, 22, 138); p.snow(110, 4); imgs.append(p)

# s03 — 육각형 얼음 결정 클로즈업
p = Px(); p.vgrad(["#0e1438", "#1c2560", "#2a2f70"], 0, H)
r = random.Random(7)
for _ in range(30): p.glow(r.randrange(W), r.randrange(H), r.randint(3, 6), r.choice([AMB, "#9fd0ff"]), .7)
PD.hexa(p, 45, 78, 22, rot=8, glow=1.0)
for (x, y, s, rot) in [(16, 32, 8, 20), (76, 42, 7, 0), (18, 120, 9, 35), (72, 124, 10, 12), (58, 16, 5, 40), (10, 80, 5, 10), (82, 92, 5, 25)]:
    PD.hexa(p, x, y, s, rot)
p.snow(70, 9); imgs.append(p)

# s04 — 아주 추운 밤: 서리 나무, 고드름, 울타리
p = Px(); p.vgrad(["#060b24", "#0f1a44", "#1a2a62"], 0, 130); p.stars(70, 120, 12)
ground(p, 130)
p.rect(-2, 70, 30, 60, "#3a3046", outline="#14122a", light="#4a4058")        # 헛간 벽
p.poly([(-4, 72), (34, 72), (30, 62), (-4, 62)], "#eef3ff", outline="#14122a")  # 눈 지붕
for x in range(0, 32, 3):
    p.line([(x, 73), (x, 73 + 3 + (x * 7) % 6)], "#9fd8ff", 1)               # 고드름
for bx, by in [(60, 40), (72, 30), (50, 55)]:                                # 서리 나뭇가지
    for k in range(5):
        a = math.radians(200 + k * 25)
        p.line([(bx, by), (bx + 16 * math.cos(a), by + 16 * math.sin(a))], "#dfe9ff", 1, outline=None)
p.line([(90, 20), (60, 40), (50, 55), (40, 60)], "#5a4a5a", 2, outline=None)
for x in range(30, 90, 12): p.rect(x, 118, 3, 14, "#5a4030", outline="#2a1a10"); p.dot(x + 1, 117, "#ffffff")
p.rect(30, 122, 60, 2, "#5a4030", outline="#2a1a10")
p.rect(74, 108, 8, 6, "#2b2a4a", outline="#14122a"); p.rect(77, 110, 2, 2, "#ffcf7a", outline=None)
r = random.Random(3)
for _ in range(14):
    x, y = r.randrange(36, 88), r.randrange(60, 110); p.dot(x, y, "#ffffff"); p.dot(x - 1, y, "#bfe8ff"); p.dot(x + 1, y, "#bfe8ff"); p.dot(x, y - 1, "#bfe8ff"); p.dot(x, y + 1, "#bfe8ff")
PD.person(p, 16, 136); p.snow(60, 13); imgs.append(p)

# s05 — 눕듯이 떨어지는 판 결정들
p = Px(); p.vgrad(["#0b1030", "#18245a", "#27306e"], 0, H)
p.glow(45, 150, 22, AMB, 1.0)
r = random.Random(5)
for _ in range(26):
    PD.plate(p, r.randint(8, 82), r.randint(20, 135), r.randint(3, 6), r.uniform(-12, 12))
p.snow(50, 6); imgs.append(p)

# s06 — 가로등 위 큰 결정, 아랫면이 거울처럼 빛을 반사
p = Px(); sky(p, 14); houses(p, 134, 8, dark=True); ground(p, 134)
big_lamp(p, 45, 150, 96, head=6, pillar=False)
hx_ = [(45 + 34 * math.cos(math.radians(60 * k)), 52 + 12 * math.sin(math.radians(60 * k))) for k in range(6)]
p.glow(45, 56, 26, AMB, 1.2)
p.poly(hx_, "#9fc8f0", outline="#e8f4ff", light="#e6f6ff", shade="#6f9cd0")
p.poly([(45 + 20 * math.cos(math.radians(60 * k)), 54 + 7 * math.sin(math.radians(60 * k))) for k in range(6)], "#ffcf7a", outline=None)
p.ell(45, 55, 5, 2, CORE, outline=None)
PD.person(p, 18, 138); p.snow(80, 15); imgs.append(p)

# s07 — 높이가 다른 결정 → 내 눈(빛줄기)
p = Px(); PD.night_street(p, lamps=(76,), pillars=False, seed=4); PD.person(p, 22, 126)
lamp, eye = (76, 99), (22, 124)
for k, py in enumerate((30, 44, 58, 72)):
    a1 = math.atan2(lamp[1] - py, lamp[0] - 49); a2 = math.atan2(eye[1] - py, eye[0] - 49)
    for (x0, y0, x1, y1) in ((lamp[0], lamp[1], 49, py), (49, py, eye[0] + 1, eye[1])):
        n = int(math.hypot(x1 - x0, y1 - y0))
        for i in range(0, n, 2): p.dot(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n, AMB)
    PD.plate(p, 49, py, 6, math.degrees((a1 + a2) / 2) - 90, glow=True)
p.snow(60, 11); imgs.append(p)

# s08 — 반짝임이 위아래로 이어져 기둥
p = Px(); sky(p, 21); houses(p, 134, 9, dark=True); ground(p, 134)
big_lamp(p, 45, 150, 104, head=6, pillar=True, ptop=10)
for y in range(14, 92, 6):
    PD.plate(p, 45 + random.Random(y).randint(-3, 3), y, 3, random.Random(y + 1).uniform(-8, 8))
PD.person(p, 16, 138); p.snow(70, 22); imgs.append(p)

# s09 — 넓은 풍경: 나 · 중간의 결정 · 먼 가로등
p = Px(); sky(p, 30)
for x in range(W):
    h = 92 + 10 * math.sin(x * .07) + 4 * math.sin(x * .23)
    for y in range(int(h), 120): p.dot(x, y, "#e8eeff" if y < h + 3 else "#3a4580")
houses(p, 122, 11, dark=True); ground(p, 122)
big_lamp(p, 76, 132, 112, head=3, pillar=True, ptop=8)
r = random.Random(4)
for _ in range(40):
    x, y = r.gauss(48, 7), r.uniform(70, 112); p.dot(x, y, r.choice(["#ffe6a8", "#ffffff", AMB]))
PD.person(p, 14, 130); p.snow(60, 31); imgs.append(p)

# s10 — 다시 거리, 웃는 아이 + 입김
p = Px(); PD.night_street(p, seed=1); PD.person(p, 34, 134)
for i, (x, y) in enumerate([(41, 132), (45, 129), (49, 125)]): p.ell(x, y, 1 + i * .6, 1 + i * .6, "#ffffff", outline="#c8d0e0")
p.snow(140, 21); imgs.append(p)

# 표지 — 가로등 하나 + 강한 빛기둥
p = Px(); p.vgrad(["#05081c", "#0b1030", "#141a45"], 0, 140); p.stars(50, 120, 41); ground(p, 140)
big_lamp(p, 45, 160, 92, head=9, ptop=0); p.snow(60, 40); cover = p

paths = []
for k, im in enumerate(imgs, 1):
    path = os.path.join(D, f"s{k:02d}.png"); im.image().save(path); paths.append(path)
cover.image().save(os.path.join(D, "cover.png"))

CAPS = [c.replace("~~", "**") for c in L.CAPS]
T = json.load(open(os.path.join(ROOT, "work/t_pillar.json")))
CAMS = [[(1.0, 540, 960), (1.3, 420, 900)], [(1.0, 540, 960), (1.3, 600, 700)], [(1.0, 540, 960), (1.35, 540, 940)],
        [(1.0, 540, 960), (1.3, 560, 800)], [(1.0, 540, 960), (1.3, 540, 900)], [(1.0, 540, 960), (1.4, 540, 700)],
        [(1.0, 540, 960), (1.12, 520, 1000)], [(1.0, 540, 960), (1.3, 540, 700)], [(1.0, 540, 960), (1.3, 540, 1200)],
        [(1.0, 540, 960), (1.25, 420, 1300)]]

import light_pillar_px as LPX   # 썸네일 규격 함수 재사용은 하지 않고 같은 방식으로 직접 만든다
from img_render import load, rich_line, font, W as IW, H as IH
from PIL import Image, ImageDraw
import numpy as np
THUMB = os.path.join(D, "thumb.png")
im = Image.fromarray(load(os.path.join(D, "cover.png"))).convert("RGBA")
g = np.zeros((IH, IW, 4), np.uint8)
for y in range(620): g[y, :, 3] = int(150 * (1 - y / 620))
im = Image.alpha_composite(im, Image.fromarray(g, "RGBA")); d = ImageDraw.Draw(im)
rich_line(d, "가로등 빛이", IW / 2, 210, 120, stroke=16); rich_line(d, "**하늘로** 솟는다?", IW / 2, 340, 130, stroke=16)
d.rounded_rectangle([300, 1640, 780, 1750], radius=55, fill=(255, 181, 71)); f = font(66)
d.text((540 - d.textlength("얼음 거울", font=f) / 2, 1655), "얼음 거울", font=f, fill=(255, 255, 255))
im.convert("RGB").save(THUMB)

ep = Ep(paths, CAPS, T, CAMS, ["가로등 빛기둥,", "빛은 **위로 안 간다?**"], end_q=["빛기둥, 직접 본 적 있나요?", "댓글로 알려 주세요"],
        hook_img=THUMB, pixel=True)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "render":
        print(json.dumps(ep.render(os.path.join(ROOT, "out/light_pillar_mypx.mp4"))))
