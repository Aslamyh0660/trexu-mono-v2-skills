# -*- coding: utf-8 -*-
"""TREXU MONO v2.2 · approved thumbnail template (Japan AI, 2026-12-26) — standalone.
python thumb_samurai.py   →  out.png / out.jpg      Needs: pillow (with RAQM), numpy, cairosvg.
Swap HERO / LOGO / FLAG / words / ACCENT per video; keep the rules in skills/thumbnail/SKILL.md §0.6."""
import math, random, io, os
import numpy as np, cairosvg
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, '..', 'trexu-mono-v2', 'fonts')
FONT_HEAD = os.path.join(FONTS, 'Lalezar-Regular.ttf')       # headline + punchline
FONT_SUB = os.path.join(FONTS, 'Vazirmatn-Black.ttf')        # subtitle
ACCENT = '#E8381F'          # ← Step 0: ask Hossein / tools/accent_from_thumb.py — never assume
PAPER, INK, PATTERN, SHADOW_HEAD = '#F4F2EE', '#0E0E0E', '#E2DDD3', '#CFC8BC'
HERO = os.path.join(HERE, 'hero-robot-samurai.png')         # transparent ink illustration
LOGO = os.path.join(HERE, 'openai.svg')                     # real logo (Simple Icons)
LINE1, PUNCH = 'پول دادن', 'خریدن!'
SUB1, SUB2, KEY = 'ژاپن کلاً از رقابت', 'هوش مصنوعی جا موند', 'جا موند'   # KEY = brush-underlined words (end of SUB2)
W, H = 1920, 1080
rgb = lambda h: tuple(int(h.lstrip('#')[i:i + 2], 16) for i in (0, 2, 4))


def torn_mask(w, h, seed=7, depth=10):
    r = random.Random(seed); pts = []
    for side in range(4):
        for i in range(34):
            f = i / 34; j = r.uniform(-depth, depth) * 0.5 + r.uniform(0, depth) * 0.5
            pts.append([(f * w, j), (w - j, f * h), (w - f * w, h - j), (j, h - f * h)][side])
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).polygon(pts, fill=255); return m


def shadowed(layer, off, col=INK):
    c = Image.new('RGBA', (layer.width + off + 4, layer.height + off + 4), (0, 0, 0, 0))
    s = Image.new('RGBA', layer.size, rgb(col) + (255,)); c.paste(s, (off, off), layer.split()[3])
    c.alpha_composite(layer); return c


def paste(img, lay, cx, cy, rot=0):
    if rot: lay = lay.rotate(rot, resample=Image.BICUBIC, expand=True)
    img.paste(lay, (int(cx - lay.width / 2), int(cy - lay.height / 2)), lay)


def seigaiha(r=60):
    im = Image.new('RGB', (W, H), rgb(PAPER)); d = ImageDraw.Draw(im)
    for j in range(int(H / (r * 0.5)) + 3):
        y = j * r * 0.5; off = 0 if j % 2 == 0 else r
        for i in range(-1, int(W / (2 * r)) + 2):
            cx = i * 2 * r + off
            for k, rr in enumerate((r, r * 0.74, r * 0.48, r * 0.22)):
                d.ellipse([cx - rr, y - rr, cx + rr, y + rr], fill=rgb(PAPER) if k == 0 else None, outline=rgb(PATTERN), width=4)
    return im


