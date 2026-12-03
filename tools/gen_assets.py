# -*- coding: utf-8 -*-
"""紫禁寻卿 · 像素美术生成器（网页版 / Unity 共用）"""
from PIL import Image, ImageDraw, ImageFilter
import os, math

OUT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'assets'))
os.makedirs(OUT, exist_ok=True)

OUTLINE = (24, 16, 22, 255)

# ---------- 基础工具 ----------
def new(w, h):
    return Image.new('RGBA', (w, h), (0, 0, 0, 0))

def outline(im, col=OUTLINE):
    a = im.split()[3]
    dil = a.filter(ImageFilter.MaxFilter(3))
    base = Image.new('RGBA', im.size, col)
    base.putalpha(dil)
    base.alpha_composite(im)
    return base

def sheet(frames, cw, ch):
    sh = new(cw * len(frames), ch)
    for i, f in enumerate(frames):
        sh.alpha_composite(f, (i * cw, 0))
    return sh

def save(im, name, scale=1):
    if scale != 1:
        im = im.resize((im.width * scale, im.height * scale), Image.NEAREST)
    im.save(os.path.join(OUT, name))

def r(d, x, y, w, h, c):
    d.rectangle([x, y, x + w - 1, y + h - 1], fill=c)

# ---------- 调色板 ----------
GOLD, GOLD_L, GOLD_D = '#d9a13c', '#f0cd77', '#a06f22'
RED, RED_D, RED_L = '#b5432f', '#8b2b22', '#d0603f'
REDW = '#a8382b'
STONE, STONE_D, STONE_L = '#e7ddc6', '#c3b69c', '#f6efdd'
BRICK, BRICK_D, BRICK_L = '#8f4a34', '#6b3427', '#c07049'
WOOD, WOOD_D = '#a1302a', '#6f1f1a'
BLUE_TILE, BLUE_TILE_L, BLUE_TILE_D = '#2f6b96', '#5b97bd', '#1d4766'
GREEN, GREEN_D, GREEN_L = '#3f8f4e', '#2a6437', '#6cbd63'
INK = '#2a211c'
SKIN, SKIN_D, SKIN_L = '#f2c49b', '#d19a70', '#ffe0bd'
HAIR, HAIR_L = '#1b1520', '#382b40'

# ============================================================
# 瓦片
# ============================================================
def tile_ground_top():
    im = new(16, 16); d = ImageDraw.Draw(im)
    r(d, 0, 0, 16, 16, '#b6ab97')
    r(d, 0, 0, 16, 2, '#dcd2bd')
    r(d, 0, 2, 16, 1, '#a1967f')
    for row, yy in enumerate([6, 11, 16]):
        d.line([0, yy, 15, yy], fill='#8c8170')
        off = 0 if row % 2 == 0 else 8
        for xx in range(off, 17, 16):
            d.line([xx, yy - 5, xx, yy], fill='#8c8170')
    return im

def tile_ground_fill():
    im = new(16, 16); d = ImageDraw.Draw(im)
    r(d, 0, 0, 16, 16, '#9c917e')
    for row, yy in enumerate([5, 10, 15]):
        d.line([0, yy, 15, yy], fill='#7d7261')
        off = 4 if row % 2 == 0 else 12
        for xx in range(off, 17, 16):
            d.line([xx, yy - 5, xx, yy], fill='#7d7261')
    r(d, 0, 0, 2, 16, '#a89c88')
    return im

def tile_stone():
    im = new(16, 16); d = ImageDraw.Draw(im)
    r(d, 0, 0, 16, 16, STONE)
    r(d, 0, 0, 16, 1, STONE_L)
    d.line([0, 15, 15, 15], fill=STONE_D)
    d.line([0, 7, 15, 7], fill=STONE_D)
    d.line([7, 0, 7, 7], fill=STONE_D)
    d.line([12, 8, 12, 15], fill=STONE_D)
    return im

def tile_wall():
    im = new(16, 16); d = ImageDraw.Draw(im)
    r(d, 0, 0, 16, 16, REDW)
    r(d, 0, 0, 16, 2, '#c0503c')
    for yy in range(3, 16, 4):
        d.line([0, yy, 15, yy], fill='#8f2d24')
    return im

def tile_roof():
    im = new(16, 16); d = ImageDraw.Draw(im)
    r(d, 0, 0, 16, 16, GOLD)
    for xx in range(0, 16, 4):
        d.line([xx, 0, xx, 15], fill=GOLD_L)
        d.line([xx + 2, 0, xx + 2, 15], fill=GOLD_D)
    return im

