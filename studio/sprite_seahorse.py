"""손으로 다듬은 픽셀 해마 스프라이트(64x96): 곡선 몸통·등 가시·말린 꼬리·3단 명암·색 외곽선(셀아웃)."""
import numpy as np, math
from PIL import Image, ImageDraw

def build(body=(255, 154, 60), belly=(255, 226, 184), bulge=1.0, eye="open"):
    Wd, Ht = 64, 96
    m = Image.new("L", (Wd, Ht), 0); d = ImageDraw.Draw(m)
    # 꼬리: 굵기가 줄어드는 곡선 + 안쪽 말림
    pts = []
    for i in range(60):
        u = i / 59
        if u < .55:
            x = 30 - 6 * math.sin(u / .55 * math.pi * .6); y = 58 + u / .55 * 22
        else:
            a = (u - .55) / .45 * math.pi * 1.6
            x = 30 - 6 * math.sin(math.pi * .6) + 7 * (1 - math.cos(a)) * -.9; y = 80 + 7 * math.sin(a)
        r = 4.2 - 2.6 * u
        d.ellipse([x - r, y - r, x + r, y + r], fill=255)
    # 몸통(물방울) + 배
    d.ellipse([20, 28, 44, 66], fill=255)
    bx = 37; d.ellipse([bx - 9 * bulge, 40 - 2 * bulge, bx + 7 * bulge, 64], fill=255)
    # 목
    d.polygon([(26, 30), (40, 30), (42, 22), (30, 20)], fill=255)
    # 머리 + 주둥이
    d.ellipse([28, 8, 46, 26], fill=255)
    d.polygon([(42, 13), (58, 15), (60, 17), (58, 20), (42, 21)], fill=255)
    d.ellipse([56, 14, 61, 20], fill=255)
    # 왕관 가시
    for x, y in [(31, 9), (35, 6), (39, 7)]: d.polygon([(x - 2, y + 3), (x, y - 3), (x + 2, y + 3)], fill=255)
    # 등 가시(왼쪽 가장자리)
    for y in range(30, 64, 4):
        xl = 20 + abs(y - 46) * .12
        d.polygon([(xl + 2, y - 1), (xl - 3, y + 1), (xl + 2, y + 3)], fill=255)
    M = np.array(m) > 0
    # 등지느러미
    f = Image.new("L", (Wd, Ht), 0); df = ImageDraw.Draw(f); df.polygon([(21, 44), (12, 40), (11, 52), (21, 54)], fill=255)
    F = (np.array(f) > 0) & ~M

    def sh(c, k): return tuple(int(v * k) if k < 1 else int(v + (255 - v) * (k - 1)) for v in c)
    px = np.zeros((Ht, Wd, 4), np.uint8)
    # 기본색 + 3단 명암(빛: 왼쪽 위)
    yy, xx = np.mgrid[0:Ht, 0:Wd]
    def shade_region(R, base):
        px[R] = (*base, 255)
        inner = R & np.roll(R, -2, 1) & np.roll(R, -2, 0)
        dark = R & ~(np.roll(R, -3, 1) & np.roll(R, -2, 0))
        px[dark] = (*sh(base, .72), 255)
        lit = R & ~(np.roll(R, 2, 1) & np.roll(R, 2, 0))
        px[lit] = (*sh(base, 1.35), 255)
        # 중간 띠 디더
        band = R & ~dark & ~lit & ~(np.roll(R, -5, 1)) & ((xx + yy) % 2 == 0)
        px[band] = (*sh(base, .85), 255)
    shade_region(M, body)
    # 배(볼록) — 색 + 가로 줄무늬
    bm = Image.new("L", (Wd, Ht), 0); ImageDraw.Draw(bm).ellipse([bx - 7 * bulge, 42, bx + 6 * bulge, 63], fill=255)
    B = (np.array(bm) > 0) & M
    shade_region(B, belly)
    for y in range(44, 63, 4): px[y, :][B[y]] = (*sh(belly, .8), 255)
    # 몸 마디 줄
    for y in range(32, 60, 5):
        row = M[y] & ~B[y]
        xs = np.where(row)[0]
        if len(xs): px[y, xs[0] + 3:xs[0] + 8] = (*sh(body, .7), 255)
    # 지느러미(반투명 + 살)
    px[F] = (*sh(body, 1.45), 200)
    for k in range(4): px[41 + k * 3, 12:21][F[41 + k * 3, 12:21]] = (*sh(body, 1.1), 230)
    # 색 외곽선(셀아웃): 위·왼쪽은 진한 갈색, 아래·오른쪽은 더 진하게
    A = M | F
    edge = (np.roll(A, 1, 0) | np.roll(A, -1, 0) | np.roll(A, 1, 1) | np.roll(A, -1, 1)) & ~A
    px[edge] = (92, 40, 22, 255)
    px[edge & (np.roll(A, -1, 0) | np.roll(A, -1, 1))] = (60, 24, 14, 255)
    # 눈
    ex, ey = 39, 15
    if eye == "happy":
        px[ey + 1, ex - 2:ex + 3] = (40, 20, 14, 255); px[ey, ex - 1:ex + 2] = (40, 20, 14, 255)
    else:
        px[ey - 2:ey + 3, ex - 2:ex + 3] = (255, 255, 255, 255)
        px[ey - 1:ey + 3, ex - 1:ex + 2] = (34, 22, 30, 255)
        px[ey - 1, ex - 1] = (255, 255, 255, 255)
        if eye == "wow": px[ey - 3, ex - 2:ex + 3] = (60, 24, 14, 255)
    # 볼터치
    px[20:22, 36:40] = (255, 122, 140, 255)
    return Image.fromarray(px, "RGBA")
