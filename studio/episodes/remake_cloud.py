"""재제작: 구름은 500톤, 가벼워서 뜨는 게 아니다 (원본 bfJSylLTDVY, 음성 job_c433519d 0~9줄)."""
import sys, os, json, math, random
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.dirname(HERE))
from px import *
from critters import critter, pick
from remake import make

KIND = pick("remake_cloud")
SC = json.load(open(os.path.join(ROOT, "work/remake_scripts.json")))["cloud"]
T = json.load(open(os.path.join(ROOT, "work/remake_timings.json")))["cloud"]["T"]


def day_sky(p, y1=H):
    p.vgrad(["#4aa8f0", "#7cc4f8", "#b8e2ff", "#e6f6ff"], 0, y1)


def hills(p, y=118, seed=1):
    for x in range(W):
        h = y + 4 * math.sin(x * .08 + seed) + 2 * math.sin(x * .21)
        for yy in range(int(h), H): p.dot(x, yy, "#6cc24a" if yy < h + 3 else ("#4ea83a" if yy < h + 14 else "#3f8f30"))
    r = random.Random(seed)
    for _ in range(40): p.dot(r.randrange(W), r.randrange(y + 8, H), r.choice(["#8ad86a", "#ffe680", "#ffffff"]))


def cloud(p, cx, cy, s=1.0, col="#ffffff", sh="#d6e4f4", dark=False):
    if dark: col, sh = "#8a94a8", "#6a7488"
    for dx, dy, r in [(-14, 4, 9), (-5, -3, 11), (7, -6, 12), (17, 2, 9), (2, 6, 12), (-10, 8, 8), (12, 8, 9)]:
        p.ell(cx + dx * s, cy + dy * s, r * s, r * s * .85, col, outline="#8aa0c0" if not dark else "#4a5468", shade=sh)


def arrow(p, x, y, length, up=True, col="#ffffff"):
    d = -1 if up else 1
    p.line([(x, y), (x, y + d * length)], col, 2, outline="#2a4a7a")
    p.poly([(x - 3, y + d * length), (x + 3, y + d * length), (x, y + d * (length + 4))], col, outline="#2a4a7a")