def tile_water(f):
    im = new(16, 16); d = ImageDraw.Draw(im)
    r(d, 0, 0, 16, 16, '#2e7d9e')
    r(d, 0, 0, 16, 2, '#57a8c4')
    for i in range(3):
        yy = 4 + i * 4 + (1 if (f + i) % 2 else 0)
        xx = (f * 3 + i * 6) % 16
        d.line([xx, yy, min(15, xx + 5), yy], fill='#8fd0e2')
    return im

def tile_lattice():
    im = new(16, 16); d = ImageDraw.Draw(im)
    r(d, 0, 0, 16, 16, '#3b221c')
    for xx in range(1, 16, 3):
        d.line([xx, 0, xx, 15], fill='#6d4230')
    for yy in range(1, 16, 3):
        d.line([0, yy, 15, yy], fill='#6d4230')
    d.rectangle([0, 0, 15, 15], outline=WOOD_D)
    return im

# ============================================================
# 道具
# ============================================================
def prop_lantern():
    im = new(12, 26); d = ImageDraw.Draw(im)
    r(d, 5, 8, 2, 18, WOOD)
    r(d, 3, 22, 6, 2, WOOD_D)
    r(d, 0, 8, 12, 2, WOOD)
    r(d, 3, 2, 6, 7, '#d9463a')
    r(d, 4, 3, 4, 5, '#f07a5a')
    r(d, 3, 1, 6, 1, GOLD)
    r(d, 3, 9, 6, 1, GOLD)
    r(d, 4, 11, 4, 2, GOLD_D)
    return outline(im)

def prop_tree(h=44):
    im = new(34, h); d = ImageDraw.Draw(im)
    r(d, 15, h - 14, 4, 14, '#6b4b30')
    r(d, 15, h - 14, 2, 14, '#8a6340')
    blobs = [(17, h - 30, 13), (10, h - 22, 9), (24, h - 22, 9), (17, h - 38, 9), (17, h - 14, 11)]
    for cx, cy, rr in blobs:
        d.ellipse([cx - rr, cy - rr + 3, cx + rr, cy + rr + 3], fill=GREEN_D)
    for cx, cy, rr in blobs:
        d.ellipse([cx - rr + 1, cy - rr + 1, cx + rr - 1, cy + rr], fill=GREEN)
    d.ellipse([10, h - 40, 22, h - 30], fill=GREEN_L)
    return outline(im)

def prop_lion():
    im = new(26, 24); d = ImageDraw.Draw(im)
    r(d, 2, 16, 20, 6, STONE_D)
    r(d, 4, 6, 14, 12, STONE)
    r(d, 4, 4, 9, 8, STONE_L)
    r(d, 12, 8, 7, 6, STONE)
    r(d, 16, 11, 4, 3, STONE_D)
    r(d, 6, 3, 3, 3, STONE_L)
    r(d, 5, 19, 3, 4, STONE_D)
    r(d, 15, 19, 3, 4, STONE_D)
    return outline(im, (60, 55, 48, 255))

def prop_stone_lamp(lit=False):
    im = new(16, 34); d = ImageDraw.Draw(im)
    r(d, 2, 28, 12, 5, STONE_D)
    r(d, 4, 24, 8, 5, STONE)
    r(d, 3, 10, 10, 14, STONE)
    r(d, 3, 10, 10, 1, STONE_L)
    r(d, 5, 13, 6, 8, '#ffe9a8' if lit else '#4a4238')
    r(d, 4, 22, 8, 2, STONE_L)
    r(d, 1, 7, 14, 3, STONE_L)
    r(d, 5, 1, 6, 6, STONE)
    r(d, 6, 2, 4, 3, GOLD if lit else STONE_D)
    return outline(im, (58, 52, 44, 255))

def prop_shard(f):
    im = new(12, 12); d = ImageDraw.Draw(im)
    c = GOLD_L if f % 2 == 0 else '#fff3c4'
    d.polygon([(6, 0), (10, 5), (8, 11), (4, 11), (2, 5)], fill=c)
    d.line([6, 2, 6, 9], fill='#fffbe6')
    d.line([3, 6, 9, 6], fill=GOLD)
    r(d, 5, 10, 2, 2, GOLD_D)
    return outline(im, (110, 70, 10, 255))

def prop_gate():
    im = new(48, 56); d = ImageDraw.Draw(im)
    r(d, 0, 44, 48, 12, STONE_D)
    r(d, 4, 12, 40, 34, REDW)
    r(d, 4, 12, 40, 3, '#c0503c')
    r(d, 16, 20, 16, 26, '#5d1f1a')
    r(d, 20, 20, 1, 26, '#7e2a22')
    r(d, 27, 20, 1, 26, '#7e2a22')
    r(d, 18, 30, 12, 2, GOLD)
    r(d, 0, 8, 48, 5, GOLD_D)
    r(d, 2, 4, 44, 5, GOLD)
    r(d, 4, 0, 40, 4, GOLD_L)
    return outline(im)

