"""픽셀아트 캔버스(채널 기준 스타일 — sample_pixel_hamdori 기준).
90x160 칸 × 12 = 1080x1920. 장면 그림은 칸 단위로 찍고, 글자는 키운 뒤 선명하게 얹는다."""
import math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, S = 90, 160, 12
BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16.0
OUT = "#3a2620"


def hx(c):
    return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) if isinstance(c, str) else tuple(c)


class Px:
    def __init__(self, bg="#000000"):
        self.a = np.zeros((H, W, 3), np.uint8); self.a[:] = hx(bg)

    # ── 배경 ──
    def vgrad(self, cols, y0=0, y1=None, x0=0, x1=None):
        y1 = H if y1 is None else y1; x1 = W if x1 is None else x1
        cols = [np.array(hx(c), float) for c in cols]
        for y in range(y0, y1):
            t = (y - y0) / max(1, y1 - y0 - 1) * (len(cols) - 1)
            i = min(int(t), len(cols) - 2); f = t - i
            for x in range(x0, x1):
                self.a[y, x] = cols[i + 1] if f > BAYER[y % 4, x % 4] else cols[i]

    def glow(self, cx, cy, r, col, k=1.0):
        c = np.array(hx(col), float)
        for y in range(max(0, int(cy - r)), min(H, int(cy + r) + 1)):
            for x in range(max(0, int(cx - r)), min(W, int(cx + r) + 1)):
                d = math.hypot(x - cx, y - cy) / r
                if d < 1 and (1 - d) * k > BAYER[y % 4, x % 4]:
                    self.a[y, x] = np.clip(self.a[y, x] * 0.55 + c * 0.45, 0, 255)

    # ── 도형 ──
    def mask(self, fn):
        im = Image.new("1", (W, H), 0); fn(ImageDraw.Draw(im)); return np.array(im, bool)

    def fill(self, m, col, outline=OUT, shade=None, light=None):
        if outline:
            d = m.copy(); d[1:] |= m[:-1]; d[:-1] |= m[1:]; d[:, 1:] |= m[:, :-1]; d[:, :-1] |= m[:, 1:]
            self.a[d & ~m] = hx(outline)
        self.a[m] = hx(col)
        if shade:   # 오른쪽 아래 그늘 2칸
            e = m.copy(); e[:, :-2] &= m[:, 2:]; e[:-2] &= m[2:]
            self.a[m & ~e] = hx(shade)
        if light:   # 왼쪽 위 하이라이트 1칸
            e = m.copy(); e[:, 1:] &= m[:, :-1]; e[1:] &= m[:-1]
            self.a[m & ~e] = hx(light)
        return m

    def ell(self, cx, cy, rx, ry, col, **k):
        return self.fill(self.mask(lambda d: d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=1)), col, **k)

    def rect(self, x, y, w, h, col, **k):
        return self.fill(self.mask(lambda d: d.rectangle([x, y, x + w - 1, y + h - 1], fill=1)), col, **k)

    def poly(self, pts, col, **k):
        return self.fill(self.mask(lambda d: d.polygon(pts, fill=1)), col, **k)

    def line(self, pts, col, w=1, outline=None):
        return self.fill(self.mask(lambda d: d.line(pts, fill=1, width=w)), col, outline=outline)

    def dot(self, x, y, col):
        if 0 <= x < W and 0 <= y < H: self.a[int(y), int(x)] = hx(col)

    def snow(self, n=110, seed=3, skip=None):
        r = random.Random(seed)
        for _ in range(n):
            x, y = r.randrange(W), r.randrange(H)
            if skip is not None and skip[y, x]: continue
            self.dot(x, y, "#ffffff")
            if r.random() < .22: self.dot(x + 1, y, "#dfe6ff"); self.dot(x, y + 1, "#dfe6ff")

    def stars(self, n=40, ymax=70, seed=5):
        r = random.Random(seed)
        for _ in range(n): self.dot(r.randrange(W), r.randrange(ymax), r.choice(["#cfd6ff", "#ffffff", "#8f97d6"]))

    # ── 출력 ──
    def image(self):
        return Image.fromarray(self.a).resize((W * S, H * S), Image.NEAREST)


FONT = "/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc"


def text(img, s, y, size=66, color="#ffffff", stroke=12):
    d = ImageDraw.Draw(img); f = ImageFont.truetype(FONT, size, index=1)
    w = d.textlength(s, font=f)
    while w > 980 and size > 40:
        size -= 2; f = ImageFont.truetype(FONT, size, index=1); w = d.textlength(s, font=f)
    d.text((540 - w / 2, y), s, font=f, fill=color, stroke_width=stroke, stroke_fill="#000000")
    return img


def caption(img, s, hi=False):
    return text(img, s, 1400, 66, "#ffd23f" if hi else "#ffffff")
