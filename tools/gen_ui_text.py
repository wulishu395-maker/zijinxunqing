# -*- coding: utf-8 -*-
"""把中文 UI 文案渲染成带透明背景的 PNG，供 Unity 直接当贴图使用"""
from PIL import Image, ImageDraw, ImageFont
import os

OUT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'unity', 'ZiJinXunQing', 'Assets', 'Resources', 'Art', 'ui'))
os.makedirs(OUT, exist_ok=True)

FONT_BOLD = 'C:/Windows/Fonts/STZHONGS.TTF'
FONT_BODY = 'C:/Windows/Fonts/simsun.ttc'

GOLD = (243, 219, 168, 255)
GOLD_DEEP = (214, 168, 92, 255)
RED = (176, 54, 42, 255)
CREAM = (245, 236, 219, 255)
DARK = (32, 18, 20, 255)


def render(text, font_path, size, color, outline=(24, 12, 14, 255), pad=6, shadow=2, spacing=0):
    font = ImageFont.truetype(font_path, size)
    lines = text.split('\n')
    widths, heights = [], []
    for ln in lines:
        box = font.getbbox(ln if ln else ' ')
        widths.append(box[2] - box[0] + (len(ln) - 1) * spacing if ln else size // 2)
        heights.append(size + 8)
    w = max(widths) + pad * 2 + shadow
    h = sum(heights) + pad * 2 + shadow
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    y = pad
    for ln in lines:
        x = pad
        for ch in ln:
            d.text((x + shadow, y + shadow), ch, font=font, fill=outline)
        for ch in ln:
            d.text((x, y), ch, font=font, fill=color, stroke_width=0)
            x += font.getbbox(ch)[2] + spacing
        y += size + 8
    return im


def save(im, name):
    im.save(os.path.join(OUT, name))
    print(name, im.size)


save(render('紫禁寻卿', FONT_BOLD, 96, GOLD, DARK, pad=10, shadow=3, spacing=10), 'ui_title.png')
save(render('英 雄 救 晶 晶 姐', FONT_BODY, 26, (232, 205, 158, 255), DARK, pad=4, shadow=1, spacing=6), 'ui_sub.png')
save(render('日头偏西，紫禁城的影子拉得很长。\n晶晶姐的凤钗碎在丹陛上，人已被掳往天坛祈年殿。\n你拾起残片，穿过宫门，一路向北。',
            FONT_BODY, 24, CREAM, DARK, pad=6, shadow=1), 'ui_story.png')
save(render('开 始 闯 宫', FONT_BOLD, 30, CREAM, DARK, pad=6, shadow=1, spacing=4), 'ui_start.png')
save(render('A / D 移动    空格 跳跃    J 挥剑', FONT_BODY, 18, (226, 208, 176, 210), DARK, pad=4, shadow=1), 'ui_hint.png')
save(render('第一章 · 紫禁城', FONT_BOLD, 26, GOLD, DARK, pad=4, shadow=2, spacing=4), 'ui_ch1.png')
save(render('沿御道向北，集齐三枚凤钗碎片', FONT_BODY, 20, CREAM, DARK, pad=4, shadow=1), 'ui_obj1.png')
save(render('第二章 · 天坛', FONT_BOLD, 26, GOLD, DARK, pad=4, shadow=2, spacing=4), 'ui_ch2.png')
save(render('击退锦衣卫统领，救出晶晶姐', FONT_BODY, 20, CREAM, DARK, pad=4, shadow=1), 'ui_obj2.png')
save(render('宫门未开 · 先集齐凤钗碎片', FONT_BODY, 20, (255, 226, 168, 255), DARK, pad=4, shadow=1), 'ui_locked.png')
save(render('宫门开启 · 前往天坛', FONT_BODY, 20, (255, 226, 168, 255), DARK, pad=4, shadow=1), 'ui_open.png')
save(render('凤钗重圆', FONT_BOLD, 56, GOLD, DARK, pad=8, shadow=2, spacing=8), 'ui_end_title.png')
save(render('祈年殿的门在你面前打开，暮光落在晶晶姐的凤冠上。\n“傻子……你真的追到这里来了。”\n她把三枚残片合拢，凤钗在掌心重新亮起。',
            FONT_BODY, 22, CREAM, DARK, pad=6, shadow=1), 'ui_end_text.png')
save(render('再 走 一 遍', FONT_BOLD, 26, CREAM, DARK, pad=6, shadow=1, spacing=4), 'ui_again.png')
save(render('已记下足迹', FONT_BODY, 18, (226, 208, 176, 235), DARK, pad=3, shadow=1), 'ui_cp.png')
print('done ->', OUT)
