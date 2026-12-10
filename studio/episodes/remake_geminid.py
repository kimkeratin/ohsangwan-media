"""재제작: 쌍둥이자리 유성우는 혜성이 만든 게 아니다 (원본 zKSJQaeu5kU, 음성 job_9b7aab05 0~9줄)."""
import sys, os, json, math, random
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.dirname(HERE))
from pxkit import *
from critters import critter, pick
from remake import make

KIND = pick("remake_geminid_b")
SC = json.load(open(os.path.join(ROOT, "work/remake_scripts.json")))["geminid"]
T = json.load(open(os.path.join(ROOT, "work/remake_timings.json")))["geminid"]["T"]


def meteor(p, x, y, L=14, col="#fff2c4"):
    for i in range(L):
        c = col if i < 4 else ("#ffcf7a" if i < 9 else "#a07a50")
        p.dot(x - i, y - i * .7, c)
    p.dot(x + 1, y, "#ffffff")


def night_hill(p, seed=1):
    night_sky(p, 130, seed)
    for x in range(W):
        h = 120 + 5 * math.sin(x * .07 + seed)
        for y in range(int(h), H): p.dot(x, y, "#e8eeff" if y < h + 2 else ("#c9d4f2" if y < h + 20 else "#aab8e0"))


S = []
# 1 별똥별 → 돌덩이가 흘림
p = Px(); night_hill(p, 1); r = random.Random(1)
for _ in range(9): meteor(p, r.randint(20, 88), r.randint(10, 90))
rock(p, 72, 22, 6, 3); critter(p, 22, 112, KIND); S.append(p)
# 2 얼음도 없는 돌이 어떻게?
p = Px(); space(p, 2); rock(p, 40, 74, 18, 4)
p.rect(64, 40, 16, 16, "#bfe8ff", outline="#3a5a8a", light="#ffffff")
p.line([(62, 38), (82, 58)], "#ff5a5a", 2, outline=None); p.line([(82, 38), (62, 58)], "#ff5a5a", 2, outline=None)
S.append(p)
# 3 보통은 혜성 먼지 띠를 지구가 지날 때
p = Px(); space(p, 3)
for k in range(60):
    t = k / 60; x = 8 + 74 * t; y = 110 - 70 * t + 6 * math.sin(t * 9)
    p.dot(x + random.Random(k).randint(-3, 3), y + random.Random(k + 1).randint(-3, 3), "#c8b8a0")
p.glow(78, 40, 8, "#9fd8ff", 1.0); p.ell(78, 40, 4, 4, "#e6f6ff", outline="#3a5a8a")
for k in range(5): p.line([(78, 40), (60 - k * 2, 30 + k * 4)], "#9fd8ff", 1, outline=None)
earth(p, 30, 120, 10); S.append(p)
# 4 엄마는 지름 6km 소행성 파에톤
p = Px(); space(p, 4); rock(p, 45, 74, 26, 7); S.append(p)
# 5 태양에 수성 절반 거리까지
p = Px(); space(p, 5); sun(p, 30, 74, 9)
for a in range(0, 360, 6): p.dot(30 + 18 * math.cos(math.radians(a)), 74 + 18 * math.sin(math.radians(a)), "#9aa3b8")
for a in range(0, 360, 4):
    rad = math.radians(a); p.dot(30 - 4 + 44 * math.cos(rad) + 40, 74 + 24 * math.sin(rad), "#ffcf7a") if False else None
for a in range(0, 360, 3):
    rad = math.radians(a); p.dot(64 + 40 * math.cos(rad), 74 + 22 * math.sin(rad), "#ffb547")
rock(p, 26, 74, 3, 8); S.append(p)
# 6 750도 달궈졌다 식으며 갈라짐
p = Px(); space(p, 6); p.glow(45, 74, 30, "#ff7a2a", 1.3); rock(p, 45, 74, 22, 9, "#8a3a2a", "#5a2418")
for pts in ([(28, 66), (38, 72), (44, 84), (56, 80), (64, 90)], [(46, 56), (48, 68), (40, 74)]): p.line(pts, "#ffcf3f", 2, outline=None)
S.append(p)
# 7 꼬리는 나트륨 가스
p = Px(); space(p, 7); sun(p, 82, 30, 14, flames=False)
for k in range(14): p.line([(46, 80), (10 - k, 100 + k * 3)], "#ffe066" if k % 2 else "#ffd040", 1, outline=None)
p.glow(30, 100, 20, "#ffe066", .8); rock(p, 46, 80, 6, 10); S.append(p)
# 8 지금 흘리는 양 ≪ 유성우 먼지
p = Px(); space(p, 8)
r = random.Random(8)
for _ in range(6): p.dot(20 + r.randint(-3, 3), 118 + r.randint(-2, 2), "#ffe066")
for _ in range(160): p.dot(64 + r.randint(-12, 12), 70 + r.randint(-40, 48), "#ffb547")
p.line([(8, 124), (82, 124)], "#9aa3b8", 1, outline=None); S.append(p)
# 9 수천 년 전 10억 톤이 한 번에 깨져
p = Px(); space(p, 9); rock(p, 34, 80, 16, 11)
rock(p, 66, 50, 9, 12)
r = random.Random(9)
for _ in range(40): p.dot(50 + r.randint(-14, 24), 64 + r.randint(-18, 18), "#ffb547")
S.append(p)
# 10 별똥별 = 부서진 바위 부스러기
p = Px(); night_hill(p, 10); r = random.Random(10)
for _ in range(12): meteor(p, r.randint(20, 88), r.randint(10, 100))
critter(p, 45, 112, KIND); S.append(p)

WORDS = ["돌덩이가 흘린", "부스러기를 흘릴까요", "혜성", "소행성 파에톤", "수성의 절반 거리", "750도", "나트륨 가스", "설명 못 한다", "10억 톤", "바위 부스러기"]
cams = [[(1.0, 540, 960), (1.3, 600, 700)], [(1.0, 540, 960), (1.3, 540, 890)], [(1.0, 540, 960), (1.3, 540, 900)], [(1.0, 540, 960), (1.4, 540, 890)],
        [(1.0, 540, 960), (1.35, 400, 890)], [(1.0, 540, 960), (1.4, 540, 890)], [(1.0, 540, 960), (1.3, 400, 1100)], [(1.0, 540, 960), (1.3, 540, 1000)],
        [(1.0, 540, 960), (1.35, 540, 860)], [(1.0, 540, 960), (1.25, 540, 1100)]]
if __name__ == "__main__":
    info = make("geminid", S, SC, WORDS, T, ["12월 별똥별의 정체", "**혜성 아닌 돌덩이**"], ["이번 주말 별똥별 보러 갈 거예요?", "댓글로 알려 주세요"],
                (["별똥별 엄마가", "**돌덩이**라고?"], "바위 혜성", "amber"), cams, render=len(sys.argv) > 1)
    if isinstance(info, dict): print(json.dumps(info))
