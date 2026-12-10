"""2026-12-10 18:30 빛기둥 — 챗지피티 고퀄 픽셀아트 그림(감독 제공) + img_render v2 형식."""
import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.dirname(HERE)); sys.path.insert(0, HERE)
from img_render import Ep, YEL, rich_line, font, W, H
from PIL import Image, ImageDraw
import light_pillar as L

D = os.path.join(ROOT, "media/20261210_pillar_px")
CAPS = [c.replace("~~", "**") for c in L.CAPS]
T = json.load(open(os.path.join(ROOT, "work/t_pillar.json")))
S = 1659 * 0 + 1920 / 1659; OX = 8
def P(x, y): return (x * S - OX, y * S)

AMB = (255, 196, 90)
def rays(t, d, cam):
    z, x0, y0 = cam
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(lay)
    lamp, eye = P(770, 850), P(150, 1245)
    for i, c in enumerate([(497, 681), (402, 749), (333, 871), (421, 1025)]):
        on = min(1, max(0, (t - 0.3 - 0.45 * i) / 0.4))
        if on <= 0: continue
        c = P(*c)
        for a, b in ((lamp, c), (c, eye)):
            ax, ay = (a[0] - x0) * z, (a[1] - y0) * z; bx, by = (b[0] - x0) * z, (b[1] - y0) * z
            n = int(((bx - ax) ** 2 + (by - ay) ** 2) ** .5 / 18)
            for j in range(n):
                px, py = ax + (bx - ax) * j / n, ay + (by - ay) * j / n
                dr.rectangle([px - 4, py - 4, px + 4, py + 4], fill=AMB + (int(230 * on),))
    return lay

CAMS = [[(1.0, 540, 960), (1.3, 420, 800)], [(1.0, 540, 960), (1.35, 520, 700)], [(1.0, 540, 960), (1.4, 520, 960)],
        [(1.0, 540, 960), (1.35, 400, 800)], [(1.0, 540, 960), (1.4, 540, 900)], [(1.0, 540, 960), (1.45, 540, 700)],
        [(1.0, 540, 960), (1.12, 520, 1000)], [(1.0, 540, 960), (1.35, 740, 800)], [(1.0, 540, 960), (1.3, 540, 1300)],
        [(1.0, 540, 960), (1.2, 320, 1300)]]
THUMB = os.path.join(ROOT, "media/20261210_pillar_PX_thumb.png")

def make_thumb():
    from img_render import load
    import numpy as np
    im = Image.fromarray(load(os.path.join(D, "cover.png"))).convert("RGBA")
    g = np.zeros((H, W, 4), np.uint8)
    for y in range(0, 620): g[y, :, 3] = int(170 * (1 - y / 620))
    im = Image.alpha_composite(im, Image.fromarray(g, "RGBA")); d = ImageDraw.Draw(im)
    rich_line(d, "가로등 빛이", W / 2, 330 - 120, 120, stroke=16)
    rich_line(d, "**하늘로** 솟는다?", W / 2, 470 - 130, 130, stroke=16)
    pw = 480; d.rounded_rectangle([540 - pw / 2, 1640, 540 + pw / 2, 1750], radius=55, fill=(255, 181, 71))
    f = font(66); tw = d.textlength("얼음 거울", font=f); d.text((540 - tw / 2, 1655), "얼음 거울", font=f, fill=(255, 255, 255))
    im.convert("RGB").save(THUMB)

make_thumb()
ep = Ep([os.path.join(D, f"s{k:02d}.png") for k in range(1, 11)], CAPS, T, CAMS,
        ["가로등 빛기둥,", "빛은 **위로 안 간다?**"], end_q=["빛기둥, 직접 본 적 있나요?", "댓글로 알려 주세요"],
        hook_img=THUMB, overlays={6: rays})

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "render":
        print(json.dumps(ep.render(os.path.join(ROOT, "out/light_pillar_px.mp4"))))
    else:
        os.makedirs(os.path.join(ROOT, "out/pxv"), exist_ok=True)
        for t in (0.3, 1.5, 3.5, 8.0, 12.5, 27.5, 29.0, 41.5):
            ep.still(t, os.path.join(ROOT, f"out/pxv/f_{t}.png"))
