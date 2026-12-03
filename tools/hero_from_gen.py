# -*- coding: utf-8 -*-
"""从生成的 1024 像素画还原 48px 精灵，并补画五官、清理杂线。
输出 36x48 的 15 帧精灵表。
"""
from PIL import Image
from collections import Counter

SRC = 'generated-images/Pixel_art_game_sprite__EXTREME_2026-12-03T04-14-34.png'
TH = 48           # 角色高度（像素）
FW, FH = 36, 48   # 帧尺寸

SKIN   = (240, 192, 152)
SKIN_D = (211, 150, 112)
SKIN_L = (255, 214, 176)
GOLD   = (185, 148, 64)
GOLD_D = (125, 95, 38)
BROWN  = (90, 65, 40)
RED    = (126, 42, 30)
ROBE   = (43, 43, 52)
ROBE_D = (26, 26, 32)
OUT    = (16, 13, 17)
BROW   = (63, 43, 34)
EYE    = (26, 21, 28)
EYEW   = (250, 244, 234)
MOUTH  = (162, 98, 79)


def base_sprite():
    src = Image.open(SRC).convert('RGB')
    W, H = src.size
    px = src.load()
    mask = Image.new('L', (W, H), 0)
    mp = mask.load()
    for y in range(H):
        for x in range(W):
            r, g, b = px[x, y]
            if not (r > 238 and g > 238 and b > 238):
                mp[x, y] = 255
    bb = mask.getbbox()
    src = src.crop(bb)
    mask = mask.crop(bb)
    w, h = src.size
    sp, mk = src.load(), mask.load()

    cols = []
    for y in range(h):
        for x in range(w):
            if mk[x, y] > 128:
                cols.append(sp[x, y])
    tmp = Image.new('RGB', (len(cols), 1))
    tmp.putdata(cols)
    q = tmp.quantize(colors=16, method=Image.MEDIANCUT)
    qp = src.quantize(palette=q).load()
    pal = q.getpalette()

    sc = h / TH
    TW = max(1, round(w / sc))
    out = Image.new('RGBA', (TW, TH), (0, 0, 0, 0))
    op = out.load()
    for ty in range(TH):
        y0, y1 = int(ty * sc), max(int(ty * sc) + 1, int((ty + 1) * sc))
        for tx in range(TW):
            x0, x1 = int(tx * sc), max(int(tx * sc) + 1, int((tx + 1) * sc))
            cnt = Counter()
            opa = tot = 0
            for y in range(y0, min(y1, h)):
                for x in range(x0, min(x1, w)):
                    tot += 1
                    if mk[x, y] > 128:
                        opa += 1
                        cnt[qp[x, y]] += 1
            if tot and opa / tot >= 0.40:
                i = cnt.most_common(1)[0][0]
                op[tx, ty] = (pal[i * 3], pal[i * 3 + 1], pal[i * 3 + 2], 255)
    return out


def remap(im):
    """把量化色重新映射到干净的配色。"""
    px = im.load()
    w, h = im.size
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if a == 0:
                continue
            # 肤色
            if r > 175 and g > 140 and b > 100 and r - b > 55:
                px[x, y] = SKIN + (255,)
            elif 150 < r <= 185 and g > 120 and b < 110:
                px[x, y] = GOLD + (255,)
            elif 105 < r <= 150 and 75 < g < 120 and b < 85:
                px[x, y] = GOLD_D + (255,)
            elif 45 < r <= 105 and 30 < g <= 75 and b < 55 and r - b > 14:
                px[x, y] = BROWN + (255,)
            elif 45 < r <= 75 and 25 < g <= 45 and b < 40 and r - b > 18:
                px[x, y] = RED + (255,)
            elif r < 55 and g < 55 and b < 55:
                # 黑：看亮度分袍身 / 暗部
                lum = (r * 3 + g * 5 + b * 2) / 10
                px[x, y] = (ROBE_D if lum < 22 else ROBE) + (255,)
            else:
                px[x, y] = ROBE + (255,)
    return im


def paint_face(im):
    """在 26x48 的原图上补五官（脸在 x9..16 / y7..11）。"""
    d = im.load()
    def put(x, y, c):
        if 0 <= x < im.width and 0 <= y < im.height:
            d[x, y] = c + (255,)
    # 眉
    put(10, 7, BROW); put(11, 7, BROW)
    put(14, 7, BROW); put(15, 7, BROW)
    # 眼（左白右瞳，朝右看）
    put(10, 8, EYEW); put(11, 8, EYE)
    put(14, 8, EYEW); put(15, 8, EYE)
    # 鼻影
    put(12, 9, SKIN_D); put(13, 9, SKIN_D)
    # 嘴
    put(12, 10, MOUTH); put(13, 10, MOUTH)
    # 下颌阴影
    put(11, 11, SKIN_D)
    put(14, 11, SKIN_D)
    return im


def to_frame(im, fw=FW, fh=FH):
    out = Image.new('RGBA', (fw, fh), (0, 0, 0, 0))
    x = (fw - im.width) // 2
    y = fh - im.height
    out.alpha_composite(im, (x, y))
    return out


if __name__ == '__main__':
    b = remap(base_sprite())
    paint_face(b)
    b.save('shots/_base48.png')
    f = to_frame(b)
    f.save('shots/_frame48.png')
    big = f.resize((f.width * 12, f.height * 12), Image.NEAREST)
    bg = Image.new('RGBA', big.size, (226, 232, 238, 255))
    bg.alpha_composite(big)
    bg.save('shots/_frame48_big.png')
    print(f.size)
