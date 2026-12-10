"""재출발 규칙 시안 — 실사 버전(녹음된 내 목소리). 실사 구간은 Pexels 무료 영상을 compose에서 끼우고,
설명 구간(문장 3~5)만 깔끔한 단면 그림(비픽셀)으로 렌더한다. 출력: out/sample_own_voice_real_diag.mp4(전체 길이, 설명 구간만 사용)"""
import sys, os, json, math
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.dirname(HERE)); sys.path.insert(0, HERE)
import numpy as np
from PIL import Image, ImageDraw
import importlib.util
spec = importlib.util.spec_from_file_location("ov", os.path.join(HERE, "sample_own_voice_1211.py")); ov = importlib.util.module_from_spec(spec); sys.argv = sys.argv[:1] + [] if False else sys.argv; spec.loader.exec_module(ov)
from img_render import Ep
from remake import split2, emph

W, H = 1080, 1920
D = os.path.join(ROOT, "media/sample_own_voice_real"); os.makedirs(D, exist_ok=True)
BLUE, ORANGE, SKIN, BG1, BG2 = (95, 216, 255), (255, 181, 71), (236, 200, 170), (16, 22, 44), (30, 40, 78)


def bg():
    a = np.zeros((H, W, 3), np.uint8)
    for y in range(H):
        f = y / H; a[y] = [int(BG1[i] * (1 - f) + BG2[i] * f) for i in range(3)]
    return Image.fromarray(a)


def head(d, cx=470, cy=900, r=300):
    """옆얼굴 단면(오른쪽을 봄): 머리뼈 원 + 코·입·턱 실루엣 + 귀."""
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=SKIN, outline=(90, 60, 50), width=10)
    d.polygon([(cx + r - 40, cy - 40), (cx + r + 70, cy + 40), (cx + r - 10, cy + 80), (cx + r + 40, cy + 120), (cx + r - 30, cy + 170), (cx + 120, cy + 300), (cx - 40, cy + 300)], fill=SKIN)
    d.line([(cx + r + 40, cy + 120), (cx + r - 30, cy + 130)], fill=(150, 70, 70), width=10)       # 입
    d.ellipse([cx + 120, cy - 110, cx + 160, cy - 70], fill=(40, 30, 30))                          # 눈
    ex, ey = cx - 40, cy + 20
    d.ellipse([ex - 70, ey - 100, ex + 50, ey + 100], fill=(220, 170, 140), outline=(90, 60, 50), width=8)   # 귀
    d.ellipse([ex - 25, ey - 25, ex + 15, ey + 25], fill=(60, 40, 40))
    return (cx + r + 30, cy + 125), (ex - 5, ey)


def dashes(d, p0, p1, col, n=9, w=22):
    for i in range(n):
        t0, t1 = i / n, (i + .55) / n
        d.line([(p0[0] + (p1[0] - p0[0]) * t0, p0[1] + (p1[1] - p0[1]) * t0), (p0[0] + (p1[0] - p0[0]) * t1, p0[1] + (p1[1] - p0[1]) * t1)], fill=col, width=w)


def wave(d, x0, x1, y, amp, per, col, w=10):
    pts = [(x, y + amp * math.sin((x - x0) / per * 2 * math.pi)) for x in range(x0, x1, 4)]
    d.line(pts, fill=col, width=w, joint="curve")


def arrowhead(d, x, y, ang, col, s=40):
    a = math.radians(ang)
    d.polygon([(x + s * math.cos(a), y + s * math.sin(a)), (x + s * .7 * math.cos(a + 2.5), y + s * .7 * math.sin(a + 2.5)), (x + s * .7 * math.cos(a - 2.5), y + s * .7 * math.sin(a - 2.5))], fill=col)


def s3():
    im = bg(); d = ImageDraw.Draw(im); m, e = head(d)
    pts = [(m[0] + 20, m[1] - 20)] + [(470 + 400 * math.cos(math.radians(a)), 820 - 380 * math.sin(math.radians(a))) for a in range(-5, 196, 5)] + [(e[0] - 90, e[1] - 10)]
    d.line(pts, fill=BLUE, width=22, joint="curve"); arrowhead(d, e[0] - 80, e[1] - 8, 10, BLUE, 60)
    dashes(d, (m[0] - 40, m[1] - 5), (e[0] + 40, e[1]), ORANGE); arrowhead(d, e[0] + 30, e[1], 182, ORANGE, 55)
    return im


def s4():
    im = bg(); d = ImageDraw.Draw(im); m, e = head(d)
    for rr in (330, 370, 410):
        d.arc([470 - rr, 900 - rr, 470 + rr, 900 + rr], 100, 330, fill=ORANGE, width=8)
    for i in range(3): wave(d, m[0] + 20 + i * 0, 1070, m[1] - 40 + i * 40, 14, 40, BLUE, 8)
    return im


def s5():
    im = bg(); d = ImageDraw.Draw(im)
    wave(d, 60, 1020, 640, 150, 460, ORANGE, 26)
    for i, h in enumerate([420, 360, 300, 140, 110, 80]):
        x = 230 + i * 110; col = ORANGE if i < 3 else BLUE
        d.rounded_rectangle([x, 1260 - h, x + 80, 1260], radius=14, fill=col)
    d.line([(200, 1262), (900, 1262)], fill=(200, 200, 220), width=6)
    return im


imgs = []
for i in range(8):
    fp = os.path.join(D, f"s{i + 1:02d}.png")
    (s3() if i == 2 else s4() if i == 3 else s5() if i == 4 else Image.new("RGB", (W, H), (0, 0, 0))).save(fp); imgs.append(fp)
caps = [split2(emph(l, [w])) for l, w in zip(ov.LINES, ov.WORDS)]
cams = [[(1.0, 540, 960), (1.15, 540, 960)] for _ in imgs]
ep = Ep(imgs, caps, ov.T, cams, ["", ""], end_q=None, hook_img=None, snow=False, pixel=False)
if __name__ == "__main__":
    for s in (7.5, 12.0, 17.0):
        ep.still(s, f"/tmp/claude-0/real_{s}.png")
    if "render" in sys.argv:
        print(json.dumps(ep.render(os.path.join(ROOT, "out/sample_own_voice_real_diag.mp4"))))
