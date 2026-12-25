# -*- coding: utf-8 -*-
"""TREXU MONO v2 · paper & ink transitions (vertical 1080x1920)."""
import sys, math
sys.path.insert(0, '/workspace/work/trexu-mono-v2')
from v2lib import *
from PIL import ImageOps, ImageChops


# ---- 1 · print roller sweep (top → bottom) ----
def _roller_strip():
    def fn():
        ww, hh = W + 180, 220
        yy = np.linspace(0, 1, hh)[:, None]
        v = 0.05 + 0.50 * np.exp(-((yy - 0.30) / 0.08) ** 2) + 0.24 * np.exp(-((yy - 0.66) / 0.10) ** 2) + 0.10 * np.exp(-((yy - 0.90) / 0.06) ** 2)
        xx = np.arange(ww)[None, :]
        hx = np.clip(np.minimum(xx, ww - 1 - xx) / 140.0, 0.35, 1.0)
        g = np.clip(v * hx, 0, 1)
        arr = np.zeros((hh, ww, 3), np.uint8)
        c = rgb(INK)
        arr[..., 0] = (255 - 255 * g + 0) * 0  # placeholder
        # metallic roller: light centre band on ink-coloured body
        base = np.array(c, np.float32)
        arrf = base[None, None, :] * (0.55 + 0.45 * g[..., None]) + 255 * (g[..., None] ** 3) * 0.55
        groove = ((xx % 90) < 6).astype(np.float32)
        arrf = np.clip(arrf + groove[..., None] * 26.0, 0, 255)
        return Image.fromarray(arrf.astype(np.uint8), 'RGB')
    return cached('v2roller', fn)


def t_press(A, B, t, at):
    e = eio_cubic(seg(t, at - 0.50, at + 0.15))
    y = lerp(-110, H + 110, e)
    out = A.copy()
    yy = int(max(0, min(H, y)))
    if yy > 0:
        out.paste(B.crop((0, 0, W, yy)), (0, 0))
    strip = _roller_strip()
    scroll = int(t * 900) % 90
    out.paste(strip.crop((scroll, 0, scroll + W, 220)), (0, int(round(y - 110))))
    # crimson kiss line just under roller
    d = ImageDraw.Draw(out)
    if 0 < yy < H:
        d.rectangle([0, max(0, yy - 8), W, min(H, yy + 2)], fill=rgb(ACC))
    return out


# ---- 2 · torn paper edge wipe (bottom → top) ----
def t_tear(A, B, t, at):
    e = cbez(0.5, 0, 0.3, 1)(seg(t, at - 0.50, at + 0.25))
    y0 = H * 0.52
    N = 40
    jag = []
    for i in range(N + 1):
        x = i / N * W
        yy = y0 + (rnd('vt' + str(i)) - 0.5) * 54 + math.sin(i * 0.7) * 9
        jag.append((x, yy))
    top_poly = [(0, 0)] + jag + [(W, 0)]
    bot_poly = jag + [(W, H), (0, H)]
    m_top = Image.new('L', (W, H), 0); ImageDraw.Draw(m_top).polygon(top_poly, fill=255)
    m_bot = Image.new('L', (W, H), 0); ImageDraw.Draw(m_bot).polygon(bot_poly, fill=255)
    top_rgb = A.copy(); ImageDraw.Draw(top_rgb).line([(x, y - 6) for x, y in jag], fill=rgb('#F7F5F0'), width=12)
    bot_rgb = A.copy(); ImageDraw.Draw(bot_rgb).line([(x, y + 6) for x, y in jag], fill=rgb('#F7F5F0'), width=12)
    top_piece = top_rgb.convert('RGBA'); top_piece.putalpha(m_top)
    bot_piece = bot_rgb.convert('RGBA'); bot_piece.putalpha(m_bot)
    out = B.convert('RGBA')
    tp = affine_layer(top_piece, W, H, CX, y0 * 0.45, dx=-e * 70, dy=-e * 1300, rot=-e * 8, scale=1.0)
    bp = affine_layer(bot_piece, W, H, CX, y0 + (H - y0) * 0.55, dx=e * 50, dy=e * 1380, rot=e * 6, scale=1.0)
    out.alpha_composite(tp)
    out.alpha_composite(bp)
    return out.convert('RGB')


