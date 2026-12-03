# -*- coding: utf-8 -*-
"""紫禁寻卿 · 主角像素图 v3
36x40 单帧，15 帧精灵表：待机4 跑6 起跳1 下落1 挥剑3
"""
import math
from PIL import Image, ImageDraw

W, H = 36, 40

SKIN, SKIN_L, SKIN_D = '#f4c9a4', '#ffe0c2', '#cf9a72'
HAIR, HAIR_L, HAIR_M = '#241d2b', '#41344f', '#2e2439'
ROBE, ROBE_L, ROBE_D = '#33406b', '#4b5c8c', '#222a44'
RED, RED_L = '#a83a2e', '#c85a44'
GOLD, GOLD_L, GOLD_D = '#c9a24a', '#efd693', '#9c7930'
BOOT, BOOT_L = '#4a3a2e', '#6d5641'
BLADE, BLADE_D = '#eef6fd', '#b3c7d9'
EYE = '#2a2130'


def new(w=W, h=H):
    return Image.new('RGBA', (w, h), (0, 0, 0, 0))


def r(d, x, y, w, h, c):
    if w <= 0 or h <= 0:
        return
    d.rectangle([x, y, x + w - 1, y + h - 1], fill=c)


def poly(d, pts, c):
    d.polygon(pts, fill=c)


def line(d, a, b, c):
    d.line([a, b], fill=c)


def outline(im, col=(28, 22, 34, 255)):
    """只在阿尔法边界外扩 1px 描边（保持内部细节）"""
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


def head(d, x0, y0, look):
    """脸 8x10（x0..x0+7, y0..y0+9）：清瘦、细眼、黑卷发、无眼镜。"""
    # ---------------- 脸 ----------------
    r(d, x0, y0, 8, 7, SKIN)
    r(d, x0 + 1, y0 + 7, 6, 2, SKIN)
    r(d, x0 + 2, y0 + 9, 4, 1, SKIN_D)
    r(d, x0 + 6, y0, 2, 7, SKIN_L)          # 右侧受光
    r(d, x0, y0 + 1, 1, 6, SKIN_D)          # 左边缘暗
    r(d, x0 + 1, y0 + 7, 1, 1, SKIN_D)

    # ---------------- 头发 ----------------
    r(d, x0 - 1, y0 - 3, 10, 1, HAIR)
    r(d, x0, y0 - 4, 8, 1, HAIR)
    r(d, x0 + 1, y0 - 5, 5, 1, HAIR)
    r(d, x0 + 2, y0 - 6, 3, 1, HAIR)
    # 两侧卷团
    r(d, x0 - 1, y0 - 2, 2, 3, HAIR)
    r(d, x0 + 8, y0 - 2, 2, 2, HAIR)
    r(d, x0 - 2, y0 - 1, 1, 3, HAIR_M)
    r(d, x0 + 9, y0 - 1, 2, 3, HAIR)
    # 卷发受光（斜向小块，避免横条）
    r(d, x0 + 1, y0 - 3, 1, 1, HAIR_L)
    r(d, x0 + 2, y0 - 4, 2, 1, HAIR_L)
    r(d, x0 + 5, y0 - 5, 1, 1, HAIR_L)
    r(d, x0 + 4, y0 - 3, 1, 1, HAIR_M)
    r(d, x0 + 6, y0 - 2, 1, 1, HAIR_M)
    from math import sin
    # 发际线 + 向左扫的刘海
    r(d, x0, y0 - 1, 7, 1, HAIR)
    r(d, x0 - 1, y0, 3, 1, HAIR)
    r(d, x0, y0 + 1, 2, 1, HAIR)
    r(d, x0 - 1, y0 + 2, 1, 2, HAIR)        # 左鬓
    r(d, x0 + 7, y0 - 1, 1, 1, HAIR_M)
    r(d, x0 + 8, y0, 1, 1, HAIR_M)

    # ---------------- 眉 ----------------
    r(d, x0 + 1, y0 + 1, 3, 1, '#6b5449')
    r(d, x0 + 5, y0 + 1, 3, 1, '#6b5449')

    # ---------------- 眼 ----------------
    r(d, x0 + 1, y0 + 3, 2, 1, '#4a3a3c')
    r(d, x0 + 1, y0 + 3, 1, 1, '#f9f0e2')
    r(d, x0 + 2, y0 + 3, 1, 1, '#241c1e')
    r(d, x0 + 5, y0 + 3, 1, 1, '#241c1e')
    r(d, x0 + 6, y0 + 3, 2, 1, '#f9f0e2')
    r(d, x0 + 6, y0 + 3, 1, 1, '#4a3a3c')
    r(d, x0 + 1, y0 + 4, 3, 1, '#ecc2a4')
    r(d, x0 + 5, y0 + 4, 3, 1, '#ecc2a4')

    # ---------------- 鼻 ----------------
    r(d, x0 + 4, y0 + 5, 1, 2, '#e6b58e')

    # ---------------- 嘴 ----------------
    r(d, x0 + 3, y0 + 7, 2, 1, '#c98d80')
    r(d, x0 + 5, y0 + 7, 1, 1, '#b87268')

    # 右缘轮廓光
    r(d, x0 + 7, y0 + 1, 1, 4, '#fff0d8')


