"""재제작: 꽁꽁 얼었다가 봄에 다시 살아나는 개구리 (원본 eoFRaJgWMTk, 음성 job_0cd6699b)."""
import sys, os, json, math, random
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.dirname(HERE))
from pxkit import *
from critters import critter, pick
from remake import make

KIND = pick("remake_woodfrog")
SC = json.load(open(os.path.join(ROOT, "work/remake_scripts.json")))["woodfrog"]
T = json.load(open(os.path.join(ROOT, "work/remake_timings.json")))["woodfrog"]["T"]


def winter_forest(p, seed=1):
    p.vgrad(["#0b1838", "#1f3a6a", "#4a6aa0"], 0, 120); p.stars(40, 80, seed)
    r = random.Random(seed)
    for x in range(-4, W, 14):
        h = r.randint(28, 46); base = 124
        for t in range(3):
            y0 = base - t * h // 3; w = 10 - t * 3
            p.poly([(x - w, y0), (x + w, y0), (x, y0 - h // 2)], "#1f3a5a", outline="#0f1a30", shade="#162a48")
            p.line([(x - w + 2, y0 - 1), (x + w - 2, y0 - 1)], "#e8eeff", 1, outline=None)
    snow_ground(p, 122)


def ice_block(p, x, y, w, h):
    p.rect(x, y, w, h, "#bfe8ff", outline="#3a6a9a", light="#ffffff", shade="#8ac0e8")
    p.line([(x + 3, y + 3), (x + 8, y + 3)], "#ffffff", 1, outline=None)


S = []
# 1 겨울마다 꽁꽁, 심장까지 멈춤
p = Px(); winter_forest(p, 1); ice_block(p, 24, 70, 42, 34); frog(p, 45, 86, 1.4, frozen=1)
heart(p, 70, 60, 1.0, "#8a8a9a"); critter(p, 14, 116, KIND); S.append(p)
# 2 봄이 되면 폴짝
p = Px(); day_sky(p); hills(p, 116, 2)
for x in range(0, W, 9): p.ell(x + 3, 120, 2, 2, "#ff9ac0", outline=None); p.ell(x + 7, 124, 2, 2, "#ffe066", outline=None)
frog(p, 50, 80, 1.6); p.line([(36, 104), (44, 92)], "#ffffff", 1, outline=None); p.line([(40, 106), (48, 94)], "#ffffff", 1, outline=None)
critter(p, 16, 112, KIND); S.append(p)
# 3 몸속 물의 3분의 2가 얼음
p = Px(); winter_forest(p, 3); frog(p, 45, 80, 2.6)
for y in range(62, 108):
    for x in range(14, 76):
        if (x + y) % 3 == 0 and y < 62 + 46 * 2 / 3 + 10 and tuple(p.a[y, x]) != (0, 0, 0): pass
p.rect(14, 60, 62, 32, "#bfe8ff", outline=None) if False else None
for k in range(14): sparkle(p, 20 + (k * 7) % 52, 62 + (k * 11) % 28, 2, "#bfe8ff")
S.append(p)
# 4 세포 속 물이 얼면 세포가 찢긴다
p = Px(); p.vgrad(["#2a1a3a", "#3a2a5a"], 0, H)
p.ell(45, 78, 30, 30, "#ff9ab0", outline=OUT, shade="#d97a90")
for a in range(0, 360, 45):
    rad = math.radians(a); p.poly([(45 + 6 * math.cos(rad), 78 + 6 * math.sin(rad)), (45 + 36 * math.cos(rad + .1), 78 + 36 * math.sin(rad + .1)), (45 + 6 * math.cos(rad + .3), 78 + 6 * math.sin(rad + .3))], "#bfe8ff", outline="#3a6a9a")
S.append(p)
# 5 간에서 포도당을 만들어 세포마다 채움
p = Px(); p.vgrad(["#3a1a2a", "#5a2a3a"], 0, H)
p.ell(28, 60, 18, 12, "#a84a4a", outline=OUT, shade="#843636")
for k in range(6):
    p.rect(46 + k * 6, 54 + (k % 2) * 4, 4, 4, "#ffffff", outline="#a8a8c8"); arrow(p, 40 + k * 6, 66, 44 + k * 6, 92, "#ffe066", 1)
for k in range(3): p.ell(30 + k * 18, 110, 7, 7, "#ff9ab0", outline=OUT); p.rect(28 + k * 18, 108, 4, 4, "#ffffff", outline=None)
S.append(p)
# 6 시럽처럼 진한 세포 속은 안 얼고, 얼음은 바깥에만
p = Px(); p.vgrad(["#8ac0e8", "#bfe8ff"], 0, H)
for k in range(5):
    x, y = 20 + (k % 3) * 25, 60 + (k // 3) * 36
    p.ell(x, y, 10, 10, "#ffb35c", outline=OUT, shade="#d9843a", light="#ffd8a0")
for k in range(18): sparkle(p, (k * 13) % 86 + 2, 40 + (k * 17) % 90, 2, "#ffffff")
S.append(p)
# 7 알래스카, 7개월까지
p = Px(); p.vgrad(["#05102a", "#0b2048", "#1a3a6a"], 0, 120); p.stars(50, 80, 7)
for k in range(30):
    x = k * 3; p.line([(x, 20 + 6 * math.sin(k * .4)), (x, 50 + 6 * math.sin(k * .4))], "#5fe39a" if k % 2 else "#4ac0a0", 1, outline=None)
winter_forest(p, 7) if False else snow_ground(p, 118)
ice_block(p, 30, 92, 30, 22); frog(p, 45, 102, .9, frozen=1); hourglass(p, 76, 100, .2); S.append(p)
# 8 멈춘 심장이 어떻게 다시 뛰는지 아직 모름
p = Px(); p.vgrad(["#1a1a3a", "#2a2a5a"], 0, H); heart(p, 45, 74, 4.0, "#ff5a6a")
p.glow(45, 74, 26, "#ff9aa0", .7)
p.line([(66, 40), (72, 36), (78, 40), (78, 44), (72, 48), (72, 52)], "#ffffff", 2, outline=None); p.rect(71, 56, 2, 2, "#ffffff", outline=None)
S.append(p)
# 9 장기 보관법을 배운다
p = Px(); p.vgrad(["#e8eef8", "#c8d4e8"], 0, H)
p.rect(14, 96, 62, 30, "#9aa8c0", outline=OUT, shade="#7a88a0")
for k, x in enumerate((24, 40, 56)):
    p.rect(x, 62, 8, 34, "#dff2ff", outline=OUT); p.rect(x + 1, 76, 6, 20, ["#7ac85a", "#ff9ab0", "#ffe066"][k], outline=None)
frog(p, 68, 84, .8); critter(p, 16, 128, KIND); S.append(p)

WORDS = ["심장까지 멈춰요", "폴짝", "3분의 2 가까이", "세포가 찢겨", "포도당", "세포 바깥에만", "7개월", "아직 아무도 몰라요", "장기 보관법"]
cams = [[(1.0, 540, 960), (1.3, 540, 1000)], [(1.0, 540, 960), (1.3, 600, 1000)], [(1.0, 540, 960), (1.3, 540, 960)], [(1.0, 540, 960), (1.4, 540, 940)],
        [(1.0, 540, 960), (1.3, 540, 900)], [(1.0, 540, 960), (1.3, 540, 900)], [(1.0, 540, 960), (1.3, 540, 1200)], [(1.0, 540, 960), (1.35, 540, 890)],
        [(1.0, 540, 960), (1.3, 540, 1000)]]
if __name__ == "__main__":
    info = make("woodfrog", S, SC, WORDS, T, ["얼었다가 봄에", "**다시 사는 개구리**"], ["겨울을 버티는 동물, 또 아는 거 있나요?", "댓글로 알려 주세요"],
                (["얼었다가", "**다시 산다**고?"], "포도당", "cyan"), cams, render=len(sys.argv) > 1)
    if isinstance(info, dict): print(json.dumps(info))