def prop_cloud(w=44, h=16):
    im = new(w, h); d = ImageDraw.Draw(im)
    for cx, cy, rr in [(w * 0.3, h * 0.62, h * 0.36), (w * 0.52, h * 0.5, h * 0.44), (w * 0.72, h * 0.65, h * 0.3)]:
        d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill='#ffffff')
    r(d, int(w * 0.15), int(h * 0.55), int(w * 0.7), int(h * 0.42), '#ffffff')
    r(d, int(w * 0.15), int(h * 0.82), int(w * 0.7), 2, '#d9eef8')
    return im

# ============================================================
# 建筑
# ============================================================
def roof(d, x, y, w, h, col=GOLD, light=GOLD_L, dark=GOLD_D, curve=3):
    """歇山式屋顶：檐角上翘（瓦垄按形状裁切）"""
    pad = curve + 4
    tmp = new(w + pad * 2, h + 8)
    ox, oy = pad, 4
    pts = [(ox + 1, oy + h), (ox + w - 1, oy + h),
           (ox + w - 1 - int(w * 0.16), oy + 1), (ox + 1 + int(w * 0.16), oy + 1)]
    mask = Image.new('L', tmp.size, 0)
    ImageDraw.Draw(mask).polygon(pts, fill=255)
    ImageDraw.Draw(tmp).polygon(pts, fill=col)
    # 瓦垄
    lines = new(*tmp.size)
    dl = ImageDraw.Draw(lines)
    for i in range(1, 14):
        xx = ox + 2 + i * (w - 4) / 14
        dl.line([(xx, oy + 2), (xx + (xx - (ox + w / 2)) * 0.10, oy + h - 1)], fill=dark, width=1)
        dl.line([(xx + 1, oy + 2), (xx + 1 + (xx - (ox + w / 2)) * 0.10, oy + h - 1)], fill=col)
    la = lines.split()[3].point(lambda v: 255 if v > 0 else 0)
    la = Image.composite(la, Image.new('L', tmp.size, 0), mask)
    lines.putalpha(la)
    tmp.alpha_composite(lines)
    # 檐口（深色）
    e = new(*tmp.size); de = ImageDraw.Draw(e)
    de.rectangle([ox, oy + h - 3, ox + w - 1, oy + h], fill=dark)
    de.rectangle([ox, oy + h - 4, ox + w - 1, oy + h - 3], fill=col)
    ea = Image.composite(e.split()[3], Image.new('L', tmp.size, 0), mask)
    e.putalpha(ea)
    tmp.alpha_composite(e)
    # 翘角
    dt = ImageDraw.Draw(tmp)
    dt.polygon([(ox, oy + h), (ox - curve, oy + h - curve - 1), (ox + 2, oy + h - 3)], fill=col)
    dt.polygon([(ox + w, oy + h), (ox + w + curve, oy + h - curve - 1), (ox + w - 2, oy + h - 3)], fill=col)
    # 正脊 + 鸱吻
    r(dt, ox + int(w * 0.14), oy - 1, int(w * 0.72), 3, light)
    r(dt, ox + int(w * 0.13) - 1, oy - 4, 3, 4, light)
    r(dt, ox + int(w * 0.86) - 2, oy - 4, 3, 4, light)
    d._image.paste(tmp, (x - pad, y - 4), tmp)


def hall(w=150, h=104, tiers=1, name=None, hall_scale=1.0):
    im = new(w, h); d = ImageDraw.Draw(im)
    base_h = 10
    body_y = h - base_h - 44
    # 台基
    r(d, int(w * 0.04), h - base_h, int(w * 0.92), base_h, STONE_D)
    r(d, int(w * 0.04), h - base_h, int(w * 0.92), 3, STONE)
    # 殿身
    bx, bw = int(w * 0.11), int(w * 0.78)
    r(d, bx, body_y, bw, 44, REDW)
    r(d, bx, body_y, bw, 3, '#c0503c')
    # 柱
    for i in range(9):
        xx = bx + 3 + i * (bw - 6) / 8
        d.line([(xx, body_y + 4), (xx, body_y + 43)], fill='#7d2620')
    # 门窗
    r(d, int(w * 0.36), body_y + 8, int(w * 0.28), 30, '#4a1d18')
    r(d, int(w * 0.485), body_y + 8, 1, 30, '#7a2a22')
    for i in range(5):
        d.line([(int(w * 0.36), body_y + 12 + i * 6), (int(w * 0.64), body_y + 12 + i * 6)], fill='#6b2620')
    for sx in (0.18, 0.72):
        r(d, int(w * sx), body_y + 10, int(w * 0.1), 22, '#3b2320')
        for k in range(3):
            d.line([(int(w * sx), body_y + 14 + k * 6), (int(w * sx + w * 0.1), body_y + 14 + k * 6)], fill='#6d4230')
    # 檐下彩画
    r(d, bx - 2, body_y - 7, bw + 4, 7, '#2f6b63')
    for i in range(6):
        xx = bx + i * (bw / 6)
        r(d, int(xx) + 2, body_y - 5, 4, 3, '#63a89a')
    # 屋顶
    roof(d, int(w * 0.05), body_y - 44, int(w * 0.9), 38)
    if tiers >= 2:
        roof(d, int(w * 0.13), body_y - 62, int(w * 0.74), 22, GOLD, GOLD_L, GOLD_D)
    # 匾额
    if name:
        r(d, int(w * 0.42), body_y + 1, int(w * 0.16), 7, '#1d2c44')
        r(d, int(w * 0.42) + 1, body_y + 2, int(w * 0.16) - 2, 5, GOLD_D)
    return outline(im)

