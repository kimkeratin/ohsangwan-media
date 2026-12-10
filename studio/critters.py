"""등장인물 = 귀여운 동물(12/10 감독 지시: 매 편 무작위). px 캔버스(90x160)용 작은 스프라이트.
critter(p, x, y, kind) — (x, y)는 얼굴 중심. 몸은 아래로 약 20칸. 모두 노란 목도리."""
import random
from px import OUT

KINDS = ["bunny", "cat", "penguin", "bear", "fox"]


def pick(seed):
    return random.Random(seed).choice(KINDS)


def _eyes(p, x, y):
    p.dot(x - 2, y, "#2a1a14"); p.dot(x + 2, y, "#2a1a14"); p.dot(x - 2, y - 1, "#ffffff"); p.dot(x + 2, y - 1, "#ffffff")
    p.dot(x - 3, y + 2, "#ff9aa0"); p.dot(x + 3, y + 2, "#ff9aa0")


def critter(p, x, y, kind="bunny"):
    C = {"bunny": ("#f6f2ee", "#d9d0c8"), "cat": ("#f5b46a", "#d98c44"), "penguin": ("#2a3560", "#1c2444"),
         "bear": ("#a8754c", "#83583a"), "fox": ("#f08a3c", "#c8682a")}[kind]
    body, shade = C
    if kind == "bunny":
        p.ell(x - 3, y - 9, 1.6, 5, body, shade=shade); p.ell(x + 3, y - 9, 1.6, 5, body, shade=shade)
        p.line([(x - 3, y - 12), (x - 3, y - 7)], "#ffb0c0", 1); p.line([(x + 3, y - 12), (x + 3, y - 7)], "#ffb0c0", 1)
    if kind in ("cat", "fox"):
        p.poly([(x - 6, y - 2), (x - 5, y - 9), (x - 1, y - 4)], body, shade=shade)
        p.poly([(x + 6, y - 2), (x + 5, y - 9), (x + 1, y - 4)], body, shade=shade)
    if kind == "bear":
        p.ell(x - 5, y - 5, 2.2, 2.2, body, shade=shade); p.ell(x + 5, y - 5, 2.2, 2.2, body, shade=shade)
    p.ell(x, y + 11, 6, 8, body, shade=shade)                                   # 몸
    if kind == "penguin":
        p.ell(x, y + 12, 4, 6, "#ffffff", outline=None)
    if kind in ("fox", "cat"):
        p.ell(x + 8, y + 15, 2.5, 5, body, shade=shade)                         # 꼬리
        if kind == "fox": p.dot(x + 8, y + 19, "#ffffff"); p.dot(x + 9, y + 19, "#ffffff")
    p.ell(x, y, 6, 5.5, body, shade=shade)                                      # 머리
    if kind in ("penguin", "fox"):
        p.ell(x, y + 1.5, 4.5, 3.5, "#ffffff", outline=None)
    _eyes(p, x, y)
    if kind == "penguin":
        p.poly([(x - 1, y + 2), (x + 1, y + 2), (x, y + 4)], "#ffa83a", outline=None)
    else:
        p.dot(x, y + 2, "#3a2620" if kind != "bunny" else "#ff8aa0")
    p.rect(x - 6, y + 5, 13, 2, "#ffcf3f", outline=OUT); p.rect(x + 3, y + 6, 2, 5, "#ffcf3f", outline=OUT)   # 목도리
    foot = "#ffa83a" if kind == "penguin" else shade
    p.rect(x - 4, y + 18, 3, 2, foot, outline=None); p.rect(x + 1, y + 18, 3, 2, foot, outline=None)
