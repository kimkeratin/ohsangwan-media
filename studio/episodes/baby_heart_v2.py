"""2026-12-10 아기 심장 — v2 형식(잘 되는 쇼츠 분석 반영: 2~3초 컷·느린 줌·외곽선 한 줄 자막·고정 제목 없음).
그림은 baby_heart.py 장면을 그대로 쓰고, 카메라·배경·자막만 바꾼다."""
import math, random, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE)); sys.path.insert(0, HERE)
from engine import *
import baby_heart as B

v = Video("baby_heart_v2", ["아기 심장은", "**첫 숨**에 바뀐다"], B.RED, bg=("#7a2c4e", "#1c0a18"))
v.v2 = True
v.hook_art = B.v.hook_art
rr = random.Random(21)
BOKEH = [(rr.uniform(0, 1080), rr.uniform(0, 1920), rr.uniform(20, 70), rr.uniform(.04, .12), rr.uniform(8, 22)) for _ in range(26)]


VESSELS = [(rr.uniform(-200, 1000), rr.uniform(300, 1700), rr.uniform(.6, 1.4), rr.uniform(0, 6)) for _ in range(7)]


def ambient(T):
    """화면을 꽉 채우는 배 속 분위기: 큰 따뜻한 빛 두 덩이 + 흐릿한 혈관 곡선 + 떠다니는 빛망울."""
    g = [f'<circle cx="{300 + 80 * math.sin(T * .3):.0f}" cy="{620 + 60 * math.cos(T * .25):.0f}" r="420" fill="#ff7a9a" opacity=".22" filter="url(#glow)"/>',
         f'<circle cx="{820 + 70 * math.cos(T * .27):.0f}" cy="{1180 + 50 * math.sin(T * .3):.0f}" r="460" fill="#ffb36b" opacity=".14" filter="url(#glow)"/>']
    for x, y, s, ph in VESSELS:
        g.append(f'<path d="M {x:.0f} {y + 20 * math.sin(T * .5 + ph):.0f} c {180 * s:.0f} -120 {360 * s:.0f} 120 {560 * s:.0f} 0 s {360 * s:.0f} -120 {560 * s:.0f} 0" '
                 f'stroke="#ff8fa6" stroke-width="{26 * s:.0f}" fill="none" opacity=".10" stroke-linecap="round" filter="url(#soft)"/>')
    return "".join(g) + "".join(f'<circle cx="{x + 30 * math.sin(T * .4 + i):.0f}" cy="{(y - sp * T) % 1920:.0f}" r="{r:.0f}" fill="#ff9aa8" opacity="{o:.2f}" filter="url(#soft)"/>'
                   for i, (x, y, r, o, sp) in enumerate(BOKEH))


v.ambient = ambient
v.cams = [[(1.25, 560, 900), (1.0, 540, 880)],
          [(1.0, 540, 880), (1.2, 640, 820)],
          [(1.35, 330, 720), (1.1, 560, 860)],
          [(1.4, 330, 840), (1.15, 720, 860)],
          [(1.6, 580, 860), (1.4, 540, 660)],
          [(1.3, 360, 860), (1.3, 760, 860)],
          [(1.1, 600, 820), (1.8, 560, 880)],
          [(1.6, 615, 660), (1.15, 440, 900)],
          [(1.0, 540, 860), (1.6, 655, 880)],
          [(1.0, 540, 880), (1.3, 540, 900)]]
for fn in B.FNS:
    v.scene(5.0, fn)
for a, b, c in B.v.caps:
    v.cap(a, b, c)

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    for T in (0.3, 1.5, 3.0, 4.0, 13.5, 22.0, 33.0, 37.5, 47.0):
        still(v, T, f"out/bv2_{T}.png")
