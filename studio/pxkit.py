"""재제작용 픽셀 소품 모음(px 캔버스 90x160)."""
import math, random
from px import *

AMB, CORE = "#ffcf7a", "#fff2c4"


def day_sky(p, y1=None): p.vgrad(["#4aa8f0", "#7cc4f8", "#b8e2ff", "#e6f6ff"], 0, H if y1 is None else y1)
def night_sky(p, y1=None, seed=5): p.vgrad(["#070b22", "#141a45", "#2e2f73", "#46397f"], 0, H if y1 is None else y1); p.stars(70, 130, seed)
def space(p, seed=5): p.vgrad(["#05050f", "#0c0a24", "#1a1240"], 0, H); p.stars(110, 160, seed)
def sea(p, y0=0, seed=1):
    p.vgrad(["#3fb0e8", "#1f7fc0", "#0f4f8a", "#08305a"], y0, H)
    r = random.Random(seed)
    for _ in range(40): p.dot(r.randrange(W), r.randrange(y0, H), "#9fdcff")
    for _ in range(12):
        x, y = r.randrange(W), r.randrange(y0 + 20, H); p.ell(x, y, 1, 1, "#cfefff", outline="#5fa8d8")


def hills(p, y=118, seed=1, c=("#6cc24a", "#4ea83a", "#3f8f30")):
    for x in range(W):
        h = y + 4 * math.sin(x * .08 + seed) + 2 * math.sin(x * .21)
        for yy in range(int(h), H): p.dot(x, yy, c[0] if yy < h + 3 else (c[1] if yy < h + 14 else c[2]))


def snow_ground(p, y0=128): p.vgrad(["#eef3ff", "#c9d4f2"], y0, H)


def sun(p, x, y, r, flames=True):
    p.glow(x, y, r * 2.2, "#ffb347", 1.3)
    if flames:
        for k in range(16):
            a = math.radians(22.5 * k)
            p.line([(x + r * math.cos(a), y + r * math.sin(a)), (x + (r + 4 + (k % 2) * 3) * math.cos(a), y + (r + 4 + (k % 2) * 3) * math.sin(a))], "#ffcf3f", 2, outline=None)
    p.ell(x, y, r, r, "#ffb020", outline="#c85a10", shade="#f08a20", light="#fff2a8")
    p.ell(x - r * .3, y - r * .3, r * .35, r * .3, "#fff2a8", outline=None)


def arrow(p, x0, y0, x1, y1, col="#ffcf3f", w=2):
    p.line([(x0, y0), (x1, y1)], col, w, outline=OUT)
    a = math.atan2(y1 - y0, x1 - x0)
    p.poly([(x1 + 4 * math.cos(a), y1 + 4 * math.sin(a)), (x1 + 3 * math.cos(a + 2.3), y1 + 3 * math.sin(a + 2.3)), (x1 + 3 * math.cos(a - 2.3), y1 + 3 * math.sin(a - 2.3))], col, outline=OUT)


def star5(p, x, y, r, col="#ffd84a"):
    pts = [(x + (r if k % 2 == 0 else r * .45) * math.cos(math.radians(-90 + 36 * k)), y + (r if k % 2 == 0 else r * .45) * math.sin(math.radians(-90 + 36 * k))) for k in range(10)]
    p.poly(pts, col, outline="#7a5a10")


def sparkle(p, x, y, r=3, col="#ffffff"):
    p.line([(x - r, y), (x + r, y)], col, 1, outline=None); p.line([(x, y - r), (x, y + r)], col, 1, outline=None)


def rock(p, x, y, r, seed=3, col="#5a5060", sh="#3a3442"):
    rr = random.Random(seed)
    pts = [(x + r * rr.uniform(.75, 1.1) * math.cos(2 * math.pi * k / 11), y + r * rr.uniform(.7, 1.05) * math.sin(2 * math.pi * k / 11)) for k in range(11)]
    p.poly(pts, col, outline=OUT, shade=sh, light="#7a7084")


def earth(p, x, y, r):
    p.ell(x, y, r, r, "#3a7fd0", outline="#1a3a6a", shade="#2a5fa8")
    p.ell(x - r * .3, y - r * .2, r * .4, r * .3, "#4fae5a", outline=None); p.ell(x + r * .35, y + r * .3, r * .3, r * .25, "#4fae5a", outline=None)


