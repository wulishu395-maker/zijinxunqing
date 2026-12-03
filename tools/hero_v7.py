# -*- coding: utf-8 -*-
"""紫禁寻卿 · 主角像素图 v7
参照开场立绘：黑色卷发、墨黑长袍 + 金线滚边、暗红内领、棕色革带 + 青玉坠 + 红穗、黑靴。
36x40，15 帧：待机4 跑6 起跳1 下落1 挥剑3
"""
import math
from PIL import Image, ImageDraw

W, H = 36, 40

OUT = (18, 15, 22, 255)

# --- 皮肤 ---
SKIN    = '#f6c9a2'
SKIN_L  = '#ffdcb8'
SKIN_D  = '#d99c73'
SKIN_D2 = '#b97b56'
# --- 头发（墨黑带冷灰高光）---
HAIR    = '#17141b'
HAIR_M  = '#2b2633'
HAIR_L  = '#413a4e'
HAIR_R  = '#5b5370'
# --- 墨黑袍 ---
ROBE    = '#26262f'
ROBE_L  = '#3a3a47'
ROBE_D  = '#191922'
ROBE_D2 = '#0f0f16'
# --- 暗红内衬 ---
RED     = '#8e2f22'
RED_L   = '#b04430'
# --- 金线 ---
GOLD    = '#b08b39'
GOLD_L  = '#e2c479'
GOLD_D  = '#7d5f22'
# --- 革带 ---
BELT    = '#4a3120'
BELT_L  = '#6d4a2e'
# --- 青玉 ---
JADE    = '#7fa79a'
JADE_L  = '#b6d6c9'
# --- 靴 ---
BOOT    = '#1b1a20'
BOOT_L  = '#6b4a2e'
BOOT_D  = '#121116'
# --- 剑 ---
BLADE   = '#eef8ff'
BLADE_D = '#a2bcd4'
# --- 五官 ---
BROW    = '#3b2c26'
EYE_P   = '#1e1922'
EYE_W   = '#fbf5ec'
NOSE    = '#e5ae86'
MOUTH   = '#c0806d'

PAL = {
    'H': HAIR, 'h': HAIR_M, 'L': HAIR_L, 'R': HAIR_R,
    'S': SKIN, 'l': SKIN_L, 's': SKIN_D,
    'B': BROW, 'E': EYE_P, 'W': EYE_W,
    'N': NOSE, 'M': MOUTH,
}

