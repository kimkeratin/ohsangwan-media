"""등장인물 = 귀여운 동물(12/10 감독 지시: 매 편 무작위). px 캔버스(90x160)용 작은 스프라이트.
critter(p, x, y, kind) — (x, y)는 얼굴 중심. 몸은 아래로 약 20칸. 모두 노란 목도리."""
import random
from px import OUT

KINDS = ["bunny", "cat", "penguin", "bear", "fox"]          # pick()용(기존 편 고정)
EXTRA = ["hamster", "panda", "chick", "mouse", "raccoon"]
ALL = KINDS + EXTRA


def pick(seed):
    return random.Random(seed).choice(KINDS)


def _eyes(p, x, y):
    p.dot(x - 2, y, "#2a1a14"); p.dot(x + 2, y, "#2a1a14"); p.dot(x - 2, y - 1, "#ffffff"); p.dot(x + 2, y - 1, "#ffffff")
    p.dot(x - 3, y + 2, "#ff9aa0"); p.dot(x + 3, y + 2, "#ff9aa0")


def critter(p, x, y, kind="bunny", full=True):
    """full=False면 얼굴만(목도리·몸·꼬리 없이)."""
    body, shade = {"bunny": ("#f6f2ee", "#d9d0c8"), "cat": ("#f5b46a", "#d98c44"), "penguin": ("#2a3560", "#1c2444"),
                   "bear": ("#a8754c", "#83583a"), "fox": ("#f08a3c", "#c8682a"), "hamster": ("#f3c98a", "#d9a868"),
                   "panda": ("#f6f6f6", "#d8d8d8"), "chick": ("#ffe066", "#e8c040"), "mouse": ("#b8bcc8", "#9498a8"),
                   "raccoon": ("#9a9aa8", "#787888")}[kind]
    if kind == "bunny":
        p.ell(x - 3, y - 9, 1.6, 5, body, shade=shade); p.ell(x + 3, y - 9, 1.6, 5, body, shade=shade)
        p.line([(x - 3, y - 12), (x - 3, y - 7)], "#ffb0c0", 1); p.line([(x + 3, y - 12), (x + 3, y - 7)], "#ffb0c0", 1)
    if kind in ("cat", "fox"):
        p.poly([(x - 6, y - 2), (x - 5, y - 9), (x - 1, y - 4)], body, shade=shade)
        p.poly([(x + 6, y - 2), (x + 5, y - 9), (x + 1, y - 4)], body, shade=shade)
    if kind in ("bear", "hamster", "raccoon"):
        p.ell(x - 5, y - 5, 2.2, 2.2, body, shade=shade); p.ell(x + 5, y - 5, 2.2, 2.2, body, shade=shade)
    if kind == "panda":
        p.ell(x - 5, y - 5, 2.2, 2.2, "#2a2a32"); p.ell(x + 5, y - 5, 2.2, 2.2, "#2a2a32")
    if kind == "mouse":
        p.ell(x - 6, y - 4, 3.2, 3.2, body, shade=shade); p.ell(x + 6, y - 4, 3.2, 3.2, body, shade=shade)
        p.ell(x - 6, y - 4, 1.6, 1.6, "#ffb0c0", outline=None); p.ell(x + 6, y - 4, 1.6, 1.6, "#ffb0c0", outline=None)
    if kind == "chick":
        p.line([(x, y - 6), (x + 1, y - 8)], "#e8c040", 1, outline=None)
    if full:
        p.ell(x, y + 11, 6, 8, body, shade=shade)                                # 몸
        if kind == "penguin": p.ell(x, y + 12, 4, 6, "#ffffff", outline=None)
        if kind in ("fox", "cat", "raccoon"):
            p.ell(x + 8, y + 15, 2.5, 5, body, shade=shade)                     # 꼬리
            if kind == "fox": p.dot(x + 8, y + 19, "#ffffff"); p.dot(x + 9, y + 19, "#ffffff")
            if kind == "raccoon": p.dot(x + 8, y + 13, "#4a4a58"); p.dot(x + 8, y + 16, "#4a4a58")
    p.ell(x, y, 6, 5.5, body, shade=shade)                                      # 머리
    if kind in ("penguin", "fox"): p.ell(x, y + 1.5, 4.5, 3.5, "#ffffff", outline=None)
    if kind == "panda": p.ell(x - 2, y, 1.8, 1.6, "#2a2a32", outline=None); p.ell(x + 2, y, 1.8, 1.6, "#2a2a32", outline=None)
    if kind == "raccoon": p.rect(x - 4, y - 1, 9, 3, "#4a4a58", outline=None)
    if kind == "hamster": p.ell(x - 4, y + 2, 2, 1.5, "#fff0d8", outline=None); p.ell(x + 4, y + 2, 2, 1.5, "#fff0d8", outline=None)
    _eyes(p, x, y)
    if kind in ("penguin", "chick"):
        p.poly([(x - 1, y + 2), (x + 1, y + 2), (x, y + 4)], "#ffa83a", outline=None)
    else:
        p.dot(x, y + 2, "#3a2620" if kind != "bunny" else "#ff8aa0")
    if full:
        p.rect(x - 6, y + 5, 13, 2, "#ffcf3f", outline=OUT); p.rect(x + 3, y + 6, 2, 5, "#ffcf3f", outline=OUT)   # 목도리
        foot = "#ffa83a" if kind in ("penguin", "chick") else shade
        p.rect(x - 4, y + 18, 3, 2, foot, outline=None); p.rect(x + 1, y + 18, 3, 2, foot, outline=None)
