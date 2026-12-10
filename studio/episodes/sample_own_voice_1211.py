"""12/10 재출발 규칙 시안: 녹음된 내 목소리가 낯선 이유 (생활 공감형, 약 30초, 반응형 훅, 수미상관).
무음 시안 — 자막 타이밍은 내레이션 속도(약 7자/초)로 추정. 사용: python3 studio/episodes/sample_own_voice_1211.py [render]"""
import sys, os, json, math, random
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.dirname(HERE))
from px import *
import pxkit as k
from critters import critter, pick
from remake import thumb, split2, emph
from img_render import Ep

KIND = pick("own-voice")          # bear
D = os.path.join(ROOT, "media/sample_own_voice"); os.makedirs(D, exist_ok=True)

LINES = ["어? 녹음한 내 목소리, 왜 이래?",
         "근데 친구들은 이게 딱 내 목소리래요.",
         "비밀은 소리가 귀로 오는 길이 두 개라는 거예요.",
         "말할 때 소리는 공기로도 오고, 머리뼈를 타고도 와요.",
         "뼈로 오는 소리는 낮은 음이 잘 전해져서, 내 귀엔 더 굵게 들려요.",
         "녹음기는 공기로 온 소리만 담으니까 그게 빠진 거죠.",
         "그러니까 녹음된 그 목소리가 남들이 듣는 진짜 내 목소리예요.",
         "다음에 영상 찍으면 괜히 또 들어 보게 될걸요?"]
WORDS = ["왜 이래", "딱 내 목소리", "두 개", "머리뼈", "더 굵게", "공기로 온 소리만", "진짜 내 목소리", "또 들어 보게"]
CPS, GAP = 7.0, 0.15
T, t = [], 0.0
for l in LINES:
    d = len(l) / CPS; T.append([round(t, 3), round(d, 3)]); t += d + GAP

# ── 소품 ──
def room(p):
    p.vgrad(["#2a2050", "#3a2c68", "#4a3878", "#5a4488"], 0, 120)
    p.rect(0, 120, 90, 40, "#8a6a4a", outline=None); p.vgrad(["#9a7a58", "#6a4a32"], 120, H)
    p.rect(62, 20, 18, 22, "#1a2a5a", outline=OUT); p.dot(68, 26, "#ffffff"); p.dot(74, 31, "#cfd6ff"); p.dot(70, 36, "#ffffff")   # 창문 밤하늘
    p.rect(8, 30, 14, 10, "#ffcf7a", outline=OUT)                                                                       # 액자
def phone(p, x, y, s=1.0, screen="#1a1a2a"):
    p.rect(x - 7 * s, y - 12 * s, 14 * s, 24 * s, "#2a2a36", outline=OUT); p.rect(x - 6 * s, y - 10 * s, 12 * s, 19 * s, screen, outline=None)
def wave(p, x0, x1, y, amp, per, col, w=1):
    pts = [(x, y + amp * math.sin((x - x0) / per * 2 * math.pi)) for x in range(int(x0), int(x1) + 1)]
    p.line(pts, col, w)
def bars(p, x, y, hs, col_low="#ff9a3c", col_hi="#5fd8ff"):
    for i, h in enumerate(hs):
        c = col_low if i < len(hs) // 2 else col_hi
        p.rect(x + i * 5, y - h, 4, h, c, outline=OUT)
def bubble(p, x, y, sym):
    p.ell(x, y, 7, 6, "#ffffff", outline=OUT); p.poly([(x - 3, y + 5), (x - 6, y + 10), (x + 1, y + 5)], "#ffffff", outline=OUT)
    if sym == "?": p.line([(x - 2, y - 3), (x, y - 4), (x + 2, y - 2), (x, y), (x, y + 1)], "#3a2620", 1); p.dot(x, y + 3, "#3a2620")
    if sym == "ok": p.line([(x - 3, y), (x - 1, y + 2), (x + 3, y - 3)], "#3aa84a", 2)
    if sym == "!": p.rect(x, y - 4, 1, 5, "#ff5a5a", outline=None); p.dot(x, y + 3, "#ff5a5a")
