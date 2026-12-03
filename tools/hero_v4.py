# -*- coding: utf-8 -*-
"""紫禁寻卿 · 主角像素图 v4（整条重画：大头、窄肩、清晰五官）
36x40 单帧，15 帧精灵表：待机4 跑6 起跳1 下落1 挥剑3
"""
import math
from PIL import Image, ImageDraw

W, H = 36, 40

OUT = (24, 18, 30, 255)
SKIN    = '#f7c9a1'
SKIN_L  = '#ffdfba'
SKIN_D  = '#d99b71'
SKIN_D2 = '#bb7c56'
HAIR    = '#1d1925'
HAIR_M  = '#322b40'
HAIR_L  = '#4d4362'
HAIR_R  = '#6c5f85'
ROBE    = '#31406c'
ROBE_L  = '#4a5e94'
ROBE_D  = '#1f2946'
ROBE_D2 = '#141a2c'
RED     = '#ae3a2b'
RED_L   = '#d15841'
GOLD    = '#c9a24a'
GOLD_L  = '#f2dc98'
GOLD_D  = '#8b6926'
BOOT    = '#4b3627'
BOOT_L  = '#6d4e36'
BOOT_D  = '#291c15'
BLADE   = '#eaf6ff'
BLADE_D = '#a7c0d7'
EYE_W   = '#f8f1e7'
EYE_P   = '#251e27'
BROW    = '#4e3a31'
MOUTH   = '#c4826f'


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
def head(d, fx, fy):
    """脸 10x11（fx..fx+9, fy..fy+10），黑卷发、干净少年感。"""
    # 脸型：上宽下窄
    r(d, fx + 1, fy, 8, 1, SKIN_L)
    r(d, fx, fy + 1, 10, 7, SKIN)
    r(d, fx + 1, fy + 8, 8, 1, SKIN)
    r(d, fx + 2, fy + 9, 6, 1, SKIN)
    r(d, fx + 3, fy + 10, 4, 1, SKIN_D)
    # 右脸受光 / 左脸暗部
    r(d, fx + 8, fy + 1, 2, 8, SKIN_L)
    r(d, fx + 9, fy + 2, 1, 6, SKIN_L)
    r(d, fx, fy + 2, 1, 6, SKIN_D)
    r(d, fx + 1, fy + 9, 2, 1, SKIN_D)
    r(d, fx + 7, fy + 9, 2, 1, SKIN_D)

    # 耳朵
    r(d, fx - 1, fy + 4, 1, 3, SKIN_D)
    r(d, fx + 10, fy + 4, 1, 3, SKIN_D)

    # 眉
    r(d, fx + 1, fy + 2, 3, 1, BROW)
    r(d, fx + 6, fy + 2, 3, 1, BROW)

    # 眼（内白外瞳，视线朝右）
    r(d, fx + 1, fy + 4, 3, 2, EYE_W)
    r(d, fx + 3, fy + 4, 1, 2, EYE_P)
    r(d, fx + 6, fy + 4, 3, 2, EYE_W)
    r(d, fx + 7, fy + 4, 1, 2, EYE_P)
    # 上眼睑
    r(d, fx + 1, fy + 3, 3, 1, SKIN_D)
    r(d, fx + 6, fy + 3, 3, 1, SKIN_D)

    # 鼻
    r(d, fx + 5, fy + 6, 1, 2, SKIN_D)
    r(d, fx + 4, fy + 7, 2, 1, SKIN_D)

    # 嘴
    r(d, fx + 4, fy + 8, 3, 1, MOUTH)
    r(d, fx + 7, fy + 8, 1, 1, '#a96a5c')

    # ---------------- 头发 ----------------
    hx = fx - 2
    # 顶（两个卷峰）
    r(d, hx + 3, fy - 7, 8, 1, HAIR)
    r(d, hx + 2, fy - 6, 10, 1, HAIR)
    r(d, hx + 1, fy - 5, 12, 1, HAIR)
    r(d, hx, fy - 4, 14, 3, HAIR)          # -4..-2 主发团
    # 两侧发脚
    r(d, hx, fy - 1, 2, 6, HAIR)
    r(d, hx + 12, fy - 1, 2, 6, HAIR)
    r(d, hx - 1, fy, 1, 4, HAIR)
    r(d, hx + 14, fy, 1, 4, HAIR)
    # 刘海：向右斜扫，露出右额
    r(d, hx + 2, fy - 1, 9, 1, HAIR)
    r(d, hx + 2, fy, 6, 1, HAIR)
    r(d, hx + 2, fy + 1, 3, 1, HAIR)
    r(d, hx + 2, fy + 2, 1, 1, HAIR)
    # 卷发的受光块（小斜块，避免横条）
    r(d, hx + 6, fy - 5, 2, 1, HAIR_M)
    r(d, hx + 9, fy - 5, 2, 1, HAIR_M)
    r(d, hx + 8, fy - 4, 3, 1, HAIR_L)
    r(d, hx + 10, fy - 3, 2, 1, HAIR_M)
    r(d, hx + 4, fy - 4, 1, 1, HAIR_M)
    r(d, hx + 11, fy - 1, 2, 2, HAIR_M)
    r(d, hx + 3, fy - 6, 1, 1, HAIR_L)
    r(d, hx + 9, fy - 2, 1, 1, HAIR_M)


