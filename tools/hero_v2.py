# -*- coding: utf-8 -*-
"""主角像素图 v3：36x40 帧"""
import math
from PIL import Image, ImageDraw

HAIR = '#191324'
HAIR_M = '#2b2238'
HAIR_L = '#4b3d5e'
SKIN = '#f3cea9'
SKIN_D = '#d9a67c'
SKIN_L = '#ffe4c6'
ROBE = '#2b3454'
ROBE_L = '#455582'
ROBE_D = '#1a2034'
RED = '#8e2a24'
GOLD = '#d9a13c'
GOLD_L = '#f2d183'
BOOT = '#493a2c'
BOOT_L = '#6b5540'
EYE = '#241a20'


def new(w, h):
    return Image.new('RGBA', (w, h), (0, 0, 0, 0))


def r(d, x, y, w, h, c):
    if w <= 0 or h <= 0:
        return
    d.rectangle([x, y, x + w - 1, y + h - 1], fill=c)


def hero(state, i, scale=1):
    W, H = 36, 40
    im = new(W, H)
    d = ImageDraw.Draw(im)

    bob = 0
    legF = legB = 0     # 前/后腿偏移
    arm = 0
    lean = 0
    sword = 'hip'
    fx = 0

    if state == 'idle':
        bob = 0 if i in (0, 1) else -1
    elif state == 'run':
        p = i / 6 * math.tau
        s = math.sin(p)
        legF = round(3.0 * s)
        legB = -legF
        arm = round(-2.0 * s)
        bob = -1 if abs(s) > 0.55 else 0
        lean = 1
    elif state == 'jump_up':
        bob = -1
        legF, legB = 2, -1
        arm = -2
    elif state == 'jump_down':
        legF, legB = -1, 2
        arm = 1
    elif state == 'attack':
        lean = 1
        arm = -1
        if i == 0:
            sword = 'back'
            arm = -3
        else:
            sword = 'swing'
            fx = i
            arm = -2 if i == 1 else 0

    y0 = bob

    # ---------- 后腿 ----------
    r(d, 15 + legB, 29 + y0, 3, 7, ROBE_D)
    r(d, 14 + legB, 35 + y0, 4, 4, '#3a2e24')
    r(d, 14 + legB, 38 + y0, 4, 1, '#2a211a')

    # ---------- 后手臂 ----------
    r(d, 11, 18 + y0 - arm, 3, 7, ROBE_D)
    r(d, 11, 25 + y0 - arm, 3, 2, SKIN_D)

    # ---------- 后摆（短，开衩） ----------
    d.polygon([(13, 24 + y0), (18, 24 + y0), (17, 28 + y0), (12, 28 + y0)], fill=ROBE_D)

    # ---------- 前摆 ----------
    d.polygon([(19, 24 + y0), (24, 24 + y0), (25, 28 + y0), (20, 28 + y0)], fill=ROBE)
    r(d, 20, 24 + y0, 4, 1, ROBE_L)

    # ---------- 躯干（V 型） ----------
    d.polygon([(11 + lean, 15 + y0), (24 + lean, 15 + y0),
               (23 + lean, 25 + y0), (12 + lean, 25 + y0)], fill=ROBE)
    r(d, 12 + lean, 16 + y0, 2, 9, ROBE_L)
    r(d, 22 + lean, 16 + y0, 1, 9, ROBE_D)
    # 交领红衬
    d.polygon([(16 + lean, 15 + y0), (20 + lean, 15 + y0), (18 + lean, 21 + y0)], fill=RED)
    r(d, 17 + lean, 15 + y0, 2, 1, '#c04a38')
    # 腰带
    r(d, 12 + lean, 24 + y0, 12, 2, GOLD)
    r(d, 17 + lean, 24 + y0, 3, 2, GOLD_L)
    # 玉佩
    r(d, 15 + lean, 26 + y0, 2, 2, '#7fb7c9')

    # ---------- 脖子 ----------
    r(d, 16 + lean, 14 + y0, 3, 2, SKIN_D)

    # ---------- 头 ----------
    r(d, 13 + lean, 5 + y0, 11, 8, SKIN)
    r(d, 14 + lean, 13 + y0, 9, 1, SKIN)
    r(d, 15 + lean, 14 + y0, 7, 1, SKIN_D)
    r(d, 13 + lean, 5 + y0, 11, 1, SKIN_L)
    r(d, 13 + lean, 6 + y0, 1, 6, SKIN_D)
    r(d, 23 + lean, 6 + y0, 1, 5, SKIN_D)

    # ---------- 卷发（整体圆顶 + 卷曲轮廓） ----------
    r(d, 15 + lean, 0 + y0, 6, 1, HAIR)
    r(d, 14 + lean, 1 + y0, 8, 1, HAIR)
    r(d, 13 + lean, 2 + y0, 10, 1, HAIR)
    r(d, 12 + lean, 3 + y0, 12, 1, HAIR)
    r(d, 11 + lean, 4 + y0, 14, 2, HAIR)
    r(d, 12 + lean, 6 + y0, 3, 1, HAIR)   # 刘海
    r(d, 17 + lean, 6 + y0, 2, 1, HAIR)
    r(d, 21 + lean, 6 + y0, 3, 1, HAIR)
    r(d, 15 + lean, 6 + y0, 1, 1, HAIR)
    r(d, 10 + lean, 4 + y0, 1, 2, HAIR)   # 左侧卷
    r(d, 25 + lean, 4 + y0, 1, 2, HAIR)   # 右侧卷
    r(d, 11 + lean, 6 + y0, 2, 5, HAIR)   # 鬓角
    r(d, 23 + lean, 6 + y0, 2, 3, HAIR)
    # 高光与层次
    r(d, 15 + lean, 1 + y0, 3, 1, HAIR_L)
    r(d, 13 + lean, 2 + y0, 3, 1, HAIR_M)
    r(d, 18 + lean, 2 + y0, 4, 1, HAIR_M)
    r(d, 17 + lean, 3 + y0, 2, 1, HAIR_M)
    r(d, 12 + lean, 4 + y0, 3, 1, HAIR_L)

    # ---------- 五官 ----------
    # 眉
    r(d, 14 + lean, 7 + y0, 3, 1, '#3a2a28')
    r(d, 19 + lean, 7 + y0, 3, 1, '#3a2a28')
    # 眼白 + 瞳
    r(d, 14 + lean, 8 + y0, 3, 2, '#fdf6ec')
    r(d, 19 + lean, 8 + y0, 3, 2, '#fdf6ec')
    r(d, 15 + lean, 8 + y0, 1, 2, EYE)
    r(d, 20 + lean, 8 + y0, 1, 2, EYE)
    r(d, 14 + lean, 9 + y0, 3, 1, '#e8cbb6')
    r(d, 19 + lean, 9 + y0, 3, 1, '#e8cbb6')
    # 细框眼镜：下沿 + 侧脚 + 鼻梁
    gl = '#f0dda8'
    r(d, 13 + lean, 10 + y0, 6, 1, gl)
    r(d, 19 + lean, 10 + y0, 5, 1, gl)
    r(d, 13 + lean, 8 + y0, 1, 2, gl)
    r(d, 22 + lean, 8 + y0, 1, 2, gl)
    r(d, 18 + lean, 8 + y0, 1, 2, gl)
    # 鼻
    r(d, 18 + lean, 10 + y0, 1, 1, SKIN_D)
    r(d, 17 + lean, 11 + y0, 1, 1, SKIN_D)
    # 嘴
    r(d, 17 + lean, 12 + y0, 2, 1, '#b07068')
    r(d, 19 + lean, 12 + y0, 1, 1, '#8f5650')

    # ---------- 前腿 ----------
    r(d, 19 + legF, 29 + y0, 3, 7, ROBE)
    r(d, 19 + legF, 29 + y0, 1, 7, ROBE_L)
    r(d, 19 + legF, 35 + y0, 5, 4, BOOT_L)
    r(d, 19 + legF, 35 + y0, 5, 1, '#7d6448')
    r(d, 19 + legF, 38 + y0, 5, 1, '#2f251c')

    # ---------- 前手臂 ----------
    r(d, 23 + lean, 18 + y0 + arm, 3, 7, ROBE_L)
    r(d, 23 + lean, 25 + y0 + arm, 3, 2, SKIN)

    # ---------- 剑 ----------
    if sword == 'hip':
        r(d, 12 + lean, 24 + y0, 2, 3, GOLD)
        r(d, 11 + lean, 26 + y0, 3, 1, GOLD_L)
    elif sword == 'swing':
        hx, hy = 25 + lean, 24 + y0 + arm
        r(d, hx - 1, hy - 1, 3, 3, GOLD)
        d.line([(hx + 2, hy), (hx + 14, hy - 5)], fill='#eef6ff')
        d.line([(hx + 2, hy + 1), (hx + 14, hy - 4)], fill='#c3d4e4')
        d.line([(hx + 1, hy - 1), (hx + 1, hy + 2)], fill=GOLD_L)
        if fx == 2:
            d.line([(hx + 5, hy - 8), (hx + 14, hy - 13)], fill='#fff8cf')
            d.line([(hx + 9, hy - 3), (hx + 17, hy - 6)], fill='#fff8cf')
    else:  # back 蓄力
        hx, hy = 24 + lean, 24 + y0 + arm
        r(d, hx - 1, hy - 1, 3, 3, GOLD)
        d.line([(hx - 2, hy - 2), (hx - 10, hy - 12)], fill='#eef6ff')
        d.line([(hx - 3, hy - 2), (hx - 11, hy - 12)], fill='#c3d4e4')

    if scale > 1:
        im = im.resize((W * scale, H * scale), Image.NEAREST)
    return im


