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
