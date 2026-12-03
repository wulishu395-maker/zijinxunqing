# -*- coding: utf-8 -*-
"""紫禁寻卿 · 主角像素图 v8
参照开场立绘：黑色卷发、墨袍 + 暗红内领 + 腰带金扣、黑靴。
像素纪律：单件衣物只用 2 个色，配饰只留 1 处（腰侧红穗），五官行行分开。
"""
import math
from PIL import Image, ImageDraw

W, H = 36, 40

OUT = (16, 13, 20, 255)

SKIN    = '#f6c9a2'
SKIN_L  = '#ffd7ae'
SKIN_D  = '#d99c73'
SKIN_D2 = '#b97b56'

HAIR    = '#1a1620'
HAIR_M  = '#2f2a38'
HAIR_L  = '#463f53'
HAIR_R  = '#5d5573'

ROBE    = '#2a2a34'
ROBE_L  = '#3c3c49'
ROBE_D  = '#1b1b24'
ROBE_D2 = '#101017'

RED     = '#8d2f22'
RED_L   = '#b34a34'
WHITE   = '#dfe3ea'

GOLD    = '#bb9440'
GOLD_L  = '#e6c87f'
GOLD_D  = '#7d5f22'

BELT    = '#4a3120'
BELT_L  = '#6b4830'

BOOT    = '#1c1b21'
BOOT_L  = '#5e4029'

BLADE   = '#dbe9f4'
BLADE_D = '#8ba2b7'

BROW    = '#4a3329'
EYE_P   = '#1d1822'
EYE_W   = '#fcf6ee'
NOSE    = '#e2a982'
MOUTH   = '#b97664'

PAL = {
    'H': HAIR, 'h': HAIR_M, 'L': HAIR_L, 'R': HAIR_R,
    'S': SKIN, 'l': SKIN_L, 's': SKIN_D,
    'B': BROW, 'E': EYE_P, 'W': EYE_W,
    'N': NOSE, 'M': MOUTH,
}

# 12 列（x13..24）× 14 行（y2..15）
HEAD = [
    '....HHHH....',   # 2   发顶
    '..HhHHHHhH..',   # 3
    '.HHHHHHHHHH.',   # 4
    'HHHHHHHHHHHR',   # 5
    'HhHHHHHHHHHh',   # 6   发际线
    'HSSSSSSSSSSH',   # 7   额
    'HSBSSSSSSBSH',   # 8   眉（2px，留 1px 皮）
    'HSSSSSSSSSSH',   # 9   眉下留白
    'HSSEESSEESSH',   # 10  上睫
    'HSSWESSEWSH',    # 11  眼
    'HSSSSNNSSSSH',   # 12  鼻
    'HSSSSMMSSSSH',   # 13  嘴
    '.SSSSSSSSSS.',   # 14
    '..SSSSSSSS..',   # 15  下巴
]


def new(w=W, h=H):
    return Image.new('RGBA', (w, h), (0, 0, 0, 0))


def r(d, x, y, w, h, c):
    if w <= 0 or h <= 0:
        return
    d.rectangle([x, y, x + w - 1, y + h - 1], fill=c)


def poly(d, pts, c):
    d.polygon(pts, fill=c)


def grid(d, rows, x0, y0, pal=PAL):
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch == '.':
                continue
            c = pal.get(ch)
            if c:
                d.point((x0 + i, y0 + j), fill=c)


def outline(im, col=OUT):
    w, h = im.size
    a = im.split()[3]
    out = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    px = a.load()
    edge = Image.new('L', (w, h), 0)
    ep = edge.load()
    for y in range(h):
        for x in range(w):
            if px[x, y] > 40:
                continue
            near = False
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nx, ny = x + dx, y + dy
                if 0 <= nx < w and 0 <= ny < h and px[nx, ny] > 40:
                    near = True
                    break
            if near:
                ep[x, y] = 255
    ink = Image.new('RGBA', (w, h), col)
    ink.putalpha(edge)
    out.alpha_composite(ink)
    out.alpha_composite(im)
    return out