def head(p, x, y, r=24, col="#a8754c", sh="#83583a"):
    """귀여운 큰 옆얼굴(곰): 오른쪽을 봄."""
    p.ell(x - r * .55, y - r * .8, r * .28, r * .28, col, shade=sh)                # 귀
    p.ell(x, y, r, r * .9, col, outline=OUT, shade=sh)
    p.ell(x + r * .85, y + r * .2, r * .35, r * .28, "#e8c8a0", outline=OUT)       # 주둥이
    p.dot(x + r * 1.15, y + r * .1, "#3a2620")
    p.ell(x + r * .35, y - r * .25, 2, 2, "#2a1a14", outline=None); p.dot(x + r * .3, y - r * .32, "#ffffff")
    p.ell(x - r * .25, y + r * .05, r * .22, r * .26, "#83583a", outline=OUT)      # 귀 구멍 자리(바깥 귀)
    return (x + r * 1.0, y + r * .35), (x - r * .25, y + r * .05)                  # 입, 귀

S = []
# 1 휴대폰에서 재생된 내 목소리에 깜짝 — 가늘고 뾰족한 파형
p = Px(); room(p); phone(p, 54, 78, 1.6, "#2a3a6a")
wave(p, 46, 63, 76, 4, 3, "#5fd8ff"); p.poly([(51, 92), (51, 98), (56, 95)], "#ffffff", outline=None)
critter(p, 28, 96, KIND); bubble(p, 16, 74, "!"); S.append(p)
# 2 친구들은 끄덕 — 맞는데?
p = Px(); room(p); critter(p, 20, 98, KIND); bubble(p, 8, 76, "?")
critter(p, 50, 98, "bunny"); critter(p, 74, 98, "cat"); bubble(p, 58, 72, "ok"); bubble(p, 82, 72, "ok"); S.append(p)
# 3 길이 두 개 — 큰 얼굴, 바깥 길(공기, 파랑) + 안쪽 길(뼈, 주황)
p = Px(); p.vgrad(["#141a3c", "#22285a", "#2e3470"]); m, e = head(p, 38, 88, 20)
arc = [(m[0] + 2 + 0, m[1])] + [(38 + 30 * math.cos(math.radians(a)), 82 - 36 * math.sin(math.radians(a))) for a in range(10, 181, 10)] + [(e[0] - 4, e[1])]
arc = [(m[0] + 3, m[1] - 2), (m[0] + 8, m[1] - 14)] + [(38 + 26 * math.cos(math.radians(a)), 70 - 22 * math.sin(math.radians(a))) for a in range(0, 181, 15)] + [(12, 80), (e[0] - 3, e[1])]
p.line(arc, "#5fd8ff", 2); k.arrow(p, 13, 84, e[0] - 3, e[1], "#5fd8ff")
for i in range(7):
    x = m[0] - 3 - i * (m[0] - 3 - e[0] - 3) / 6; y = m[1] - 1 - i * (m[1] - 1 - e[1]) / 6
    p.rect(x - 1, y - 1, 3, 3, "#ffb547", outline=None)
S.append(p)
# 4 공기로도, 머리뼈를 타고도 — 머리가 울림
p = Px(); p.vgrad(["#141a3c", "#22285a", "#2e3470"]); m, e = head(p, 40, 84)
for r in (27, 30, 33):
    for a in range(0, 360, 12):
        rr = math.radians(a); p.dot(40 + r * math.cos(rr), 84 + r * .9 * math.sin(rr), "#ffb547")
