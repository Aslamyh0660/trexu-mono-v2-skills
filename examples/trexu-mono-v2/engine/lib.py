# -*- coding: utf-8 -*-
"""Monochrome Editorial toolkit for Pillow — paper, ink, halftone, ONE accent."""
import sys, os, math, random
sys.path.insert(0, '/workspace/work/mono-motion/pydeps')
import numpy as np
import arabic_reshaper
from bidi.algorithm import get_display
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

W, H = 1080, 1920
CX, CY = 540, 960
FPS = 30
DUR = 30.0
NF = 900

# ---- palette (fixed + one accent) ----
PAPER = '#F4F2EE'
GREY = '#E6E2DA'   # newsprint / grey paper
INK = '#0E0E0E'
G1 = '#D4D0C8'
G2 = '#A3A3A3'
G3 = '#6B6B6B'
G4 = '#3A3A3A'
WHITE = '#FFFFFF'
ACC = '#E11D48'

FDIR = '/workspace/work/mono-motion/fonts/'
FA_BLACK = 'Vazirmatn-Black.ttf'
FA_XBOLD = 'Vazirmatn-ExtraBold.ttf'
FA_BOLD = 'Vazirmatn-Bold.ttf'
FA_MED = 'Vazirmatn-Medium.ttf'
FA_REG = 'Vazirmatn-Regular.ttf'
EN_BLACK = 'Inter-Black.ttf'
EN_XBOLD = 'Inter-XBold.ttf'
EN_BOLD = 'Inter-Bold.ttf'
EN_SEMI = 'Inter-SemiBold.ttf'
EN_MED = 'Inter-Medium.ttf'
MONO_BOLD = 'JetBrainsMono-Bold.ttf'
MONO_MED = 'JetBrainsMono-Medium.ttf'
MONO_REG = 'JetBrainsMono-Regular.ttf'

def rgb(h):
    if isinstance(h, tuple): return h
    h = h.lstrip('#')
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))

def mixc(a, b, k):
    a, b = rgb(a) if isinstance(a, str) else a, rgb(b) if isinstance(b, str) else b
    k = max(0.0, min(1.0, k))
    return (int(a[0] + (b[0] - a[0]) * k), int(a[1] + (b[1] - a[1]) * k), int(a[2] + (b[2] - a[2]) * k))

# ---- easing ----
def cl(x):
    return 0.0 if x < 0 else 1.0 if x > 1 else x

def lerp(a, b, k):
    return a + (b - a) * k

def eo_expo(x):
    x = cl(x)
    return 1.0 if x >= 1 else 1 - 2 ** (-10 * x)

def eo_cubic(x):
    x = cl(x); return 1 - (1 - x) ** 3

def eo_quart(x):
    x = cl(x); return 1 - (1 - x) ** 4

def ei_cubic(x):
    x = cl(x); return x ** 3

def ei_quart(x):
    x = cl(x); return x ** 4

def eio_cubic(x):
    x = cl(x)
    return 4 * x * x * x if x < 0.5 else 1 - (-2 * x + 2) ** 3 / 2

def eio_quart(x):
    x = cl(x)
    return 8 * x ** 4 if x < 0.5 else 1 - (-2 * x + 2) ** 4 / 2

def eo_back(x, s=1.70158):
    x = cl(x)
    return 1 + (s + 1) * (x - 1) ** 3 + s * (x - 1) ** 2

def eo_soft_back(x, s=1.2):
    x = cl(x); return eo_back(x, s)

def cbez(x1, y1, x2, y2):
    """CSS cubic-bezier easing curve."""
    def sample(u):
        return 3 * (1 - u) ** 2 * u * x1 + 3 * (1 - u) * u * u * x2 + u ** 3, \
               3 * (1 - u) ** 2 * u * y1 + 3 * (1 - u) * u * u * y2 + u ** 3
    def fn(x):
        x = cl(x)
        if x <= 0: return 0.0
        if x >= 1: return 1.0
        lo, hi = 0.0, 1.0
        for _ in range(26):
            mid = (lo + hi) / 2
            bx, _ = sample(mid)
            if bx < x: lo = mid
            else: hi = mid
        _, by = sample((lo + hi) / 2)
        return by
    return fn

