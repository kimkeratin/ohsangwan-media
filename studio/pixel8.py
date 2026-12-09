"""8비트 캔버스: 72x128 칸, 1칸=15px(1080x1920). 패미컴풍 고정 팔레트, 도형마다 검은 외곽선 + 한 단계 그늘.
글자층은 270x480(1칸=4px)에 한글 픽셀 글꼴(Unifont)로 따로 찍어 읽기 좋게 한다."""
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFont
W, H, B = 72, 128, 15
UW, UH, US = 270, 480, 4
FONT = ImageFont.truetype("/usr/share/fonts/opentype/unifont/unifont.otf", 16)
P = {  # 패미컴풍 팔레트
    "k": (0, 0, 0), "w": (252, 252, 252), "g": (188, 188, 188), "dg": (116, 116, 116),
    "sky": (60, 188, 252), "blue": (0, 120, 248), "navy": (0, 0, 168), "night": (36, 24, 140), "deep": (20, 12, 72),
    "cyan": (0, 232, 216), "lcyan": (164, 228, 252), "green": (0, 168, 0), "lgreen": (88, 216, 84),
    "yel": (248, 216, 120), "gold": (248, 184, 0), "org": (252, 160, 68), "red": (248, 56, 0), "pink": (248, 164, 192),
    "skin": (252, 216, 168), "skind": (228, 148, 104), "brown": (172, 124, 0), "dbrown": (136, 20, 0), "sand": (240, 208, 176),
    "purple": (104, 68, 252), "mag": (216, 0, 204),
}
def C(c): return P[c] if isinstance(c, str) else c

class Art:
    def __init__(self, bg="k"):
        self.px = np.zeros((H, W, 3), np.uint8); self.px[:] = C(bg)
    def band(self, rows):
        for i, (y, c) in enumerate(rows):
            self.px[y:(rows[i + 1][0] if i + 1 < len(rows) else H)] = C(c)
    def _m(self, fn):
        im = Image.new("1", (W, H), 0); fn(ImageDraw.Draw(im)); return np.array(im, bool)
    def stamp(self, m, col, dark=None, outline=True):
        if outline:
            d = m.copy()
            d[1:] |= m[:-1]; d[:-1] |= m[1:]; d[:, 1:] |= m[:, :-1]; d[:, :-1] |= m[:, 1:]
            self.px[d & ~m] = P["k"]
        self.px[m] = C(col)
        if dark:  # 오른쪽·아래 1칸 그늘
            e = m.copy(); e[:, :-1] &= m[:, 1:]; e[:-1] &= m[1:]
            self.px[m & ~e] = C(dark)
    def ell(self, cx, cy, rx, ry, col, dark=None, **k): self.stamp(self._m(lambda d: d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=1)), col, dark, **k)
    def rect(self, x, y, w, h, col, dark=None, **k): self.stamp(self._m(lambda d: d.rectangle([x, y, x + w - 1, y + h - 1], fill=1)), col, dark, **k)
    def poly(self, pts, col, dark=None, **k): self.stamp(self._m(lambda d: d.polygon(pts, fill=1)), col, dark, **k)
    def line(self, pts, col, w=1, **k): self.stamp(self._m(lambda d: d.line(pts, fill=1, width=w)), col, None, **k)
    def dot(self, x, y, col):
        if 0 <= x < W and 0 <= y < H: self.px[int(y), int(x)] = C(col)
    def image(self): return Image.fromarray(self.px).resize((W * B, H * B), Image.NEAREST)

class UI:
    def __init__(self): self.im = Image.new("RGBA", (UW, UH), (0, 0, 0, 0)); self.d = ImageDraw.Draw(self.im)
    def text(self, x, y, s, col=(255, 255, 255), size=1, center=False, shadow=True):
        tw = int(FONT.getlength(s)); m = Image.new("L", (tw + 2, 18), 0); dm = ImageDraw.Draw(m); dm.fontmode = "1"; dm.text((0, 0), s, font=FONT, fill=255)
        if size > 1: m = m.resize((m.width * size, m.height * size), Image.NEAREST)
        x0 = x - m.width // 2 if center else x
        if shadow:
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (2, 2)): self.im.paste((0, 0, 0, 255), (x0 + dx, y + dy), m)
        self.im.paste(tuple(col) + (255,), (x0, y), m)
    def title(self, l1, l2, hl=(248, 216, 120)):
        self.text(135, 16, l1, center=True); self.text(135, 38, l2, hl, size=2, center=True)
    def dialog(self, l1, l2, t, t0, hl=(248, 216, 120)):
        d = self.d
        d.rectangle([10, 400, 259, 466], fill=(0, 0, 0, 255)); d.rectangle([12, 402, 257, 464], outline=(252, 252, 252)); d.rectangle([14, 404, 255, 462], outline=(252, 252, 252))
        n = int((t - t0) * 14); s1, s2 = l1[:max(0, n)], l2[:max(0, n - len(l1))]
        if s1: self.text(135 - int(FONT.getlength(l1)) // 2, 413, s1, shadow=False)
        if s2: self.text(135 - int(FONT.getlength(l2)) // 2, 437, s2, hl, shadow=False)
        if n > len(l1) + len(l2) and int(t * 3) % 2: self.text(242, 450, "▼", shadow=False)
    def stamp(self, x, y, s, bg=(248, 184, 0)):
        w = int(FONT.getlength(s)) + 16
        self.d.rectangle([x - w // 2, y, x + w // 2, y + 26], fill=bg + (255,)); self.d.rectangle([x - w // 2, y, x + w // 2, y + 26], outline=(0, 0, 0))
        self.text(x, y + 5, s, (0, 0, 0), center=True, shadow=False)
    def image(self): return self.im.resize((UW * US, UH * US), Image.NEAREST)

def compose(art, ui):
    img = art.image().convert("RGBA"); img.alpha_composite(ui.image()); return img.convert("RGB")

def render(frame_fn, dur, out, fps=30, step=1 / 10):
    import subprocess, os
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", str(fps), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out + ".part.mp4"], stdin=subprocess.PIPE)
    last = im = None
    for i in range(int(dur * fps)):
        key = int(i / fps / step)
        if key != last: im = frame_fn(key * step).tobytes(); last = key
        p.stdin.write(im)
    p.stdin.close(); p.wait(); os.replace(out + ".part.mp4", out)