for i in range(3): wave(p, m[0] + 3, 88, m[1] - 4 + i * 0, 2, 4, "#5fd8ff")
p.glow(e[0], e[1], 8, "#ffffff", 1.2); S.append(p)
# 5 뼈로 오는 소리 = 낮은 음이 큼 — 굵고 느린 파형 + 낮은 음 막대 높음
p = Px(); p.vgrad(["#1a1230", "#2a1a48", "#3a2458"])
wave(p, 8, 82, 60, 9, 28, "#ffb547", 3)
bars(p, 25, 112, [26, 22, 18, 9, 7, 5]); critter(p, 72, 110, KIND); p.glow(36, 98, 14, "#ffb547", 0.9); S.append(p)
# 6 녹음기는 공기 소리만 — 마이크, 뼈 소리(주황)는 X, 낮은 음 막대 쪼그라듦
p = Px(); p.vgrad(["#0e1a30", "#14284a", "#1e3460"])
p.ell(24, 60, 8, 10, "#c8ccd8", outline=OUT, shade="#9aa0b0"); p.rect(22, 70, 4, 16, "#5a5a6a", outline=OUT)
for gx in range(18, 31, 3): p.line([(gx, 53), (gx, 67)], "#8a90a0", 1)
wave(p, 36, 86, 64, 3, 5, "#5fd8ff", 2); k.arrow(p, 40, 64, 34, 62, "#5fd8ff")
wave(p, 40, 84, 44, 6, 22, "#8a6a3a", 2); p.line([(52, 34), (72, 54)], "#ff5a5a", 3); p.line([(72, 34), (52, 54)], "#ff5a5a", 3)
bars(p, 30, 100, [5, 4, 4, 9, 8, 7]); critter(p, 76, 96, KIND); S.append(p)
# 7 남들이 듣는 진짜 내 목소리 — 휴대폰 파형 = 친구 귀에 들어가는 파형
p = Px(); room(p); phone(p, 20, 76, 1.2, "#2a3a6a"); wave(p, 15, 26, 74, 3, 3, "#5fd8ff")
wave(p, 30, 56, 70, 3, 3, "#5fd8ff"); critter(p, 66, 98, "bunny")
k.heart(p, 80, 72, 1.0); critter(p, 20, 104, KIND); S.append(p)
# 8 수미상관 — 첫 장면으로, 이번엔 웃으며 다시 재생
p = Px(); room(p); phone(p, 54, 78, 1.6, "#2a3a6a"); wave(p, 46, 63, 76, 4, 3, "#5fd8ff")
p.poly([(51, 92), (51, 98), (56, 95)], "#ffffff", outline=None); critter(p, 28, 96, KIND); k.sparkle(p, 14, 74, 3, "#ffd23f"); k.sparkle(p, 40, 70, 2, "#ffd23f"); S.append(p)

cams = [[(1.0, 540, 960), (1.2, 540, 1000)] for _ in S]
cams[0] = [(1.0, 540, 960), (1.25, 480, 1050)]; cams[4] = [(1.0, 540, 960), (1.2, 420, 1100)]

if __name__ == "__main__":
    paths = []
    for i, p in enumerate(S, 1):
        fp = os.path.join(D, f"s{i:02d}.png"); p.image().save(fp); paths.append(fp)
    tp = os.path.join(D, "thumb.png"); thumb(paths[0], ["녹음한 내 목소리", "**왜 이래?!**"], "남들은 이걸 들음", "cyan", tp)
    caps = [split2(emph(l, [w])) for l, w in zip(LINES, WORDS)]
    ep = Ep(paths, caps, T, cams, ["녹음한 내 목소리", "**왜 이래?!**"], end_q=None, hook_img=tp, snow=False, pixel=True)
    for s in (0.3, 1.5, 4.0, 9.0, 14.0, 19.5, 24.0, 29.0):
        ep.still(s, f"/tmp/claude-0/ov_{s}.png")
    if len(sys.argv) > 1:
        info = ep.render(os.path.join(ROOT, "out/sample_own_voice.mp4")); print(json.dumps(info))
    print("dur", ep.dur, "chars", sum(len(l) for l in LINES))