def pavilion(w=170, h=190):
    """祈年殿：三重蓝瓦圆顶"""
    im = new(w, h); d = ImageDraw.Draw(im)
    cx = w // 2
    # 三层台基
    for i in range(3):
        rw = int(w * (0.44 - i * 0.05))
        y = h - 10 - i * 7
        r(d, cx - rw, y - 7, rw * 2, 8, STONE_D)
        r(d, cx - rw, y - 7, rw * 2, 2, STONE)
    # 殿身
    bw = int(w * 0.32)
    by = h - 31 - 52
    r(d, cx - bw, by, bw * 2, 52, REDW)
    for i in range(9):
        xx = cx - bw + 4 + i * (bw * 2 - 8) / 8
        d.line([(xx, by + 2), (xx, by + 51)], fill='#7d2620')
    r(d, cx - 13, by + 12, 26, 36, '#421915')
    r(d, cx, by + 12, 1, 36, '#7a2a22')
    for i in range(4):
        d.line([(cx - 13, by + 16 + i * 7), (cx + 13, by + 16 + i * 7)], fill='#6b2620')
    # 三重檐
    specs = [(0.44, 26), (0.37, 22), (0.30, 18)]
    yy = by - 2
    for rw_f, hh in specs:
        rw = int(w * rw_f)
        yy -= hh - 4
        layer = new(w, h)
        dl = ImageDraw.Draw(layer)
        pts = [(cx - rw, yy + hh), (cx + rw, yy + hh),
               (cx + int(rw * 0.42), yy), (cx - int(rw * 0.42), yy)]
        dl.polygon(pts, fill=BLUE_TILE)
        mask = Image.new('L', (w, h), 0)
        ImageDraw.Draw(mask).polygon(pts, fill=255)
        lines = new(w, h); dln = ImageDraw.Draw(lines)
        for i in range(1, 14):
            xx = cx - rw + i * (rw * 2) / 14
            dln.line([(xx, yy + 2), (xx + (xx - cx) * 0.10, yy + hh - 3)], fill=BLUE_TILE_L)
        la = Image.composite(lines.split()[3], Image.new('L', (w, h), 0), mask)
        lines.putalpha(la)
        layer.alpha_composite(lines)
        d._image.alpha_composite(layer)
        r(d, cx - rw, yy + hh - 3, rw * 2, 3, BLUE_TILE_D)
        r(d, cx - int(rw * 0.45), yy - 1, int(rw * 0.9), 2, GOLD)
    # 金顶
    r(d, cx - 2, yy - 8, 4, 8, GOLD_L)
    d.ellipse([cx - 4, yy - 13, cx + 3, yy - 6], fill=GOLD)
    return outline(im)

def wall_segment(w=96, h=70):
    im = new(w, h); d = ImageDraw.Draw(im)
    r(d, 0, 12, w, h - 12, REDW)
    r(d, 0, 12, w, 2, '#c0503c')
    for yy in range(18, h, 8):
        d.line([(0, yy), (w, yy)], fill='#902d24')
    # 瓦顶
    r(d, -1, 4, w + 2, 9, GOLD)
    r(d, -1, 4, w + 2, 2, GOLD_L)
    r(d, 0, 12, w, 2, GOLD_D)
    r(d, -2, 2, w + 4, 3, GOLD_D)
    return outline(im)