# ---- 3 · hard inversion slice cut ----
def t_invert(A, B, t, at):
    f = int(math.floor((t - (at - 0.2)) * 30))
    N = 7
    out = Image.new('RGB', (W, H), rgb(INK))
    src = B if t >= at else A
    scatter = abs(t - at) < 0.17
    for i in range(N):
        y0 = int(round(i * H / N)); y1 = int(round((i + 1) * H / N))
        band = src.crop((0, y0, W, y1))
        off = 0
        if scatter:
            off = int((rnd('vi%d_%d' % (i, f)) - 0.5) * 300 * (1 if f % 2 else -1))
        if f % 3 == 1 and scatter:
            band = ImageOps.invert(ImageOps.grayscale(band)).convert('RGB')
        out.paste(band, (off, y0))
    return out


# ---- 4 · giant type mask reveal ----
def t_typemask(A, B, t, at, arg):
    word, base, color, w0s = arg
    base_sp = sprite(word, FA_BLACK if base == 'R' else EN_BLACK, w0s, color, base=base)
    w0, h0 = base_sp.size
    e = cbez(0.70, 0, 0.84, 0)(seg(t, at - 0.55, at + 0.30))
    s = lerp(0.62, 18.0, e)
    al = base_sp.split()[3]
    mask = al.transform((W, H), Image.AFFINE, (1 / s, 0, w0 / 2 - CX / s, 0, 1 / s, h0 / 2 - CY / s), resample=Image.BILINEAR)
    out = A.copy()
    out.paste(B, (0, 0), mask)
    return out


# ---- 5 · halftone-dot dive ----
def t_dot(A, B, t, at):
    px, py = CX, CY
    e = cbez(0.55, 0, 0.9, 0.4)(seg(t, at - 0.58, at))
    k = 34 ** e
    fx = lerp(CX, px, min(1.0, e * 1.5))
    fy = lerp(CY, py, min(1.0, e * 1.5))
    out = A.transform((W, H), Image.AFFINE, (1 / k, 0, fx - CX / k, 0, 1 / k, fy - CY / k), resample=Image.BILINEAR)
    d = cbez(0.3, 0, 0.2, 1)(seg(t, at - 0.32, at + 0.22))
    if d > 0.001:
        R = d * 1350
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        dist = np.sqrt((xx - CX) ** 2 + (yy - CY) ** 2)
        fxg = (xx % 22) - 11 + 0.5
        fyg = (yy % 22) - 11 + 0.5
        dd = np.sqrt(fxg * fxg + fyg * fyg)
        a = np.clip(13 - dd, 0, 1) * np.clip(R - dist + 0.5, 0, 1)
        mask = Image.fromarray((a * 255).astype(np.uint8), 'L')
        out.paste(B, (0, 0), mask)
        if d < 0.97:
            dr = ImageDraw.Draw(out)
            dr.ellipse([CX - R, CY - R, CX + R, CY + R], outline=rgb(ACC), width=max(2, int(12 * (1 - d))))
    return out


# ---- 6 · shredder strips ----
def t_shred(A, B, t, at):
    N = 10
    sw = W / N
    out = B.copy()
    for i in range(N):
        st = at - 0.42 + rnd('vsh' + str(i)) * 0.18
        e = ei_cubic(seg(t, st, st + 0.40))
        x0 = int(round(i * sw)); x1 = int(round((i + 1) * sw))
        if e <= 0.001:
            out.paste(A.crop((x0, 0, x1, H)), (x0, 0))
            continue
        col = A.crop((x0, 0, x1, H)).convert('RGBA')
        dirn = 1 if i % 2 else -1
        res = affine_layer(col, W, H, (x0 + x1) / 2, H / 2, dx=0, dy=dirn * e * (H + 340), rot=dirn * e * 7, scale=1.0)
        out.paste(res, (0, 0), res)
    return out


