#!/usr/bin/env python3
"""TREXU MONO v2.1 · Vox-style real-photo print cut-outs (paper / ink / ONE accent only).

Turns a REAL photo (Wikimedia Commons / press kit, licence logged in public/photos/SOURCES.md)
into a collage element that belongs on the paper page:
  --mode halftone   ink halftone dots on paper (default, the house look)
  --mode duotone    ink → paper tonal print (faces, detailed objects)
  --mode accent     duotone ink → ACCENT (ONE element per beat at most)
Shape:
  --cut rect        torn-paper rectangle (default for scenes / places / events)
  --cut subject     cut out the subject (alpha from the PNG itself, or rembg if installed) with a
                    paper sticker border — use for objects (robot arm, train, chip, person)
Extras: --tape (masking-tape strip), --shadow (hard 45° ink offset, never blurred), --tilt deg.

python tools/vox_photo.py in.jpg out.png --mode halftone --cut subject --shadow 12 --tilt -3 --width 900 --accent "#E8381F"
"""
import argparse, math, random
import numpy as np
from PIL import Image, ImageOps, ImageFilter, ImageDraw, ImageChops

PAPER, INK = (244, 242, 238), (14, 14, 14)
BIG = False   # --hq switches to the larger isnet model for hair / fine edges


def hexrgb(h):
    h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def subject_alpha(im):
    if im.mode == 'RGBA' and im.getextrema()[3][0] < 250:
        return im.split()[3]
    try:
        from rembg import remove, new_session          # light model, CPU-friendly (~5 MB)
        return remove(im.convert('RGB'), session=new_session('isnet-general-use' if BIG else 'u2netp')).split()[3]
    except Exception:
        raise SystemExit('No alpha in the image and rembg is not installed: pip install rembg  (or pass a cut-out PNG)')


def halftone(gray, pitch):
    g = np.asarray(gray, np.float32) / 255.0
    h, w = g.shape
    out = Image.new('L', (w, h), 255)
    d = ImageDraw.Draw(out)
    for y in range(0, h, pitch):
        for x in range(0, w, pitch):
            v = 1.0 - g[min(h - 1, y + pitch // 2), min(w - 1, x + pitch // 2)]
            r = math.sqrt(v) * pitch * 0.62
            if r > 0.6:
                cx, cy = x + pitch / 2, y + pitch / 2
                d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=0)
    return out


def torn_mask(w, h, seed=7, depth=10):
    rnd = random.Random(seed)
    pts = []
    for side in range(4):
        n = 34
        for i in range(n):
            f = i / n
            j = rnd.uniform(-depth, depth) * 0.5 + rnd.uniform(0, depth) * 0.5
            if side == 0: pts.append((f * w, j))
            elif side == 1: pts.append((w - j, f * h))
            elif side == 2: pts.append((w - f * w, h - j))
            else: pts.append((j, h - f * h))
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).polygon(pts, fill=255)
    return m


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('src'); ap.add_argument('dst')
    ap.add_argument('--mode', default='halftone', choices=['halftone', 'duotone', 'accent'])
    ap.add_argument('--cut', default='rect', choices=['rect', 'subject'])
    ap.add_argument('--width', type=int, default=900)
    ap.add_argument('--pitch', type=int, default=0, help='halftone pitch px (default width/70)')
    ap.add_argument('--accent', default=None)
    ap.add_argument('--shadow', type=int, default=12)
    ap.add_argument('--tilt', type=float, default=0.0)
    ap.add_argument('--tape', action='store_true')
    ap.add_argument('--border', type=int, default=14, help='paper sticker border for --cut subject')
    ap.add_argument('--hq', action='store_true')
    ap.add_argument('--gamma', type=float, default=1.0, help='>1 darkens light subjects (yellow robots, white products) so the halftone reads')
    ap.add_argument('--flip', action='store_true', help='mirror horizontally (compose a reach toward the text)')
    a = ap.parse_args()
    global BIG; BIG = a.hq

    im = Image.open(a.src); im = ImageOps.exif_transpose(im)
    if a.flip:
        im = ImageOps.mirror(im)
    s = a.width / im.width
    im = im.resize((a.width, int(im.height * s)), Image.LANCZOS)
    alpha = subject_alpha(im) if a.cut == 'subject' else None
    gray = ImageOps.autocontrast(ImageOps.grayscale(im.convert('RGB')), cutoff=1)
    gray = gray.filter(ImageFilter.UnsharpMask(2, 110, 2))
    if a.gamma != 1.0:
        gray = gray.point(lambda v, g=a.gamma: int(255 * (v / 255.0) ** g))
    if a.mode == 'halftone':
        ht = halftone(gray, a.pitch or max(6, a.width // 110))
        art = Image.merge('RGB', [ht.point(lambda v, p=p, i=i: int(i + (p - i) * v / 255)) for p, i in zip(PAPER, INK)])
    else:
        hi = hexrgb(a.accent) if a.mode == 'accent' else PAPER
        if a.mode == 'accent' and not a.accent:
            raise SystemExit('--mode accent needs --accent <the film ACCENT hex>')
        art = ImageOps.colorize(gray, INK, hi)
    w, h = art.size
    if a.cut == 'subject':
        al = alpha.point(lambda v: 255 if v > 110 else 0)
        pad = a.border + a.shadow + 20
        canvas = Image.new('RGBA', (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0))
        big = Image.new('L', canvas.size, 0); big.paste(al, (pad, pad))
        sticker = big.filter(ImageFilter.MaxFilter(a.border * 2 + 1)) if a.border else big
        if a.shadow:
            sh = Image.new('L', canvas.size, 0); sh.paste(sticker, (a.shadow, a.shadow))
            canvas.paste(Image.new('RGBA', canvas.size, INK + (255,)), (0, 0), sh)
        canvas.paste(Image.new('RGBA', canvas.size, PAPER + (255,)), (0, 0), sticker)
        art_l = Image.new('RGBA', canvas.size, (0, 0, 0, 0)); art_l.paste(art.convert('RGBA'), (pad, pad))
        canvas.paste(art_l, (0, 0), big)
    else:
        pad = a.shadow + 20
        canvas = Image.new('RGBA', (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0))
        m = torn_mask(w, h)
        if a.shadow:
            sh = Image.new('L', canvas.size, 0); sh.paste(m, (pad + a.shadow, pad + a.shadow))
            canvas.paste(Image.new('RGBA', canvas.size, INK + (255,)), (0, 0), sh)
        canvas.paste(art.convert('RGBA'), (pad, pad), m)
    if a.tape:
        tw, th = int(canvas.width * 0.28), max(26, canvas.width // 22)
        tape = Image.new('RGBA', (tw, th), (229, 225, 217, 215))
        tape = tape.rotate(-6, expand=True, resample=Image.BICUBIC)
        canvas.alpha_composite(tape, (canvas.width // 2 - tape.width // 2, max(0, pad - th // 2 - 6)))
    if a.tilt:
        canvas = canvas.rotate(a.tilt, expand=True, resample=Image.BICUBIC)
    canvas.save(a.dst)
    print('saved', a.dst, canvas.size)


if __name__ == '__main__':
    main()
