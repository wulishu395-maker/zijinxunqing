# -*- coding: utf-8 -*-
"""紫禁寻卿 · 主角精灵表（48 高）
底图由开场立绘经图生图得到，众数降采样还原像素网格，再手绘五官。
输出 36x48 × 15 帧：待机4 跑6 起跳1 下落1 挥剑3
"""
import os
import sys
from collections import Counter

from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hero_poses as hp

SRC = 'generated-images/Pixel_art_game_sprite__EXTREME_2026-12-03T04-14-34.png'
TH = 48
FW, FH = 36, 48

# 目标配色
C_SKIN = (238, 190, 152)
C_SKIN_D = (203, 145, 110)
C_GOLD = (152, 121, 56)
C_BROWN = (86, 62, 38)
C_RED = (108, 38, 28)
C_HAIR = (24, 22, 28)
C_BROW = (58, 40, 32)
C_EYE = (24, 20, 26)
C_EYEW = (246, 240, 230)
C_SKIN_L = (255, 214, 178)
C_MOUTH = (150, 96, 78)


def near(c, t, tol=26):
    return all(abs(c[i] - t[i]) <= tol for i in range(3))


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


def grade(im):
    """配色微调：提亮肤色、压暗金线、红内衬更沉"""
    px = im.load()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = px[x, y]
            if not a:
                continue
            c = (r, g, b)
            if near(c, (183, 154, 84), 30):
                px[x, y] = C_GOLD + (255,)
            elif near(c, (140, 106, 72), 22):
                px[x, y] = C_BROWN + (255,)
            elif near(c, (211, 182, 140), 26):
                px[x, y] = C_SKIN + (255,)
            elif near(c, (58, 30, 23), 16):
                px[x, y] = C_RED + (255,)
            elif r > 190 and g > 150 and b > 110:
                px[x, y] = C_SKIN + (255,)
    return im


def draw_face(im):
    """简单干净的少年脸：两瞳 + 细眉 + 小嘴"""
    p = im.load()
    # 脸底（x9..16 / y6..11）
    for x in range(10, 16):
        p[x, 6] = C_SKIN + (255,)
    for x in range(9, 17):
        p[x, 7] = C_SKIN + (255,)
        p[x, 8] = C_SKIN + (255,)
    for x in range(10, 16):
        p[x, 9] = C_SKIN + (255,)
    for x in range(11, 15):
        p[x, 10] = C_SKIN + (255,)
        p[x, 11] = C_SKIN_D + (255,)
    # 眉（1px）
    p[11, 7] = C_BROW + (255,)
    p[14, 7] = C_BROW + (255,)
    # 眼（1px 深瞳，细长）
    p[11, 8] = C_EYE + (255,)
    p[14, 8] = C_EYE + (255,)
    # 嘴（1px 淡）
    p[12, 10] = (176, 116, 96, 255)
    return im


def rim_light(im, strength=0.34, warm=(168, 158, 186)):
    """右侧轮廓一圈亮边，避免深色袍子糊在暗背景里"""
    px = im.load()
    w, h = im.size
    g = im.copy()
    gp = g.load()
    for y in range(h):
        for x in range(w):
            r, cb, b, a = px[x, y]
            if not a:
                continue
            edge = (x + 1 >= w) or px[x + 1, y][3] == 0
            if not edge:
                continue
            lum = (r * 3 + cb * 5 + b * 2) / 10
            k = strength * (1.0 if lum < 60 else 0.55)
            gp[x, y] = (min(255, int(r + (warm[0] - r) * k)),
                        min(255, int(cb + (warm[1] - cb) * k)),
                        min(255, int(b + (warm[2] - b) * k)), 255)
    return g


def frame(im):
    out = Image.new('RGBA', (FW, FH), (0, 0, 0, 0))
    out.alpha_composite(im, ((FW - im.width) // 2, FH - im.height))
    return out


def shift_rows(fr, y0, y1, dx):
    """只平移某几行（做脚部/身体位移）"""
    out = fr.copy()
    band = fr.crop((0, y0, FW, y1))
    out.paste((0, 0, 0, 0), (0, y0, FW, y1))
    out.alpha_composite(band, (dx, y0))
    return out


def posed(fig, th):
    """把图生图姿态还原为 36x48 帧（带边缘光）"""
    return hp.to_frame(hp.rim_light(hp.modal_down(fig, th)))


def build():
    b = grade(base_sprite())
    draw_face(b)
    b = rim_light(b)
    base = frame(b)
    frames = []

    # 待机 4 帧：轻微呼吸
    for k, dy in enumerate([0, 0, 1, 0]):
        f = Image.new('RGBA', (FW, FH), (0, 0, 0, 0))
        f.alpha_composite(base.crop((0, 0, FW, FH - dy)), (0, dy))
        frames.append(f)

    # 跑 4 帧：长袍跑姿（同一张图里生成的四帧，服装与待机一致）
    run = [posed(hp.figure(hp.RUN4, i), 46) for i in range(4)]

    def bob(fr, dy):
        o = Image.new('RGBA', (FW, FH), (0, 0, 0, 0))
        o.alpha_composite(fr.crop((0, 0, FW, FH - dy)), (0, dy))
        return o

    # 4..7 跑；8..9 留空帧（旧 6 帧结构兼容 Unity，实际不用）
    frames += [bob(run[0], 0), bob(run[1], 1), bob(run[2], 0), bob(run[3], 1)]
    frames += [bob(run[0], 1), bob(run[1], 0)]

    # 起跳：接触帧上提、收脚
    up = Image.new('RGBA', (FW, FH), (0, 0, 0, 0))
    up.alpha_composite(run[1].crop((0, 2, FW, FH)), (0, 0))
    frames.append(up)

    # 下落：反侧接触帧下沉
    dn = Image.new('RGBA', (FW, FH), (0, 0, 0, 0))
    dn.alpha_composite(run[2].crop((0, 0, FW, FH - 1)), (0, 1))
    frames.append(dn)

    # 挥剑 3 帧：举剑蓄力 → 劈出 → 收势
    windup = posed(hp.figure(hp.ATK, 0), 44)
    slash = posed(hp.figure(hp.ATK, 1), 46)
    frames += [windup, slash, base]

    sheet = Image.new('RGBA', (FW * len(frames), FH), (0, 0, 0, 0))
    for i, f in enumerate(frames):
        sheet.alpha_composite(f, (i * FW, 0))
    return sheet


def preview(sheet, path, scale=8):
    n = sheet.width // FW
    out = Image.new('RGBA', (n * (FW * scale + 6) + 6, FH * scale + 12), (226, 232, 238, 255))
    for i in range(n):
        f = sheet.crop((i * FW, 0, (i + 1) * FW, FH)).resize((FW * scale, FH * scale), Image.NEAREST)
        out.alpha_composite(f, (6 + i * (FW * scale + 6), 6))
    out.save(path)
    return out.size


if __name__ == '__main__':
    sheet = build()
    for p in ('assets/hero.png', 'web-game/assets/hero.png',
              'unity/ZiJinXunQing/Assets/Resources/Art/hero.png'):
        os.makedirs(os.path.dirname(p), exist_ok=True)
        sheet.save(p)
    print('sheet', sheet.size, 'frames', sheet.width // FW)
    print(preview(sheet, 'shots/_hero48_prev.png'))
