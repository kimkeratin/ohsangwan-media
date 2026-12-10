"""기존 영상 픽셀아트 재제작 공통(12/10 감독 지시: 음성은 그대로, 디자인만 교체).
make(이름, 장면 Px 목록, 문장 목록, 강조어, 타이밍, 훅 질문 2줄, 끝 질문 2줄, 썸네일(2줄, 태그, 색)) → 무음 mp4 + 썸네일."""
import os, re, json
import numpy as np
from PIL import Image, ImageDraw
from img_render import Ep, load, rich_line, font, W, H

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PILL = {"blue": (91, 155, 255), "cyan": (95, 216, 255), "amber": (255, 181, 71), "red": (255, 90, 90), "green": (95, 227, 154)}


def split2(s):
    s = s.strip()
    if len(s) <= 16: return s
    mid = len(s) / 2
    cands = [m.end() for m in re.finditer(r", ", s)] or [m.start() for m in re.finditer(r" ", s)]
    k = min(cands, key=lambda i: abs(i - mid))
    return s[:k].strip() + "\n" + s[k:].strip()


def emph(s, words):
    for w in words:
        if w in s and "**" + w not in s:
            return s.replace(w, f"**{w}**", 1)
    return s


def thumb(cover_png, lines, pill, color, out):
    im = Image.fromarray(load(cover_png)).convert("RGBA")
    g = np.zeros((H, W, 4), np.uint8)
    for y in range(620): g[y, :, 3] = int(160 * (1 - y / 620))
    im = Image.alpha_composite(im, Image.fromarray(g, "RGBA")); d = ImageDraw.Draw(im)
    acc = PILL[color]
    for i, (l, size, y) in enumerate(zip(lines, (120, 130), (210, 340))):
        parts = re.split(r"\*\*", l); f = font(size)
        tot = sum(d.textlength(p, font=f) for p in parts); x = W / 2 - tot / 2
        for j, p in enumerate(parts):
            d.text((x, y), p, font=f, fill=acc if j % 2 else (255, 255, 255), stroke_width=16, stroke_fill=(0, 0, 0)); x += d.textlength(p, font=f)
    f = font(66); pw = max(480, d.textlength(pill, font=f) + 140)
    d.rounded_rectangle([W / 2 - pw / 2, 1640, W / 2 + pw / 2, 1750], radius=55, fill=acc)
    d.text((W / 2 - d.textlength(pill, font=f) / 2, 1655), pill, font=f, fill=(255, 255, 255))
    im.convert("RGB").save(out)


def make(name, scenes, lines, words, T, hook, end_q, th, cams=None, render=True):
    D = os.path.join(ROOT, "media/remake", name); os.makedirs(D, exist_ok=True)
    paths = []
    for k, p in enumerate(scenes, 1):
        path = os.path.join(D, f"s{k:02d}.png"); p.image().save(path); paths.append(path)
    tp = os.path.join(D, "thumb.png"); thumb(paths[0] if len(th) < 4 else th[3], th[0], th[1], th[2], tp)
    caps = [split2(emph(l.replace("**", "").replace("~~", ""), words)) for l in lines]
    cams = cams or [[(1.0, 540, 960), (1.25, 540, 900)] for _ in scenes]
    ep = Ep(paths, caps, T, cams, hook, end_q=end_q, hook_img=tp, pixel=True)
    if not render: return ep
    out = os.path.join(ROOT, f"out/{name}.mp4")
    info = ep.render(out); info["out"] = out; info["thumb"] = tp
    json.dump(info, open(os.path.join(D, "render.json"), "w"))
    return info
