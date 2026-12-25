# -*- coding: utf-8 -*-
"""TREXU MONO v2 · 16:9 editorial thumbnail (1920x1080) + 9:16 contact sheet (4x4)."""
import sys, os, math, subprocess
sys.path.insert(0, '/workspace/work/trexu-mono-v2')
from v2lib import *
from PIL import Image, ImageDraw, ImageFilter
import scenes_a as SA
import scenes_b as SB
import numpy as np

OUT = '/workspace/output/trexu-mono-v2'
os.makedirs(OUT, exist_ok=True)
TW, TH = 1920, 1080


def finish_big(img, seed=3, grain=2.6, fiber=0.024):
    arr = np.asarray(img).astype(np.float32)
    h, w = arr.shape[:2]
    rng = np.random.default_rng(seed)
    sm = rng.random((h // 36 + 2, w // 36 + 2)).astype(np.float32)
    f = np.asarray(Image.fromarray((sm * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)).astype(np.float32) / 255.0
    arr = arr * (1.0 - (f[..., None] - 0.45) * fiber)
    g = rng.normal(0, 1, (h, w)).astype(np.float32)
    arr = arr + np.clip(g, -2.2, 2.2)[..., None] * grain
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))


# ====================================================================== 16:9 THUMBNAIL
def make_thumb_16x9():
    img = Image.new('RGB', (TW, TH), rgb(PAPER))
    # subtle dot grid + bleed word
    df = dot_field(TW, TH, pitch=30, r=2.2, color='#E3DED4', alpha=1.0)
    img.paste(df, (0, 0), df)
    bleed = sprite('JAPAN', EN_BLACK, 360, '#ECE8E0', base='L')
    put(img, bleed, 150, 1040, align='l')
    # ---------- hero (right side) : crimson sun + halftone torii + robot arm
    hx, hy = 1500, 560
    # crimson sun disc
    sun = cached('tsun', lambda: (lambda L: (L.circle((300, 300), 240, ACC), L.out())[1])(Layer(600, 600, 2)))
    paste(img, sun, hx + 40, hy - 150)
    # halftone torii
    tr = torii_layer(INK, 820, 604, 14)
    paste(img, tr, hx, hy + 110)
    # dotted baseline
    bl = cached('tbl', lambda: dot_field(860, 14, pitch=18, r=3.6, color=INK, alpha=0.95))
    paste(img, bl, hx, hy + 442)
    # small mono technical caption under hero
    text(img, 'INDUSTRIAL ROBOTICS · NO.1', MONO_BOLD, 24, GRAY, hx + 30, 1034, align='center', base='L')
    # ---------- text block (left side), RTL right-aligned at x = 1085
    tx = 1085
    d = ImageDraw.Draw(img)
    d.rectangle([84, 96, 100, 112], fill=rgb(ACC))
    text(img, 'J A P A N  ·  A I  A R C H I T E C T U R E', MONO_BOLD, 27, INK, 118, 104, align='l', base='L')
    hairline(img, 84, 142, tx, 142, INK, 3)
    # line 1: چرا ژاپن
    text(img, 'چرا ژاپن', FA_BLACK, 236, INK, tx, 300, align='r')
    # crimson tilted block : AI نداره؟
    bw, bh = 950, 250
    blk = Image.new('RGBA', (bw, bh), rgb(ACC) + (255,))
    bd = ImageDraw.Draw(blk)
    bd.rectangle([0, 0, bw - 1, bh - 1], fill=rgb(ACC))
    # text inside block (composed on a wider layer then rotated together)
    blk_l = Image.new('RGBA', (bw, bh), (0, 0, 0, 0))
    ImageDraw.Draw(blk_l).rectangle([0, 0, bw - 1, bh - 1], fill=rgb(ACC) + (255,))
    draw_parts(blk_l, [('AI', EN_BLACK, 206, WHITE), ('نداره؟', FA_BLACK, 200, WHITE)], bw - 46, bh // 2 - 4, align='r', gap=32)
    blk_rot = blk_l.rotate(-2.6, resample=Image.BICUBIC, expand=True)
    # hard offset shadow
    sh = Image.new('RGBA', blk_rot.size, (0, 0, 0, 0))
    sh.paste(Image.new('RGBA', blk_rot.size, rgb(INK) + (255,)), (0, 0), blk_rot.split()[3])
    paste(img, sh, 560 + 14, 545 + 16, rot=0.0)
    paste(img, blk_rot, 560, 545)
    # subtitle
    w = draw_parts(img, [('کشورِ', FA_BLACK, 74, INK), ('ربات‌ها،', FA_BLACK, 74, INK), ('بدونِ', FA_BLACK, 74, INK), ('مغز', FA_BLACK, 74, ACC)], tx, 770, align='r', gap=22)
    draw_brush_stroke(img, (tx, 826), (tx - w * 0.58, 820), 1.0, color=ACC, wmax=20, seed='tu')
    text(img, 'WHY HAS JAPAN NO FRONTIER MODEL ?', MONO_BOLD, 28, GRAY, tx, 880, align='r', base='L')
    # crimson rubber stamp
    stamp_hit(img, ['بدون مغز!'], 590, 990, 10.0, 9.0, rot=-6, size=74, shade=False)
    img = finish_big(img)
    p = os.path.join(OUT, 'thumb-16x9.png')
    img.save(p)
    print('saved', p, img.size)
    return p


# ====================================================================== CONTACT SHEET 9:16 (4x4)
SHEET_T = [2.4, 6.6, 13.9, 17.6, 24.6, 28.8, 32.4, 38.9, 43.8, 50.6, 57.9, 62.6, 74.4, 86.6, 108.9, 119.2]


def make_contact_sheet():
    cols, rows = 4, 4
    tw, th = 400, 711
    gap = 22
    pad = 26
    head = 86
    Wc = pad * 2 + cols * tw + (cols - 1) * gap
    Hc = head + pad + rows * (th + 40) + (rows - 1) * gap + pad
    sheet = Image.new('RGB', (Wc, Hc), (16, 16, 16))
    d = ImageDraw.Draw(sheet)
    d.text((pad, 26), 'TREXU MONO v2  ·  9:16  ·  120s  ·  CONTACT SHEET', fill=(244, 242, 238))
    for i, t in enumerate(SHEET_T):
        f = int(round(t * 30))
        fp = '/workspace/work/trexu-mono-v2/frames/f_%04d.png' % f
        if not os.path.exists(fp):
            print('missing frame', fp); continue
        im = Image.open(fp).convert('RGB').resize((tw, th), Image.LANCZOS)
        r, c = divmod(i, cols)
        x = pad + c * (tw + gap)
        y = head + pad + r * (th + 40 + gap)
        sheet.paste(im, (x, y))
        # timestamp
        mm = int(t) // 60; ss = t - mm * 60
        lab = '%02d:%04.1f' % (mm, ss)
        d.rectangle([x, y + th + 6, x + 104, y + th + 32], fill=(24, 24, 24))
        d.text((x + 8, y + th + 12), lab, fill=(244, 242, 238))
    p = os.path.join(OUT, 'contact-sheet-9x16.jpg')
    sheet.save(p, quality=90)
    print('saved', p, sheet.size)


if __name__ == '__main__':
    make_thumb_16x9()
    make_contact_sheet()