def hero(st, i):
    im = new()
    d = ImageDraw.Draw(im)

    bob = 0
    lean = 0
    bl = fl = 0          # 后 / 前腿水平位移
    by = fy = 0          # 后 / 前腿抬起
    ba = 0               # 后手摆动
    fa = 0               # 前手摆动
    sword = 'low'
    arc = 0

    if st == 'idle':
        bob = 0 if i % 2 == 0 else -1
        fa = 0 if i % 2 == 0 else -1
    elif st == 'run':
        p = i / 6 * math.tau
        s = math.sin(p)
        bl = round(3 * s)
        fl = -bl
        by = max(0, round(-2.2 * s))
        fy = max(0, round(2.2 * s))
        ba = round(-2.5 * s)
        fa = -ba
        bob = -1 if abs(s) > 0.55 else 0
        lean = 1
    elif st == 'jump_up':
        bob = -1
        bl, fl = -2, 2
        fy = 3
        ba, fa = -3, -2
        lean = 1
        sword = 'up'
    elif st == 'jump_down':
        bl, fl = -3, 1
        fy = 1
        ba, fa = 2, 1
        sword = 'up'
    elif st == 'attack':
        lean = 1
        if i == 0:       # 蓄力
            sword = 'back'
            fa = -2
            by, fy = 0, 0
        elif i == 1:     # 挥出
            sword = 'swing'
            fa = 1
            lean = 2
            arc = 1
        else:            # 收势
            sword = 'swing2'
            fa = 1
            lean = 2
            arc = 2

    y0 = bob + 1   # 脚底落在第 39 行

    # ---------------- 后手 ----------------
    r(d, 10 + lean, 18 + y0 + ba, 3, 8, ROBE_D)
    r(d, 10 + lean, 25 + y0 + ba, 3, 2, SKIN_D)

    # ---------------- 后腿 ----------------
    r(d, 14 + bl, 30 + y0, 3, 7 - by, '#2c3654')
    r(d, 12 + bl, 36 + y0 - by, 5, 3, BOOT)
    r(d, 12 + bl, 36 + y0 - by, 5, 1, '#63493a')

    # ---------------- 后襟 ----------------
    poly(d, [(13, 26 + y0), (23, 26 + y0), (23, 30 + y0), (12, 30 + y0)], ROBE_D)
    r(d, 12, 30 + y0, 12, 1, '#161d31')

    # ---------------- 躯干 ----------------
    r(d, 12 + lean, 17 + y0, 12, 2, ROBE_L)                 # 肩
    r(d, 13 + lean, 19 + y0, 10, 7, ROBE)                   # 胸
    r(d, 13 + lean, 19 + y0, 2, 7, ROBE_D)                  # 左侧暗部
    r(d, 21 + lean, 19 + y0, 2, 7, ROBE_L)                  # 右侧受光
    # 交领
    r(d, 16 + lean, 17 + y0, 3, 1, RED_L)
    poly(d, [(15 + lean, 18 + y0), (18 + lean, 20 + y0), (18 + lean, 18 + y0)], RED_L)
    poly(d, [(21 + lean, 18 + y0), (18 + lean, 20 + y0), (18 + lean, 18 + y0)], RED)
    r(d, 18 + lean, 20 + y0, 1, 1, '#7d2a22')
    # 前襟线
    r(d, 18 + lean, 22 + y0, 1, 4, ROBE_D)

    # ---------------- 前腿 ----------------
    r(d, 18 + fl, 30 + y0, 3, 7 - fy, '#3d4a72')
    r(d, 18 + fl, 30 + y0, 1, 7 - fy, '#55679a')
    r(d, 17 + fl, 30 + y0, 1, 7 - fy, '#161d31')
    r(d, 17 + fl, 36 + y0 - fy, 5, 3, BOOT_L)
    r(d, 17 + fl, 36 + y0 - fy, 5, 1, '#87705a')

    # ---------------- 腰带 ----------------
    r(d, 12 + lean, 24 + y0, 12, 1, GOLD)
    r(d, 12 + lean, 24 + y0, 6, 1, GOLD_L)
    r(d, 12 + lean, 25 + y0, 12, 1, '#8f6f2c')
    r(d, 17 + lean, 24 + y0, 2, 2, GOLD_L)
    r(d, 17 + lean, 25 + y0, 1, 1, GOLD_D)
    # 腰间玉佩
    r(d, 20 + lean, 25 + y0, 2, 2, '#8fb8ae')
    r(d, 20 + lean, 25 + y0, 1, 1, '#c9e2da')

    # ---------------- 头 ----------------
    # 颈
    r(d, 16 + lean, 15 + y0, 3, 2, SKIN_D)
    head(d, 13 + lean, 6 + y0, 1)

    # ---------------- 前手 + 剑 ----------------
    hx = 22 + lean
    hy = 19 + y0 + fa
    r(d, hx, hy, 3, 7, ROBE_L)
    r(d, hx, hy + 7, 3, 2, SKIN)
    r(d, hx, hy + 7, 1, 2, SKIN_L)
    px, py = hx + 1, hy + 8          # 手心位置

    if sword == 'low':
        r(d, px - 1, py - 1, 3, 2, GOLD_D)
        r(d, px - 1, py - 1, 3, 1, GOLD_L)
        for k in range(9):
            line(d, (px + 2 + k // 4, py + k), (px + 3 + k // 4, py + k), BLADE if k % 3 else BLADE_D)
        line(d, (px + 3, py + 8), (px + 4, py + 11), BLADE_D)
    elif sword == 'up':
        r(d, px - 1, py - 2, 3, 2, GOLD_D)
        r(d, px - 1, py - 2, 3, 1, GOLD_L)
        for k in range(9):
            line(d, (px + 1 - k // 3, py - k), (px + 2 - k // 3, py - k), BLADE if k % 3 else BLADE_D)
    elif sword == 'back':
        r(d, px - 1, py - 3, 3, 2, GOLD_D)
        r(d, px - 1, py - 3, 3, 1, GOLD_L)
        for k in range(10):
            line(d, (px + 1 - k, py - 3 - k * 0.8), (px + 2 - k, py - 3 - k * 0.8), BLADE if k % 3 else BLADE_D)
    elif sword == 'swing':
        r(d, px - 1, py - 1, 3, 3, GOLD_D)
        r(d, px - 1, py - 1, 3, 1, GOLD_L)
        for k in range(12):
            line(d, (px + 2 + k, py - k * 0.55), (px + 3 + k, py - 1 - k * 0.55), BLADE if k % 4 else BLADE_D)
        # 剑气弧
        for k in range(7):
            ax = px + 3 + k * 1.6
            ay = py - 7 - k * 0.5
            line(d, (ax, ay - 4), (ax + 1, ay - 1), (255, 250, 226, 200))
    else:  # swing2
        r(d, px - 1, py - 1, 3, 3, GOLD_D)
        r(d, px - 1, py - 1, 3, 1, GOLD_L)
        for k in range(12):
            line(d, (px + 2 + k, py + 1 + k * 0.5), (px + 3 + k, py + 1 + k * 0.5), BLADE if k % 4 else BLADE_D)
    if arc == 2:
        # 收势残影
        for k in range(3):
            yy = py - 6 + k * 6
            line(d, (px + 4, yy), (px + 13, yy + 2), (255,250,225,120))

    return outline(im)


def build_sheet(path):
    order = [('idle', i) for i in range(4)] + [('run', i) for i in range(6)] + \
            [('jump_up', 0), ('jump_down', 0)] + [('attack', i) for i in range(3)]
    sheet = new(W * len(order), H)
    for k, (st, i) in enumerate(order):
        sheet.alpha_composite(hero(st, i), (k * W, 0))
    sheet.save(path)
    return sheet.size


def preview(path, scale=9):
    order = [('idle', 0), ('run', 1), ('run', 4), ('jump_up', 0), ('attack', 0), ('attack', 1), ('attack', 2)]
    cols = len(order)
    out = Image.new('RGBA', (cols * (W * scale + 8) + 8, H * scale + 16), (233, 238, 242, 255))
    for k, (st, i) in enumerate(order):
        f = hero(st, i).resize((W * scale, H * scale), Image.NEAREST)
        out.alpha_composite(f, (8 + k * (W * scale + 8), 8))
    out.save(path)
    return out.size


if __name__ == '__main__':
    print(build_sheet('assets/hero.png'))
    print(build_sheet('web-game/assets/hero.png'))
    print(preview('shots/_hero_prev.png'))
    print(build_sheet('unity/ZiJinXunQing/Assets/Resources/Art/hero.png'))
