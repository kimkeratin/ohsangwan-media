"""동화책 수채화풍 견본 영상(약 12초, 무음): AI 그림 3장 + 천천히 다가가는 카메라 + 떠다니는 빛 입자 + 자막."""
import sys, os, base64, math, random
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from engine import Video, prog, eio, lerp
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
IMGS = [base64.b64encode(open(f"{ROOT}/media/sample_story/seahorse_{i}.jpg", "rb").read()).decode() for i in (1, 2, 3)]
rnd = random.Random(2)
MOTES = [(rnd.uniform(0, 1080), rnd.uniform(500, 1900), rnd.uniform(3, 8), rnd.uniform(.2, .6)) for _ in range(28)]

def shot(i, z0, z1, x0=0, x1=0, y0=0, y1=0):
    def fn(t, d):
        k = eio(t / d); z = lerp(z0, z1, k); dx = lerp(x0, x1, k); dy = lerp(y0, y1, k)
        w, h = 1188 * z, 2112 * z
        s = f'<image href="data:image/jpeg;base64,{IMGS[i]}" x="{540 - w/2 + dx:.1f}" y="{960 - h/2 + dy:.1f}" width="{w:.1f}" height="{h:.1f}"/>'
        s += '<rect width="1080" height="560" fill="url(#shade)"/>'
        for mx, my, r, sp in MOTES:  # 위로 떠오르는 빛 알갱이
            y = (my - t * 60 * sp) % 1920
            s += f'<circle cx="{mx + 12 * math.sin(t * sp * 3 + mx):.0f}" cy="{y:.0f}" r="{r:.1f}" fill="#fff8d8" opacity="{.35 + .3 * math.sin(t * 2 + mx):.2f}"/>'
        return s
    return fn

v = Video("storybook_seahorse", ["새끼를 낳는 건", "**아빠** 해마?"], "#ffd23f", bg=("#9cc9b8", "#5e8f7a"))
v.defs_extra = '<linearGradient id="shade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity=".45"/><stop offset="1" stop-color="#000" stop-opacity="0"/></linearGradient>'
v.scene(4.2, shot(0, 1.0, 1.08, 0, 0, 0, 40))
v.scene(4.0, shot(1, 1.05, 1.14, 0, 30, 0, -60))
v.scene(4.3, shot(2, 1.12, 1.0, 0, 0, -50, 0))
v.cap(0.3, 4.1, "바다 숲에 사는 **아빠 해마**,\n배가 유난히 볼록하죠?")
v.cap(4.2, 8.1, "그 안엔 엄마가 넣어 둔\n**알 수백 개**가 들어 있어요.")
v.cap(8.2, 12.4, "때가 되면 아빠가\n**새끼들을 직접 낳아요!**")

if __name__ == "__main__":
    from engine import render, still
    if len(sys.argv) > 2 and sys.argv[2] == "still":
        for t in (1.0, 6.0, 10.5): still(v, t, f"{sys.argv[1]}_{t}.png")
    else:
        render(v, sys.argv[1])
