"""재제작: 해마는 수컷인데 왜 새끼를 낳을까? (원본 KrNxFl7igC4, 음성 job_9b7aab05 10~20줄)."""
import sys, os, json, math, random
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.dirname(HERE))
from pxkit import *
from critters import critter, pick
from remake import make

SC = json.load(open(os.path.join(ROOT, "work/remake_scripts.json")))["seahorse"]
T = json.load(open(os.path.join(ROOT, "work/remake_timings.json")))["seahorse"]["T"]
F = ("#ff8fb0", "#d96a8a")   # 암컷 색


def reef(p, seed=1):
    sea(p, 0, seed)
    r = random.Random(seed)
    for x in range(0, W, 7):
        h = r.randint(8, 22)
        p.line([(x, H), (x + r.randint(-2, 2), H - h)], r.choice(["#3fae6a", "#5ac87a", "#ff7a8a"]), 2, outline=None)
    for _ in range(4):
        x = r.randrange(W); p.ell(x, H - 4, 6, 4, "#c88a5a", outline=OUT)


S = []
# 1 아빠가 배를 부풀려 새끼를 낳음
p = Px(); reef(p, 1); seahorse(p, 45, 70, 2.4, belly=1.5)
r = random.Random(1)
for _ in range(14): seahorse(p, 45 + r.randint(-30, 30), 110 + r.randint(-10, 20), .4)
bubbles(p, 10, 2); S.append(p)
# 2 왜 하필 수컷이?
p = Px(); reef(p, 2); seahorse(p, 40, 74, 2.2, belly=1.3)
p.ell(70, 40, 10, 9, "#ffffff", outline=OUT); p.line([(66, 48), (60, 54)], "#ffffff", 2, outline=OUT)
p.line([(67, 36), (70, 34), (73, 36), (73, 38), (70, 40), (70, 42)], "#5a6aa8", 2, outline=None); p.rect(69, 44, 2, 2, "#5a6aa8", outline=None)
bubbles(p, 8, 3); S.append(p)
# 3 짝짓기 춤, 암컷이 알을 쏙
p = Px(); reef(p, 3); seahorse(p, 30, 74, 2.0, F[0], F[1]); seahorse(p, 60, 74, 2.0, flip=True, belly=1.2)
for k in range(5): p.ell(42 + k * 3, 80 + (k % 2), 1.5, 1.5, "#ff9a3a", outline=OUT)
heart(p, 45, 40, 1.4); S.append(p)
# 4 주머니 안에서 수정, 입구를 닫음
p = Px(); reef(p, 4); seahorse(p, 45, 66, 3.0, belly=1.4)
for k in range(9): p.ell(42 + (k % 3) * 3, 74 + (k // 3) * 3, 1.2, 1.2, "#ff9a3a", outline=None)
p.line([(36, 64), (40, 62)], OUT, 1, outline=None); S.append(p)
# 5 주머니가 사람 태반처럼
p = Px(); p.vgrad(["#3a1a2a", "#5a2438"], 0, H)
p.ell(45, 78, 34, 40, "#ffb35c", outline=OUT, shade="#d9843a")
r = random.Random(5)
for _ in range(16):
    x0, y0 = r.randint(20, 70), r.randint(46, 110); p.line([(x0, y0), (x0 + r.randint(-10, 10), y0 + r.randint(-10, 10))], "#ff5a6a", 1, outline=None)
for k in range(6): seahorse(p, 30 + (k % 3) * 15, 66 + (k // 3) * 22, .45)
S.append(p)
# 6 혈관이 촘촘, 산소·영양 주고 CO2 빼고
p = Px(); p.vgrad(["#3a1a2a", "#5a2438"], 0, H); p.ell(45, 78, 34, 40, "#ffb35c", outline=OUT, shade="#d9843a")
for _ in range(40):
    x0, y0 = r.randint(16, 74), r.randint(42, 114); p.line([(x0, y0), (x0 + r.randint(-8, 8), y0 + r.randint(-8, 8))], "#ff3a5a", 1, outline=None)
for k in range(6): p.ell(18 + k * 10, 30, 2, 2, "#9fd8ff", outline=OUT)
for k in range(4): p.ell(24 + k * 14, 128, 2, 2, "#b8b8c8", outline=OUT)
S.append(p)
# 7 열흘~한 달 품는다
p = Px(); reef(p, 7)
for i, b in enumerate((1.0, 1.3, 1.6)): seahorse(p, 18 + i * 27, 74, 1.4, belly=b)
S.append(p)
# 8 배를 수축시켜 천 마리 넘게
p = Px(); reef(p, 8); seahorse(p, 26, 66, 2.0, belly=1.1)
r = random.Random(8)
for _ in range(60): seahorse(p, 40 + r.randint(0, 46), 30 + r.randint(0, 100), .3)
S.append(p)
# 9 암컷은 다음 알을 미리 만든다
p = Px(); reef(p, 9); seahorse(p, 45, 70, 2.4, F[0], F[1], belly=1.2)
p.glow(44, 76, 10, "#ff9a3a", 1.0)
for k in range(7): p.ell(40 + (k % 3) * 3, 72 + (k // 3) * 3, 1.2, 1.2, "#ff9a3a", outline=None)
S.append(p)
# 10 번식 간격이 짧아진다(가설)
p = Px(); reef(p, 10); seahorse(p, 26, 70, 1.6, F[0], F[1]); seahorse(p, 64, 70, 1.6, flip=True, belly=1.4)
arrow(p, 36, 50, 54, 50, "#ffe066"); arrow(p, 54, 100, 36, 100, "#ffe066"); S.append(p)
# 11 아침에 출산, 저녁에 또 임신
p = Px(); p.vgrad(["#ffb36b", "#ff8a6a", "#5a5aa8", "#1a2a5a"], 0, 70); sea(p, 70, 11)
sun(p, 20, 50, 8, flames=False); p.ell(72, 30, 6, 6, "#fff4cf", outline=None); p.ell(70, 28, 6, 6, "#5a5aa8", outline=None)
seahorse(p, 45, 104, 2.0, belly=1.4)
for k in range(6): seahorse(p, 60 + k * 4, 120 + (k % 2) * 6, .35)
S.append(p)

WORDS = ["새끼를 직접 낳아요", "수컷이 임신", "알을 쏙", "입구를 닫죠", "사람 태반", "산소와 영양", "한 달쯤", "천 마리", "다음 알", "유력한 가설", "또 임신"]
cams = [[(1.0, 540, 960), (1.3, 540, 900)] for _ in range(11)]
if __name__ == "__main__":
    info = make("seahorse", S, SC, WORDS, T, ["해마는", "**아빠가 낳는다?**"], ["아빠가 낳는 동물, 또 아는 거 있나요?", "댓글로 알려 주세요"],
                (["임신한 쪽이", "**아빠**라고?"], "천 마리", "cyan"), cams, render=len(sys.argv) > 1)
    if isinstance(info, dict): print(json.dumps(info))
