# -*- coding: utf-8 -*-
"""紫禁寻卿 · 主角像素图 v5
36x40；头部手工布点（12 宽脸 8），窄肩窄腰，腿脚分离。
15 帧：待机4 跑6 起跳1 下落1 挥剑3
"""
import math
from PIL import Image, ImageDraw

W, H = 36, 40

OUT = (24, 18, 30, 255)
SKIN    = '#f7c9a1'
SKIN_L  = '#ffdcb6'
SKIN_D  = '#d99b71'
SKIN_D2 = '#b97a55'
HAIR    = '#1d1925'
HAIR_M  = '#332c42'
HAIR_L  = '#4f4566'
HAIR_R  = '#6f6288'
ROBE    = '#31406c'
ROBE_L  = '#4c6098'
ROBE_D  = '#1f2946'
ROBE_D2 = '#131a2b'
RED     = '#ae3a2b'
RED_L   = '#d15841'
WHITE   = '#e8ecf2'
GOLD    = '#c9a24a'
GOLD_L  = '#f2dc98'
GOLD_D  = '#8b6926'
BOOT    = '#4b3627'
BOOT_L  = '#6f5037'
BOOT_D  = '#291c15'
BLADE   = '#eef8ff'
BLADE_D = '#a2bcd4'
EYE_W   = '#fbf5ec'
EYE_P   = '#241d28'
BROW    = '#4e3a31'
MOUTH   = '#c07f6c'
LIP     = '#a8675a'


def new(w=W, h=H):
    return Image.new('RGBA', (w, h), (0, 0, 0, 0))


def r(d, x, y, w, h, c):
    if w <= 0 or h <= 0:
        return
    d.rectangle([x, y, x + w - 1, y + h - 1], fill=c)


def poly(d, pts, c):
    d.polygon(pts, fill=c)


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


# ---------------------------------------------------------------- 头
def head(d, dx=0, dy=0):
    """脸 x15..22 / y8..15；头发 y3..7，鬓角包到 y13。"""
    fx, fy = 15 + dx, 8 + dy

    # ---- 脸 ----
    r(d, fx, fy, 8, 6, SKIN)                 # 额头+面颊
    r(d, fx + 1, fy + 6, 6, 1, SKIN)         # 下巴
    r(d, fx + 2, fy + 7, 4, 1, SKIN_D)       # 下巴底
    r(d, fx, fy, 1, 6, SKIN_D)               # 左颊暗
    r(d, fx + 1, fy + 6, 1, 1, SKIN_D)
    r(d, fx + 7, fy, 1, 6, SKIN_L)           # 右颊受光
    r(d, fx + 6, fy + 6, 1, 1, SKIN_D)

    # ---- 眉 ----
    r(d, fx + 1, fy + 1, 3, 1, BROW)
    r(d, fx + 5, fy + 1, 3, 1, BROW)

    # ---- 眼 ----
    r(d, fx + 1, fy + 2, 2, 1, EYE_P)        # 上睫
    r(d, fx + 5, fy + 2, 2, 1, EYE_P)
    r(d, fx + 1, fy + 3, 1, 1, EYE_W)
    r(d, fx + 2, fy + 3, 1, 1, EYE_P)
    r(d, fx + 5, fy + 3, 1, 1, EYE_W)
    r(d, fx + 6, fy + 3, 1, 1, EYE_P)
    # 眼下阴影（1px，让脸有立体）
    r(d, fx + 1, fy + 4, 3, 1, SKIN_D)
    r(d, fx + 5, fy + 4, 3, 1, SKIN_D)
    r(d, fx + 2, fy + 4, 2, 1, SKIN)

    # ---- 鼻 ----
    r(d, fx + 3, fy + 4, 2, 1, SKIN)         # 鼻梁受光
    r(d, fx + 4, fy + 5, 2, 1, SKIN_D)

    # ---- 嘴 ----
    r(d, fx + 3, fy + 6, 3, 1, MOUTH)
    r(d, fx + 6, fy + 6, 1, 1, LIP)

    # ---- 头发 ----
    r(d, fx + 2, fy - 5, 5, 1, HAIR)          # y3 发顶
    r(d, fx + 1, fy - 4, 7, 1, HAIR)          # y4
    r(d, fx - 1, fy - 3, 10, 1, HAIR)         # y5
    r(d, fx - 2, fy - 2, 12, 1, HAIR)         # y6
    r(d, fx - 2, fy - 1, 12, 1, HAIR)         # y7 发际线
    # 鬓角（沿脸两侧向下）
    r(d, fx - 2, fy, 2, 5, HAIR)
    r(d, fx + 8, fy, 2, 5, HAIR)
    r(d, fx - 2, fy + 5, 1, 2, HAIR)
    r(d, fx + 9, fy + 5, 1, 2, HAIR)
    # 斜刘海：从左上压到右，露出右额
    r(d, fx, fy, 2, 1, HAIR)
    r(d, fx + 1, fy + 1, 1, 1, HAIR)
    # 发丝高光（右侧受光，小块斜排）
    r(d, fx + 3, fy - 4, 1, 1, HAIR_M)
    r(d, fx + 5, fy - 4, 2, 1, HAIR_M)
    r(d, fx + 6, fy - 3, 2, 1, HAIR_L)
    r(d, fx + 4, fy - 3, 1, 1, HAIR_M)
    r(d, fx + 7, fy - 5, 1, 1, HAIR_M)
    r(d, fx + 8, fy - 2, 1, 2, HAIR_M)
    r(d, fx + 9, fy - 1, 1, 2, HAIR_R)
    r(d, fx + 2, fy - 5, 1, 1, HAIR_M)
    r(d, fx - 1, fy - 3, 1, 1, HAIR_M)