def drop(p, x, y, r=2, col="#9fd8ff"):
    p.ell(x, y, r, r, col, outline="#2a5a8a"); p.dot(x - r // 2, y - r // 2, "#ffffff")


def elephant(p, x, y):
    p.ell(x, y, 5, 4, "#9aa4b8", outline=OUT, shade="#7a8498")
    p.ell(x - 5, y - 2, 3, 3, "#9aa4b8", outline=OUT); p.line([(x - 8, y - 1), (x - 8, y + 3)], "#9aa4b8", 1)
    p.dot(x - 6, y - 3, OUT)
    for dx in (-3, 3): p.rect(x + dx - 1, y + 3, 2, 3, "#7a8498", outline=None)


def umbrella(p, x, y, col="#ff5a6a"):
    p.poly([(x - 9, y), (x + 9, y), (x + 6, y - 5), (x, y - 7), (x - 6, y - 5)], col, outline=OUT, shade="#c83a4a")
    p.line([(x, y), (x, y + 10)], "#5a3a2a", 1)


S = []
# 1 뭉게구름 500톤
p = Px(); day_sky(p); hills(p); cloud(p, 45, 58, 1.6); critter(p, 22, 112, KIND); S.append(p)
# 2 왜 안 떨어질까? — 구름 아래 우산 든 동물
p = Px(); day_sky(p); hills(p, seed=2); cloud(p, 45, 50, 1.4); umbrella(p, 46, 96); critter(p, 46, 106, KIND)
for i, (x, y) in enumerate([(60, 80), (64, 76)]): p.ell(x, y, 1 + i, 1 + i, "#ffffff", outline="#8aa0c0")
S.append(p)
# 3 1세제곱킬로미터 상자 속 물방울
p = Px(); day_sky(p); hills(p, seed=3)
cloud(p, 45, 66, 1.5)
for (a, b) in [((18, 40), (72, 40)), ((72, 40), (72, 94)), ((72, 94), (18, 94)), ((18, 94), (18, 40)), ((18, 40), (28, 30)), ((72, 40), (82, 30)), ((82, 30), (28, 30)), ((82, 30), (82, 84)), ((82, 84), (72, 94))]:
    p.line([a, b], "#ffcf3f", 1, outline=None)
r = random.Random(3)
for _ in range(30): drop(p, r.randint(22, 70), r.randint(44, 90), 1)
critter(p, 14, 114, KIND); S.append(p)
# 4 코끼리 백 마리쯤
p = Px(); day_sky(p); hills(p, 110, 4); cloud(p, 45, 34, 1.3)
for row in range(4):
    for i in range(7): elephant(p, 9 + i * 12 + (row % 2) * 5, 104 + row * 12)
S.append(p)
# 5 지름 0.02mm — 돋보기로 본 작은 물방울
p = Px(); day_sky(p); hills(p, seed=5); cloud(p, 30, 40, 1.0)
p.ell(52, 74, 22, 22, "#e6f6ff", outline=OUT); p.ell(52, 74, 20, 20, "#cfeaff", outline=None)
r = random.Random(5)
for _ in range(14): drop(p, 52 + r.randint(-14, 14), 74 + r.randint(-14, 14), 2)
p.line([(66, 90), (76, 104)], "#8a5a3a", 4, outline=OUT); critter(p, 80, 112, KIND); S.append(p)
# 6 공기 저항, 아주 천천히
p = Px(); p.vgrad(["#b8e2ff", "#e6f6ff"], 0, H); cloud(p, 45, 22, 1.2)
drop(p, 45, 74, 6)
for x in (36, 45, 54): arrow(p, x, 108, 14, True, "#e8f4ff")
p.line([(64, 60), (64, 90)], "#7a8aa8", 1, outline=None)
for y in range(60, 92, 6): p.dot(65, y, "#7a8aa8")
critter(p, 20, 130, KIND); S.append(p)
# 7 상승기류
p = Px(); day_sky(p); hills(p, seed=7); cloud(p, 45, 36, 1.5)
for i, x in enumerate((20, 34, 48, 62, 76)):
    for k in range(3):
        y = 112 - k * 18 - (i % 2) * 6
        p.line([(x, y), (x + 2, y - 5), (x, y - 10)], "#ffb36b", 2, outline=None)
    arrow(p, x, 62, 6, True, "#ffcf7a")
critter(p, 12, 120, KIND); S.append(p)
# 8 물방울이 떠 있음
p = Px(); p.vgrad(["#cfe0f0", "#eef5ff"], 0, H)
r = random.Random(8)
for _ in range(45): drop(p, r.randint(6, 84), r.randint(20, 130), r.choice([1, 2]))
for x in (20, 45, 70): arrow(p, x, 150, 10, True, "#ffcf7a")
S.append(p)
# 9 백만 개가 뭉쳐 빗방울 → 비
p = Px(); p.vgrad(["#5a6a88", "#8a9ab8", "#b8c8d8"], 0, 120); hills(p, 120, 9)
cloud(p, 45, 30, 1.5, dark=True)
r = random.Random(9)
for _ in range(40):
    x, y = r.randint(4, 86), r.randint(46, 125); p.line([(x, y), (x - 1, y + 4)], "#bfe8ff", 1, outline=None)
umbrella(p, 46, 110, "#ffcf3f"); critter(p, 46, 120, KIND); S.append(p)
# 10 결국 잘게 쪼개서 떠 있다 — 맑은 하늘
p = Px(); day_sky(p); hills(p, seed=10)
for k, col in enumerate(["#ff6a6a", "#ffb35c", "#ffe680", "#6ad86a", "#6ab0ff", "#a07aff"]):
    for a in range(0, 181, 2):
        rad = math.radians(a); R = 40 - k * 2
        p.dot(45 + R * math.cos(rad), 118 - R * math.sin(rad) * .9, col)
cloud(p, 26, 40, 1.0); cloud(p, 70, 30, .8); critter(p, 45, 112, KIND); S.append(p)

WORDS = ["500톤", "왜 안 떨어질까요", "50만 킬로그램", "코끼리 백 마리", "0.02밀리미터", "1센티미터", "상승기류", "떠 있게", "초속 7미터", "잘게 쪼개"]
cams = [[(1.0, 540, 960), (1.3, 540, 700)], [(1.0, 540, 960), (1.3, 560, 1100)], [(1.0, 540, 960), (1.3, 540, 800)], [(1.0, 540, 960), (1.25, 540, 1400)],
        [(1.0, 540, 960), (1.3, 620, 880)], [(1.0, 540, 960), (1.3, 540, 900)], [(1.0, 540, 960), (1.25, 540, 1000)], [(1.0, 540, 960), (1.3, 540, 900)],
        [(1.0, 540, 960), (1.3, 540, 1100)], [(1.0, 540, 960), (1.25, 540, 1200)]]
if __name__ == "__main__":
    info = make("cloud", S, SC, WORDS, T, ["구름은 500톤인데", "**왜 안 떨어질까?**"], ["구름 무게, 상상했던 것보다 무겁나요?", "댓글로 알려 주세요"],
                (["구름 한 덩이가", "**500톤**이라고?"], "코끼리 100마리", "blue"), cams, render=len(sys.argv) > 1)
    if isinstance(info, dict): print(json.dumps(info))
