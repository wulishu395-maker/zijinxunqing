# -*- coding: utf-8 -*-
"""把图生图的姿态稿还原成像素精灵（众数降采样 + 固定调色板）

用法：
    python tools/hero_poses.py            # 生成对比图，挑选缩放
"""
import os
import sys
from collections import Counter

from PIL import Image

FW, FH = 36, 48

# 与现有精灵一致的调色板
PAL = [
    (10, 9, 11),      # 轮廓黑
    (18, 16, 14),     # 袍最暗
    (23, 25, 23),     # 袍暗
    (38, 39, 38),     # 袍主色
    (57, 53, 63),     # 袍高光 / 头发高光
    (68, 57, 43),     # 暗褐
    (86, 62, 38),     # 革带
    (108, 38, 28),    # 暗红内衬
    (150, 52, 38),
    (152, 121, 56),   # 金线
    (196, 164, 86),   # 金高光
    (110, 150, 120),  # 玉坠
    (203, 145, 110),  # 肤色暗
    (238, 190, 152),  # 肤色
    (255, 214, 178),  # 肤色亮
    (150, 152, 160),  # 剑身暗
    (206, 208, 214),  # 剑身亮
    (58, 40, 32),     # 眉
    (24, 20, 26),     # 眼
]


def nearest(c):
    best, bd = PAL[0], 1 << 30
    for p in PAL:
        d = (c[0] - p[0]) ** 2 * 3 + (c[1] - p[1]) ** 2 * 4 + (c[2] - p[2]) ** 2 * 2
        if d < bd:
            bd, best = d, p
    return best


def figure(path, seg=0, split=True):
    """读取图，去白底，按列切分，返回第 seg 个人物的 RGBA 图"""
    src = Image.open(path).convert('RGB')
    W, H = src.size
    px = src.load()
    m = Image.new('L', (W, H), 0)
    mp = m.load()
    for y in range(H):
        for x in range(W):
            r, g, b = px[x, y]
            if not (r > 236 and g > 236 and b > 236):
                mp[x, y] = 255

    if split:
        cols = [any(mp[x, y] for y in range(H)) for x in range(W)]
        segs, s = [], None
        for x, v in enumerate(cols + [False]):
            if v and s is None:
                s = x
            if not v and s is not None:
                if x - s > 20:
                    segs.append((s, x))
                s = None
        x0, x1 = segs[seg]
    else:
        x0, x1 = 0, W

    sub = src.crop((x0, 0, x1, H))
    sm = m.crop((x0, 0, x1, H))
    bb = sm.getbbox()
    sub = sub.crop(bb)
    sm = sm.crop(bb)
    out = sub.convert('RGBA')
    out.putalpha(sm)
    return out


def modal_down(fig, th):
    """众数降采样：每个目标像素取源块内出现最多的颜色（量化后）"""
    w, h = fig.size
    sc = h / th
    tw = max(1, round(w / sc))
    sp = fig.convert('RGB').load()
    ap = fig.split()[3].load()
    out = Image.new('RGBA', (tw, th), (0, 0, 0, 0))
    op = out.load()
    for ty in range(th):
        y0 = int(ty * sc)
        y1 = max(y0 + 1, int((ty + 1) * sc))
        for tx in range(tw):
            x0 = int(tx * sc)
            x1 = max(x0 + 1, int((tx + 1) * sc))
            cnt = Counter()
            opa = tot = 0
            for y in range(y0, min(y1, h)):
                for x in range(x0, min(x1, w)):
                    tot += 1
                    if ap[x, y] > 120:
                        opa += 1
                        cnt[nearest(sp[x, y])] += 1
            if tot and opa / tot >= 0.38:
                op[tx, ty] = cnt.most_common(1)[0][0] + (255,)
    return out


def rim_light(im, strength=0.30, warm=(176, 168, 196)):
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
            k = strength * (1.0 if lum < 60 else 0.5)
            gp[x, y] = (min(255, int(r + (warm[0] - r) * k)),
                        min(255, int(cb + (warm[1] - cb) * k)),
                        min(255, int(b + (warm[2] - b) * k)), 255)
    return g


def to_frame(spr, dx=0, dy=0):
    out = Image.new('RGBA', (FW, FH), (0, 0, 0, 0))
    x = (FW - spr.width) // 2 + dx
    y = FH - spr.height + dy
    out.alpha_composite(spr, (x, y))
    return out


def strip(frames, path, scale=8, bg=(226, 232, 238, 255)):
    n = len(frames)
    out = Image.new('RGBA', (n * (FW * scale + 6) + 6, FH * scale + 12), bg)
    for i, f in enumerate(frames):
        out.alpha_composite(f.resize((FW * scale, FH * scale), Image.NEAREST),
                            (6 + i * (FW * scale + 6), 6))
    out.save(path)
    return out.size


REF = 'generated-images/Pixel_art_game_sprite__EXTREME_2026-12-03T04-14-34.png'
RUN = 'generated-images/Pixel_art_character_animation__2026-12-03T05-08-00.png'
ATK = 'generated-images/Pixel_art_character_animation__2026-12-03T05-08-19.png'
RUN3 = 'generated-images/Pixel_art_character_sprite__EX_2026-12-03T05-10-59.png'
RUN4 = 'generated-images/Pixel_art_run_cycle_sheet__EXT_2026-12-03T08-31-53.png'

if __name__ == '__main__':
    base = to_frame(rim_light(modal_down(figure(REF, 0, False), 48)))
    r1 = figure(RUN, 0)
    r2 = figure(RUN, 1)
    a1 = figure(ATK, 0)
    a2 = figure(ATK, 1)
    frames = [base]
    for h in (42, 44, 46, 48):
        frames.append(to_frame(rim_light(modal_down(r1, h))))
    for h in (40, 42, 44):
        frames.append(to_frame(rim_light(modal_down(a1, h))))
    for h in (42, 44, 46):
        frames.append(to_frame(rim_light(modal_down(a2, h))))
    print(strip(frames, 'shots/_pose_scale.png', 6))
    # 同时输出各自尺寸信息
    for name, f in (('run1', r1), ('run2', r2), ('atk1', a1), ('atk2', a2)):
        print(name, f.size)