def flag(w=900):
    h = int(w * 2 / 3); f = Image.new('RGBA', (w, h), (255, 255, 255, 255)); r = int(h * 0.3)   # official: disc Ø = 3/5 height
    ImageDraw.Draw(f).ellipse([w // 2 - r, h // 2 - r, w // 2 + r, h // 2 + r], fill=rgb(ACCENT) + (255,))
    f.putalpha(torn_mask(w, h, 21, 14)); a = f.split()[3]
    f.paste(Image.new('RGBA', f.size, rgb(INK) + (255,)), (0, 0), ImageChops.subtract(a, a.filter(ImageFilter.MinFilter(7))))
    return shadowed(f, 16)


def tape(w, h, rot):
    return Image.new('RGBA', (w, h), (229, 225, 217, 225)).rotate(rot, expand=True, resample=Image.BICUBIC)


def logo_card(s=300):
    png = cairosvg.svg2png(url=LOGO, output_height=int(s * 0.77) * 4)
    lg = Image.open(io.BytesIO(png)).convert('RGBA'); lg = lg.crop(lg.split()[3].getbbox())
    lg = lg.resize((int(lg.width * s * 0.77 / lg.height), int(s * 0.77)), Image.LANCZOS)
    ink = Image.new('RGBA', lg.size, rgb(INK) + (0,)); ink.putalpha(lg.split()[3])
    c = Image.new('RGBA', (s, s), rgb('#FAF8F4') + (255,)); c.alpha_composite(ink, ((s - ink.width) // 2, (s - ink.height) // 2))
    c.putalpha(torn_mask(s, s, 3, 7)); return shadowed(c, 12)


def sticker(layer, border=14, shadow=14):
    pad = border + shadow + 4; Wd, Hd = layer.width + 2 * pad, layer.height + 2 * pad
    a = Image.new('L', (Wd, Hd), 0); a.paste(layer.split()[3], (pad, pad)); st = a.filter(ImageFilter.MaxFilter(border * 2 + 1))
    c = Image.new('RGBA', (Wd, Hd), (0, 0, 0, 0)); sh = Image.new('L', (Wd, Hd), 0); sh.paste(st, (shadow, shadow))
    c.paste(Image.new('RGBA', (Wd, Hd), rgb(INK) + (255,)), (0, 0), sh)
    c.paste(Image.new('RGBA', (Wd, Hd), rgb('#FAF8F4') + (255,)), (0, 0), st); c.alpha_composite(layer, (pad, pad)); return c


def rq(s, path, size, fill):
    fo = ImageFont.truetype(path, size, layout_engine=ImageFont.Layout.RAQM)
    l, t, r, b = fo.getbbox(s, direction='rtl'); im = Image.new('RGBA', (r - l + 8, b - t + 8), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((4 - l, 4 - t), s, font=fo, fill=rgb(fill), direction='rtl'); return im


def headline(img, s, size, xr, yt):
    sp = rq(s, FONT_HEAD, size, INK); sh = Image.new('RGBA', sp.size, rgb(SHADOW_HEAD) + (255,)); sh.putalpha(sp.split()[3])
    for k in (14, 9, 5): img.paste(sh, (int(xr - sp.width + k), int(yt + k)), sh)     # stepped hard print shadow
    img.paste(sp, (int(xr - sp.width), int(yt)), sp)


def punch_block(s, size, rot=-2.6):
    sp = rq(s, FONT_HEAD, size, '#FFFFFF'); L = Image.new('RGBA', (sp.width + 112, sp.height + 52), rgb(ACCENT) + (255,))
    L.alpha_composite(sp, (56, 26)); R = L.rotate(rot, resample=Image.BICUBIC, expand=True)
    S = Image.new('RGBA', R.size, rgb(INK) + (255,)); S.putalpha(R.split()[3]); return R, S


def brush(img, x0, x1, y, th=20, seed=5):
    r = random.Random(seed); w = int(x1 - x0) + 80; h = th * 4; m = Image.new('L', (w, h), 0); d = ImageDraw.Draw(m); top, bot = [], []
    for i in range(61):
        f = i / 60; tp = math.sin(math.pi * min(1, f * 1.15)) ** 0.6 if f < 0.87 else max(0.15, (1 - f) / 0.13 * 0.8)
        cx = 40 + f * (x1 - x0); cy = h / 2 + math.sin(f * 3.1) * 4 - f * 6; ww = th * (0.55 + 0.45 * tp) + r.uniform(-2, 2)
        top.append((cx, cy - ww / 2)); bot.append((cx, cy + ww / 2 + r.uniform(0, 3)))
    d.polygon(top + bot[::-1], fill=255)
    for _ in range(7):
        yy = h / 2 + r.uniform(-th * 0.4, th * 0.4); xs = 40 + r.uniform(0.45, 0.8) * (x1 - x0)
        d.line([(xs, yy), (w - 30, yy + r.uniform(-2, 2))], fill=0, width=r.choice([1, 2, 2, 3]))
    lay = Image.new('RGBA', (w, h), rgb(ACCENT) + (255,)); lay.putalpha(m); lay = lay.rotate(-1.5, resample=Image.BICUBIC, expand=True)
    img.paste(lay, (int(x0 - 40), int(y - lay.height / 2)), lay)


def grain(img, seed=3):
    a = np.asarray(img).astype(np.float32); g = np.random.default_rng(seed).normal(0, 1, a.shape[:2]).astype(np.float32)
    return Image.fromarray(np.clip(a + np.clip(g, -2.2, 2.2)[..., None] * 2.6, 0, 255).astype(np.uint8))


def make(out='out'):
    img = seigaiha()
    paste(img, flag(900), 520, 360, rot=-5); paste(img, tape(200, 46, -10), 220, 85); paste(img, tape(200, 46, 12), 860, 80)
    paste(img, logo_card(300), 900, 560, rot=9)
    hero = Image.open(HERO).convert('RGBA'); hero = hero.crop(hero.split()[3].getbbox())
    sc = 1020 / hero.height * 1.18; hero = hero.resize((int(hero.width * sc), int(hero.height * sc)), Image.LANCZOS)
    st = sticker(hero); img.paste(st, (40, H - st.height + 260), st)
    tx = 1830
    headline(img, LINE1, 250, tx, 110)
    R, S = punch_block(PUNCH, 230); paste(img, S, tx - R.width / 2 + 16, 538); paste(img, R, tx - R.width / 2, 520)
    fo = ImageFont.truetype(FONT_SUB, 70, layout_engine=ImageFont.Layout.RAQM)
    full = fo.getlength(SUB2, direction='rtl'); key = fo.getlength(KEY, direction='rtl')
    brush(img, tx - full - 6, tx - full + key + 10, 924)
    d = ImageDraw.Draw(img)
    d.text((tx, 806), SUB1, font=fo, fill=rgb(INK), anchor='rs', direction='rtl')
    d.text((tx, 896), SUB2, font=fo, fill=rgb(INK), anchor='rs', direction='rtl')
    img = grain(img); img.save(out + '.png'); img.convert('RGB').save(out + '.jpg', quality=92); return out


if __name__ == '__main__':
    print(make(os.path.join(HERE, 'out')))
