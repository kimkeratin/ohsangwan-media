"""픽셀아트 직접 그리기 견본(해마). 1픽셀 = 12px."""
import sys, os, random, subprocess
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pixel_sprites import sprite, SEAHORSE, BABY
from engine import Video, still
PX = 12
rnd = random.Random(5)
PAL = {"o": "#2a1408", "Y": "#ff9a3c", "W": "#ffffff", "k": "#111111", "f": "#ffd08a", "B": "#ffd9a8", "b": "#e98a3a"}
BPAL = {"o": "#2a1408", "Y": "#ffcf7a"}

def bg():
    s = []
    bands = ["#5fe0ee", "#47cbe2", "#33b2d6", "#2397c6", "#187db3", "#10679d"]
    for i, c in enumerate(bands): s.append(f'<rect x="0" y="{i*240}" width="1080" height="240" fill="{c}"/>')
    s.append('<rect x="0" y="1440" width="1080" height="480" fill="#0b5689"/>')
    for x in (96, 396, 744):  # 빛줄기(계단식)
        for k in range(20): s.append(f'<rect x="{x + k*12}" y="{k*72}" width="72" height="72" fill="#ffffff" opacity=".08"/>')
    s.append('<rect x="0" y="1500" width="1080" height="420" fill="#e8c98e"/><rect x="0" y="1500" width="1080" height="12" fill="#c9a56a"/>')
    for x in (120, 168, 948):  # 해초
        for k in range(18): s.append(f'<rect x="{x + (k//3 % 2)*12}" y="{1500 - k*24}" width="24" height="24" fill="#2e9a6a"/>')
    for _ in range(16):
        x, y = rnd.randrange(0, 90)*12, rnd.randrange(50, 120)*12
        s.append(f'<rect x="{x}" y="{y}" width="24" height="24" fill="none" stroke="#e8fbff" stroke-width="6" opacity=".7"/>')
    return "".join(s)

BG = bg()
def scene(t, d):
    bob = (int(t * 3) % 2) * 12
    s = BG + sprite(SEAHORSE, PAL, 360, 620 + bob, 24)
    for k in range(10):  # 새끼들이 차례로 나와 올라감
        p = (t * 0.6 + k * 0.1) % 1.0
        x = 420 - k*36 + (k % 3)*24; y = int(980 - p * 420) // 12 * 12
        s += sprite(BABY, BPAL, x, y, 12)
    # 노란 동그라미(픽셀 링)
    cx, cy, r = 456, 900, 132
    import math
    for a in range(0, 360, 6):
        x = int(cx + r*math.cos(math.radians(a)))//12*12; y = int(cy + r*math.sin(math.radians(a)))//12*12
        s += f'<rect x="{x}" y="{y}" width="12" height="12" fill="#ffd23f"/>'
    return s

v = Video("pixel_seahorse", ["새끼를 낳는 건", "**아빠** 해마?"], "#ffd23f", bg=("#5fe0ee", "#0b5689"))
v.scene(5.0, scene); v.cap(0.2, 5.0, "해마는 **아빠**가 배 주머니로\n새끼를 낳아요.")
v.pixel = 0  # 이미 픽셀로 그렸으니 자동 변환 끔
v.pixel_caption = True
if __name__ == "__main__":
    v.pixel = 0
    still(v, 2.0, sys.argv[1])
