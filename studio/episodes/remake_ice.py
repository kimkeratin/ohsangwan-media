"""재제작: 영하 20도에서도 얼음이 미끄러운 진짜 이유 (원본 ErO6EyWYi2Q, 원래 무음 — 자막 + 배경음)."""
import sys, os, json, math, random
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.dirname(HERE))
from pxkit import *
from critters import critter, pick
from remake import make

KIND = pick("remake_ice_b")
D = json.load(open(os.path.join(ROOT, "work/remake_silent.json")))["ice"]
SC = [c.replace("\n", " ") for c in D["caps"]]; T = D["T"]


def rink(p, seed=1):
    p.vgrad(["#9fd0ff", "#cfe8ff"], 0, 90)
    for x in range(0, W, 14): p.poly([(x, 90), (x + 7, 72), (x + 14, 90)], "#3a6a8a", outline="#1f3a5a")
    p.vgrad(["#dff4ff", "#a8d8f0"], 90, H)
    r = random.Random(seed)
    for _ in range(12): x, y = r.randrange(W), r.randrange(96, H); p.line([(x, y), (x + 6, y)], "#ffffff", 1, outline=None)


def skate(p, x, y):
    p.rect(x - 6, y - 8, 10, 8, "#5a3a2a", outline=OUT); p.line([(x - 8, y + 1), (x + 6, y + 1)], "#c8d0e0", 1, outline=OUT)


def molecules(p, x0, y0, cols, rows, wobble_top=False, layer=False):
    for j in range(rows):
        for i in range(cols):
            dx = (math.sin(i * 1.7 + j) * 1.5 if (wobble_top and j == 0) else 0)
            p.ell(x0 + i * 8 + dx, y0 + j * 8, 2.6, 2.6, "#9fd8ff" if not (layer and j == 0) else "#5fb8ff", outline="#3a6a9a")
            if i < cols - 1 and not (wobble_top and j == 0): p.line([(x0 + i * 8 + 3, y0 + j * 8), (x0 + i * 8 + 5, y0 + j * 8)], "#ffffff", 1, outline=None)
    if layer: p.rect(x0 - 4, y0 - 5, cols * 8, 3, "#5fb8ff", outline=None)


S = []
# 1 학교에서 배운 설명은 틀렸다
p = Px(); rink(p, 1); critter(p, 45, 104, KIND)
for k in range(3): p.line([(30 - k * 4, 124), (40 - k * 4, 124)], "#ffffff", 1, outline=None)
S.append(p)
# 2 압력 때문에 녹아서 미끄럽다?
p = Px(); rink(p, 2); skate(p, 45, 100); arrow(p, 45, 70, 45, 88, "#ff8a5a")
p.ell(45, 103, 8, 1.5, "#5fb8ff", outline=None); S.append(p)
# 3 녹는점은 고작 몇 도
p = Px(); rink(p, 3); skate(p, 30, 104)
p.rect(62, 40, 8, 60, "#ffffff", outline=OUT); p.ell(66, 104, 7, 7, "#ff5a5a", outline=OUT); p.rect(64, 78, 4, 22, "#ff5a5a", outline=None)
for k in range(6): p.line([(70, 46 + k * 9), (73, 46 + k * 9)], OUT, 1, outline=None)
S.append(p)
# 4 영하 20도 스키장에서는?
p = Px(); p.vgrad(["#6ab0f0", "#cfe8ff"], 0, H)
for x in range(W): 
    h = 40 + x * 1.0
    for y in range(int(h), H): p.dot(x, y, "#eef6ff" if (x + y) % 7 else "#d8e8f8")
critter(p, 30, 62, KIND); p.line([(18, 74), (40, 80)], "#ff5a5a", 2, outline=OUT)
p.rect(70, 30, 8, 40, "#ffffff", outline=OUT); p.rect(72, 56, 4, 14, "#5b9bff", outline=None); S.append(p)
# 5 비밀은 얼음 표면
p = Px(); rink(p, 5); p.ell(45, 70, 24, 24, "#e6f6ff", outline=OUT); molecules(p, 30, 62, 4, 3)
p.line([(62, 88), (74, 104)], "#8a5a3a", 4, outline=OUT); S.append(p)
# 6 안쪽은 꽉, 맨 위는 흔들
p = Px(); p.vgrad(["#0f2a4a", "#1a3a6a"], 0, H); molecules(p, 9, 50, 10, 8, wobble_top=True)
for i in range(10): p.line([(9 + i * 8 - 2, 42), (9 + i * 8 + 2, 40)], "#ffe066", 1, outline=None)
S.append(p)
# 7 영하에서도 물처럼 움직이는 얇은 층
p = Px(); p.vgrad(["#0f2a4a", "#1a3a6a"], 0, H); molecules(p, 9, 56, 10, 8, layer=True)
p.glow(45, 50, 30, "#5fb8ff", .6); S.append(p)
# 8 1859년 패러데이
p = Px(); p.vgrad(["#3a2a1a", "#5a4028"], 0, H)
p.rect(16, 90, 58, 36, "#f4ecd8", outline=OUT, shade="#d8cca8"); p.line([(45, 90), (45, 126)], "#c8b890", 1, outline=None)
for k in range(5): p.line([(20, 96 + k * 5), (40, 96 + k * 5)], "#8a7a5a", 1, outline=None)
p.rect(66, 60, 4, 26, "#f4ecd8", outline=OUT); p.glow(68, 56, 8, "#ffcf7a", 1.3); p.ell(68, 56, 2, 3, "#ffe066", outline=None)
p.line([(56, 84), (62, 70)], "#ffffff", 1, outline=None); S.append(p)
# 9 지금도 연구 중
p = Px(); p.vgrad(["#e8eef8", "#c8d4e8"], 0, H)
p.rect(36, 50, 10, 40, "#5a6070", outline=OUT); p.rect(30, 90, 30, 8, "#5a6070", outline=OUT); p.rect(26, 110, 40, 6, "#3a4050", outline=OUT)
p.ell(41, 46, 6, 4, "#5a6070", outline=OUT); p.rect(48, 96, 16, 4, "#bfe8ff", outline=OUT)
critter(p, 74, 108, KIND); S.append(p)
# 10 결론: 밟기 전부터 이미 미끄럽다
p = Px(); rink(p, 10); critter(p, 50, 104, KIND)
for k in range(4): p.line([(20 - k * 3, 118 + k), (38 - k * 3, 118 + k)], "#ffffff", 1, outline=None)
S.append(p)

cams = [[(1.0, 540, 960), (1.3, 540, 1100)]] * 10
if __name__ == "__main__":
    info = make("ice", S, SC, [], T, ["얼음은 왜", "**미끄러울까?**"], ["빙판길에서 미끄러진 적 있나요?", "댓글로 알려 주세요"],
                (["압력 때문에", "**녹는 게 아니다**"], "영하 20도", "cyan"), cams, render=len(sys.argv) > 1)
    if isinstance(info, dict): print(json.dumps(info))
