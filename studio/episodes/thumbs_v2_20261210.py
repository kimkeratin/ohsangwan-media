"""12/10 감독 지시: 리메이크 8편 썸네일 재작업(끌어올리기).
원칙(CLAUDE.md 썸네일 절차): 어두운 배경 + 주인공 극적 클로즈업(화면 60~80%) + 빛나는 이상한 디테일 하나 + 작은 동물 얼굴(놀람) + 질문 2줄 + 태그.
출력: media/remake/<id>/thumb_v2.png"""
import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from px import Px, OUT, W, H
import pxkit as k
from critters import critter
from remake import thumb, ROOT


def dark(p, cols=("#04060c", "#0a1028", "#141a3c", "#0a0e22"), seed=7, stars=60):
    p.vgrad(list(cols)); p.stars(stars, 150, seed)


def peek(p, x, y, kind):
    """작은 동물 얼굴 + 놀람 표시."""
    critter(p, x, y, kind, full=False)
    p.rect(x + 7, y - 12, 2, 5, "#ffffff", outline=OUT); p.rect(x + 7, y - 6, 2, 2, "#ffffff", outline=OUT)


def reindeer():
    p = Px(); dark(p, ("#03050c", "#081030", "#101a48", "#0a0f2a"))
    p.vgrad(["#0a0f2a", "#1a2450"], 140, H)
    # 큰 순록 머리 클로즈업(왼쪽 얼굴)
    s = 3.2; x, y = 62, 108
    k.reindeer(p, x, y, s, eye="#5fd8ff", glow=False)
    p.glow(x - 6 * s, y - 8 * s, 18, "#5fd8ff", 1.6)
    p.ell(x - 6 * s, y - 8 * s, 4.5, 4.5, "#5fd8ff", outline=OUT); p.ell(x - 6 * s, y - 8 * s, 2, 2, "#e8fbff", outline=None)
    p.snow(60, 4)
    peek(p, 76, 128, "fox")
    return p


def ice():
    p = Px(); dark(p, ("#03060c", "#071630", "#0c2448", "#0c2448"))
    # 끝없는 빙판(원근)
    p.poly([(0, 95), (90, 95), (90, 160), (0, 160)], "#9fd4ee", outline=None)
    p.vgrad(["#cfeeff", "#8fc4e0", "#5a94b8"], 95, H)
    for i in range(6): p.line([(10 + i * 14, 100), (i * 22 - 10, 160)], "#e8f8ff", 1)
    # 표면의 얇은 물층(빛나는 디테일 하나)
    p.glow(45, 96, 40, "#5fd8ff", 1.0)
    p.rect(0, 94, 90, 2, "#5fd8ff", outline=None); p.rect(0, 93, 90, 1, "#e8fbff", outline=None)
    # 미끄러지는 펭귄(크게)
    critter(p, 46, 80, "penguin")
    for dx in (-14, -20, -26): p.line([(46 + dx, 96), (46 + dx + 5, 96)], "#ffffff", 1)
    p.snow(40, 9)
    return p


def frog():
    p = Px(); dark(p, ("#03060c", "#081428", "#0e2040", "#0a1630"))
    # 큰 얼음 덩어리 속 개구리
    p.rect(12, 60, 66, 62, "#9fd8f0", outline="#1a4a6a")
    p.vgrad(["#c8f0ff", "#8ccbe8", "#6aaed0"], 61, 121, 13, 77)
    k.frog(p, 45, 92, 3.0, frozen=1.0)
    for (a, b) in ((16, 64), (70, 70), (20, 112), (66, 110)): p.line([(a, b), (a + 6, b + 4)], "#ffffff", 1)
    # 빛나는 심장 하나(멈췄다가 다시 뛰는)
    p.glow(45, 102, 14, "#ff5a6a", 1.5); k.heart(p, 45, 102, 1.6)
    p.snow(70, 3)
    peek(p, 76, 132, "bunny")
    return p


def cloud():
    p = Px(); dark(p, ("#03050c", "#0a1230", "#16224e", "#1c2a5a"))
    # 거대한 구름(화면 가득) + 아래 아주 작은 동물(스케일 대비)
    p.glow(45, 88, 46, "#9fc8ff", 0.9)
    for (cx, cy, r) in ((24, 92, 16), (45, 80, 22), (68, 90, 17), (35, 100, 15), (58, 102, 15)):
        p.ell(cx, cy, r, r * .85, "#f4f8ff", outline="#5a6a9a", shade="#c8d4f0")
    p.vgrad(["#1c2a5a", "#2a3a6a"], 138, H)
    # 물방울(작게, 떠 있음)
    for (dx, dy) in ((20, 122), (30, 126), (52, 124), (66, 121), (44, 128)): p.ell(dx, dy, 1, 1.4, "#7fd0ff", outline="#2a5a8a")
    critter(p, 74, 112, "hamster")
    return p


