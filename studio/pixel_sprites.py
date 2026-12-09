"""진짜 픽셀아트: 글자 격자(스프라이트)를 블록으로 찍는다. 한 글자 = 1픽셀, 팔레트 키로 색 지정. '.'은 투명."""
def sprite(rows, pal, x, y, px):
    out = []
    for j, row in enumerate(rows):
        i = 0
        while i < len(row):
            c = row[i]
            if c == "." or c == " ":
                i += 1; continue
            k = i
            while k < len(row) and row[k] == c: k += 1   # 같은 색 가로 묶음
            out.append(f'<rect x="{x + i*px}" y="{y + j*px}" width="{(k-i)*px}" height="{px}" fill="{pal[c]}"/>')
            i = k
    return "".join(out)

SEAHORSE = [
"........oo.o....",
".......oYYoYo...",
"......oYYYYYo...",
"..ooooYYYWkYo...",
"ooYYYYYYYYYYo...",
".ooooYYYYYYo....",
"......oYYYYYo...",
".....oYYYYYYYoo.",
".....oYYYYYYfffo",
"....oBBBBYYYYffo",
"...oBBBBBBYYYfo.",
"...oBBbBBBYYYYo.",
"...oBBBBbBYYYo..",
"...oBbBBBBYYYo..",
"....oBBBBBYYo...",
".....oBBBYYYo...",
"......oYYYYo....",
"......oYYYo.....",
".......oYYo.....",
".......oYYo.....",
"....ooooYYo.....",
"...oYYooYo......",
"...oYo.oYo......",
"...oYYYYo.......",
"....oooo........",
]
BABY = [".oo.", "oYYo", ".oY.", ".oY.", "oY..", ".o.."]
