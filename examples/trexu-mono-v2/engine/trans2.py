# -*- coding: utf-8 -*-
"""TREXU MONO v2.1 · paper & ink transitions (resolution-agnostic: W/H come from v2lib).
v2.1 fixes: typemask word lands on an EMPTY page first; misreg direction/wrap bug; slice without flicker;
run() carries every transition with a soft camera move. QA every build with tools/check_transitions.py."""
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


# ---- 3 · ink/paper slice (v2.1: no flicker, no random scatter, no invert flash) ----
# Seven horizontal bands of the next page slide in from alternating sides with a 50 ms stagger.
def t_invert(A, B, t, at):
    N = 7
    out = A.copy()
    for i in range(N):
        y0 = int(round(i * H / N)); y1 = int(round((i + 1) * H / N))
        st = at - 0.40 + i * 0.05
        e = cbez(0.65, 0, 0.35, 1)(seg(t, st, st + 0.45))
        if e <= 0:
            continue
        dirn = 1 if i % 2 else -1
        x = int(round(dirn * (1 - e) * W))
        out.paste(B.crop((0, y0, W, y1)), (x, y0))
        if 0 < e < 1:
            edge = x if dirn > 0 else x + W
            ImageDraw.Draw(out).rectangle([edge - 3, y0, edge + 3, y1], fill=rgb(INK))
    return out


# ---- 4 · giant type mask reveal (v2.1: word on an EMPTY page) ----
# Phase 1  at-0.95 → at-0.55 : the old page clears into one blank field (no old elements left)
# Phase 2  at-0.55 → at-0.30 : the word sits alone on the blank page, next world visible ONLY inside it
# Phase 3  at-0.40 → at+0.60 : the word travels to camera (in-out ease) until it fills the frame
TM_PRE, TM_POST = 1.00, 0.60


def t_typemask(A, B, t, at, arg):
    word, base, color, w0s = arg[:4]
    # blank page tone = the OPPOSITE of the incoming world, so the world inside the letters reads clearly
    if len(arg) > 4:
        field_hex = arg[4]
    else:
        lum = float(np.asarray(B.convert('L').resize((64, 36))).mean())
        field_hex = INK if lum > 128 else PAPER
    field = Image.new('RGB', (W, H), rgb(field_hex))
    base_sp = sprite(word, FA_BLACK if base == 'R' else EN_BLACK, w0s, color, base=base)
    w0, h0 = base_sp.size
    al = base_sp.split()[3]
    c = cbez(0.65, 0, 0.35, 1)(seg(t, at - TM_PRE, at - 0.50))          # clear old page (in-out, no pop)
    appear = cbez(0.65, 0, 0.35, 1)(seg(t, at - 0.75, at - 0.40))      # word lands on blank page
    grow = cbez(0.45, 0, 0.25, 1)(seg(t, at - 0.40, at + TM_POST))     # smooth travel to camera, soft landing
    # old page: gently recedes (scale 1 → 0.96) while it dissolves into the blank field
    Ash = affine_layer(A.convert('RGBA'), W, H, CX, CY, scale=lerp(1.0, 0.96, c)).convert('RGB')
    out = Image.blend(Ash, field, c)
    s = lerp(0.58, 0.70, appear) * (30.0 ** grow)          # exponential zoom = constant perceived speed
    mask = al.transform((W, H), Image.AFFINE, (1 / s, 0, w0 / 2 - CX / s, 0, 1 / s, h0 / 2 - CY / s), resample=Image.BILINEAR)
    if appear < 1:
        mask = mask.point(lambda v, a=appear: int(v * a))
    # hard ink offset shadow of the word while it is small (print feel), fades as it grows
    if grow < 0.35 and appear > 0:
        off = int(round(12 * s / 0.7))
        sh = Image.new('L', (W, H), 0); sh.paste(mask, (off, off))
        sh = ImageChops.subtract(sh, mask).point(lambda v, k=(1 - grow / 0.35): int(v * k))
        out.paste(Image.new('RGB', (W, H), rgb(ACC if field_hex == INK else INK)), (0, 0), sh)
    out.paste(B, (0, 0), mask)
    if grow > 0.60:   # last stretch: the leftover field between giant letters melts away, lands exactly on B
        out = Image.blend(out, B, cbez(0.65, 0, 0.35, 1)((grow - 0.60) / 0.40))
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


