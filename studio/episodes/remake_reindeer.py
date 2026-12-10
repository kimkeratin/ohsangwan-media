"""재제작: 순록 눈이 겨울마다 색이 바뀌는 이유 (원본 atla0XdkFDk, 원래 무음 — 자막 + 배경음)."""
import sys, os, json, math, random
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.dirname(HERE))
from pxkit import *
from critters import critter, pick
from remake import make

KIND = pick("remake_reindeer")
D = json.load(open(os.path.join(ROOT, "work/remake_silent.json")))["reindeer"]
SC = [c.replace("\n", " ") for c in D["caps"]]; T = D["T"]


def arctic(p, seed=1, aurora=True):
    night_sky(p, 120, seed)
    if aurora:
        for k in range(30):
            x = k * 3; p.line([(x, 20 + 8 * math.sin(k * .35)), (x, 44 + 8 * math.sin(k * .35))], "#5fe39a" if k % 2 else "#4ac0a0", 1, outline=None)
    snow_ground(p, 118)


S = []
# 1 크리스마스쯤 파랗게 변하는 눈
p = Px(); arctic(p, 1); reindeer(p, 40, 92, 2.0); critter(p, 76, 116, KIND); S.append(p)
# 2 여름엔 황금빛, 겨울엔 짙은 파랑
p = Px(); p.vgrad(["#ffcf7a", "#ffb35c"], 0, 80); p.vgrad(["#141a45", "#2e2f73"], 80, H); p.stars(20, 70, 2) if False else None
eye_big(p, 45, 40, 18, "#f2b84b"); eye_big(p, 45, 120, 18, "#3a7fd8")
p.line([(0, 80), (W, 80)], "#ffffff", 1, outline=None); S.append(p)
# 3 눈 안쪽의 거울 같은 반사판
p = Px(); p.vgrad(["#1a1a3a", "#2a2a5a"], 0, H)
p.ell(45, 76, 34, 34, "#f4ecd8", outline=OUT); p.ell(45, 76, 30, 30, "#2a2a3a", outline=None)
for a in range(200, 340, 4):
    rad = math.radians(a); p.dot(45 + 31 * math.cos(rad + math.pi), 76 + 31 * math.sin(rad + math.pi), "#5fd8ff")
p.ell(16, 76, 4, 10, "#9fd8ff", outline=OUT); p.glow(45, 104, 10, "#5fd8ff", 1.0); S.append(p)
# 4 빛을 한 번 더 튕겨서 더 잘 보이게
p = Px(); p.vgrad(["#05081c", "#141a45"], 0, H); p.stars(40, 160, 4)
eye_big(p, 45, 76, 20, "#5fd8ff"); p.glow(45, 76, 16, "#5fd8ff", .8)
arrow(p, 8, 60, 34, 72, "#ffe066"); arrow(p, 56, 72, 82, 60, "#5fd8ff"); S.append(p)
# 5 북극의 긴 겨울 밤, 동공을 활짝
p = Px(); arctic(p, 5, False); p.ell(70, 24, 6, 6, "#fff4cf", outline=None); reindeer(p, 40, 96, 1.6)
eye_big(p, 22, 40, 10, "#2a2a3a"); S.append(p)
# 6 눈 속 압력이 올라간다
p = Px(); p.vgrad(["#1a1a3a", "#2a2a5a"], 0, H); eye_big(p, 45, 76, 22, "#5fd8ff")
for k in range(8):
    a = math.radians(45 * k); arrow(p, 45 + 40 * math.cos(a), 76 + 34 * math.sin(a), 45 + 30 * math.cos(a), 76 + 25 * math.sin(a), "#ff8a5a")
S.append(p)
# 7 섬유 사이가 좁아지면 황금빛→파란빛
p = Px(); p.vgrad(["#1a1a3a", "#2a2a5a"], 0, H)
for i in range(6): p.line([(10, 30 + i * 8), (40, 30 + i * 8)], "#d9c08a", 2, outline=None)
for i in range(10): p.line([(50, 30 + i * 4), (80, 30 + i * 4)], "#d9c08a", 2, outline=None)
p.glow(25, 100, 10, "#f2b84b", 1.2); p.ell(25, 100, 6, 6, "#f2b84b", outline=None)
p.glow(65, 100, 10, "#5b9bff", 1.2); p.ell(65, 100, 6, 6, "#5b9bff", outline=None)
arrow(p, 36, 100, 54, 100, "#ffffff"); S.append(p)
# 8 어둠 속 예민함, 선명함은 조금 포기
p = Px(); arctic(p, 8, False); reindeer(p, 30, 96, 1.4)
for k in range(5): p.ell(62 + k * 4, 112, 3, 2, "#9ac07a", outline=OUT)
p.glow(22, 86, 6, "#5fd8ff", 1.0); S.append(p)
# 9 산타 썰매의 진짜 길잡이는 순록 눈
p = Px(); arctic(p, 9); reindeer(p, 26, 84, 1.3)
p.poly([(50, 86), (80, 86), (84, 96), (52, 96)], "#c83a3a", outline=OUT, shade="#a02a2a"); p.line([(48, 100), (86, 100)], "#d9c08a", 2, outline=None)
p.line([(34, 88), (50, 90)], "#8a5a3a", 1, outline=None); critter(p, 66, 78, KIND); S.append(p)

WORDS = ["파랗게 변해요", "짙은 파란색", "거울 같은 반사판", "한 번 더", "활짝 연 채", "압력", "파란빛", "예민하게", "순록 눈"]
cams = [[(1.0, 540, 960), (1.35, 420, 900)], [(1.0, 540, 960), (1.3, 540, 1400)], [(1.0, 540, 960), (1.35, 540, 900)], [(1.0, 540, 960), (1.35, 540, 900)],
        [(1.0, 540, 960), (1.3, 400, 1000)], [(1.0, 540, 960), (1.3, 540, 900)], [(1.0, 540, 960), (1.3, 540, 1100)], [(1.0, 540, 960), (1.3, 400, 1050)],
        [(1.0, 540, 960), (1.3, 500, 1000)]]
if __name__ == "__main__":
    info = make("reindeer", S, SC, [], T, ["순록 눈은 왜 겨울에", "**파랗게 변할까?**"], ["순록 눈, 파랗게 바뀌는 거 알았나요?", "댓글로 알려 주세요"],
                (["순록 눈이", "**파랗게** 빛난다?"], "겨울 한정", "blue"), cams, render=len(sys.argv) > 1)
    if isinstance(info, dict): print(json.dumps(info))
