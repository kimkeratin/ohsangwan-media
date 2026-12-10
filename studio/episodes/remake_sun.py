"""재제작: 태양은 불타지 않는다 (원본 cKcs1i0R2ks, 음성 job_c433519d 10~18줄)."""
import sys, os, json, math, random
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.dirname(HERE))
from pxkit import *
from critters import critter, pick
from remake import make

KIND = pick("remake_sun")
SC = json.load(open(os.path.join(ROOT, "work/remake_scripts.json")))["sun"]
T = json.load(open(os.path.join(ROOT, "work/remake_timings.json")))["sun"]["T"]
S = []
# 1 불덩이 같지만 불이 아니다
p = Px(); p.vgrad(["#ff9a4a", "#ffc46a", "#ffe6a8"], 0, 120); hills(p, 118, 1, ("#c87a3a", "#a85a2a", "#8a4422"))
sun(p, 45, 60, 22); critter(p, 22, 116, KIND); S.append(p)
# 2 석탄이었다면 몇천 년 만에
p = Px(); space(p, 2)
for k in range(28):
    a = 2 * math.pi * k / 28; rr = 14 + (k % 3) * 5
    rock(p, 45 + rr * math.cos(a), 70 + rr * math.sin(a), 5, seed=k, col="#2a2a30", sh="#18181c")
p.glow(45, 70, 22, "#ff7a2a", 1.2)
for k in range(10):
    x = 30 + k * 3; p.line([(x, 52), (x + 2, 44 - (k % 3) * 3)], "#ffb020", 2, outline=None)
hourglass(p, 72, 122, .15); S.append(p)
# 3 46억 년째 빛남
p = Px(); space(p, 3); sun(p, 45, 56, 18)
hourglass(p, 45, 118, .9); critter(p, 18, 126, KIND); S.append(p)
# 4 중력이 중심을 눌러 1500만 도
p = Px(); space(p, 4)
for r_, c in [(34, "#ff8a20"), (26, "#ffb030"), (18, "#ffd860"), (10, "#fff2c4")]:
    p.ell(45, 74, r_, r_, c, outline="#c85a10" if r_ == 34 else None)
p.glow(45, 74, 12, "#ffffff", 1.3)
for k in range(8):
    a = math.radians(45 * k)
    arrow(p, 45 + 46 * math.cos(a), 74 + 46 * math.sin(a), 45 + 37 * math.cos(a), 74 + 37 * math.sin(a), "#9fd8ff")
S.append(p)
# 5 수소 원자핵이 합쳐져 헬륨
p = Px(); p.vgrad(["#3a0a0a", "#7a1a10", "#c84a20"], 0, H); p.glow(45, 74, 30, "#ffd860", 1.0)
p.ell(24, 74, 7, 7, "#ff6a5a", outline=OUT, light="#ffb0a0"); p.ell(66, 74, 7, 7, "#ff6a5a", outline=OUT, light="#ffb0a0")
arrow(p, 32, 74, 38, 74, "#ffffff"); arrow(p, 58, 74, 52, 74, "#ffffff")
p.ell(45, 110, 9, 9, "#ffe066", outline=OUT, light="#fff6b0"); p.ell(42, 108, 3, 3, "#ff6a5a", outline=None); p.ell(48, 112, 3, 3, "#6ab0ff", outline=None)
for k in range(8): sparkle(p, 45 + 12 * math.cos(k), 92 + 6 * math.sin(k), 2, "#fff2c4")
S.append(p)
# 6 사라진 아주 작은 질량 → 엄청난 에너지
p = Px(); space(p, 6)
for k in range(24):
    a = 2 * math.pi * k / 24; L = 30 + (k % 3) * 8
    p.line([(45 + 6 * math.cos(a), 74 + 6 * math.sin(a)), (45 + L * math.cos(a), 74 + L * math.sin(a))], "#fff2a8" if k % 2 else "#ffcf3f", 1, outline=None)
p.glow(45, 74, 24, "#ffffff", 1.5); p.ell(45, 74, 3, 3, "#ffffff", outline=None); S.append(p)
# 7 매초 400만 톤이 빛이 되어도 50억 년 더
p = Px(); space(p, 7); sun(p, 30, 50, 16); earth(p, 72, 118, 9)
for k in range(5): arrow(p, 44 + k * 2, 58 + k * 6, 64 - k, 112 - k * 2, "#ffe680", 1)
hourglass(p, 20, 120, .7); S.append(p)
# 8 에너지가 표면까지 수만 년
p = Px(); space(p, 8)
p.ell(45, 74, 38, 38, "#ff9a30", outline="#c85a10"); p.ell(45, 74, 30, 30, "#ffb840", outline=None); p.ell(45, 74, 10, 10, "#fff2c4", outline=None)
r = random.Random(8); x, y = 45, 74; pts = [(x, y)]
for _ in range(40):
    x = min(80, max(10, x + r.choice([-4, -3, 3, 4]))); y = min(110, max(38, y + r.choice([-4, -3, 3, 4]))); pts.append((x, y))
    if math.hypot(x - 45, y - 74) > 36: break
p.line(pts, "#ffffff", 1, outline=None); p.ell(pts[-1][0], pts[-1][1], 2, 2, "#ffffff", outline=None); S.append(p)
# 9 오늘 얼굴에 닿은 햇빛은 4만 년 전 출발
p = Px(); day_sky(p); hills(p, 116, 9); sun(p, 70, 24, 10)
for k in range(4): p.line([(64 - k * 3, 32 + k), (30 - k * 2, 100 + k)], "#fff2a8", 1, outline=None)
critter(p, 28, 108, KIND)
for (x, y) in [(36, 96), (40, 92)]: sparkle(p, x, y, 2, "#fff2a8")
S.append(p)

WORDS = ["불에 타는 게 아니에요", "몇천 년", "46억 년", "1500만 도", "헬륨", "엄청난 에너지", "400만 톤", "수만 년", "4만 년 전"]
cams = [[(1.0, 540, 960), (1.3, 540, 720)], [(1.0, 540, 960), (1.3, 540, 840)], [(1.0, 540, 960), (1.3, 540, 1300)], [(1.0, 540, 960), (1.4, 540, 890)],
        [(1.0, 540, 960), (1.3, 540, 1100)], [(1.0, 540, 960), (1.5, 540, 890)], [(1.0, 540, 960), (1.3, 700, 1200)], [(1.0, 540, 960), (1.35, 540, 890)],
        [(1.0, 540, 960), (1.3, 400, 1200)]]
if __name__ == "__main__":
    info = make("sun", S, SC, WORDS, T, ["태양은", "**불타지 않는다?**"], ["오늘 햇빛, 4만 년 전 출발이라니 신기하죠?", "댓글로 알려 주세요"],
                (["태양은 사실", "**불이 아니다**"], "4만 년 전 빛", "blue"), cams, render=len(sys.argv) > 1)
    if isinstance(info, dict): print(json.dumps(info))