# ---------------------------------------------------------------- 单帧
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

    # ---------------- 后手 ----------------
    ax = 12 + L + ba
    r(d, ax, 19 + b, 3, 6, ROBE_D)
    r(d, ax, 24 + b, 3, 2, SKIN_D)

    # ---------------- 腿 ----------------
    # 后腿
    r(d, 15 + bl, 29 + b, 3, 6 - by, ROBE_D2)
    r(d, 14 + bl, 34 + b - by, 4, 4, BOOT_D)
    r(d, 14 + bl, 34 + b - by, 4, 1, BOOT)
    # 前腿
    r(d, 19 + fl, 29 + b, 3, 6 - fy, ROBE_D)
    r(d, 19 + fl, 29 + b, 1, 6 - fy, ROBE)
    r(d, 18 + fl, 34 + b - fy, 5, 4, BOOT)
    r(d, 18 + fl, 34 + b - fy, 5, 1, BOOT_L)
    r(d, 18 + fl, 37 + b - fy, 5, 1, BOOT_D)

    # ---------------- 下摆 ----------------
    poly(d, [(14 + L, 25 + b), (22 + L, 25 + b), (23 + L, 29 + b), (13 + L, 29 + b)], ROBE)
    r(d, 13 + L, 28 + b, 11, 1, ROBE_D)
    r(d, 13 + L, 29 + b, 11, 1, ROBE_D2)
    r(d, 14 + L, 25 + b, 2, 4, ROBE_D)
    r(d, 21 + L, 25 + b, 2, 4, ROBE_L)
    r(d, 18 + L, 26 + b, 1, 3, ROBE_D2)      # 开衩

    # ---------------- 躯干 ----------------
    r(d, 14 + L, 18 + b, 9, 2, ROBE_L)       # 肩
    r(d, 14 + L, 20 + b, 9, 5, ROBE)         # 胸
    r(d, 14 + L, 20 + b, 1, 5, ROBE_D)
    r(d, 22 + L, 20 + b, 1, 5, ROBE_L)
    r(d, 15 + L, 24 + b, 7, 2, ROBE_D)       # 腰收
    # 交领（外红内白）
    r(d, 16 + L, 17 + b, 4, 1, RED_L)
    r(d, 17 + L, 18 + b, 3, 1, WHITE)
    poly(d, [(14 + L, 19 + b), (18 + L, 23 + b), (18 + L, 19 + b)], RED_L)
    poly(d, [(22 + L, 19 + b), (18 + L, 23 + b), (18 + L, 19 + b)], RED)
    r(d, 18 + L, 23 + b, 1, 1, '#8a2c22')

    # ---------------- 腰带 ----------------
    r(d, 14 + L, 24 + b, 9, 1, GOLD)
    r(d, 14 + L, 24 + b, 4, 1, GOLD_L)
    r(d, 14 + L, 25 + b, 9, 1, GOLD_D)
    r(d, 17 + L, 24 + b, 3, 2, GOLD_L)
    r(d, 18 + L, 25 + b, 1, 1, GOLD_D)

    # ---------------- 颈 + 头 ----------------
    r(d, 17 + L, 16 + b, 4, 2, SKIN_D)
    r(d, 18 + L, 16 + b, 2, 1, SKIN)
    head(d, L, b)

    # ---------------- 前手 + 剑 ----------------
    hx = 22 + L
    hy = 19 + b + fa
    r(d, hx, hy, 3, 6, ROBE_L)
    r(d, hx + 2, hy, 1, 6, ROBE)
    r(d, hx, hy + 6, 3, 2, SKIN)
    r(d, hx, hy + 6, 1, 2, SKIN_L)
    px, py = hx + 1, hy + 7

    def hilt(w=3):
        r(d, px - 1, py - 2, w, 2, GOLD_D)
        r(d, px - 1, py - 2, w, 1, GOLD_L)

    if sword == 'low':
        hilt()
        for k in range(12):
            r(d, px + 2, py - 1 + k, 1, 1, BLADE if k % 4 else BLADE_D)
            if k > 3:
                r(d, px + 3, py - 1 + k, 1, 1, BLADE_D if k % 3 else BLADE)
        r(d, px + 1, py + 1, 1, 3, RED)       # 剑穗
    elif sword == 'up':
        hilt()
        for k in range(10):
            r(d, px + 1 - k // 4, py - 3 - k, 2, 1, BLADE if k % 4 else BLADE_D)
        r(d, px - 2, py - 1, 2, 2, RED)
    elif sword == 'back':
        hilt()
        for k in range(10):
            r(d, px - 1 - k, py - 2 - k, 2, 1, BLADE if k % 4 else BLADE_D)
        r(d, px + 1, py + 1, 2, 2, RED)
    elif sword == 'swing':
        hilt()
        for k in range(12):
            r(d, px + 2 + k, py - 2 - k, 2, 1, BLADE if k % 4 else BLADE_D)
        r(d, px + 1, py + 2, 2, 2, RED)
    else:
        hilt()
        for k in range(12):
            r(d, px + 2 + k, py + 1 + k // 2, 2, 1, BLADE if k % 4 else BLADE_D)
        r(d, px + 1, py - 3, 2, 2, RED)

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
    preview('shots/_v5_prev.png')
    print('ok')