# ---- 8 · misregistration plate slide (v2.1: fixed direction, no wrap-around) ----
def _shift(a, dx):
    if dx == 0:
        return a
    o = np.empty_like(a)
    if dx > 0:
        o[:, dx:] = a[:, :-dx]; o[:, :dx] = a[:, :1]
    else:
        o[:, :dx] = a[:, -dx:]; o[:, dx:] = a[:, -1:]
    return o


def t_misreg(A, B, t, at):
    e = E_IO(seg(t, at - 0.60, at + 0.30))
    a = np.asarray(A); b = np.asarray(B)
    split = int(round(W * e))                       # B grows from the left edge, A leaves to the right
    a2 = _shift(a, int(round(e * 120)))             # outgoing plate drifts right
    b2 = _shift(b, -int(round((1 - e) * 120)))      # incoming plate registers from the left
    out = a2.copy()
    out[:, :split] = b2[:, :split]
    im = Image.fromarray(out, 'RGB')
    if 0 < split < W:
        ImageDraw.Draw(im).rectangle([split - 6, 0, split + 6, H], fill=rgb(ACC))
    return im


# ---- v2.1 · smooth runner: every transition is carried by a soft camera move ----
# Outgoing page eases forward (≤3 % push) during the pre-roll, incoming page settles from 103 % → 100 %
# during the post-roll, so nothing ever "snaps". Use run() from the composer, never TRANS[k] directly.
# Native windows each effect was drawn for; run() time-stretches an effect to the (longer) window in TWIN,
# so you slow a transition down by giving it a longer window — never by editing the effect.
NATIVE = {'press': (0.50, 0.15), 'tear': (0.50, 0.25), 'invert': (0.45, 0.40), 'typemask': (1.00, 0.60),
          'dot': (0.58, 0.22), 'shred': (0.45, 0.25), 'bleed': (0.45, 0.15), 'misreg': (0.60, 0.30)}
MIN_WINDOW = 0.80   # v2.1 rule: no scene-to-scene pass shorter than 0.8 s in total


def run(kind, A, B, t, at, pre, post, arg=None):
    ka = cbez(0.65, 0, 0.35, 1)(seg(t, at - pre, at))          # 0 → 1, stays 1 after the cut
    kb = cbez(0.22, 1, 0.36, 1)(seg(t, at, at + post))         # 0 before the cut, → 1 at the end
    A = affine_layer(A.convert('RGBA'), W, H, CX, CY, scale=1.0 + 0.03 * ka).convert('RGB')
    if kb < 1:
        B = affine_layer(B.convert('RGBA'), W, H, CX, CY, scale=1.03 - 0.03 * kb).convert('RGB')
    npre, npost = NATIVE[kind]
    tt = at + (t - at) * (npre / pre if t < at else npost / post)     # effect clock (scenes keep real time)
    fn = TRANS[kind]
    return fn(A, B, tt, at, arg) if kind == 'typemask' else fn(A, B, tt, at)


TRANS = {
    'press': t_press, 'tear': t_tear, 'invert': t_invert, 'typemask': t_typemask,
    'dot': t_dot, 'shred': t_shred, 'bleed': t_bleed, 'misreg': t_misreg,
}
# (kind, pre-roll, post-roll, arg) for boundaries 1..19
TWIN = [
    ('press', 0.80, 0.24, None),
    ('tear', 0.80, 0.40, None),
    ('invert', 0.72, 0.64, None),
    ('typemask', 1.00, 0.60, ('چین', 'R', INK, 420)),
    ('dot', 0.93, 0.35, None),
    ('shred', 0.72, 0.40, None),
    ('bleed', 0.72, 0.24, None),
    ('invert', 0.72, 0.64, None),
    ('press', 0.80, 0.24, None),
    ('typemask', 1.00, 0.60, ('13%', 'L', PAPER, 420)),
    ('misreg', 0.96, 0.48, None),
    ('tear', 0.80, 0.40, None),
    ('press', 0.80, 0.24, None),
    ('invert', 0.72, 0.64, None),
    ('typemask', 1.00, 0.60, ('LLM', 'L', PAPER, 420)),
    ('bleed', 0.72, 0.24, None),
    ('dot', 0.93, 0.35, None),
    ('tear', 0.80, 0.40, None),
]