# ============================================================
# 角色
# ============================================================
def hero_frame(state, i):
    im = new(32, 32); d = ImageDraw.Draw(im)
    bob = 0; leg = 0; arm = 0; lean = 0; sword = 'down'; fx = 0
    if state == 'idle':
        bob = 0 if i % 2 == 0 else -1
    elif state == 'run':
        p = i / 6 * math.tau
        leg = round(2.4 * math.sin(p)); arm = round(2.0 * math.sin(p))
        bob = -1 if abs(math.sin(p)) > 0.6 else 0
        lean = 1
    elif state == 'jump_up':
        bob = -1; leg = 1; arm = -1
    elif state == 'jump_down':
        leg = -1; arm = 1
    elif state == 'attack':
        if i == 0:
            sword = 'back'; lean = 0
        else:
            sword = 'swing'; lean = 1; fx = i
    y0 = bob
    # 后腿 + 靴
    r(d, 13 + leg, 24 + y0, 3, 6, '#333f63')
    r(d, 12 + leg, 29 + y0, 4, 2, '#3a3128')
    # 后手
    r(d, 10, 15 + y0 + arm, 3, 6, '#262f49')
    r(d, 10, 20 + y0 + arm, 3, 2, SKIN_D)
    # 马尾
    r(d, 9, 6 + y0, 2, 7, HAIR)
    r(d, 9, 12 + y0, 2, 3, '#2b2136')
    # 袍摆
    d.polygon([(11, 21 + y0), (21, 21 + y0), (22, 25 + y0), (10, 25 + y0)], fill='#333f63')
    d.polygon([(11, 21 + y0), (15, 21 + y0), (14, 25 + y0), (10, 25 + y0)], fill='#4b5b8a')
    r(d, 10, 24 + y0, 13, 1, GOLD)
    r(d, 17, 25 + y0, 1, 4, '#22283e')
    # 躯干
    r(d, 12 + lean, 13 + y0, 9, 8, '#333f63')
    r(d, 12 + lean, 13 + y0, 2, 8, '#4b5b8a')
    r(d, 19 + lean, 13 + y0, 2, 8, '#202840')
    # 肩
    r(d, 11 + lean, 13 + y0, 2, 3, '#4b5b8a')
    r(d, 20 + lean, 13 + y0, 2, 3, '#333f63')
    # 腰带
    r(d, 11 + lean, 20 + y0, 11, 2, GOLD)
    r(d, 15 + lean, 20 + y0, 2, 2, GOLD_L)
    # 交领红衬
    r(d, 15 + lean, 13 + y0, 3, 4, '#8f2f28')
    r(d, 14 + lean, 13 + y0, 1, 2, '#b5432f')
    r(d, 18 + lean, 13 + y0, 1, 2, '#b5432f')
    # 颈
    r(d, 15 + lean, 12 + y0, 3, 1, SKIN_D)
    # 头
    r(d, 12 + lean, 5 + y0, 9, 8, SKIN)
    r(d, 12 + lean, 5 + y0, 9, 1, SKIN_L)
    r(d, 20 + lean, 6 + y0, 1, 6, SKIN_D)
    # 卷发（蓬松不规则）
    r(d, 11 + lean, 3 + y0, 11, 2, HAIR)
    r(d, 10 + lean, 2 + y0, 4, 2, HAIR)
    r(d, 15 + lean, 1 + y0, 3, 2, HAIR)
    r(d, 19 + lean, 2 + y0, 3, 2, HAIR)
    r(d, 20 + lean, 3 + y0, 2, 2, HAIR)
    r(d, 11 + lean, 5 + y0, 1, 5, HAIR)
    r(d, 13 + lean, 4 + y0, 2, 1, '#2e2438')
    r(d, 17 + lean, 4 + y0, 2, 1, '#2e2438')
    r(d, 10 + lean, 4 + y0, 1, 4, HAIR)
    # 眼镜
    r(d, 15 + lean, 7 + y0, 6, 1, '#e6d6ae')
    r(d, 15 + lean, 9 + y0, 6, 1, '#e6d6ae')
    r(d, 15 + lean, 8 + y0, 1, 1, '#e6d6ae')
    r(d, 20 + lean, 8 + y0, 1, 1, '#e6d6ae')
    r(d, 16 + lean, 8 + y0, 4, 1, '#cfe2ee')
    r(d, 17 + lean, 8 + y0, 2, 1, '#2a1e26')
    r(d, 17 + lean, 8 + y0, 1, 1, '#ffffff')
    # 鼻与嘴
    r(d, 20 + lean, 9 + y0, 1, 1, SKIN_D)
    r(d, 17 + lean, 11 + y0, 2, 1, '#b8705e')
    # 前腿 + 靴
    r(d, 18 - leg, 24 + y0, 3, 6, '#44527a')
    r(d, 18 - leg, 29 + y0, 4, 2, '#4d4234')
    # 前手
    r(d, 21 + lean, 15 + y0 - arm, 3, 6, '#44527a')
    r(d, 21 + lean, 20 + y0 - arm, 3, 2, SKIN)
    # 剑
    hx, hy = 22 + lean, 21 + y0 - arm
    if sword == 'down':
        r(d, hx - 1, hy - 1, 3, 2, GOLD_D)
        d.line([(hx + 2, hy), (hx + 4, hy + 8)], fill='#eaf2fa')
        d.line([(hx + 3, hy), (hx + 5, hy + 8)], fill='#b9c9d8')
    elif sword == 'swing':
        r(d, hx - 1, hy - 1, 3, 3, GOLD_D)
        d.line([(hx + 2, hy - 1), (hx + 10, hy - 3)], fill='#eaf2fa')
        d.line([(hx + 2, hy), (hx + 10, hy - 2)], fill='#b9c9d8')
        if fx == 2:
            d.line([(hx + 4, hy - 6), (hx + 10, hy - 9)], fill='#fff6c9')
            d.line([(hx + 7, hy - 3), (hx + 12, hy - 5)], fill='#fff6c9')
    elif sword == 'back':
        r(d, hx - 1, hy - 2, 3, 2, GOLD_D)
        d.line([(hx - 1, hy - 2), (hx - 6, hy - 8)], fill='#eaf2fa')
        d.line([(hx - 2, hy - 2), (hx - 7, hy - 8)], fill='#b9c9d8')
    return outline(im)


