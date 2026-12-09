"""8비트 테스트: 별똥별의 정체 (무음, 16초)."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pixel8 import Art, UI, compose, render, P
rnd = random.Random(5); STARS = [(rnd.randrange(72), rnd.randrange(80)) for _ in range(40)]

def night(a, t):
    a.band([(0, "deep"), (40, "night"), (78, "purple")])
    for i, (x, y) in enumerate(STARS):
        if (i + int(t * 4)) % 7: a.dot(x, y, "w" if i % 3 else "yel")
    a.poly([(0, 128), (0, 96), (12, 88), (24, 96), (24, 92), (40, 82), (56, 92), (56, 88), (72, 96), (72, 128)], "k")
    for x, y in [(6, 102), (14, 102), (36, 96), (44, 96), (62, 104)]: a.rect(x, y, 3, 3, "yel", outline=False)

def frame(t):
    a, u = Art(), UI(); night(a, t)
    u.title("겨울밤 별똥별", "정체는?")
    if t < 4:      # 1. 별똥별 휙
        k = (t % 2) / 2; x0, y0 = 66 - int(k * 50), 14 + int(k * 26)
        a.line([(x0, y0), (min(71, x0 + 14), max(0, y0 - 7))], "w", 1, outline=False); a.dot(x0, y0, "yel")
        u.dialog("겨울밤 하늘을 가르는", "별똥별, 사실은…", t, .3)
    elif t < 8:    # 2. 확대: 모래알
        k = t - 4
        a.rect(10, 20, 52, 52, "deep", outline=True)
        a.ell(36, 46, 6, 5, "brown", "dbrown"); a.dot(34, 44, "sand"); a.dot(38, 48, "dbrown")
        a.line([(44, 40), (58, 30)], "w", 1, outline=False)
        if k > 1: u.text(30, 300, "실제 크기: 모래알~콩알", (248, 216, 120))
        u.dialog("대부분 모래알만 한", "작은 돌 부스러기예요", t, 4.2)
    elif t < 12:   # 3. 초속 수십 km로 공기와 충돌 → 빛
        k = t - 8; x = 60 - int(k * 9); y = 18 + int(k * 6)
        for i in range(6): a.dot(x + 2 + i * 2, y - 1 - i, "org" if i < 2 else "yel")
        a.ell(x, y, 2, 2, "red"); a.dot(x, y, "w")
        u.text(150, 120, f"초속 {int(20 + k * 4)}km", (88, 216, 84))
        u.dialog("초속 수십 km로 날아와", "공기를 뜨겁게 달궈 빛나요", t, 8.2)
    else:          # 4. 유성우 예고
        k = t - 12
        for i in range(5):
            p = ((k * .6 + i * .23) % 1); x0, y0 = 70 - int(p * 60) - i * 3, 6 + int(p * 40) + i * 4
            a.line([(x0, y0), (min(71, x0 + 8), max(0, y0 - 4))], "w", 1, outline=False)
        u.dialog("12월 중순엔 유성이 쏟아지는", "쌍둥이자리 유성우!", t, 12.2)
        if k > 2.3: u.stamp(70, 300, "상식 완료!")
    return compose(a, u)

if __name__ == "__main__":
    out = sys.argv[1]
    if len(sys.argv) > 2:
        for s in (3.0, 6.0, 10.0, 15.0): frame(s).save(f"{out}_{s}.png")
    else: render(frame, 16.0, out)