def lin(t, a, b, fn=eo_expo):
    if b == a: return 1.0 if t >= b else 0.0
    return fn(cl((t - a) / (b - a)))

def seg(t, a, b):
    return cl((t - a) / (b - a))

# ---- deterministic pseudo random ----
def rnd(seed):
    h = 0
    for ch in str(seed):
        h = (h * 131 + ord(ch)) & 0xffffffff
    return ((h ^ (h >> 13)) * 2654435761 & 0xffffffff) / 0xffffffff

# ---- Persian shaping ----
_sh_cache = {}
def shape_fa(s):
    r = _sh_cache.get(s)
    if r is None:
        r = get_display(arabic_reshaper.reshape(s), base_dir='R')
        _sh_cache[s] = r
    return r

def fa_w(s, size, fontname=FA_BLACK):
    return font(fontname, size).getlength(shape_fa(s))

# ---- fonts & sprites ----
_fonts = {}
def font(name, size):
    key = (name, int(size))
    f = _fonts.get(key)
    if f is None:
        f = ImageFont.truetype(FDIR + name, int(size))
        _fonts[key] = f
    return f

_sprites = {}
def sprite(text, fontname, size, color, base='R'):
    """Tight RGBA sprite of text. base 'R' shapes Persian (RTL); 'L' draws as-is."""
    key = (text, fontname, int(size), color, base)
    sp = _sprites.get(key)
    if sp is not None:
        return sp
    disp = shape_fa(text) if base == 'R' else text
    f = font(fontname, int(size))
    bb = f.getbbox(disp)
    pad = 6
    w = max(1, bb[2] - bb[0]) + pad * 2
    h = max(1, bb[3] - bb[1]) + pad * 2
    img = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.text((pad - bb[0], pad - bb[1]), disp, font=f, fill=rgb(color))
    # crop transparent border
    ab = img.getbbox()
    if ab and (ab != (0, 0, w, h)):
        img = img.crop(ab)
    sp = img
    _sprites[key] = sp
    return sp

def alpha_sprite(sp, a):
    a = round(max(0.0, min(1.0, a)) * 16) / 16.0
    if a >= 0.999: return sp
    if a <= 0.001: return None
    key = (id(sp), a)
    img = _sprites.get(key)
    if img is None:
        img = sp.copy()
        r, g, b, al = img.split()
        al = al.point(lambda v: int(v * a))
        img = Image.merge('RGBA', (r, g, b, al))
        _sprites[key] = img
    return img

def scaled_sprite(sp, s):
    if abs(s - 1.0) < 0.005: return sp
    key = (id(sp), round(s, 3))
    img = _sprites.get(key)
    if img is None:
        w = max(1, int(sp.width * s)); h = max(1, int(sp.height * s))
        img = sp.resize((w, h), Image.LANCZOS if s < 1 else Image.BICUBIC)
        _sprites[key] = img
    return img

def rot_sprite(sp, deg):
    key = (id(sp), round(deg, 1))
    img = _sprites.get(key)
    if img is None:
        img = sp.rotate(deg, resample=Image.BICUBIC, expand=True)
        _sprites[key] = img
    return img

def put(canvas, sp, x, y, align='center', alpha=1.0, scale=1.0, rot=None):
    """Paste sprite on RGB canvas. align: center | r (right edge at x) | l (left edge at x) | rt(right,top) | lt | ct"""
    if sp is None: return (0, 0)
    if alpha < 0.999: sp = alpha_sprite(sp, alpha)
    if sp is None: return (0, 0)
    if abs(scale - 1.0) > 0.004: sp = scaled_sprite(sp, scale)
    if rot is not None: sp = rot_sprite(sp, rot)
    w, h = sp.size
    if align == 'center':
        px, py = int(round(x - w / 2)), int(round(y - h / 2))
    elif align == 'r':
        px, py = int(round(x - w)), int(round(y - h / 2))
    elif align == 'l':
        px, py = int(round(x)), int(round(y - h / 2))
    elif align == 'rt':
        px, py = int(round(x - w)), int(round(y))
    elif align == 'lt':
        px, py = int(round(x)), int(round(y))
    elif align == 'ct':
        px, py = int(round(x - w / 2)), int(round(y))
    elif align == 'rb':
        px, py = int(round(x - w)), int(round(y - h))
    elif align == 'lb':
        px, py = int(round(x)), int(round(y - h))
    else:
        px, py = int(round(x)), int(round(y))
    canvas.paste(sp, (px, py), sp)
    return (w, h)

