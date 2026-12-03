# -*- coding: utf-8 -*-
"""去掉纯白背景并裁剪透明边（用于立绘）"""
import sys
from collections import deque
from PIL import Image, ImageFilter


def cutout(src, dst, thresh=232, tol=16, blur=0.9):
    im = Image.open(src).convert('RGBA')
    w, h = im.size
    px = im.load()

    def is_bg(x, y):
        r, g, b, a = px[x, y]
        return a > 0 and min(r, g, b) >= thresh and (max(r, g, b) - min(r, g, b)) <= tol

    vis = bytearray(w * h)
    dq = deque()
    for x in range(w):
        for y in (0, h - 1):
            if not vis[y * w + x] and is_bg(x, y):
                vis[y * w + x] = 1
                dq.append((x, y))
    for y in range(h):
        for x in (0, w - 1):
            if not vis[y * w + x] and is_bg(x, y):
                vis[y * w + x] = 1
                dq.append((x, y))
    while dq:
        x, y = dq.popleft()
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nx, ny = x + dx, y + dy
            if 0 <= nx < w and 0 <= ny < h and not vis[ny * w + nx] and is_bg(nx, ny):
                vis[ny * w + nx] = 1
                dq.append((nx, ny))

    mask = Image.new('L', (w, h), 255)
    mp = mask.load()
    for y in range(h):
        row = y * w
        for x in range(w):
            if vis[row + x]:
                mp[x, y] = 0
    mask = mask.filter(ImageFilter.GaussianBlur(blur))
    im.putalpha(mask)
    bbox = im.split()[3].getbbox()
    if bbox:
        im = im.crop(bbox)
    im.save(dst, optimize=True)
    return im.size


if __name__ == '__main__':
    print(cutout(sys.argv[1], sys.argv[2]))
