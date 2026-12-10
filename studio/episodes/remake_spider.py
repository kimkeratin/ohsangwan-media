"""재제작: 거미는 바람도 없는데 왜 날아오를까? (원본 Fk0NPrW7TE8, 음성 job_59a1776a)."""
import sys, os, json, math, random
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.dirname(HERE))
from pxkit import *
from critters import critter, pick
from remake import make

KIND = pick("remake_spider_x")
SC = json.load(open(os.path.join(ROOT, "work/remake_scripts.json")))["spider"]
T = json.load(open(os.path.join(ROOT, "work/remake_timings.json")))["spider"]["T"]


def grass(p, y=124, seed=1):
    hills(p, y, seed)
    r = random.Random(seed)
    for _ in range(30):
        x = r.randrange(W); h = r.randint(4, 10); p.line([(x, y + 2), (x + r.choice([-1, 1]), y + 2 - h)], "#4ea83a", 1, outline=None)


S = []
# 1 바람 한 점 없는 날 떠오르는 거미
p = Px(); day_sky(p); grass(p); p.line([(40, 124), (42, 92)], "#4ea83a", 2, outline=None)
silk(p, 44, 70, 5, 40); spider(p, 44, 74, 1.4); critter(p, 16, 112, KIND); S.append(p)
# 2 뭐가 들어 올리나?
p = Px(); day_sky(p); grass(p, seed=2); silk(p, 45, 40, 5, 34); spider(p, 45, 46, 1.6)
critter(p, 30, 112, KIND)
for (x, y) in [(38, 98), (41, 94)]: p.ell(x, y, 1, 1, "#ffffff", outline="#8aa0c0")
S.append(p)
# 3 다윈의 배에 내려앉는 거미들
p = Px(); day_sky(p, 96); sea(p, 96, 3); ship(p, 45, 100)
r = random.Random(3)
for _ in range(12):
    x, y = r.randint(10, 80), r.randint(20, 80); silk(p, x, y, 3, 10); spider(p, x, y, .6)
S.append(p)
# 4 공기 속 전기(1m마다 120V)
p = Px(); day_sky(p); grass(p, seed=4)
for k, y in enumerate(range(30, 120, 14)):
    for x in range(0, W, 4): p.dot(x + (k % 2) * 2, y, "#ffe066")
bolt(p, 70, 40, 1.2); critter(p, 20, 112, KIND); S.append(p)
# 5 바람 막은 상자에 전기장만
p = Px(); p.vgrad(["#e8eef8", "#c8d4e8"], 0, H)
p.rect(14, 46, 62, 70, "#dff2ff", outline=OUT); p.rect(16, 48, 58, 4, "#c8a040", outline=None); p.rect(16, 110, 58, 4, "#c8a040", outline=None)
for x in range(20, 72, 8):
    for y in range(56, 108, 6): p.dot(x, y, "#ffcf3f")
spider(p, 45, 104, 1.2)
p.rect(70, 124, 14, 10, "#5a6070", outline=OUT); p.ell(77, 129, 2, 2, "#ff5a5a", outline=None)
S.append(p)
# 6 발끝으로 서서 실을 뿜고 떠오름
p = Px(); p.vgrad(["#e8eef8", "#c8d4e8"], 0, H); p.rect(14, 46, 62, 70, "#dff2ff", outline=OUT)
silk(p, 45, 80, 5, 26); spider(p, 45, 86, 1.5, tiptoe=True); S.append(p)
# 7 전기 끄면 내려오고 켜면 올라감
p = Px(); p.vgrad(["#e8eef8", "#c8d4e8"], 0, H)
for i, (on, x) in enumerate(((False, 24), (True, 66))):
    p.rect(x - 16, 40, 32, 70, "#dff2ff", outline=OUT)
    p.rect(x - 5, 118, 10, 14, "#5a6070", outline=OUT); p.rect(x - 2, 120 if on else 126, 4, 6, "#ffe066" if on else "#8a8a9a", outline=None)
    if on: silk(p, x, 56, 3, 12); spider(p, x, 60, 1.0)
    else: spider(p, x, 104, 1.0)
S.append(p)
# 8 다리 감각털이 전기장을 느낀다
p = Px(); p.vgrad(["#1a1a3a", "#2a2a5a"], 0, H)
p.line([(10, 120), (40, 80), (80, 60)], "#3a3044", 7, outline=OUT)
r = random.Random(8)
for k in range(24):
    t = k / 24; x = 10 + 70 * t; y = 120 - 60 * t + (8 if t < .45 else 0) * 0
    p.line([(x, y - 4), (x + r.randint(-2, 2), y - 10)], "#c8c0d8", 1, outline=None)
for k in range(10): sparkle(p, r.randint(10, 80), r.randint(30, 110), 2, "#ffe066")
S.append(p)
# 9 4km 높이, 수백 km
p = Px(); p.vgrad(["#2a6ad0", "#5aa0f0", "#a8d8ff"], 0, 110)
for x in range(W):
    h = 110 + 6 * math.sin(x * .1) + 3 * math.sin(x * .3)
    for y in range(int(h), H): p.dot(x, y, "#e8f4ff" if y < h + 4 else "#b8cce8")
silk(p, 45, 40, 5, 26); spider(p, 45, 46, 1.2)
for x0 in (12, 66): p.ell(x0, 90, 9, 4, "#ffffff", outline="#b8cce8")
S.append(p)
# 10 지구의 전기를 타고 나는 거미
p = Px(); space(p, 10); earth(p, 45, 150, 46)
for k in range(5):
    a0 = math.radians(200 + k * 35); p.line([(45 + 52 * math.cos(a0), 150 + 52 * math.sin(a0)), (45 + 60 * math.cos(a0), 150 + 60 * math.sin(a0))], "#ffe066", 1, outline=None)
silk(p, 45, 70, 5, 22); spider(p, 45, 76, 1.3); S.append(p)

WORDS = ["바람 한 점 없는 날", "들어 올리는", "다윈", "120볼트", "전기장만", "떠올랐어요", "켜면 또 올라갔죠", "감각털", "4킬로미터", "지구의 전기"]
cams = [[(1.0, 540, 960), (1.3, 540, 800)], [(1.0, 540, 960), (1.3, 540, 620)], [(1.0, 540, 960), (1.3, 540, 900)], [(1.0, 540, 960), (1.25, 540, 900)],
        [(1.0, 540, 960), (1.3, 540, 1000)], [(1.0, 540, 960), (1.4, 540, 1000)], [(1.0, 540, 960), (1.3, 790, 900)], [(1.0, 540, 960), (1.3, 540, 1000)],
        [(1.0, 540, 960), (1.3, 540, 600)], [(1.0, 540, 960), (1.3, 540, 900)]]
if __name__ == "__main__":
    info = make("spider", S, SC, WORDS, T, ["거미는 날개 없이", "**하늘을 난다?**"], ["거미 비행, 처음 알았나요?", "댓글로 알려 주세요"],
                (["날개 없는 거미가", "**하늘을 난다**"], "120볼트", "cyan"), cams, render=len(sys.argv) > 1)
    if isinstance(info, dict): print(json.dumps(info))