def hourglass(p, x, y, top_sand=.5):
    p.rect(x - 9, y - 16, 18, 2, "#8a5a3a", outline=OUT); p.rect(x - 9, y + 14, 18, 2, "#8a5a3a", outline=OUT)
    p.poly([(x - 7, y - 14), (x + 7, y - 14), (x, y)], "#dff2ff", outline=OUT); p.poly([(x - 7, y + 14), (x + 7, y + 14), (x, y)], "#dff2ff", outline=OUT)
    h = int(12 * top_sand)
    p.poly([(x - h * .55, y - h), (x + h * .55, y - h), (x, y - 1)], "#ffcf6a", outline=None)
    p.poly([(x - 6, y + 13), (x + 6, y + 13), (x, y + 13 - (12 - h))], "#ffcf6a", outline=None)


def spider(p, x, y, s=1.0, tiptoe=False):
    """귀여운 거미(동그란 몸, 큰 눈)."""
    for k, side in ((0, -1), (1, -1), (2, -1), (3, -1), (0, 1), (1, 1), (2, 1), (3, 1)):
        a = math.radians(200 + k * 18) if side < 0 else math.radians(-20 - k * 18)
        kx, ky = x + side * 5 * s, y + (k - 1.5) * 1.5 * s
        fx, fy = kx + side * 6 * s, ky + (5 if not tiptoe else 7) * s
        p.line([(x, y), (kx, ky - 2 * s), (fx, fy)], "#2a2230", 1, outline=None)
    p.ell(x, y + (-2 if tiptoe else 0) * s, 4.5 * s, 4 * s, "#3a3044", outline=OUT, light="#5a5066")
    p.ell(x, y - 4 * s, 3.2 * s, 2.8 * s, "#4a4054", outline=OUT)
    for dx in (-1.2, 1.2):
        p.ell(x + dx * s, y - 4.5 * s, 1.1 * s, 1.1 * s, "#ffffff", outline=None); p.dot(x + dx * s, y - 4.5 * s, "#1a1220")


