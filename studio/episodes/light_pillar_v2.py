"""2026-12-10 빛기둥 — v2 형식(2~3초 컷·느린 줌·외곽선 한 줄 자막·고정 제목 없음). 그림은 light_pillar.py 장면 재사용."""
import math, random, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE)); sys.path.insert(0, HERE)
from engine import *
import light_pillar as L

v = Video("light_pillar_v2", ["가로등 빛기둥,", "빛은 **위로 안 간다?**"], L.AMB, bg=("#1c3360", "#04070e"))
v.v2 = True
v.hook_art = L.v.hook_art
rr = random.Random(31)
SNOW = [(rr.uniform(0, 1080), rr.uniform(0, 1920), rr.uniform(2, 6), rr.uniform(40, 120)) for _ in range(90)]


def ambient(T):
    return "".join(f'<circle cx="{(x + 25 * math.sin(T * .8 + i)) % 1080:.0f}" cy="{(y + sp * T) % 1920:.0f}" r="{r:.1f}" fill="#fff" opacity="{r / 9:.2f}"/>'
                   for i, (x, y, r, sp) in enumerate(SNOW))


v.ambient = ambient
v.cams = [[(1.0, 540, 880), (1.5, 540, 780)],
          [(1.2, 420, 850), (1.2, 640, 860)],
          [(1.0, 540, 850), (1.5, 540, 830)],
          [(1.3, 400, 860), (1.4, 800, 840)],
          [(1.2, 540, 760), (1.2, 540, 900)],
          [(1.0, 520, 880), (1.5, 520, 700)],
          [(1.0, 520, 800), (1.4, 520, 680)],
          [(1.3, 540, 700), (1.0, 540, 880)],
          [(1.0, 520, 880), (1.4, 520, 800)],
          [(1.0, 540, 880), (1.25, 540, 820)]]
for fn in L.FNS:
    v.scene(5.0, fn)
for a, b, c in L.v.caps:
    v.cap(a, b, c)

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    for T in (1.5, 4.0, 13.5, 27.0, 33.0, 38.0, 47.0):
        still(v, T, f"out/lv2_{T}.png")