def guard_frame(state, i):
    im = new(32, 34); d = ImageDraw.Draw(im)
    bob = 0; fax = 0; bax = 0; fby = 0; bby = 0; arm = 0
    if state == 'walk':
        p = i / 4 * math.tau
        fax = round(2 * math.sin(p)); bax = -fax
        fby = max(0, round(1.6 * math.sin(p))); bby = max(0, round(-1.6 * math.sin(p)))
        bob = -1 if abs(math.sin(p)) > 0.6 else 0
    elif state == 'attack':
        arm = -3 if i == 0 else 2
    y0 = 2 + bob
    # 腿
    r(d, 14 + bax, 25 + y0, 3, 5, '#4a3a30')
    r(d, 13 + bax, 30 + y0 - bby, 4, 2, '#6a4a34')
    r(d, 17 + fax, 25 + y0, 3, 5, '#5b463a')
    r(d, 17 + fax, 30 + y0 - fby, 4, 2, '#8a6444')
    # 披风
    d.polygon([(11, 15 + y0), (21, 15 + y0), (23, 28 + y0), (9, 28 + y0)], fill='#6d2320')
    # 躯干
    r(d, 12, 15 + y0, 10, 9, '#9c322c')
    r(d, 12, 15 + y0, 10, 2, '#b5453a')
    r(d, 11, 21 + y0, 12, 2, '#c9a24a')
    # 头
    r(d, 12, 6 + y0, 10, 9, '#e6b78d')
    r(d, 12, 6 + y0, 10, 1, '#f4c9a0')
    r(d, 18, 10 + y0, 2, 2, '#2a1e26')
    r(d, 18, 10 + y0, 1, 1, '#ffffff')
    r(d, 16, 13 + y0, 2, 1, '#c08e68')
    # 斗笠
    r(d, 8, 4 + y0, 17, 2, '#5d4a33')
    d.polygon([(9, 4 + y0), (24, 4 + y0), (20, 0 + y0), (13, 0 + y0)], fill='#4a3b2a')
    r(d, 15, 0 + y0, 4, 2, '#8a6b45')
    # 手臂 + 长枪
    r(d, 21, 16 + y0 + arm, 3, 7, '#9c322c')
    r(d, 21, 22 + y0 + arm, 3, 2, '#e6b78d')
    sx = 25
    d.line([(sx, 3 + y0 + arm), (sx, 32 + y0)], fill='#7a5a34')
    d.line([(sx + 1, 3 + y0 + arm), (sx + 1, 32 + y0)], fill='#9a7444')
    d.polygon([(sx - 2, 5 + y0 + arm), (sx + 3, 5 + y0 + arm), (sx, 0 + y0 + arm)], fill='#d7e2ec')
    r(d, sx - 2, 5 + y0 + arm, 5, 1, '#b0c0d0')
    # 飘带
    r(d, 10, 16 + y0, 2, 8, '#c9a24a')
    return outline(im)