def head(d, dx=0, dy=0):
    grid(d, HEAD, 13 + dx, 2 + dy)
    # 卷发高光：右上受光，小块斜排，不铺满
    r(d, 15 + dx, 3 + dy, 2, 1, HAIR_M)
    r(d, 18 + dx, 4 + dy, 2, 1, HAIR_M)
    r(d, 21 + dx, 4 + dy, 1, 1, HAIR_L)
    r(d, 22 + dx, 5 + dy, 1, 2, HAIR_M)
    r(d, 16 + dx, 5 + dy, 1, 1, HAIR_M)
    r(d, 14 + dx, 5 + dy, 1, 1, HAIR_L)


def hero(state, i):
    im = new()
    d = ImageDraw.Draw(im)

    bob = 0
    lean = 0
    bl = fl = 0
    by = fy = 0
    ba = 0
    fa = 0
    sword = 'low'

    if state == 'idle':
        bob = 0 if i % 2 == 0 else -1
        fa = 0 if i % 2 == 0 else 1
    elif state == 'run':
        p = i / 6 * math.tau
        s = math.sin(p)
        bl = round(3 * s)
        fl = -bl
        by = max(0, round(-2 * s))
        fy = max(0, round(2 * s))
        ba = round(-2 * s)
        fa = -ba
        bob = -1 if abs(s) > 0.55 else 0
        lean = 1
    elif state == 'jump_up':
        bob = -1
        bl, fl = -2, 3
        fy = 3
        ba, fa = -3, -3
        lean = 1
        sword = 'up'
    elif state == 'jump_down':
        bl, fl = -3, 2
        fy = 1
        ba, fa = 2, 2
        lean = 1
        sword = 'up'
    elif state == 'attack':
        lean = 1
        if i == 0:
            sword = 'back'
            fa = -2
        elif i == 1:
            sword = 'swing'
            fa = 1
            lean = 2
        else:
            sword = 'swing2'
            fa = 1
            lean = 2

    b, L = bob, lean

    # ---------------- 后手臂 ----------------
    ax = 11 + L + ba
    r(d, ax, 18 + b, 3, 6, ROBE_D)
    r(d, ax, 23 + b, 3, 1, ROBE_D2)
    r(d, ax + 1, 24 + b, 2, 1, SKIN_D)

    # ---------------- 腿 ----------------
    r(d, 15 + bl, 29 + b, 3, 6 - by, ROBE_D2)
    r(d, 14 + bl, 34 + b - by, 4, 4, BOOT)
    r(d, 14 + bl, 34 + b - by, 4, 1, BOOT_L)
    r(d, 19 + fl, 29 + b, 3, 6 - fy, ROBE_D)
    r(d, 19 + fl, 29 + b, 1, 6 - fy, ROBE_L)
    r(d, 18 + fl, 34 + b - fy, 5, 4, BOOT)
    r(d, 18 + fl, 34 + b - fy, 5, 1, BOOT_L)
    r(d, 18 + fl, 37 + b - fy, 5, 1, ROBE_D2)

    # ---------------- 下摆 ----------------
    poly(d, [(14 + L, 25 + b), (22 + L, 25 + b), (23 + L, 29 + b), (13 + L, 29 + b)], ROBE)
    r(d, 14 + L, 25 + b, 1, 4, ROBE_D)
    r(d, 22 + L, 25 + b, 1, 4, ROBE_L)
    r(d, 18 + L, 26 + b, 1, 3, ROBE_D)         # 开衩
    r(d, 17 + L, 27 + b, 1, 1, RED)            # 里衬一点红
    r(d, 13 + L, 28 + b, 11, 1, ROBE_D)
    r(d, 13 + L, 29 + b, 11, 1, ROBE_D2)

    # ---------------- 躯干 ----------------
    r(d, 14 + L, 17 + b, 9, 1, ROBE_L)         # 肩
    r(d, 14 + L, 18 + b, 9, 5, ROBE)
    r(d, 14 + L, 18 + b, 1, 5, ROBE_D)         # 左缘
    r(d, 22 + L, 18 + b, 1, 5, ROBE_D2)        # 右肩缝
    refl = 15 + L
    r(d, refl, 21 + b, 7, 1, ROBE_D)           # 腰下暗
    # 领口：白内领 + 暗红外领
    r(d, 17 + L, 17 + b, 4, 1, RED_L)
    r(d, 17 + L, 18 + b, 4, 1, WHITE)
    r(d, 16 + L, 18 + b, 1, 1, RED)
    r(d, 21 + L, 18 + b, 1, 1, RED)
    # 交领斜缝（暗色，不抢眼）
    r(d, 20 + L, 19 + b, 1, 1, ROBE_D2)
    r(d, 19 + L, 20 + b, 1, 1, ROBE_D2)
    r(d, 18 + L, 21 + b, 1, 1, ROBE_D2)

    # ---------------- 腰带 ----------------
    r(d, 14 + L, 23 + b, 9, 1, BELT_L)
    r(d, 14 + L, 24 + b, 9, 1, BELT)
    r(d, 18 + L, 23 + b, 2, 2, GOLD)
    r(d, 18 + L, 23 + b, 2, 1, GOLD_L)
    # 腰侧红穗（唯一配饰）
    r(d, 15 + L, 25 + b, 1, 3, RED_L)

    # ---------------- 颈 + 头 ----------------
    r(d, 17 + L, 15 + b, 4, 2, SKIN_D)
    r(d, 17 + L, 15 + b, 2, 1, SKIN)
    head(d, L, b)

    # ---------------- 前手臂 + 剑 ----------------
    hx = 22 + L
    hy = 18 + b + fa
    r(d, hx, hy, 3, 6, ROBE_L)
    r(d, hx + 1, hy, 1, 6, ROBE)
    r(d, hx, hy + 5, 3, 1, ROBE_D)
    r(d, hx, hy + 6, 3, 2, SKIN)
    r(d, hx + 2, hy + 6, 1, 2, SKIN_D)
    px, py = hx + 1, hy + 8

    def guard():
        r(d, px - 1, py - 1, 3, 1, GOLD_L)
        r(d, px - 1, py, 3, 1, GOLD_D)

    if sword == 'low':
        guard()
        for k in range(9):
            r(d, px, py + 1 + k, 1, 1, BLADE)
            r(d, px + 1, py + 1 + k, 1, 1, BLADE_D)
        r(d, px, py + 10, 1, 1, BLADE)
    elif sword == 'up':
        guard()
        for k in range(9):
            r(d, px - k // 5, py - 2 - k, 1, 1, BLADE)
            r(d, px + 1 - k // 5, py - 2 - k, 1, 1, BLADE_D)
        r(d, px, py - 11, 1, 1, BLADE)
    elif sword == 'back':
        guard()
        for k in range(9):
            r(d, px - 1 - k, py - 2 - k, 1, 1, BLADE)
            r(d, px - 1 - k, py - 1 - k, 1, 1, BLADE_D)
    elif sword == 'swing':
        guard()
        for k in range(10):
            r(d, px + 2 + k, py - 3 - k, 1, 1, BLADE)
            r(d, px + 2 + k, py - 2 - k, 1, 1, BLADE_D)
    else:
        guard()
        for k in range(10):
            r(d, px + 2 + k, py + 2 + k // 3, 1, 1, BLADE)
            r(d, px + 2 + k, py + 3 + k // 3, 1, 1, BLADE_D)

    return outline(im)


def build_sheet(path):
    order = [('idle', i) for i in range(4)] + [('run', i) for i in range(6)] + \
            [('jump_up', 0), ('jump_down', 0)] + [('attack', i) for i in range(3)]
    sheet = new(W * len(order), H)
    for k, (st, i) in enumerate(order):
        sheet.alpha_composite(hero(st, i), (k * W, 0))
    sheet.save(path)
    return sheet.size


def preview(path, scale=10):
    order = [('idle', 0), ('idle', 1), ('run', 1), ('run', 3), ('run', 5),
             ('jump_up', 0), ('jump_down', 0), ('attack', 0), ('attack', 1), ('attack', 2)]
    cols = len(order)
    out = Image.new('RGBA', (cols * (W * scale + 8) + 8, H * scale + 16), (226, 232, 238, 255))
    for k, (st, i) in enumerate(order):
        f = hero(st, i).resize((W * scale, H * scale), Image.NEAREST)
        out.alpha_composite(f, (8 + k * (W * scale + 8), 8))
    out.save(path)
    return out.size


if __name__ == '__main__':
    preview('shots/_v8_prev.png')
    print('ok')