def text(canvas, s, fontname, size, color, x, y, align='center', base='R', alpha=1.0, scale=1.0, rot=None):
    sp = sprite(s, fontname, size, color, base)
    return put(canvas, sp, x, y, align=align, alpha=alpha, scale=scale, rot=rot)

# ---- shapes ----
def rect(canvas, box, fill=None, outline=None, width=1):
    d = ImageDraw.Draw(canvas)
    if fill is not None:
        d.rectangle([int(v) for v in box], fill=rgb(fill) if isinstance(fill, str) else fill)
    if outline is not None:
        d.rectangle([int(v) for v in box], outline=rgb(outline) if isinstance(outline, str) else outline, width=width)

def flat_card(canvas, cx, cy, w, h, fill, shadow=None, off=(14, 14), rot=0.0, scale=1.0, alpha=1.0, outline=None, ow=0):
    """Rectangular paper card with flat offset shadow; optional rotation about its centre."""
    key = ('card', w, h, fill, shadow, off, outline, ow)
    lay = _sprites.get(key)
    if lay is None:
        ox = max(0, off[0]) if shadow else 0
        oy = max(0, off[1]) if shadow else 0
        pad = 4
        size = (w + ox + pad * 2, h + oy + pad * 2)
        lay = Image.new('RGBA', size, (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        if shadow:
            d.rectangle([pad + off[0], pad + off[1], pad + off[0] + w - 1, pad + off[1] + h - 1], fill=rgb(shadow) + (255,))
        d.rectangle([pad, pad, pad + w - 1, pad + h - 1], fill=rgb(fill) + (255,),
                    outline=(rgb(outline) + (255,)) if outline else None, width=ow)
        _sprites[key] = lay
    img = lay
    if alpha < 0.999:
        img = alpha_sprite(img, alpha)
        if img is None: return
    if abs(scale - 1.0) > 0.004: img = scaled_sprite(img, scale)
    if abs(rot) > 0.05: img = rot_sprite(img, rot)
    ww, hh = img.size
    canvas.paste(img, (int(round(cx - ww / 2)), int(round(cy - hh / 2))), img)

def round_card(canvas, cx, cy, w, h, r, fill, outline=None, ow=0, alpha=1.0, scale=1.0):
    key = ('rrect', w, h, r, fill, outline, ow)
    lay = _sprites.get(key)
    if lay is None:
        pad = 2
        lay = Image.new('RGBA', (w + pad * 2, h + pad * 2), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        d.rounded_rectangle([pad, pad, pad + w - 1, pad + h - 1], radius=r, fill=rgb(fill) + (255,),
                            outline=(rgb(outline) + (255,)) if outline else None, width=ow)
        _sprites[key] = lay
    img = lay
    if alpha < 0.999:
        img = alpha_sprite(img, alpha)
        if img is None: return
    if abs(scale - 1.0) > 0.004: img = scaled_sprite(img, scale)
    ww, hh = img.size
    canvas.paste(img, (int(round(cx - ww / 2)), int(round(cy - hh / 2))), img)

# ---- textures ----
def _smooth_noise(shape, cell, rng):
    h, w = shape
    small = rng.random((max(2, h // cell + 2), max(2, w // cell + 2))).astype(np.float32)
    im = Image.fromarray((small * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)
    return np.asarray(im).astype(np.float32) / 255.0

_rng = np.random.default_rng(4242)
_FIB = _smooth_noise((H, W), 48, _rng) * 0.35 + _smooth_noise((H, W), 9, _rng) * 0.65
_FIB = np.clip((_FIB - 0.30) / 0.40, 0, 1).astype(np.float32)   # 0..1 fibre field
_GRAINS = []
for _i in range(12):
    _g = np.random.default_rng(900 + _i).normal(0, 1, (H, W)).astype(np.float32)
    _g = np.clip(_g, -2.2, 2.2) / 2.2
    _GRAINS.append(_g)

def finish(img, t, dark=False, grain=4.6, fiber=0.032):
    """Apply paper fibre + 12 fps film grain to an RGB frame."""
    arr = np.asarray(img).astype(np.float32)
    if fiber > 0:
        f = _FIB[..., None]
        if dark:
            arr = arr + (255.0 - arr) * (f * fiber * 0.9)
        else:
            arr = arr * (1.0 - f * fiber)
    if grain > 0:
        g = _GRAINS[int(t * 12) % 12]
        arr = arr + g[..., None] * grain
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))

# ---- shake / camera ----
def shake_params(t, hits, amp=9.0):
    dx = dy = rot = 0.0
    sc = 1.0
    for h in hits:
        d = t - h
        if 0 <= d < 0.35:
            k = (1 - d / 0.35) ** 2
            dx += math.sin(d * 95) * amp * k
            dy += math.cos(d * 81) * amp * k
            rot += math.sin(d * 60) * 0.55 * k
            sc += 0.035 * k
    return dx, dy, rot, sc

def camera(img, t, hits=(), amp=9.0, zoom=1.0):
    dx, dy, rot, sc = shake_params(t, hits, amp)
    sc *= zoom
    if abs(dx) < 0.01 and abs(dy) < 0.01 and abs(rot) < 0.01 and abs(sc - 1.0) < 0.0005:
        return img
    th = math.radians(rot)
    c, s = math.cos(th), math.sin(th)
    # image content rotated by rot (CCW visually), shifted by (dx,dy), zoomed by sc about centre
    inv = 1.0 / sc
    px, py = CX + dx, CY + dy
    A = c * inv; B = s * inv
    D = -s * inv; E = c * inv
    C = CX - A * px - B * py
    F = CY - D * px - E * py
    return img.transform((W, H), Image.AFFINE, (A, B, C, D, E, F), resample=Image.BILINEAR)

def xform_paste(canvas, layer, cx, cy, rot=0.0, scale=1.0, alpha=1.0, resample=Image.BICUBIC):
    """Transform (no cache) and paste an RGBA layer centred at (cx, cy)."""
    img = layer
    if abs(scale - 1.0) > 0.004:
        img = img.resize((max(1, int(round(img.width * scale))), max(1, int(round(img.height * scale)))), resample)
    if abs(rot) > 0.05:
        img = img.rotate(rot, resample=resample, expand=True)
    if alpha < 0.999:
        r, g, b, a = img.split()
        a = a.point(lambda v: int(v * alpha))
        img = Image.merge('RGBA', (r, g, b, a))
    canvas.paste(img, (int(round(cx - img.width / 2)), int(round(cy - img.height / 2))), img)

def fit_size(s, fontname, maxw, start=100):
    w100 = fa_w(s, 100, fontname)
    if w100 <= 0: return start
    return min(start, int(maxw * 100.0 / w100))

def affine_layer(layer, w, h, cx, cy, dx=0.0, dy=0.0, rot=0.0, scale=1.0):
    """Apply rotate/scale about (cx,cy) then shift (dx,dy) to an RGBA layer restricted to (w,h) output."""
    th = math.radians(rot)
    c, s = math.cos(th), math.sin(th)
    inv = 1.0 / scale
    px, py = cx + dx, cy + dy
    A = c * inv; B = s * inv
    D = -s * inv; E = c * inv
    C = cx - A * px - B * py
    F = cy - D * px - E * py
    return layer.transform((w, h), Image.AFFINE, (A, B, C, D, E, F), resample=Image.BILINEAR, fillcolor=(0, 0, 0, 0))

# ---- halftone dot field ----
_dot_cache = {}
def dot_pattern(pitch=24, r=6.0, color=G1, bg=None, size=None, aa=True):
    """RGBA (or RGB if bg) tileable dot pattern image."""
    key = (pitch, r, color, bg, size)
    im = _dot_cache.get(key)
    if im is not None: return im
    w, h = size if size else (W, H)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    # anti-aliased distance to nearest dot centre on a staggered? plain square grid
    fx = (xx % pitch) - pitch / 2.0 + 0.5
    fy = (yy % pitch) - pitch / 2.0 + 0.5
    d = np.sqrt(fx * fx + fy * fy)
    if aa:
        m = np.clip(r + 0.7 - d, 0, 1)
    else:
        m = (d <= r).astype(np.float32)
    col = rgb(color) if isinstance(color, str) else color
    if bg is None:
        out = np.zeros((h, w, 4), np.float32)
        out[..., 0], out[..., 1], out[..., 2] = col
        out[..., 3] = m * 255
        im = Image.fromarray(out.astype(np.uint8), 'RGBA')
    else:
        b = np.array(rgb(bg) if isinstance(bg, str) else bg, np.float32)
        c2 = np.array(col, np.float32)
        out = b[None, None, :] + (c2[None, None, :] - b[None, None, :]) * m[..., None]
        im = Image.fromarray(out.astype(np.uint8), 'RGB')
    _dot_cache[key] = im
    return im

def paste_dots(canvas, box, pitch=24, r=6.0, color=G1, alpha=1.0):
    """Paste dot pattern inside box (x0,y0,x1,y1) on RGB canvas."""
    x0, y0, x1, y1 = [int(v) for v in box]
    pat = dot_pattern(pitch, r, color, None, (x1 - x0, y1 - y0))
    if alpha < 0.999: pat = alpha_sprite(pat, alpha)
    if pat is None: return
    canvas.paste(pat, (x0, y0), pat)

def halftone_disc(size, R, pitch=26, r=6.5, color=G1, fade_out=None):
    """RGBA layer (size x size) of dots inside a disc of radius R; optional edge fade width."""
    key = ('hfdisc', size, R, pitch, r, color, fade_out)
    im = _sprites.get(key)
    if im is not None: return im
    yy, xx = np.mgrid[0:size, 0:size].astype(np.float32)
    cx = cy = (size - 1) / 2.0
    dist = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2)
    m = np.clip(R + 0.5 - dist, 0, 1)
    if fade_out:
        m = m * np.clip((R - dist) / fade_out, 0, 1)
    fx = (xx % pitch) - pitch / 2.0 + 0.5
    fy = (yy % pitch) - pitch / 2.0 + 0.5
    d = np.sqrt(fx * fx + fy * fy)
    dots = np.clip(r + 0.7 - d, 0, 1)
    a = m * dots
    col = rgb(color)
    out = np.zeros((size, size, 4), np.float32)
    out[..., 0], out[..., 1], out[..., 2] = col
    out[..., 3] = a * 255
    im = Image.fromarray(out.astype(np.uint8), 'RGBA')
    _sprites[key] = im
    return im

def star_polygon(cx, cy, R, r_in, n=5, rot_deg=0.0):
    pts = []
    for i in range(n * 2):
        ang = math.radians(rot_deg - 90 + i * 180.0 / n)
        rr = R if i % 2 == 0 else r_in
        pts.append((cx + math.cos(ang) * rr, cy + math.sin(ang) * rr))
    return pts

def halftone_shape(layer_size, poly_pts_fn, pitch=26, r=6.5, color=G1):
    """RGBA layer of dots clipped to a polygon. poly_pts_fn(w,h)->pts in layer coords."""
    s = layer_size
    im = _sprites.get(('hfshape', id(poly_pts_fn), s, pitch, r, color))
    if im is not None: return im
    mask = Image.new('L', (s, s), 0)
    ImageDraw.Draw(mask).polygon(poly_pts_fn(s, s), fill=255)
    m = np.asarray(mask).astype(np.float32) / 255.0
    yy, xx = np.mgrid[0:s, 0:s].astype(np.float32)
    fx = (xx % pitch) - pitch / 2.0 + 0.5
    fy = (yy % pitch) - pitch / 2.0 + 0.5
    d = np.sqrt(fx * fx + fy * fy)
    dots = np.clip(r + 0.7 - d, 0, 1)
    a = m * dots
    col = rgb(color)
    out = np.zeros((s, s, 4), np.float32)
    out[..., 0], out[..., 1], out[..., 2] = col
    out[..., 3] = a * 255
    im = Image.fromarray(out.astype(np.uint8), 'RGBA')
    _sprites[('hfshape', id(poly_pts_fn), s, pitch, r, color)] = im
    return im

# ---- stamp (rubber stamp look, worn) ----
def stamp_sprite(lines, fontname, size, color=ACC, border=9, pad_x=46, pad_y=34, gap=10, lh=1.12, inner=True):
    key = ('stamp', tuple(lines), fontname, size, color, border, pad_x, pad_y, gap, lh, inner)
    sp = _sprites.get(key)
    if sp is not None: return sp
    sprites = [sprite(ln, fontname, size, color, 'R') for ln in lines]
    tw = max(s.width for s in sprites) - 12
    th = sum(s.height - 12 for s in sprites) + gap * (len(lines) - 1)
    w = tw + pad_x * 2 + border * 2 + 10
    h = th + pad_y * 2 + border * 2 + 10
    img = Image.new('RGBA', (int(w), int(h)), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    c = rgb(color)
    d.rectangle([1, 1, w - 2, h - 2], fill=c + (255,))
    # knock out interior -> frame
    d.rectangle([1 + border, 1 + border, w - 2 - border, h - 2 - border], fill=(0, 0, 0, 0))
    if inner:
        b2 = max(2, border // 3)
        o = border + 12
        d.rectangle([o, o, w - 1 - o, h - 1 - o], outline=c + (255,), width=b2)
    y = border + pad_y + 4
    for s in sprites:
        sw, sh = s.width - 12, s.height - 12
        x = (w - sw) / 2.0
        img.paste(s, (int(round(x)) - 6, int(round(y)) - 6), s)
        y += sh + gap
    # worn ink texture: punch sparse holes / uneven alpha
    rng = np.random.default_rng(77 + len(lines) * 13 + size)
    n = _smooth_noise((img.height, img.width), 9, rng) * 0.6 + _smooth_noise((img.height, img.width), 3, rng) * 0.4
    keep = np.clip((n - 0.22) * 4.0, 0.0, 1.0)
    a = np.asarray(img).astype(np.float32)
    a[..., 3] = a[..., 3] * (0.82 + 0.18 * keep)
    img = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), 'RGBA')
    _sprites[key] = img
    return img

def draw_brush_stroke(canvas, p0, p1, frac, color=ACC, wmax=26, tail=0.0, seed='sl', splatter=True):
    """Tapered ink slash from p0 -> p1, revealed up to frac (0..1)."""
    if frac <= 0: return
    x0, y0 = p0; x1, y1 = p1
    L = math.hypot(x1 - x0, y1 - y0)
    n = 60
    nshow = max(2, int(n * cl(frac)))
    pts_up, pts_dn = [], []
    for i in range(nshow + 1):
        s = (i / n) * min(1.0, frac)
        px = x0 + (x1 - x0) * s
        py = y0 + (y1 - y0) * s
        nx, ny = -(y1 - y0) / L, (x1 - x0) / L
        # width profile: swell then taper
        w = wmax * (0.35 + 0.65 * math.sin(math.pi * (s ** 0.72))) * (1.0 if s < 0.92 else (1 - (s - 0.92) / 0.08 * 0.5))
        j1 = (rnd(seed + str(i)) - 0.5) * 3.5
        j2 = (rnd(seed + 'b' + str(i)) - 0.5) * 3.5
        pts_up.append((px + nx * (w / 2 + j1), py + ny * (w / 2 + j1)))
        pts_dn.append((px - nx * (w / 2 + j2), py - ny * (w / 2 + j2)))
    poly = pts_up + pts_dn[::-1]
    d = ImageDraw.Draw(canvas)
    d.polygon(poly, fill=rgb(color))
    if splatter and frac > 0.9:
        hx, hy = x0 + (x1 - x0) * frac, y0 + (y1 - y0) * frac
        for k in range(7):
            ang = rnd(seed + 'sp' + str(k)) * math.pi * 2
            dist = 14 + rnd(seed + 'sd' + str(k)) * 46
            r = 2.5 + rnd(seed + 'sr' + str(k)) * 5
            d.ellipse([hx + math.cos(ang) * dist - r, hy + math.sin(ang) * dist - r,
                       hx + math.cos(ang) * dist + r, hy + math.sin(ang) * dist + r], fill=rgb(color))

# ---- typing helper ----
def typing_state(text, t, t0, t1):
    """returns number of visible characters (logical order, left-to-right typing in R)"""
    n = len(text)
    k = int(cl((t - t0) / (t1 - t0)) * n)
    return max(0, min(n, k))