def silk(p, x, y, n=5, length=40, col="#e8f4ff"):
    for k in range(n):
        dx = (k - n // 2) * 3
        p.line([(x, y), (x + dx * 2, y - length), (x + dx * 3, y - length - 8)], col, 1, outline=None)


def ship(p, x, y):
    p.poly([(x - 18, y), (x + 18, y), (x + 13, y + 7), (x - 13, y + 7)], "#8a5a3a", outline=OUT, shade="#6a4228")
    p.line([(x, y), (x, y - 32)], "#5a3a2a", 2, outline=None); p.line([(x - 10, y - 4), (x - 10, y - 24)], "#5a3a2a", 1, outline=None)
    p.poly([(x + 1, y - 30), (x + 15, y - 8), (x + 1, y - 6)], "#f4ecd8", outline=OUT, shade="#d8cca8")
    p.poly([(x - 9, y - 22), (x - 1, y - 8), (x - 9, y - 6)], "#f4ecd8", outline=OUT)


def bolt(p, x, y, s=1.0, col="#ffe066"):
    p.poly([(x, y), (x + 5 * s, y), (x + 1 * s, y + 7 * s), (x + 5 * s, y + 7 * s), (x - 3 * s, y + 18 * s), (x, y + 9 * s), (x - 4 * s, y + 9 * s)], col, outline=OUT)


def seahorse(p, x, y, s=1.0, col="#ffb35c", sh="#d9843a", belly=1.0, flip=False):
    """귀여운 해마(옆모습, S자 몸, 가는 주둥이, 말린 꼬리). belly>1이면 배가 볼록."""
    f = -1 if flip else 1
    X = lambda dx: x + f * dx * s
    p.poly([(X(-2), y - 13 * s), (X(1), y - 16 * s), (X(3), y - 13 * s)], sh, outline=OUT)            # 머리 위 왕관
    p.ell(x, y - 9 * s, 4 * s, 4 * s, col, outline=OUT, shade=sh)                                     # 머리
    p.rect(min(X(3), X(10)), y - 9.5 * s, abs(X(10) - X(3)) + 1, max(1, 2 * s), col, outline=OUT)     # 가는 주둥이
    p.ell(X(1), y + 1 * s, 3.5 * s, 6 * s, col, outline=OUT, shade=sh)                                # 몸통
    if belly > 1.05: p.ell(X(3.5), y + 3 * s, 2.5 * belly * s, 4.5 * s, col, outline=OUT, shade=sh)  # 볼록한 배(육아낭)
    for k in range(4): p.line([(X(-2), y + (-3 + 2.5 * k) * s), (X(3), y + (-3 + 2.5 * k) * s)], sh, 1, outline=None)   # 마디
    pts = [(X(0), y + 6 * s), (X(-1), y + 11 * s), (X(1), y + 15 * s), (X(4), y + 15 * s), (X(5), y + 12 * s), (X(3), y + 11 * s)]
    p.line(pts, col, max(1, int(2 * s)), outline=OUT)                                                  # 말린 꼬리
    p.ell(X(-3.5), y - 1 * s, 1.5 * s, 3 * s, "#ffe0b0", outline=OUT)                                  # 등지느러미
    p.dot(X(1), y - 10 * s, "#2a1a14"); p.dot(X(1.6), y - 10.6 * s, "#ffffff")
    p.dot(X(-1), y - 7.5 * s, "#ff9aa0")


def bubbles(p, n=12, seed=1, y0=0, y1=None):
    r = random.Random(seed)
    for _ in range(n): x, y = r.randrange(W), r.randrange(y0, H if y1 is None else y1); p.ell(x, y, 1, 1, "#cfefff", outline="#5fa8d8")


def frog(p, x, y, s=1.0, col="#7ac85a", sh="#5aa83a", frozen=0.0):
    if frozen > 0: col, sh = ("#9fd0d8", "#7ab0c0") if frozen > .5 else (col, sh)
    p.ell(x, y + 3 * s, 9 * s, 6 * s, col, outline=OUT, shade=sh)
    for dx in (-5, 5): p.ell(x + dx * s, y - 3 * s, 3 * s, 3 * s, col, outline=OUT); p.ell(x + dx * s, y - 3 * s, 1.5 * s, 1.5 * s, "#ffffff", outline=None); p.dot(x + dx * s, y - 3 * s, "#1a1a1a")
    p.line([(x - 4 * s, y + 3 * s), (x + 4 * s, y + 3 * s)], OUT, 1, outline=None)
    for dx in (-8, 8): p.ell(x + dx * s, y + 8 * s, 3 * s, 1.5 * s, col, outline=OUT)
    p.dot(x - 6 * s, y + 2 * s, "#ff9aa0"); p.dot(x + 6 * s, y + 2 * s, "#ff9aa0")


def heart(p, x, y, s=1.0, col="#ff5a6a"):
    p.poly([(x, y + 5 * s), (x - 5 * s, y), (x - 5 * s, y - 2 * s), (x - 3 * s, y - 4 * s), (x, y - 2 * s), (x + 3 * s, y - 4 * s), (x + 5 * s, y - 2 * s), (x + 5 * s, y)], col, outline=OUT)


def reindeer(p, x, y, s=1.0, eye="#5fd8ff", glow=True, col="#8a5a3a", sh="#6a4228"):
    """귀여운 순록 옆모습(머리 왼쪽)."""
    p.ell(x + 8 * s, y + 6 * s, 11 * s, 7 * s, col, outline=OUT, shade=sh)                       # 몸
    for dx in (0, 5, 12, 17): p.rect(x + dx * s, y + 11 * s, max(1, 2 * s), 8 * s, sh, outline=OUT)   # 다리
    p.ell(x + 2 * s, y + 9 * s, 4 * s, 2.5 * s, "#f4ecd8", outline=None)                       # 배 털
    p.rect(x - 4 * s, y - 4 * s, 5 * s, 8 * s, col, outline=OUT)                                # 목
    p.ell(x - 6 * s, y - 7 * s, 6 * s, 4.5 * s, col, outline=OUT, shade=sh)                     # 머리
    p.ell(x - 11 * s, y - 6 * s, 2 * s, 1.6 * s, "#3a2620", outline=None)                       # 코
    for side in (-1, 1):                                                                         # 뿔
        bx = x - 4 * s + side * 2 * s
        p.line([(bx, y - 11 * s), (bx + side * 3 * s, y - 17 * s), (bx + side * 1 * s, y - 21 * s)], "#d9c08a", max(1, int(s)), outline=None)
        p.line([(bx + side * 3 * s, y - 17 * s), (bx + side * 7 * s, y - 19 * s)], "#d9c08a", max(1, int(s)), outline=None)
    if glow: p.glow(x - 6 * s, y - 8 * s, 4 * s, eye, 1.3)
    p.ell(x - 6 * s, y - 8 * s, 1.4 * s, 1.4 * s, eye, outline=None); p.dot(x - 6.5 * s, y - 8.6 * s, "#ffffff")
    p.ell(x + 19 * s, y + 2 * s, 2 * s, 1.5 * s, "#f4ecd8", outline=None)                      # 꼬리


def eye_big(p, x, y, r, iris="#5fd8ff"):
    p.ell(x, y, r, r * .8, "#ffffff", outline=OUT)
    p.ell(x, y, r * .55, r * .55, iris, outline=OUT); p.ell(x, y, r * .25, r * .25, "#1a1a2a", outline=None)
    p.ell(x - r * .2, y - r * .2, r * .1 + 1, r * .1 + 1, "#ffffff", outline=None)