def boss_frame(state, i):
    im = new(48, 56); d = ImageDraw.Draw(im)
    bob = 0; fax = 0; bax = 0; arm = 0
    if state == 'walk':
        p = i / 4 * math.tau
        fax = round(3 * math.sin(p)); bax = -fax
        bob = -1 if abs(math.sin(p)) > 0.6 else 0
    elif state == 'idle':
        bob = 0 if i % 2 == 0 else -1
    elif state == 'attack':
        arm = -4 if i == 0 else 3
    y0 = 5 + bob
    # 腿
    r(d, 20 + bax, 42 + y0, 5, 8, '#3a2b28')
    r(d, 18 + bax, 49 + y0, 7, 3, '#4a3a30')
    r(d, 26 + fax, 42 + y0, 5, 8, '#4a3630')
    r(d, 25 + fax, 49 + y0, 7, 3, '#5b463a')
    # 披风
    d.polygon([(14, 22 + y0), (34, 22 + y0), (39, 48 + y0), (9, 48 + y0)], fill='#5d1d1b')
    d.polygon([(14, 22 + y0), (24, 22 + y0), (26, 48 + y0), (9, 48 + y0)], fill='#72241f')
    # 躯干
    r(d, 15, 22 + y0, 18, 17, '#9c322c')
    r(d, 15, 22 + y0, 18, 3, '#b5453a')
    r(d, 14, 33 + y0, 20, 4, '#c9a24a')
    r(d, 18, 36 + y0, 12, 2, '#d8b264')
    # 肩甲
    for sx in (11, 31):
        r(d, sx, 21 + y0, 6, 8, '#7a2723')
        r(d, sx, 21 + y0, 6, 2, '#c9a24a')
    # 头
    r(d, 18, 10 + y0, 12, 12, '#e6b78d')
    r(d, 18, 10 + y0, 12, 1, '#f4c9a0')
    r(d, 26, 14 + y0, 2, 2, '#2a1e26')
    r(d, 26, 14 + y0, 1, 1, '#ffffff')
    r(d, 24, 19 + y0, 3, 2, '#7a4a38')
    # 铁盔
    r(d, 16, 8 + y0, 16, 4, '#3c2f24')
    d.polygon([(16, 8 + y0), (32, 8 + y0), (30, 3 + y0), (18, 3 + y0)], fill='#4a3b2a')
    r(d, 16, 2 + y0, 16, 3, '#5d4a33')
    r(d, 22, 1 + y0, 4, 2, GOLD)
    r(d, 21, 5 + y0, 6, 2, GOLD_D)
    # 手臂 + 大刀
    r(d, 33, 24 + y0 + arm, 5, 11, '#9c322c')
    r(d, 33, 35 + y0 + arm, 5, 3, '#e6b78d')
    bx, by = 35, 28 + y0 + arm
    d.line([(bx, by), (bx + 4, by + 16)], fill='#6b4a2c')
    d.line([(bx + 1, by), (bx + 5, by + 16)], fill='#8a6338')
    d.polygon([(bx + 2, by - 8), (bx + 11, by + 3), (bx + 8, by + 14), (bx + 2, by + 8)], fill='#cfdae4')
    d.polygon([(bx + 2, by - 8), (bx + 8, by - 1), (bx + 4, by + 5)], fill='#eef4fa')
    r(d, bx, by + 7, 6, 2, GOLD)
    return outline(im)


def princess_frame(i):
    im = new(32, 48); d = ImageDraw.Draw(im)
    bob = 0 if i % 2 == 0 else -1
    # 裙
    d.polygon([(11, 21 + bob), (21, 21 + bob), (26, 45), (6, 45)], fill='#a8322c')
    d.polygon([(11, 21 + bob), (16, 21 + bob), (15, 45), (6, 45)], fill='#c14a3c')
    d.polygon([(15, 22 + bob), (17, 22 + bob), (19, 45), (13, 45)], fill='#f2e6cf')
    r(d, 7, 43, 18, 2, '#8a241f')
    r(d, 7, 39, 18, 1, GOLD_D)
    r(d, 9, 35, 14, 1, GOLD_D)
    # 上身
    r(d, 11, 12 + bob, 10, 10, '#b5432f')
    r(d, 11, 12 + bob, 10, 1, '#c95c46')
    r(d, 10, 18 + bob, 12, 3, '#e2c37a')
    # 霞帔
    r(d, 9, 14 + bob, 2, 13, '#e8cd8c')
    r(d, 21, 14 + bob, 2, 13, '#e8cd8c')
    # 手
    r(d, 14, 20 + bob, 4, 2, '#f7d0a8')
    r(d, 15, 21 + bob, 2, 2, '#f2c49b')
    # 头
    r(d, 11, 2 + bob, 10, 10, '#f7d0a8')
    r(d, 11, 2 + bob, 10, 1, '#ffe3c2')
    # 头发
    r(d, 9, 0 + bob, 14, 4, HAIR)
    r(d, 8, 3 + bob, 3, 20, '#241a28')
    r(d, 21, 3 + bob, 3, 17, '#241a28')
    r(d, 10, 3 + bob, 2, 3, HAIR)
    # 凤冠
    r(d, 10, -2 + bob, 12, 3, GOLD)
    r(d, 13, -3 + bob, 6, 2, GOLD_L)
    r(d, 8, -1 + bob, 3, 2, GOLD_D)
    r(d, 21, -1 + bob, 3, 2, GOLD_D)
    r(d, 15, -1 + bob, 2, 1, '#c0392b')
    r(d, 11, 1 + bob, 1, 2, GOLD_D)
    r(d, 20, 1 + bob, 1, 2, GOLD_D)
    # 脸
    r(d, 17, 7 + bob, 2, 2, '#2a1e26')
    r(d, 17, 7 + bob, 1, 1, '#ffffff')
    r(d, 13, 7 + bob, 1, 2, '#2a1e26')
    r(d, 15, 10 + bob, 3, 1, '#e08a86')
    r(d, 12, 8 + bob, 1, 2, '#f2a0a0')
    r(d, 20, 8 + bob, 1, 2, '#f2a0a0')
    return outline(im)



