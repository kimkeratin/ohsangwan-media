"""2026-12-10 픽셀아트 시안: 빛기둥 4장 + 아기 심장 4장 (햄돌이 기준 스타일, 배경까지 전부 픽셀)."""
import sys, os, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from px import *

OUTDIR = sys.argv[1] if len(sys.argv) > 1 else "out/pxd"
os.makedirs(OUTDIR, exist_ok=True)
AMB, CORE = "#ffcf7a", "#fff2c4"


# ───────── 공통: 겨울밤 거리 ─────────
def night_street(p, lamps=(18, 45, 72), pillars=True, seed=1):
    p.vgrad(["#0b1030", "#141a45", "#1f2560", "#2e2f73", "#46397f"], 0, 128)
    p.stars(45, 70)
    p.ell(74, 18, 6, 6, "#fff4cf", outline=None); p.ell(71, 16, 6, 6, "#141a45", outline=None)
    r = random.Random(seed)
    for x in range(W):   # 먼 산
        h = 96 + 5 * math.sin(x * .09) + 2 * math.sin(x * .27)
        for y in range(int(h), 128): p.dot(x, y, "#5d6aa8" if y < h + 2 else "#2a3470")
    x = 0
    while x < W:       # 집들
        w = r.randint(11, 16); h = r.randint(12, 20); top = 126 - h
        p.rect(x, top, w, h + 4, r.choice(["#2b2a4a", "#33305a", "#262445"]), outline="#14122a")
        p.poly([(x - 1, top), (x + w // 2, top - 6), (x + w, top)], "#e8eeff", outline="#14122a")   # 눈 덮인 지붕
        for wx in range(x + 2, x + w - 3, 5):
            for wy in range(top + 3, top + h - 3, 6):
                if r.random() < .7: p.rect(wx, wy, 3, 3, r.choice(["#ffcf7a", "#ffb35c", "#ffe29a"]), outline=None)
        x += w + r.randint(0, 3)
    p.vgrad(["#eef3ff", "#c9d4f2"], 128, H)          # 눈 바닥
    for lx in lamps:
        if pillars:
            for y in range(6, 98):
                t = (y - 6) / 92.0
                for dx in range(-4, 5):
                    k = t * (1 - abs(dx) / 5) ** 1.3
                    if k > BAYER[y % 4, (lx + dx) % 4] * 0.9:
                        p.dot(lx + dx, y, CORE if abs(dx) <= 0 and t > .35 else AMB)
        p.glow(lx, 99, 9, AMB, 1.2)
        p.rect(lx - 1, 99, 2, 34, "#2b2b3d", outline="#14122a")
        p.poly([(lx - 4, 99), (lx + 4, 99), (lx + 2, 95), (lx - 2, 95)], "#2b2b3d", outline="#14122a")
        p.dot(lx, 99, CORE); p.dot(lx - 1, 99, CORE)


def person(p, x, y, look_up=True):
    """목도리 두른 꼬마 실루엣(관찰자)."""
    p.ell(x, y + 10, 5, 7, "#3d5a9e", shade="#2c4278")       # 패딩
    p.ell(x, y, 5, 5, "#f6d3b5", shade="#e2ae8c")             # 얼굴
    p.rect(x - 6, y - 6, 12, 4, "#e0403f", outline=OUT)        # 털모자
    p.ell(x, y - 7, 2, 2, "#ffffff")
    p.rect(x - 5, y + 4, 11, 2, "#ffcf3f", outline=None)       # 목도리
    p.dot(x - 2 + (1 if look_up else 0), y - 1, "#2a1a14"); p.dot(x + 2 + (1 if look_up else 0), y - 1, "#2a1a14")
    p.rect(x - 4, y + 17, 3, 3, "#3a2620", outline=None); p.rect(x + 1, y + 17, 3, 3, "#3a2620", outline=None)


def plate(p, cx, cy, half, tilt=0.0, glow=False):
    dx, dy = math.cos(math.radians(tilt)) * half, math.sin(math.radians(tilt)) * half
    if glow: p.glow(cx, cy + 1, half + 3, AMB, 1.0)
    p.line([(cx - dx, cy - dy), (cx + dx, cy + dy)], "#d8f2ff", w=2, outline="#3a5a8a")
    p.dot(cx - dx * .5, cy - dy * .5 - 1, "#ffffff")


def hexa(p, cx, cy, r, rot=0, glow=0.0):
    pts = [(cx + r * math.cos(math.radians(60 * k + rot)), cy + r * math.sin(math.radians(60 * k + rot))) for k in range(6)]
    if glow: p.glow(cx, cy, r * 1.6, AMB, glow)
    p.poly(pts, "#bfe8ff", outline="#3a5a8a", light="#ffffff", shade="#8cc4e8")
    inner = [(cx + r * .55 * math.cos(math.radians(60 * k + rot)), cy + r * .55 * math.sin(math.radians(60 * k + rot))) for k in range(6)]
    p.line(inner + [inner[0]], "#e8f8ff", 1)
    for k in range(3):
        a = math.radians(60 * k + rot)
        p.line([(cx - r * .9 * math.cos(a), cy - r * .9 * math.sin(a)), (cx + r * .9 * math.cos(a), cy + r * .9 * math.sin(a))], "#e8f8ff", 1)


# L1 — 훅: 가로등 위로 솟은 빛기둥
p = Px(); night_street(p)
person(p, 30, 136)
p.snow(120, 3)
im = p.image(); text(im, "가로등 빛기둥,", 330, 104); text(im, "빛은 위로 안 간다?", 460, 104, "#ffd23f")
caption(im, "사실 빛은 위로 한 줄기도 안 나가요", True); im.save(f"{OUTDIR}/L1.png")

# L2 — 정체: 납작한 육각형 얼음 결정
p = Px(); p.vgrad(["#0e1438", "#1c2560", "#2a2f70"], 0, H)
r = random.Random(7)
for _ in range(30):   # 멀리 흐린 불빛(보케)
    p.glow(r.randrange(W), r.randrange(H), r.randint(3, 6), r.choice([AMB, "#9fd0ff"]), .7)
hexa(p, 45, 70, 20, rot=8, glow=1.0)
for (x, y, s, rot) in [(16, 30, 8, 20), (76, 40, 7, 0), (20, 112, 9, 35), (72, 116, 10, 12), (60, 18, 5, 40), (12, 76, 5, 10), (82, 84, 5, 25)]:
    hexa(p, x, y, s, rot)
plate(p, 40, 138, 7, 0); plate(p, 66, 146, 6, 4)
p.snow(70, 9)
im = p.image(); caption(im, "정체는 납작한 육각형 얼음 결정", True); im.save(f"{OUTDIR}/L2.png")

# L3 — 원리: 수평으로 누운 결정 아랫면 = 작은 거울
p = Px(); night_street(p, lamps=(76,), pillars=False, seed=4)
eye = (22, 124)
person(p, 22, 126)
lamp = (76, 99)
for k, py in enumerate((30, 44, 58, 72)):
    px_ = 49
    a1 = math.atan2(lamp[1] - py, lamp[0] - px_); a2 = math.atan2(eye[1] - py, eye[0] - px_)
    tilt = math.degrees((a1 + a2) / 2) - 90
    for (x0, y0, x1, y1) in ((lamp[0], lamp[1], px_, py), (px_, py, eye[0] + 1, eye[1])):
        n = int(math.hypot(x1 - x0, y1 - y0))
        for i in range(0, n, 2): p.dot(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n, AMB)
    plate(p, px_, py, 6, tilt, glow=True)
p.snow(60, 11)
im = p.image(); caption(im, "결정 아랫면이 작은 거울이 되어", False); im.save(f"{OUTDIR}/L3.png")

# L4 — 끝: 다시 거리, 댓글 질문
p = Px(); night_street(p, seed=1)
person(p, 30, 136)
p.snow(140, 21)
im = p.image(); text(im, "빛기둥, 직접 본 적 있나요?", 300, 76); text(im, "댓글로 알려 주세요", 400, 62, "#ffd23f")
caption(im, "하늘이 영하로 한참 내려갔다는 뜻이에요", True); im.save(f"{OUTDIR}/L4.png")


# ───────── 아기 심장 ─────────
SK, SKD, PINK = "#f8d6bc", "#e8b294", "#f4a3b4"


def heart_icon(p, cx, cy, col="#ff4a5a", glow=True):
    if glow: p.glow(cx, cy, 8, "#ff6a7a", 1.2)
    p.poly([(cx, cy + 4), (cx - 4, cy), (cx - 4, cy - 2), (cx - 2, cy - 4), (cx, cy - 2), (cx + 2, cy - 4), (cx + 4, cy - 2), (cx + 4, cy)], col, outline="#7a1020")
    p.dot(cx - 2, cy - 2, "#ffd0d6")


# B1 — 훅: 첫 숨, 응애
p = Px(); p.vgrad(["#3a2a4a", "#5a3a58", "#7a4a5e"], 0, 110)
p.rect(8, 14, 34, 40, "#1b2050", outline="#2a1a22")                  # 창문(밖은 눈 오는 밤)
for x in range(9, 41):
    for y in range(15, 53):
        if random.Random(x * 99 + y).random() < .06: p.dot(x, y, "#ffffff")
p.line([(25, 14), (25, 53)], "#c9a27a", 2, outline=None); p.line([(8, 34), (41, 34)], "#c9a27a", 2, outline=None)
p.glow(70, 30, 18, "#ffcf7a", 1.0); p.ell(70, 24, 6, 4, "#ffe6a8", outline="#7a5a3a")  # 스탠드 조명
p.vgrad(["#d9b48a", "#b98e66"], 110, H)                                # 바닥
p.rect(10, 96, 70, 44, "#f4e8d8", outline=OUT, shade="#d8c8b0")       # 아기 침대 매트
p.ell(45, 108, 24, 16, "#bfe3ff", shade="#93c3ec", light="#e6f4ff")   # 포대기
for x in range(26, 64, 6): p.line([(x, 96), (x + 3, 122)], "#ffffff", 1)
p.ell(45, 88, 12, 11, SK, shade=SKD)                                   # 얼굴
p.ell(45, 80, 11, 5, "#bfe3ff", outline=OUT)                           # 모자
p.line([(39, 86), (42, 87)], "#5a3a2a", 1); p.line([(48, 87), (51, 86)], "#5a3a2a", 1)   # 감은 눈
p.ell(45, 93, 3, 2, "#c9414f", outline=OUT)                            # 응애 입
p.ell(37, 91, 2, 1, "#ff9aa0", outline=None); p.ell(53, 91, 2, 1, "#ff9aa0", outline=None)
heart_icon(p, 45, 108)
for i, (x, y) in enumerate([(60, 78), (66, 72), (71, 64)]):            # 첫 숨 입김
    p.ell(x, y, 2 + i, 2 + i, "#ffffff", outline="#c8d0e0")
im = p.image(); text(im, "아기 심장은", 300, 104); text(im, "첫 숨에 바뀐다", 430, 104, "#ffd23f")
caption(im, "첫 숨을 쉬는 순간, 피가 다니는 길이 바뀌어요", True); im.save(f"{OUTDIR}/B1.png")

# B2 — 배 속: 탯줄로 산소
p = Px(); p.vgrad(["#4a1426", "#7a2238", "#5a1a2e"], 0, H)
p.ell(45, 84, 42, 48, "#c94f63", outline="#5a1426")                    # 자궁(둥근 방)
p.ell(45, 84, 38, 44, "#e8798a", outline=None)
for _ in range(60):
    x, y = random.randrange(10, 80), random.randrange(42, 128)
    if (x - 45) ** 2 / 38 ** 2 + (y - 84) ** 2 / 44 ** 2 < 1: p.dot(x, y, "#f4a3b4")
p.ell(20, 50, 11, 8, "#8a2034", outline="#4a0f1c", shade="#6a1828")   # 태반
p.ell(52, 74, 12, 11, SK, shade=SKD, light="#ffeede")                  # 아기 머리
p.ell(52, 96, 13, 15, SK, shade=SKD)                                   # 몸(웅크림)
p.ell(44, 100, 6, 9, SK, shade=SKD)                                    # 다리
p.ell(60, 88, 4, 6, SK, shade=SKD)                                     # 팔
p.line([(46, 74), (48, 74)], "#5a3a2a", 1); p.line([(55, 74), (57, 74)], "#5a3a2a", 1)
p.ell(46, 78, 2, 1, "#ff9aa0", outline=None)
cord = [(27, 54), (30, 66), (24, 76), (30, 86), (40, 92), (46, 96)]
p.line(cord, "#d98aa0", 3, outline="#7a3048")
for i, (x, y) in enumerate(cord[1:-1]):
    p.ell(x + 3, y - 2, 2, 2, "#ff5a6a", outline="#7a1020"); p.dot(x + 2, y - 3, "#ffd0d6")
p.ell(70, 112, 6, 5, "#a8d0f0", outline="#3a5a8a")                     # 물 찬 폐(쉬는 중)
p.ell(80, 112, 6, 5, "#a8d0f0", outline="#3a5a8a")
for x in (68, 72, 79, 82): p.dot(x, 111, "#ffffff")
im = p.image(); caption(im, "배 속에선 탯줄로 산소를 받아요", False); im.save(f"{OUTDIR}/B2.png")


def heart_house(p, door_open=True, ductus=True, walkers=True, shut_fx=False):
    p.vgrad(["#3a1426", "#5a1c34", "#3a1426"], 0, H)
    r = random.Random(2)
    for _ in range(40): p.glow(r.randrange(W), r.randrange(H), r.randint(3, 6), "#ff7a8a", .5)
    # 큰 관(위): 폐동맥(파랑)·대동맥(빨강), 지름길(보라)
    p.rect(26, 22, 8, 26, "#5b8cff", outline="#1a2a5a", shade="#3a64c8")
    p.rect(56, 14, 8, 34, "#ff5a5a", outline="#5a1020", shade="#c83a3a")
    p.rect(34, 14, 30, 8, "#ff5a5a", outline="#5a1020", shade="#c83a3a")
    p.rect(6, 24, 22, 6, "#5b8cff", outline="#1a2a5a"); p.ell(6, 27, 5, 7, "#a8d0f0", outline="#3a5a8a")   # 폐로 가는 길
    if ductus: p.line([(34, 30), (44, 24), (56, 20)], "#b07cff", 4, outline="#3a1a6a")
    # 네 방(2x2 집)
    p.rect(10, 48, 34, 34, "#2f3c78", outline="#1a1a3a", shade="#26305f")   # 우심방
    p.rect(46, 48, 34, 34, "#7a2a3a", outline="#3a0f18", shade="#621f2e")   # 좌심방
    p.rect(10, 84, 34, 40, "#2f3c78", outline="#1a1a3a", shade="#26305f")   # 우심실
    p.rect(46, 84, 34, 40, "#7a2a3a", outline="#3a0f18", shade="#621f2e")   # 좌심실
    for x, y, c in [(27, 64, "#8fb0ff"), (63, 64, "#ff9aa0"), (27, 104, "#8fb0ff"), (63, 104, "#ff9aa0")]:
        p.rect(x - 6, y - 1, 12, 2, c, outline=None)                        # 방 표시 줄(이름은 자막으로)
    # 벽의 작은 문(난원공)
    p.rect(43, 56, 4, 18, "#b98e66", outline=OUT)
    if door_open:
        p.glow(45, 65, 8, "#ffcf7a", 1.2)
        p.poly([(47, 56), (53, 53), (53, 77), (47, 74)], "#e0a860", outline=OUT, shade="#b0803c")
        p.dot(51, 66, "#ffe6a8")
    else:
        p.rect(43, 56, 4, 18, "#e0a860", outline=OUT); p.dot(45, 65, "#ffe6a8")
    if walkers:
        for i, (x, y) in enumerate([(22, 66), (32, 64), (40, 66), (52, 64), (60, 66)]):
            p.ell(x, y, 3, 2, "#ff5a6a", outline="#7a1020"); p.dot(x - 1, y - 1, "#ffd0d6")
    if shut_fx:
        for k in range(8):
            a = math.radians(45 * k)
            p.line([(45 + 7 * math.cos(a), 65 + 7 * math.sin(a)), (45 + 11 * math.cos(a), 65 + 11 * math.sin(a))], "#ffe680", 1)


# B3 — 원리: 작은 문(난원공)과 지름길(동맥관)
p = Px(); heart_house(p, door_open=True)
im = p.image(); caption(im, "난원공이라는 작은 문으로 폐를 건너뛰죠", True); im.save(f"{OUTDIR}/B3.png")

# B4 — 첫 숨: 문이 탁 닫힘
p = Px(); heart_house(p, door_open=False, ductus=False, walkers=False, shut_fx=True)
for i, (x, y) in enumerate([(14, 12), (8, 6)]): p.ell(x, y, 3 + i, 3 + i, "#ffffff", outline="#c8d0e0")
im = p.image(); text(im, "탁!", 560, 150, "#ffd23f", 16); caption(im, "왼쪽 압력이 세져서 문이 탁 닫혀요", True); im.save(f"{OUTDIR}/B4.png")