# ---------------------------------------------------------------- 身体
def hero(state, i):
    im = new()
    d = ImageDraw.Draw(im)

    bob = 0
    lean = 0
    bl = fl = 0            # 后 / 前腿水平位移
    by = fy = 0            # 后 / 前腿抬起
    ba = 0
    fa = 0
    sword = 'low'

    if state == 'idle':
        bob = 0 if i % 2 == 0 else -1
        fa = 0 if i % 2 == 0 else 1
    elif state == 'run':
        p = i / 6 * math.tau
        s = math.sin(p)
        bl = round(3.4 * s)
        fl = -bl
        by = max(0, round(-2.4 * s))
        fy = max(0, round(2.4 * s))
        ba = round(-2.6 * s)
        fa = -ba
        bob = -1 if abs(s) > 0.5 else 0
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
        ba, fa = 3, 2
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

    b = bob                     # 站立行偏移
    L = lean

    # ---------------- 后手臂 ----------------
    ax = 10 + L + ba
    r(d, ax, 20 + b, 3, 6, ROBE_D)
    r(d, ax, 25 + b, 3, 2, SKIN_D)

    # ---------------- 腿 ----------------
    # 后腿（暗）
    r(d, 14 + bl, 31 + b, 4, 5 - by, ROBE_D2)
    r(d, 13 + bl, 35 + b - by, 5, 4, BOOT_D)
    r(d, 13 + bl, 35 + b - by, 5, 1, BOOT)
    # 前腿（亮）
    r(d, 18 + fl, 31 + b, 4, 5 - fy, ROBE_D)
    r(d, 18 + fl, 31 + b, 1, 5 - fy, ROBE)
    r(d, 17 + fl, 35 + b - fy, 5, 4, BOOT)
    r(d, 17 + fl, 35 + b - fy, 5, 1, BOOT_L)
    r(d, 17 + fl, 38 + b - fy, 5, 1, BOOT_D)

    # ---------------- 下摆 ----------------
    poly(d, [(12 + L, 27 + b), (24 + L, 27 + b), (25 + L, 31 + b), (11 + L, 31 + b)], ROBE)
    r(d, 11 + L, 31 + b, 15, 1, ROBE_D2)
    r(d, 11 + L, 30 + b, 15, 1, ROBE_D)
    r(d, 12 + L, 27 + b, 2, 4, ROBE_D)
    r(d, 22 + L, 27 + b, 2, 4, ROBE_L)
    # 前襟开衩
    r(d, 17 + L, 28 + b, 1, 3, ROBE_D2)

    # ---------------- 躯干 ----------------
    r(d, 12 + L, 19 + b, 12, 2, ROBE_L)          # 肩
    r(d, 13 + L, 21 + b, 10, 5, ROBE)            # 胸
    r(d, 13 + L, 21 + b, 2, 5, ROBE_D)
    r(d, 21 + L, 21 + b, 2, 5, ROBE_L)
    r(d, 12 + L, 26 + b, 12, 2, ROBE_D)          # 腰
    # 交领
    r(d, 16 + L, 18 + b, 4, 1, RED_L)
    poly(d, [(14 + L, 19 + b), (18 + L, 22 + b), (18 + L, 19 + b)], RED_L)
    poly(d, [(22 + L, 19 + b), (18 + L, 22 + b), (18 + L, 19 + b)], RED)
    r(d, 18 + L, 22 + b, 1, 1, '#8a2c22')
    # 衣襟线
    r(d, 18 + L, 23 + b, 1, 3, ROBE_D)

    # ---------------- 腰带 ----------------
    r(d, 12 + L, 26 + b, 12, 1, GOLD)
    r(d, 12 + L, 26 + b, 6, 1, GOLD_L)
    r(d, 12 + L, 27 + b, 12, 1, GOLD_D)
    r(d, 17 + L, 26 + b, 3, 2, GOLD_L)
    r(d, 18 + L, 27 + b, 1, 1, GOLD_D)

    # ---------------- 颈 + 头 ----------------
    r(d, 16 + L, 17 + b, 4, 2, SKIN_D)
    r(d, 17 + L, 17 + b, 2, 1, SKIN)
    head(d, 14 + L, 6 + b)

    # ---------------- 前手臂 + 剑 ----------------
    hx = 21 + L
    hy = 20 + b + fa
    r(d, hx, hy, 3, 6, ROBE_L)
    r(d, hx + 2, hy, 1, 6, ROBE)
    r(d, hx, hy + 6, 3, 2, SKIN)
    r(d, hx, hy + 6, 1, 2, SKIN_L)
    px, py = hx + 1, hy + 7

    if sword == 'low':
        r(d, px - 1, py - 1, 3, 2, GOLD_D)
        r(d, px - 1, py - 1, 3, 1, GOLD_L)
        for k in range(10):
            line_y = py + k
            r(d, px + 2, line_y, 1, 1, BLADE if k % 4 else BLADE_D)
            if k > 4:
                r(d, px + 3, line_y, 1, 1, BLADE_D)
        r(d, px + 2, py + 9, 2, 2, BLADE_D)
    elif sword == 'up':
        r(d, px - 1, py - 2, 3, 2, GOLD_D)
        r(d, px - 1, py - 2, 3, 1, GOLD_L)
        for k in range(9):
            r(d, px + 1 - k // 3, py - 1 - k, 2, 1, BLADE if k % 4 else BLADE_D)
    elif sword == 'back':
        r(d, px - 1, py - 2, 3, 2, GOLD_D)
        r(d, px - 1, py - 2, 3, 1, GOLD_L)
        for k in range(9):
            r(d, px - k, py - 2 - k, 2, 1, BLADE if k % 4 else BLADE_D)
    elif sword == 'swing':
        r(d, px - 1, py - 1, 3, 3, GOLD_D)
        r(d, px - 1, py - 1, 3, 1, GOLD_L)
        for k in range(11):
            r(d, px + 2 + k, py - k, 2, 1, BLADE if k % 4 else BLADE_D)
    else:
        r(d, px - 1, py - 1, 3, 3, GOLD_D)
        r(d, px - 1, py - 1, 3, 1, GOLD_L)
        for k in range(11):
            r(d, px + 2 + k, py + 1 + k // 2, 2, 1, BLADE if k % 4 else BLADE_D)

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
    preview('shots/_v4_prev.png')
    print('ok')