def build_sheet(path):
    order = [('idle', i) for i in range(4)] + [('run', i) for i in range(6)] + \
            [('jump_up', 0), ('jump_down', 0)] + [('attack', i) for i in range(3)]
    sheet = new(36 * len(order), 40)
    for k, (st, i) in enumerate(order):
        sheet.alpha_composite(hero(st, i), (k * 36, 0))
    sheet.save(path)
    return sheet.size


if __name__ == '__main__':
    states = [('idle', 4), ('run', 6), ('jump_up', 1), ('jump_down', 1), ('attack', 3)]
    S = 8
    cells = []
    for st, n in states:
        for i in range(n):
            cells.append((st, i))
    cols = 8
    rows = (len(cells) + cols - 1) // cols
    out = Image.new('RGBA', (cols * 36 * S, rows * 40 * S), (236, 226, 206, 255))
    for k, (st, i) in enumerate(cells):
        out.alpha_composite(hero(st, i, S), ((k % cols) * 36 * S, (k // cols) * 40 * S))
    out.save('assets/_v2_hero.png')
    print('sheet', build_sheet('assets/hero.png')); print('sheet', build_sheet('web-game/assets/hero.png'))
    one = hero('idle', 0, 16)
    one.save('assets/_v2_one.png')
    print(out.size)