def ui_heart(full=True):
    im = new(11, 10); d = ImageDraw.Draw(im)
    pat = [
        "..xx.xx..",
        ".xxxxxxxx",
        "xxxxxxxxx",
        "xxxxxxxxx",
        ".xxxxxxx.",
        "..xxxxx..",
        "...xxx...",
        "....x....",
    ]
    c = '#d93a3a' if full else '#6b4a4a'
    c2 = '#f0705e' if full else '#7d5a5a'
    for y, row in enumerate(pat):
        for x, ch in enumerate(row):
            if ch == 'x':
                d.point((x + 1, y + 1), fill=c)
    if full:
        for y, row in enumerate(pat[:4]):
            for x, ch in enumerate(row):
                if ch == 'x' and x < 5:
                    d.point((x + 1, y + 1), fill=c2)
    return outline(im, (52, 18, 22, 255))


def prop_banner():
    im = new(12, 30); d = ImageDraw.Draw(im)
    r(d, 4, 0, 4, 2, '#6b4a30')
    r(d, 1, 2, 10, 22, '#b5432f')
    r(d, 2, 3, 8, 20, '#c9543c')
    r(d, 1, 2, 10, 2, GOLD)
    r(d, 1, 22, 10, 2, GOLD_D)
    r(d, 5, 6, 2, 10, '#f0cd77')
    d.polygon([(1, 24), (11, 24), (6, 29)], fill='#b5432f')
    d.polygon([(3, 24), (9, 24), (6, 27)], fill='#c9543c')
    return outline(im)

# ============================================================
# 生成
# ============================================================
if __name__ == '__main__':
    save(tile_ground_top(), 'tile_ground_top.png')
    save(tile_ground_fill(), 'tile_ground_fill.png')
    save(tile_stone(), 'tile_stone.png')
    save(tile_wall(), 'tile_wall.png')
    save(tile_roof(), 'tile_roof.png')
    save(tile_lattice(), 'tile_lattice.png')
    for i in range(3):
        save(tile_water(i), f'tile_water_{i}.png')

    save(prop_lantern(), 'prop_lantern.png')
    save(prop_tree(), 'prop_tree.png')
    save(prop_lion(), 'prop_lion.png')
    save(prop_stone_lamp(False), 'prop_lamp_off.png')
    save(prop_stone_lamp(True), 'prop_lamp_on.png')
    save(prop_gate(), 'prop_gate.png')
    save(prop_cloud(64, 22), 'prop_cloud.png')
    save(prop_banner(), 'prop_banner.png')
    save(prop_shard(0), 'prop_shard_0.png')
    save(prop_shard(1), 'prop_shard_1.png')
    save(ui_heart(True), 'ui_heart.png')
    save(ui_heart(False), 'ui_heart_empty.png')

    save(hall(180, 120, tiers=2, name='太和殿'), 'bld_hall_big.png')
    save(hall(120, 92, tiers=1), 'bld_hall_small.png')
    save(pavilion(170, 190), 'bld_pavilion.png')
    save(wall_segment(96, 70), 'bld_wall.png')

    hero = []
    for i in range(4): hero.append(hero_frame('idle', i))
    for i in range(6): hero.append(hero_frame('run', i))
    hero.append(hero_frame('jump_up', 0))
    hero.append(hero_frame('jump_down', 0))
    for i in range(3): hero.append(hero_frame('attack', i))
    save(sheet(hero, 32, 32), 'hero.png')

    guard = [guard_frame('walk', i) for i in range(4)] + [guard_frame('attack', i) for i in range(2)]
    save(sheet(guard, 32, 34), 'guard.png')

    boss = [boss_frame('walk', i) for i in range(4)] + [boss_frame('attack', i) for i in range(2)]
    save(sheet(boss, 48, 56), 'boss.png')

    save(sheet([princess_frame(i) for i in range(2)], 32, 48), 'princess_sprite.png')

    # 预览（放大 4 倍拼接）
    preview = new(480, 32)
    for i, f in enumerate(hero):
        preview.alpha_composite(f, (i * 32, 0))
    save(preview, '_preview_hero.png', 3)
    gp = new(32 * 6, 34)
    for i, f in enumerate(guard): gp.alpha_composite(f, (i * 32, 0))
    save(gp, '_preview_guard.png', 4)
    print('assets generated ->', OUT)