def sun():
    p = Px(); k.space(p, 11)
    # 화면을 꽉 채우는 태양 클로즈업, 중심핵만 하얗게 빛남(핵융합)
    k.sun(p, 45, 98, 36, flames=True)
    p.glow(45, 98, 16, "#ffffff", 1.7); p.ell(45, 98, 6, 6, "#fffbe8", outline=None)
    for a in range(0, 360, 45):
        r = math.radians(a); p.dot(45 + 10 * math.cos(r), 98 + 10 * math.sin(r), "#ffffff")
    return p


def spider():
    p = Px(); dark(p, ("#03050c", "#08102a", "#0e1a40", "#14224e"))
    # 하늘로 빛나는 전기 실 + 큰 거미
    for kx in range(5):
        x0 = 45 + (kx - 2) * 2
        p.line([(x0, 84), (x0 + (kx - 2) * 9, 52), (x0 + (kx - 2) * 13, 30)], "#bfeaff", 1)
    p.glow(45, 55, 34, "#5fd8ff", 1.1)
    for kx in range(5):
        x0 = 45 + (kx - 2) * 2
        p.line([(x0, 84), (x0 + (kx - 2) * 9, 52)], "#e8fbff", 1)
    k.spider(p, 45, 98, 3.0, tiptoe=True)
    # 저 아래 지구(스케일 대비)
    k.earth(p, 45, 205, 70)
    for (bx, by) in ((14, 70), (76, 64)): k.bolt(p, bx, by, 0.8, "#5fd8ff")
    peek(p, 76, 128, "bear")
    return p


def geminid():
    p = Px(); k.space(p, 21)
    # 쏟아지는 별똥별 + 그 끝에 큰 돌덩이(소행성)
    r = random.Random(5)
    for _ in range(9):
        x, y = r.randrange(5, 85), r.randrange(50, 120)
        p.line([(x, y), (x - 10, y - 7)], "#ffcf7a", 1); p.dot(x, y, "#ffffff")
    p.glow(58, 104, 30, "#ffb547", 1.0)
    k.rock(p, 58, 104, 20, seed=4)
    p.line([(40, 92), (6, 70)], "#ffcf7a", 3); p.line([(42, 96), (4, 80)], "#ffe8b0", 1)
    peek(p, 18, 130, "panda")
    return p


def seahorse():
    p = Px(); p.vgrad(["#020812", "#041a34", "#06284a", "#041a34"]); k.bubbles(p, 18, 3)
    # 큰 해마(아빠) — 배 주머니만 분홍으로 빛남
    s = 3.8; x, y = 40, 102
    k.seahorse(p, x, y, s, belly=1.5)
    p.glow(x + 3.5 * s, y + 3 * s, 16, "#ff8ab0", 1.6)
    p.ell(x + 3.5 * s, y + 3 * s, 2.5 * 1.5 * s * .7, 4.5 * s * .7, "#ffb0c8", outline=None)
    for (dx, dy) in ((-2, -3), (2, 0), (-1, 4), (3, 5)): k.seahorse(p, x + 3.5 * s + dx * 1.6, y + 3 * s + dy * 1.6, 0.35)
    return p


SPEC = {
    "reindeer": (reindeer, ["순록 눈이", "**파랗게** 빛난다?"], "겨울에만", "cyan"),
    "ice": (ice, ["얼음이 미끄러운 건", "**압력** 탓이 아니다"], "영하 20도", "cyan"),
    "woodfrog": (frog, ["심장이 멈춰도", "**봄에** 깨어난다"], "꽁꽁 언 몸", "red"),
    "cloud": (cloud, ["구름 한 덩이가", "**500톤**이라고?"], "코끼리 100마리", "blue"),
    "sun": (sun, ["태양은 사실", "**불이** 아니다"], "1500만 도", "amber"),
    "spider": (spider, ["날개 없는 거미가", "**하늘을** 난다"], "전기의 힘", "cyan"),
    "geminid": (geminid, ["별똥별 엄마가", "**돌덩이**라고?"], "13~14일 밤", "amber"),
    "seahorse": (seahorse, ["새끼를 낳는 건", "**아빠**라고?"], "수컷 임신", "red"),
}

if __name__ == "__main__":
    only = sys.argv[1:] or list(SPEC)
    for name in only:
        fn, lines, pill, color = SPEC[name]
        D = os.path.join(ROOT, "media/remake", name)
        cov = os.path.join(D, "thumb_v2_art.png"); fn().image().save(cov)
        thumb(cov, lines, pill, color, os.path.join(D, "thumb_v2.png"))
        print(name)
