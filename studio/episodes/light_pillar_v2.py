"""2026-12-10 빛기둥 — v2 형식(2~3초 컷·느린 줌·외곽선 한 줄 자막·고정 제목 없음). 그림은 light_pillar.py 장면 재사용."""
import math, random, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE)); sys.path.insert(0, HERE)
from engine import *
import light_pillar as L

v = Video("light_pillar_v2", ["가로등 빛기둥,", "빛은 **위로 안 간다?**"], L.AMB, bg=("#26477e", "#060a14"))
v.v2 = True
v.hook_art = L.v.hook_art
rr = random.Random(31)
SNOW = [(rr.uniform(0, 1080), rr.uniform(0, 1920), rr.uniform(2, 6), rr.uniform(40, 120)) for _ in range(90)]


rb = random.Random(5)
SKY = []
x = -20
while x < 1100:
    w = rb.uniform(70, 160); h = rb.uniform(80, 260)
    wins = [(x + rb.uniform(10, w - 20), 1180 - rb.uniform(20, h - 20)) for _ in range(int(w * h / 3500))]
    SKY.append((x, w, h, wins)); x += w + rb.uniform(-10, 20)
FLAKES = [(rr.uniform(0, 1080), rr.uniform(0, 1920), rr.uniform(10, 22), rr.uniform(120, 200)) for _ in range(10)]


def ambient(T):
    """꽉 찬 겨울밤 거리: 하늘 빛번짐 + 먼 건물 실루엣과 창불 + 앞쪽 큰 흐린 눈송이 + 내리는 눈."""
    g = ['<rect x="0" y="700" width="1080" height="520" fill="#ffb547" opacity=".07" filter="url(#glow)"/>']
    for x, w, h, wins in SKY:
        g.append(f'<rect x="{x:.0f}" y="{1180 - h:.0f}" width="{w:.0f}" height="{h + 120:.0f}" fill="#0a1222" opacity=".85"/>')
        g += [f'<rect x="{wx:.0f}" y="{wy:.0f}" width="10" height="14" fill="#ffcf7a" opacity=".55"/>' for wx, wy in wins]
    g.append('<rect x="0" y="1180" width="1080" height="740" fill="#0b111d"/>')
    g += [f'<circle cx="{(fx + 40 * math.sin(T * .6 + i)) % 1080:.0f}" cy="{(fy + sp * T) % 1920:.0f}" r="{r:.0f}" fill="#fff" opacity=".18" filter="url(#soft)"/>'
          for i, (fx, fy, r, sp) in enumerate(FLAKES)]
    return "".join(g) + "".join(f'<circle cx="{(x + 25 * math.sin(T * .8 + i)) % 1080:.0f}" cy="{(y + sp * T) % 1920:.0f}" r="{r:.1f}" fill="#fff" opacity="{r / 9:.2f}"/>'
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
