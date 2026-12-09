"""픽셀아트 캔버스: 216x384 저해상도에 도형을 '안티앨리어싱 없이' 그리고, 도형마다 1px 외곽선·명암을 자동으로 넣은 뒤 5배로 키운다(1080x1920).
글자는 한글 픽셀 글꼴 Unifont(16px 비트맵)로 찍는다.

사용:
    c = Canvas(bg="#5fe0ee")
    c.ellipse(100, 150, 30, 40, "#ff9a3c")          # 중심, 반지름, 색 (외곽선·명암 자동)
    c.poly([(x,y),...], "#ffd08a"); c.rect(x,y,w,h,col); c.line([(x,y),...], col, width)
    c.text(108, 30, "해마는 아빠가", "#fff", size=2, center=True)   # size는 16px의 배수
    c.save("out.png")  /  c.to_image()  (1080x1920 PIL 이미지)
"""
import numpy as np
from PIL import Image, ImageDraw, ImageFont
W, H, BLOCK = 216, 384, 5
INK = (20, 18, 28)
FONT = "/usr/share/fonts/opentype/unifont/unifont.otf"

def rgb(c):
    if isinstance(c, tuple): return c
    c = c.lstrip("#"); return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))
def shade(c, k):
    r, g, b = rgb(c)
    if k < 0: return tuple(int(v * (1 + k)) for v in (r, g, b))
    return tuple(int(v + (255 - v) * k) for v in (r, g, b))

def _shift(m, dx, dy):
    o = np.zeros_like(m)
    ys, yd = (slice(dy, None), slice(None, -dy or None)) if dy >= 0 else (slice(None, dy), slice(-dy, None))
    xs, xd = (slice(dx, None), slice(None, -dx or None)) if dx >= 0 else (slice(None, dx), slice(-dx, None))
    o[ys, xs] = m[yd, xd]
    return o

class Canvas:
    def __init__(self, bg="#000000"):
        self.px = np.zeros((H, W, 3), np.uint8); self.px[:] = rgb(bg)

    def fill(self, rows):  # 위에서 아래로 색 띠: [(y0, color), ...]
        for i, (y, c) in enumerate(rows):
            y1 = rows[i + 1][0] if i + 1 < len(rows) else H
            self.px[y:y1] = rgb(c)

    def _mask(self, draw_fn):
        im = Image.new("1", (W, H), 0); draw_fn(ImageDraw.Draw(im))
        return np.array(im, bool)

    def stamp(self, m, col, outline=True, shading=True, light=.35, dark=-.28):
        c = rgb(col)
        if outline:
            d = m | _shift(m, 1, 0) | _shift(m, -1, 0) | _shift(m, 0, 1) | _shift(m, 0, -1)
            self.px[d & ~m] = INK
        self.px[m] = c
        if shading:
            self.px[m & ~_shift(m, -2, -2)] = shade(c, dark)     # 오른쪽 아래 그늘
            self.px[m & ~_shift(m, 2, 2) & ~_shift(m, 1, 1)] = shade(c, light)  # 왼쪽 위 빛(1px)
        return m

    def ellipse(self, cx, cy, rx, ry, col, **k):
        return self.stamp(self._mask(lambda d: d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=1)), col, **k)
    def poly(self, pts, col, **k):
        return self.stamp(self._mask(lambda d: d.polygon(pts, fill=1)), col, **k)
    def rect(self, x, y, w, h, col, **k):
        return self.stamp(self._mask(lambda d: d.rectangle([x, y, x + w - 1, y + h - 1], fill=1)), col, **k)
    def line(self, pts, col, width=3, **k):
        return self.stamp(self._mask(lambda d: d.line(pts, fill=1, width=width, joint="curve")), col, **k)
    def dot(self, x, y, col, s=1):
        self.px[y:y + s, x:x + s] = rgb(col)

    def text(self, x, y, s, col="#ffffff", size=1, center=False, outline=True):
        f = ImageFont.truetype(FONT, 16)
        tw = int(f.getlength(s)); im = Image.new("1", (tw + 4, 18), 0)
        d = ImageDraw.Draw(im); d.fontmode = "1"; d.text((0, 0), s, font=f, fill=1)
        m = np.array(im, bool)
        if size > 1: m = m.repeat(size, 0).repeat(size, 1)
        h, w = m.shape; x0 = x - w // 2 if center else x
        full = np.zeros((H, W), bool)
        ys, xs = max(0, y), max(0, x0); ye, xe = min(H, y + h), min(W, x0 + w)
        full[ys:ye, xs:xe] = m[ys - y:ye - y, xs - x0:xe - x0]
        self.stamp(full, col, outline=outline, shading=False)
        return w

    def to_image(self): return Image.fromarray(self.px).resize((W * BLOCK, H * BLOCK), Image.NEAREST)
    def save(self, path): self.to_image().save(path)