# 12 列（x13..24）× 14 行（y2..15）
HEAD = [
    '....HHHH....',   # 2  发顶
    '..HhHHHHhH..',   # 3
    '.HHHHHHHHHH.',   # 4
    'HHHHHHHHHHHR',   # 5
    'HHHHHHHHHHHR',   # 6  发际线
    'HSSSSSSSSSSH',   # 7  额
    'HSBBBSSBBBSH',   # 8  眉
    'HSSEESSEESSH',   # 9  上睫
    'HSSWESSEWSH',    # 10 眼
    'HSSSSNNSSSSH',   # 11 鼻
    'HSSSSMMSSSSH',   # 12 嘴
    'HSSSSSSSSSSH',   # 13
    '.HSSSSSSSSH.',   # 14
    '..SSSSSSSS..',   # 15 下巴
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
    # 卷发高光（右上方受光，小块斜排）
    r(d, 15 + dx, 3 + dy, 2, 1, HAIR_M)
    r(d, 18 + dx, 3 + dy, 1, 1, HAIR_L)
    r(d, 20 + dx, 3 + dy, 2, 1, HAIR_M)
    r(d, 21 + dx, 4 + dy, 1, 1, HAIR_L)
    r(d, 22 + dx, 5 + dy, 1, 2, HAIR_M)
    r(d, 14 + dx, 4 + dy, 1, 1, HAIR_M)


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
    r(d, ax, 18 + b, 2, 7, ROBE_D)
    r(d, ax + 2, 18 + b, 1, 7, ROBE_D2)        # 分隔
    r(d, ax, 23 + b, 2, 1, ROBE_D2)            # 袖口
    r(d, ax, 24 + b, 2, 1, SKIN_D)

    # ---------------- 腿 ----------------
    r(d, 15 + bl, 29 + b, 3, 6 - by, ROBE_D2)
    r(d, 14 + bl, 34 + b - by, 4, 4, BOOT)
    r(d, 14 + bl, 34 + b - by, 4, 1, BOOT_L)
    r(d, 19 + fl, 29 + b, 3, 6 - fy, '#1d1d26')
    r(d, 19 + fl, 29 + b, 1, 6 - fy, ROBE_D)
    r(d, 18 + fl, 34 + b - fy, 5, 4, BOOT)
    r(d, 18 + fl, 34 + b - fy, 5, 1, BOOT_L)
    r(d, 18 + fl, 37 + b - fy, 5, 1, BOOT_D)

    # ---------------- 下摆 ----------------
    poly(d, [(14 + L, 25 + b), (22 + L, 25 + b), (23 + L, 29 + b), (13 + L, 29 + b)], ROBE)
    r(d, 14 + L, 25 + b, 1, 4, ROBE_D)
    r(d, 22 + L, 25 + b, 1, 4, ROBE_L)
    # 前襟：暗红内衬从开衩露出
    r(d, 17 + L, 26 + b, 1, 3, RED)
    # 金线滚边（沿开衩两侧）
    r(d, 16 + L, 26 + b, 1, 3, GOLD_D)
    r(d, 18 + L, 26 + b, 1, 3, GOLD_D)
    # 下摆金边 + 阴影
    r(d, 13 + L, 28 + b, 11, 1, GOLD_D)
    r(d, 14 + L, 28 + b, 2, 1, GOLD)
    r(d, 19 + L, 28 + b, 4, 1, GOLD)
    r(d, 13 + L, 29 + b, 11, 1, ROBE_D2)

    # ---------------- 躯干 ----------------
    r(d, 14 + L, 17 + b, 9, 1, ROBE_L)         # 肩
    r(d, 14 + L, 18 + b, 9, 5, ROBE)           # 胸
    r(d, 14 + L, 18 + b, 1, 5, ROBE_D)
    r(d, 22 + L, 18 + b, 1, 5, ROBE_D2)        # 右肩缝（分隔前臂）
    r(d, 15 + L, 21 + b, 7, 1, ROBE_D)         # 腰下暗
    # 领口：暗红内领
    r(d, 17 + L, 17 + b, 4, 1, RED_L)
    r(d, 16 + L, 18 + b, 1, 1, RED_L)
    r(d, 21 + L, 18 + b, 1, 1, RED)
    # 交领：金线斜襟（左襟压右襟）
    for k in range(5):
        r(d, 20 + L - k, 18 + b + k, 1, 1, GOLD if k % 2 == 0 else GOLD_D)
    # 斜襟内暗部
    r(d, 19 + L, 19 + b, 1, 1, ROBE_D2)
    r(d, 18 + L, 20 + b, 1, 1, ROBE_D2)

    # ---------------- 革带 + 玉佩 ----------------
    r(d, 14 + L, 23 + b, 9, 1, BELT_L)
    r(d, 14 + L, 24 + b, 9, 1, BELT)
    r(d, 18 + L, 23 + b, 2, 2, GOLD)
    r(d, 18 + L, 23 + b, 2, 1, GOLD_L)
    # 青玉坠 + 红穗
    r(d, 15 + L, 25 + b, 2, 2, JADE)
    r(d, 15 + L, 25 + b, 1, 1, JADE_L)
    r(d, 15 + L, 27 + b, 1, 1, GOLD_D)
    r(d, 15 + L, 28 + b, 1, 2, '#a32b26')

    # ---------------- 颈 + 头 ----------------
    r(d, 17 + L, 15 + b, 4, 2, SKIN_D)
    r(d, 18 + L, 15 + b, 2, 1, SKIN)
    head(d, L, b)

    # ---------------- 前手臂 + 剑 ----------------
    hx = 22 + L
    hy = 18 + b + fa
    r(d, hx, hy, 3, 6, ROBE_L)
    r(d, hx + 1, hy, 1, 6, ROBE)
    r(d, hx, hy + 5, 3, 2, ROBE_D)             # 宽袖口
    r(d, hx, hy + 6, 3, 2, SKIN)
    r(d, hx, hy + 6, 1, 2, SKIN_L)
    px, py = hx + 1, hy + 8

    def guard():
        r(d, px - 1, py - 1, 3, 1, GOLD_L)
        r(d, px - 1, py, 3, 1, GOLD_D)

    if sword == 'low':
        guard()
        for k in range(10):
            r(d, px, py + 1 + k, 1, 1, BLADE)
            r(d, px + 1, py + 1 + k, 1, 1, BLADE_D)
        r(d, px, py + 11, 1, 1, BLADE)
    elif sword == 'up':
        guard()
        for k in range(10):
            r(d, px - k // 5, py - 2 - k, 1, 1, BLADE)
            r(d, px + 1 - k // 5, py - 2 - k, 1, 1, BLADE_D)
        r(d, px, py - 12, 1, 1, BLADE)
    elif sword == 'back':
        guard()
        for k in range(10):
            r(d, px - 1 - k, py - 2 - k, 1, 1, BLADE)
            r(d, px - 1 - k, py - 1 - k, 1, 1, BLADE_D)
    elif sword == 'swing':
        guard()
        for k in range(11):
            r(d, px + 2 + k, py - 3 - k, 1, 1, BLADE)
            r(d, px + 2 + k, py - 2 - k, 1, 1, BLADE_D)
    else:
        guard()
        for k in range(11):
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
    preview('shots/_v7_prev.png')
    print('ok')