# ---- 7 · ink bleed (organic blot reveal) ----
def t_bleed(A, B, t, at):
    e = cbez(0.55, 0, 0.35, 1)(seg(t, at - 0.45, at + 0.06))
    if e <= 0.001:
        return A
    cx, cy = CX, CY
    Rout = e * 1900
    band = max(0.0, 210.0 * (1 - e) + 26)
    def poly(R):
        pts = []
        n = 84
        for i in range(n):
            g = i / n * 2 * math.pi
            rr = R * (1 + 0.075 * math.sin(g * 7 + t * 4) + 0.05 * math.sin(g * 13 - t * 6) + (rnd('vbl%d' % i) - 0.5) * 0.08)
            pts.append((cx + math.cos(g) * rr, cy + math.sin(g) * rr))
        return pts
    m_out = Image.new('L', (W, H), 0); ImageDraw.Draw(m_out).polygon(poly(Rout), fill=255)
    Rin = Rout - band
    if Rin > 8:
        m_in = Image.new('L', (W, H), 0); ImageDraw.Draw(m_in).polygon(poly(Rin), fill=255)
    else:
        m_in = Image.new('L', (W, H), 0)
    ring = ImageChops.subtract(m_out, m_in)
    out = A.copy()
    if Rin > 8:
        out.paste(B, (0, 0), m_in)
    out.paste(Image.new('RGB', (W, H), rgb(INK)), (0, 0), ring)
    # thin crimson rim
    if Rin > 8:
        rim = ImageChops.subtract(m_in, Image.new('L', (W, H), 0)) if False else None
    return out


# ---- 8 · misregistration plate slide ----
def t_misreg(A, B, t, at):
    e = E_IO(seg(t, at - 0.46, at + 0.16))
    a = np.asarray(A)
    b = np.asarray(B)
    dx = int(round((1 - e) * 140))
    # A slides left, B slides right (they register at e=1)
    a2 = np.roll(a, -dx, axis=1) if dx else a
    b2 = np.roll(b, dx, axis=1) if dx else b
    split = int(round(W * (1 - e)))
    out = np.empty_like(a)
    out[:, :split] = b2[:, :split]
    out[:, split:] = a2[:, split:]
    im = Image.fromarray(out, 'RGB')
    d = ImageDraw.Draw(im)
    if 0 < split < W:
        d.rectangle([split - 7, 0, split + 7, H], fill=rgb(ACC))
    return im


TRANS = {
    'press': t_press, 'tear': t_tear, 'invert': t_invert, 'typemask': t_typemask,
    'dot': t_dot, 'shred': t_shred, 'bleed': t_bleed, 'misreg': t_misreg,
}
# (kind, pre-roll, post-roll, arg) for boundaries 1..19
TWIN = [
    ('press', 0.50, 0.15, None),
    ('tear', 0.50, 0.25, None),
    ('invert', 0.20, 0.20, None),
    ('typemask', 0.55, 0.30, ('چین', 'R', INK, 420)),
    ('dot', 0.58, 0.22, None),
    ('shred', 0.45, 0.25, None),
    ('bleed', 0.45, 0.15, None),
    ('invert', 0.20, 0.20, None),
    ('press', 0.50, 0.15, None),
    ('typemask', 0.55, 0.30, ('13%', 'L', PAPER, 420)),
    ('misreg', 0.46, 0.16, None),
    ('tear', 0.50, 0.25, None),
    ('press', 0.50, 0.15, None),
    ('invert', 0.20, 0.20, None),
    ('typemask', 0.55, 0.30, ('LLM', 'L', PAPER, 420)),
    ('bleed', 0.45, 0.15, None),
    ('dot', 0.58, 0.22, None),
    ('tear', 0.50, 0.25, None),
]
