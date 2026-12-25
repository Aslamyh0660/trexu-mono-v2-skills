# -*- coding: utf-8 -*-
"""TREXU MONO v2 · shared toolkit on top of the mono-motion editorial library.
Adds: cv2 supersampled vector layers, real halftone dots, rich RTL text parts, odometer,
paper panels, stamp shots, and reusable 2D pictograms. NO 3D anywhere."""
import sys, os, math
sys.path.insert(0, '/workspace/work/mono-motion')
from lib import *
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFilter, ImageChops

# ---------- extended palette (same system, subtle greys) ----------
PAPER_D = '#E5E1D9'
GRAY = '#6B6660'
INK2 = '#1C1B19'
INK3 = '#2A2825'
WHITE = '#FFFFFF'
PAPER_HI = '#FAF8F4'

# ---------- motion language: Premium / Calm-Sharp ----------
E_IN = cbez(0.22, 1, 0.36, 1)
E_OUT = cbez(0.70, 0, 0.84, 0)
E_IO = cbez(0.65, 0, 0.35, 1)
E_POP = cbez(0.34, 1.56, 0.64, 1)   # small physical punch for stamps only

def p_in(t, t0, d=0.40):
    return E_IN(cl((t - t0) / d))

def p_out(t, t0, d=0.25):
    return E_OUT(cl((t - t0) / d))

def appear(t, t0, d=0.40, out=None, od=0.22):
    """0..1 presence with clean enter and optional exit."""
    a = E_IN(cl((t - t0) / d))
    if out is not None:
        a *= (1.0 - E_OUT(cl((t - out) / od)))
    return a

def sl(t, t0, d):
    """linear 0..1 segment eased with E_IN"""
    return E_IN(cl((t - t0) / d))

# ---------- caching ----------
_CC = {}
def cached(key, fn):
    if key not in _CC:
        _CC[key] = fn()
    return _CC[key]

# ---------- cv2 supersampled vector Layer ----------
class Layer:
    def __init__(self, w, h, ss=2):
        self.ss = ss
        self.w = w
        self.h = h
        self.a = np.zeros((h * ss, w * ss, 4), np.uint8)

    def _p(self, pt):
        return (int(round(pt[0] * self.ss)), int(round(pt[1] * self.ss)))

    def _col(self, col, alpha=255):
        c = rgb(col) if isinstance(col, str) else col
        return (int(c[0]), int(c[1]), int(c[2]), int(alpha))

    def poly(self, pts, col, alpha=255):
        P = np.array([self._p(p) for p in pts], np.int32)
        cv2.fillPoly(self.a, [P], self._col(col, alpha), lineType=cv2.LINE_AA)

    def line(self, p0, p1, col, th=6, alpha=255):
        cv2.line(self.a, self._p(p0), self._p(p1), self._col(col, alpha),
                 max(1, int(round(th * self.ss))), cv2.LINE_AA)

    def pline(self, pts, col, th=6, alpha=255):
        P = np.array([self._p(p) for p in pts], np.int32)
        cv2.polylines(self.a, [P], False, self._col(col, alpha), max(1, int(round(th * self.ss))), cv2.LINE_AA)

    def circle(self, c, r, col, th=0, alpha=255, fill=True):
        if fill:
            cv2.circle(self.a, self._p(c), int(r * self.ss), self._col(col, alpha), -1, cv2.LINE_AA)
        else:
            cv2.circle(self.a, self._p(c), int(r * self.ss), self._col(col, alpha), max(1, int(round(th * self.ss))), cv2.LINE_AA)

    def ellipse(self, c, rx, ry, col, th=0, alpha=255, fill=True, ang=0, a0=0, a1=360):
        if fill:
            cv2.ellipse(self.a, self._p(c), (int(rx * self.ss), int(ry * self.ss)), ang, 0, 360, self._col(col, alpha), -1, cv2.LINE_AA)
        else:
            cv2.ellipse(self.a, self._p(c), (int(rx * self.ss), int(ry * self.ss)), ang, a0, a1, self._col(col, alpha), max(1, int(round(th * self.ss))), cv2.LINE_AA)

    def arc(self, c, rx, ry, a0, a1, col, th=8, alpha=255, ang=0):
        cv2.ellipse(self.a, self._p(c), (int(rx * self.ss), int(ry * self.ss)), ang, a0, a1, self._col(col, alpha), max(1, int(round(th * self.ss))), cv2.LINE_AA)

    def rrect(self, x0, y0, x1, y1, r, col, th=0, alpha=255, fill=True):
        p0, p1 = self._p((x0, y0)), self._p((x1, y1))
        rr = int(r * self.ss)
        if fill:
            cv2.rectangle(self.a, p0, p1, self._col(col, alpha), -1, cv2.LINE_AA)
        else:
            cv2.rectangle(self.a, p0, p1, self._col(col, alpha), max(1, int(round(th * self.ss))), cv2.LINE_AA)

    def rect(self, x0, y0, x1, y1, col, alpha=255):
        cv2.rectangle(self.a, self._p((x0, y0)), self._p((x1, y1)), self._col(col, alpha), -1)

    def cov(self):
        """1x coverage mask float 0..1 from alpha."""
        m = cv2.resize(self.a[..., 3], (self.w, self.h), interpolation=cv2.INTER_AREA)
        return m.astype(np.float32) / 255.0

    def out(self, blur=0.0):
        a = self.a
        if self.ss != 1:
            a = cv2.resize(a, (self.w, self.h), interpolation=cv2.INTER_AREA)
        im = Image.fromarray(a, 'RGBA')
        if blur > 0:
            im = im.filter(ImageFilter.GaussianBlur(blur))
        return im


def halftone(cov, pitch=18.0, color=INK, angle=18.0, maxr=0.60, gamma=1.0, alpha=1.0):
    """True dot halftone: cov (h,w) 0..1 -> RGBA PIL."""
    h, w = cov.shape
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    a = math.radians(angle)
    c, s = math.cos(a), math.sin(a)
    u = (xx * c + yy * s) / pitch
    v = (-xx * s + yy * c) / pitch
    du = (u - np.floor(u) - 0.5) * pitch
    dv = (v - np.floor(v) - 0.5) * pitch
    d = np.sqrt(du * du + dv * dv)
    cvg = np.clip(cov, 0, 1)
    if gamma != 1.0:
        cvg = cvg ** gamma
    r = maxr * pitch * np.sqrt(cvg)
    al = np.clip(r - d + 0.65, 0, 1) * alpha
    col = rgb(color)
    out = np.zeros((h, w, 4), np.uint8)
    out[..., 0] = col[0]; out[..., 1] = col[1]; out[..., 2] = col[2]
    out[..., 3] = (al * 255).astype(np.uint8)
    return Image.fromarray(out, 'RGBA')


def dot_field(w, h, pitch=22.0, r=2.6, color=INK, alpha=1.0, angle=0.0, ox=0.0, oy=0.0):
    """Simple regular dot grid RGBA layer."""
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    a = math.radians(angle)
    c, s = math.cos(a), math.sin(a)
    u = (xx + ox) * c + (yy + oy) * s
    v = -(xx + ox) * s + (yy + oy) * c
    du = (u % pitch) - pitch / 2.0
    dv = (v % pitch) - pitch / 2.0
    d = np.sqrt(du * du + dv * dv)
    m = np.clip(r - d + 0.7, 0, 1) * alpha
    col = rgb(color)
    out = np.zeros((h, w, 4), np.uint8)
    out[..., 0] = col[0]; out[..., 1] = col[1]; out[..., 2] = col[2]
    out[..., 3] = (m * 255).astype(np.uint8)
    return Image.fromarray(out, 'RGBA')


# ---------- text helpers ----------
def is_fa(s):
    return any('\u0600' <= ch <= '\u06FF' for ch in s)

def sp_of(txt, fn, size, col):
    return sprite(txt, fn, int(size), col, base='R' if is_fa(txt) else 'L')

def parts_w(parts, gap=0.0):
    return sum(sp_of(p[0], p[1], p[2], p[3]).width for p in parts) + gap * max(0, len(parts) - 1)

def draw_parts(canvas, parts, x, y, align='r', alpha=1.0, dy=0.0, gap=0.0, scale=1.0):
    """Draw mixed RTL parts. First part sits at the right (logical order)."""
    total = parts_w(parts, gap) * scale
    if align == 'r': cx = x
    elif align == 'c': cx = x + total / 2.0
    else: cx = x + total
    for (txt, fn, size, col) in parts:
        sp = sp_of(txt, fn, size, col)
        w = sp.width * scale
        if alpha > 0.004:
            put(canvas, sp, cx, y + dy, align='r', alpha=alpha, scale=scale)
        cx -= w + gap * scale
    return total

def fit_parts(parts, maxw, scale=1.0, gap=0.0):
    w = parts_w(parts, gap) * scale
    if w <= maxw:
        return scale
    return scale * maxw / w


# ---------- compositing helpers ----------
def paste(img, lay, cx, cy, rot=0.0, scale=1.0, alpha=1.0, anchor='c'):
    """Paste RGBA layer with optional transform. anchor c | t (top-center at cy) | b | l | r"""
    if lay is None or alpha <= 0.004:
        return
    im = lay
    if abs(scale - 1.0) > 0.003:
        im = im.resize((max(1, int(round(im.width * scale))), max(1, int(round(im.height * scale)))), Image.BICUBIC if scale > 1 else Image.LANCZOS)
    if abs(rot) > 0.03:
        im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
    if alpha < 0.996:
        im = alpha_sprite(im, alpha)
        if im is None:
            return
    if anchor == 'c':
        px, py = cx - im.width / 2.0, cy - im.height / 2.0
    elif anchor == 't':
        px, py = cx - im.width / 2.0, cy
    elif anchor == 'b':
        px, py = cx - im.width / 2.0, cy - im.height
    elif anchor == 'l':
        px, py = cx, cy - im.height / 2.0
    elif anchor == 'r':
        px, py = cx - im.width, cy - im.height / 2.0
    else:
        px, py = cx, cy
    img.paste(im, (int(round(px)), int(round(py))), im)


def flat(img, cx, cy, w, h, fill, shadow=None, off=(10, 12), rot=0.0, scale=1.0, alpha=1.0, outline=None, ow=0):
    """Hard offset-shadow rectangle card (PIL-based, crisp, cached)."""
    key = ('fl', int(w), int(h), fill, shadow, off, outline, ow)
    lay = cached(key, lambda: _flat_layer(w, h, fill, shadow, off, outline, ow))
    paste(img, lay, cx, cy, rot=rot, scale=scale, alpha=alpha)


def _flat_layer(w, h, fill, shadow, off, outline, ow):
    pad = 2
    ox, oy = off if shadow else (0, 0)
    lay = Image.new('RGBA', (int(w + abs(ox) + pad * 2), int(h + abs(oy) + pad * 2)), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    if shadow:
        d.rectangle([pad + ox, pad + oy, pad + ox + w - 1, pad + oy + h - 1], fill=rgb(shadow) + (255,))
    d.rectangle([pad, pad, pad + w - 1, pad + h - 1], fill=rgb(fill) + (255,),
                outline=(rgb(outline) + (255,)) if outline else None, width=ow)
    return lay


def dashed_rect(img, box, color, width=6, dash=26, gap=18, phase=0.0):
    """Crisp dashed border drawn with PIL on RGB canvas."""
    x0, y0, x1, y1 = [int(v) for v in box]
    d = ImageDraw.Draw(img)
    c = rgb(color)
    def seg(p0, p1):
        L = math.hypot(p1[0] - p0[0], p1[1] - p0[1])
        n = int(L // (dash + gap)) + 1
        for i in range(n):
            a = phase + i * (dash + gap)
            b = min(L, a + dash)
            if a >= L: break
            k0, k1 = a / L, b / L
            d.line([(p0[0] + (p1[0] - p0[0]) * k0, p0[1] + (p1[1] - p0[1]) * k0),
                    (p0[0] + (p1[0] - p0[0]) * k1, p0[1] + (p1[1] - p0[1]) * k1)], fill=c, width=width)
    seg((x0, y0), (x1, y0)); seg((x1, y0), (x1, y1)); seg((x1, y1), (x0, y1)); seg((x0, y1), (x0, y0))


def grain_tile(seed='a', size=180):
    """Small tileable paper-fibre speckle for panels (keeps file sizes low: static, baked)."""
    def fn():
        rng = np.random.default_rng(abs(hash(seed)) % 9999)
        n = rng.random((size, size)).astype(np.float32)
        a = (np.clip((n - 0.80) * 5.0, 0, 1) * 26).astype(np.uint8)
        out = np.zeros((size, size, 4), np.uint8)
        out[..., 0] = 14; out[..., 1] = 14; out[..., 2] = 14
        out[..., 3] = a
        return Image.fromarray(out, 'RGBA')
    return cached(('grain', seed, size), fn)


def tile_paste(img, tile, box, alpha=1.0):
    x0, y0, x1, y1 = [int(v) for v in box]
    tw, th = tile.size
    for yy in range(y0, y1, th):
        for xx in range(x0, x1, tw):
            img.paste(tile, (xx, yy), alpha_sprite(tile, alpha) if alpha < 0.996 else tile)


# ---------- stamp (worn crimson rubber stamp, slams) ----------
def stamp_layer(lines, fontname=FA_BLACK, size=104, color=ACC, border=10, pad_x=44, pad_y=28, gap=6, rot=0.0):
    key = ('st2', tuple(lines), fontname, size, color, border, pad_x, pad_y, gap, rot)
    def fn():
        sp = stamp_sprite(list(lines), fontname, size, color, border=border, pad_x=pad_x, pad_y=pad_y, gap=gap)
        if abs(rot) > 0.05:
            sp = sp.rotate(rot, resample=Image.BICUBIC, expand=True)
        return sp
    return cached(key, fn)


def stamp_hit(img, lines, cx, cy, t, t0, rot=-7.0, size=104, fontname=FA_BLACK, color=ACC, shade=True, dur=0.13):
    """Rubber stamp slam: drops from 2.4x, settles with micro-punch. Returns hit time if landed."""
    if t < t0:
        return False
    e = E_POP(cl((t - t0) / dur))
    sc = lerp(2.35, 1.0, e)
    al = cl((t - t0) / 0.045)
    sp = stamp_layer(lines, fontname, size, color, rot=rot)
    # tiny paper-dust ring under stamp
    if shade and t - t0 < 0.30:
        k = (t - t0) / 0.30
        d = ImageDraw.Draw(img)
        rw = sp.width * 0.56 * (0.6 + 0.6 * k)
        rh = sp.height * 0.56 * (0.6 + 0.6 * k)
        c = mixc(rgb(color), (244, 242, 238), 0.55 * k + 0.3)
        d.ellipse([cx - rw, cy - rh + 10, cx + rw, cy + rh + 10], outline=c, width=max(1, int(6 * (1 - k))))
    paste(img, sp, cx, cy, rot=rot, scale=sc * 1.0, alpha=al)
    return True


# ---------- halftone pictograms (cached RGBA layers, ink or white) ----------
def _cov_shape(fn, w, h, ss=1):
    lay = Layer(w, h, ss)
    fn(lay)
    return lay.cov()


def torii_layer(color=INK, w=760, h=560, pitch=15.0):
    """Bold 2D Torii gate silhouette as true halftone print."""
    def fn():
        def draw(L):
            # pillars (slightly leaning in)
            L.poly([(170, 150), (236, 150), (252, 520), (196, 520)], color)
            L.poly([(524, 150), (590, 150), (564, 520), (508, 520)], color)
            # kasagi (top curved lintel)
            L.poly([(40, 92), (720, 70), (738, 118), (640, 138), (120, 154), (22, 136)], color)
            # shimaki (second beam)
            L.poly([(96, 178), (664, 160), (672, 196), (104, 214)], color)
            # nuki (tie beam)
            L.poly([(78, 280), (682, 268), (686, 304), (82, 316)], color)
            # gakuzuka (centre tablet)
            L.poly([(360, 160), (400, 158), (402, 282), (362, 284)], color)
            # base stones
            L.circle((222, 522), 34, color)
            L.circle((536, 522), 34, color)
        cov = _cov_shape(draw, w, h)
        return halftone(cov, pitch=pitch, color=color, angle=22, maxr=0.58, gamma=0.9)
    return cached(('torii', color, w, h, pitch), fn)


def robot_arm_layer(color=INK, w=700, h=600, pitch=0):
    """2D articulated industrial robot arm (line + solid hull), origin at base centre bottom."""
    def fn():
        def draw(L):
            bx, by = w * 0.32, h - 56
            # base pedestal
            L.poly([(bx - 96, by), (bx + 112, by), (bx + 86, by - 62), (bx - 70, by - 62)], color)
            L.rect(bx - 40, by - 116, bx + 56, by - 62, color)
            # shoulder joint
            L.circle((bx + 4, by - 132), 48, color)
            # lower arm up-right (thick boom)
            L.poly([(bx - 26, by - 152), (bx + 34, by - 168), (bx + 268, by - 380), (bx + 206, by - 424)], color)
            L.circle((bx + 236, by - 404), 42, color)
            # forearm down-right (thick)
            L.poly([(bx + 208, by - 428), (bx + 264, by - 380), (bx + 474, by - 232), (bx + 428, by - 190)], color)
            L.circle((bx + 452, by - 212), 36, color)
            # wrist block
            L.poly([(bx + 440, by - 236), (bx + 478, by - 192), (bx + 534, by - 232), (bx + 500, by - 276)], color)
            # gripper: two chunky jaws
            L.poly([(bx + 512, by - 276), (bx + 560, by - 318), (bx + 586, by - 292), (bx + 540, by - 250)], color)
            L.poly([(bx + 486, by - 246), (bx + 532, by - 204), (bx + 564, by - 230), (bx + 516, by - 272)], color)
            L.circle((bx + 540, by - 264), 14, PAPER_HI)
        cov = _cov_shape(draw, w, h)
        if pitch <= 0:
            lay = Layer(w, h, 2); draw(lay); return lay.out()
        return halftone(cov, pitch=pitch, color=color, angle=-18, maxr=0.55)
    return cached(('arm', color, w, h, pitch), fn)


def icon_layer(kind, size=150, color=INK, accent=ACC):
    """Small 2D bold pictograms for editorial rows / cards."""
    def fn():
        L = Layer(size, size, 2)
        s = size; c = color
        if kind == 'coin':
            L.circle((s * .5, s * .52), s * .38, c)
            L.circle((s * .5, s * .52), s * .26, PAPER_HI)
            L.rect(s * .46, s * .34, s * .54, s * .70, c)
            L.rect(s * .36, s * .48, s * .64, s * .56, c)
        elif kind == 'building':
            L.rect(s * .16, s * .30, s * .46, s * .86, c)
            L.rect(s * .52, s * .14, s * .84, s * .86, c)
            for i in range(3):
                L.rect(s * .22, s * .38 + i * s * .13, s * .40, s * .45 + i * s * .13, PAPER_HI)
                L.rect(s * .58, s * .22 + i * s * .16, s * .78, s * .30 + i * s * .16, PAPER_HI)
            L.rect(s * .08, s * .86, s * .92, s * .92, c)
        elif kind == 'network':
            pts = [(s * .5, s * .16), (s * .18, s * .46), (s * .82, s * .46), (s * .30, s * .80), (s * .70, s * .80)]
            for a in [0]:
                for i in range(len(pts)):
                    for j in range(i + 1, len(pts)):
                        L.line(pts[i], pts[j], c, th=s * .035)
            for p in pts:
                L.circle(p, s * .085, PAPER_HI); L.circle(p, s * .06, c)
            L.circle((s * .5, s * .16), s * .07, accent)
        elif kind == 'book':
            L.poly([(s * .10, s * .24), (s * .48, s * .32), (s * .48, s * .86), (s * .10, s * .78)], c)
            L.poly([(s * .52, s * .32), (s * .90, s * .24), (s * .90, s * .78), (s * .52, s * .86)], c)
            L.rect(s * .48, s * .32, s * .52, s * .86, PAPER_HI)
            for i in range(3):
                L.line((s * .18, s * .40 + i * s * .12), (s * .40, s * .44 + i * s * .12), PAPER_HI, th=s * .035)
                L.line((s * .60, s * .44 + i * s * .12), (s * .82, s * .40 + i * s * .12), PAPER_HI, th=s * .035)
        elif kind == 'article':
            L.rect(s * .18, s * .10, s * .82, s * .90, c)
            L.rect(s * .24, s * .18, s * .76, s * .32, PAPER_HI)
            for i in range(4):
                L.rect(s * .24, s * .40 + i * s * .11, s * .76 if i < 3 else s * .58, s * .46 + i * s * .11, PAPER_HI)
        elif kind == 'site':
            L.rect(s * .10, s * .16, s * .90, s * .84, c)
            L.rect(s * .16, s * .22, s * .84, s * .36, PAPER_HI)
            L.circle((s * .24, s * .29), s * .035, c)
            L.circle((s * .34, s * .29), s * .035, c)
            L.circle((s * .44, s * .29), s * .035, c)
            L.rect(s * .16, s * .44, s * .84, s * .78, PAPER_HI)
            L.poly([(s * .5, s * .50), (s * .68, s * .72), (s * .32, s * .72)], c)
        elif kind == 'code':
            L.rect(s * .08, s * .14, s * .92, s * .86, c)
            L.line((s * .36, s * .34), (s * .20, s * .50), PAPER_HI, th=s * .07)
            L.line((s * .20, s * .50), (s * .36, s * .66), PAPER_HI, th=s * .07)
            L.line((s * .64, s * .34), (s * .80, s * .50), PAPER_HI, th=s * .07)
            L.line((s * .80, s * .50), (s * .64, s * .66), PAPER_HI, th=s * .07)
            L.line((s * .56, s * .30), (s * .44, s * .70), accent, th=s * .06)
        elif kind == 'chat':
            L.rrect(s * .08, s * .14, s * .92, s * .70, s * .10, c)
            L.poly([(s * .28, s * .68), (s * .46, s * .68), (s * .26, s * .90)], c)
            for i in range(3):
                L.circle((s * .30 + i * s * .20, s * .42), s * .055, PAPER_HI)
        elif kind == 'chip':
            L.rect(s * .24, s * .24, s * .76, s * .76, c)
            L.rect(s * .36, s * .36, s * .64, s * .64, accent)
            for i in range(4):
                o = s * (.30 + i * .13)
                L.line((o, s * .10), (o, s * .24), c, th=s * .05)
                L.line((o, s * .76), (o, s * .90), c, th=s * .05)
                L.line((s * .10, o), (s * .24, o), c, th=s * .05)
                L.line((s * .76, o), (s * .90, o), c, th=s * .05)
        elif kind == 'train':
            L.poly([(s * .05, s * .56), (s * .62, s * .56), (s * .86, s * .44), (s * .95, s * .58), (s * .95, s * .72), (s * .05, s * .72)], c)
            L.rect(s * .12, s * .30, s * .76, s * .48, c)
            L.rect(s * .17, s * .35, s * .30, s * .44, PAPER_HI)
            L.rect(s * .34, s * .35, s * .47, s * .44, PAPER_HI)
            L.rect(s * .51, s * .35, s * .62, s * .44, PAPER_HI)
            L.circle((s * .24, s * .76), s * .07, c); L.circle((s * .74, s * .76), s * .07, c)
            L.line((s * .02, s * .86), (s * .98, s * .86), c, th=s * .035)
        elif kind == 'headphones':
            L.arc((s * .5, s * .52), s * .34, s * .34, 180, 360, c, th=s * .09)
            L.rect(s * .10, s * .48, s * .28, s * .80, c); L.rect(s * .72, s * .48, s * .90, s * .80, c)
            L.rect(s * .07, s * .58, s * .13, s * .70, accent)
        elif kind == 'robot':
            L.rrect(s * .16, s * .28, s * .84, s * .76, s * .10, c)
            L.circle((s * .36, s * .48), s * .07, PAPER_HI); L.circle((s * .64, s * .48), s * .07, PAPER_HI)
            L.circle((s * .36, s * .48), s * .035, accent); L.circle((s * .64, s * .48), s * .035, accent)
            L.rect(s * .30, s * .60, s * .70, s * .66, PAPER_HI)
            L.line((s * .5, s * .28), (s * .5, s * .12), c, th=s * .06); L.circle((s * .5, s * .11), s * .055, accent)
            L.rect(s * .10, s * .44, s * .16, s * .62, c); L.rect(s * .84, s * .44, s * .90, s * .62, c)
        elif kind == 'target':
            L.circle((s * .5, s * .5), s * .38, c, th=s * .06, fill=False)
            L.circle((s * .5, s * .5), s * .22, c, th=s * .06, fill=False)
            L.circle((s * .5, s * .5), s * .07, accent)
            for (a, b) in [((s * .5, s * .02), (s * .5, s * .22)), ((s * .5, s * .78), (s * .5, s * .98)),
                           ((s * .02, s * .5), (s * .22, s * .5)), ((s * .78, s * .5), (s * .98, s * .5))]:
                L.line(a, b, c, th=s * .06)
        elif kind == 'globe':
            L.circle((s * .5, s * .5), s * .40, c)
            L.ellipse((s * .5, s * .5), s * .17, s * .40, PAPER_HI, th=s * .045, fill=False)
            L.line((s * .10, s * .5), (s * .90, s * .5), PAPER_HI, th=s * .045)
            L.line((s * .16, s * .32), (s * .84, s * .32), PAPER_HI, th=s * .035)
            L.line((s * .16, s * .68), (s * .84, s * .68), PAPER_HI, th=s * .035)
        return L.out()
    return cached(('icon', kind, size, color, accent), fn)


# ---------- background builders ----------
def bg_paper(shade=PAPER, big_text=None, big_font=EN_BLACK, big_size=760, big_color='#EAE6DE',
             big_pos=(540, 1020), pitch=0, dot_col=None, dot_r=2.2):
    key = ('bgp', shade, big_text, big_font, big_size, big_color, big_pos, pitch, dot_col, dot_r)
    def fn():
        im = Image.new('RGB', (W, H), rgb(shade))
        if pitch > 0:
            df = dot_field(W, H, pitch=pitch, r=dot_r, color=dot_col or '#DCD7CD', alpha=1.0)
            im.paste(df, (0, 0), df)
        if big_text:
            sp = sprite(big_text, big_font, big_size, big_color, base='R' if is_fa(big_text) else 'L')
            paste(im, sp, big_pos[0], big_pos[1])
        return im
    return cached(key, fn).copy()


def bg_ink(shade=INK, pitch=56, dot_col='#1B1A18', dot_r=2.2, big_text=None, big_font=EN_BLACK, big_size=720,
           big_color='#161614', big_pos=(540, 1020)):
    key = ('bgi', shade, pitch, dot_col, dot_r, big_text, big_font, big_size, big_color, big_pos)
    def fn():
        im = Image.new('RGB', (W, H), rgb(shade))
        if pitch > 0:
            df = dot_field(W, H, pitch=pitch, r=dot_r, color=dot_col, alpha=1.0, angle=0)
            im.paste(df, (0, 0), df)
        if big_text:
            sp = sprite(big_text, big_font, big_size, big_color, base='R' if is_fa(big_text) else 'L')
            paste(im, sp, big_pos[0], big_pos[1])
        return im
    return cached(key, fn).copy()


# ---------- misc drawing ----------
def hairline(img, x0, y0, x1, y1, color=INK, w=3):
    ImageDraw.Draw(img).line([(int(x0), int(y0)), (int(x1), int(y1))], fill=rgb(color), width=int(w))

def tag(img, s, x, y, color=GRAY, size=30, align='l', alpha=1.0, tracking=0):
    """Small tracked mono/latin tag line."""
    if tracking:
        s = (' ' * 0).join(list(s)) if tracking > 0 else s
    txt = ' '.join(list(s)) if tracking else s
    text(img, txt, MONO_BOLD, size, color, x, y, align={'l': 'l', 'r': 'r', 'c': 'center'}[align], base='L', alpha=alpha)

def mark_slash(img, p0, p1, frac, color=ACC, wmax=28, seed='sl'):
    draw_brush_stroke(img, p0, p1, frac, color=color, wmax=wmax, seed=seed)

def arc_ticks(img, cx, cy, r, n, color=GRAY, w=4, lmin=12, lmax=24, a0=180, a1=360, alpha=1.0):
    d = ImageDraw.Draw(img)
    for i in range(n + 1):
        a = math.radians(a0 + (a1 - a0) * i / n)
        l = lmax if i % 5 == 0 else lmin
        x0, y0 = cx + math.cos(a) * (r - l), cy + math.sin(a) * (r - l)
        x1, y1 = cx + math.cos(a) * r, cy + math.sin(a) * r
        d.line([(x0, y0), (x1, y1)], fill=rgb(color), width=w if i % 5 == 0 else max(2, w - 2))


# ---------- shared scene helpers ----------
def header_tag(img, s, t, t0, color=INK, bgcol=PAPER, x=84, y=150, size=27):
    """Editorial header: crimson square + tracked mono tag + hairline rule. Enters with 0.35s ease."""
    a = p_in(t, t0, 0.35)
    if a <= 0.004:
        return
    dy = (1 - a) * -10
    d = ImageDraw.Draw(img)
    d.rectangle([x, int(y + dy + 6), x + 13, int(y + dy + 19)], fill=rgb(ACC))
    txt = ' '.join(list(s))
    text(img, txt, MONO_BOLD, size, color, x + 30, y + dy + 12, align='l', base='L', alpha=a)
    hairline(img, x, int(y + dy + 44), W - x, int(y + dy + 44), mixc(color, bgcol, 0.72), 2)


def headline(img, parts, x, y, t, t0, align='c', gap=12.0, dur=0.42, rise=52.0, alpha_mul=2.6, out=None, od=0.22):
    """Slide-up headline entry."""
    a = appear(t, t0, dur, out, od)
    if a <= 0.004:
        return 0.0
    dy = (1 - a) * rise
    return draw_parts(img, parts, x, y + dy, align=align, alpha=min(1.0, a * alpha_mul), gap=gap)


def big_num(img, s, x, y, size=220, color=INK, t=None, t0=None, align='c', alpha=1.0, scale=1.0, fontname=EN_BLACK):
    sp = sprite(s, fontname, size, color, base='L')
    a = alpha
    sc = scale
    if t is not None and t0 is not None:
        e = p_in(t, t0, 0.36)
        if e <= 0.004:
            return
        a *= min(1.0, e * 2.4)
        sc *= lerp(1.28, 1.0, e)
    put(img, sp, x, y, align=align, alpha=a, scale=sc)


def check_mark(lay_canvas, cx, cy, s, color=ACC, frac=1.0, th=None):
    """Crimson tick drawn on RGB canvas via PIL lines (frac 0..1 reveals)."""
    if frac <= 0:
        return
    pts = [(cx - s * 0.50, cy + s * 0.02), (cx - s * 0.12, cy + s * 0.40), (cx + s * 0.55, cy - s * 0.36)]
    d = ImageDraw.Draw(lay_canvas)
    w = th or max(4, int(s * 0.18))
    def seg(p0, p1, f):
        if f <= 0: return
        d.line([p0, (p0[0] + (p1[0] - p0[0]) * f, p0[1] + (p1[1] - p0[1]) * f)], fill=rgb(color), width=w)
    if frac <= 0.45:
        seg(pts[0], pts[1], frac / 0.45)
    else:
        seg(pts[0], pts[1], 1.0)
        seg(pts[1], pts[2], (frac - 0.45) / 0.55)


def x_mark(img, cx, cy, s, color=ACC, frac=1.0, th=None):
    if frac <= 0:
        return
    d = ImageDraw.Draw(img)
    w = th or max(5, int(s * 0.16))
    half = s * 0.42
    f1 = cl(frac / 0.5); f2 = cl((frac - 0.5) / 0.5)
    d.line([(cx - half, cy - half), (cx - half + 2 * half * f1, cy - half + 2 * half * f1)], fill=rgb(color), width=w)
    if f2 > 0:
        d.line([(cx + half, cy - half), (cx + half - 2 * half * f2, cy - half + 2 * half * f2)], fill=rgb(color), width=w)


def odo_panel(V, target_int, tenths=True, size=300, color=WHITE, dot_col=WHITE, b_col=ACC, prefix=None, prefix_col=ACC, prefix_size=None):
    """Rolling odometer layer for value V (float). Returns RGBA image."""
    f = font(EN_BLACK, size)
    bb = f.getbbox('0')
    ch_ = bb[3] - bb[1] + 30
    dsp = str(target_int)
    nd = len(dsp)
    dw = int(max(f.getlength(str(d)) for d in range(10))) + 10
    dot_w = int(f.getlength('.')) + 14 if tenths else 0
    bw = int(f.getlength('B')) + 18 if b_col else 0
    pw = int(font(EN_BLACK, prefix_size or int(size * 0.62)).getlength(prefix)) + 10 if prefix else 0
    total = pw + nd * dw + dot_w + (dw if tenths else 0) + bw + 30
    lay = Image.new('RGBA', (total, ch_), (0, 0, 0, 0))
    def wheel(pos, x0, col):
        b = int(math.floor(pos)) % 10
        frac = pos - math.floor(pos)
        roll = frac
        sp = sprite(str(b), EN_BLACK, size, col, base='L')
        sp2 = sprite(str((b + 1) % 10), EN_BLACK, size, col, base='L')
        dx = x0 + (dw - sp.width) // 2
        y0 = (ch_ - sp.height) // 2
        oy = -roll * ch_
        lay.paste(sp, (dx, int(round(y0 + oy))), sp)
        if roll > 0.01:
            lay.paste(sp2, (dx, int(round(y0 + oy + ch_))), sp2)
    x = pw
    if prefix:
        sp = sprite(prefix, EN_BLACK, prefix_size or int(size * 0.62), prefix_col, base='L')
        lay.paste(sp, (int(size * 0.06), (ch_ - sp.height) // 2 + int(size * 0.16)), sp)
    # integer wheels from most significant to ones
    for i in range(nd):
        k = nd - 1 - i           # power index: ones=0
        pos = V / (10 ** k)
        b = int(math.floor(pos)) % 10
        frac = pos - math.floor(pos)
        roll = cl((frac - 0.90) / 0.10)
        sp = sprite(str(b), EN_BLACK, size, color, base='L')
        sp2 = sprite(str((b + 1) % 10), EN_BLACK, size, color, base='L')
        dx = x + (dw - sp.width) // 2
        y0 = (ch_ - sp.height) // 2
        oy = -roll * ch_
        lay.paste(sp, (dx, int(round(y0 + oy))), sp)
        if roll > 0.01:
            lay.paste(sp2, (dx, int(round(y0 + oy + ch_))), sp2)
        x += dw
    if tenths:
        spdot = sprite('.', EN_BLACK, size, color, base='L')
        lay.paste(spdot, (x + (dot_w - spdot.width) // 2, (ch_ - spdot.height) // 2 + int(size * 0.12)), spdot)
        x += dot_w
        pos = V * 10.0
        b = int(math.floor(pos)) % 10
        frac = pos - math.floor(pos)
        sp = sprite(str(b), EN_BLACK, size, dot_col, base='L')
        sp2 = sprite(str((b + 1) % 10), EN_BLACK, size, dot_col, base='L')
        dx = x + (dw - sp.width) // 2
        y0 = (ch_ - sp.height) // 2
        lay.paste(sp, (dx, int(round(y0 - frac * ch_))), sp)
        if frac > 0.01:
            lay.paste(sp2, (dx, int(round(y0 - frac * ch_ + ch_))), sp2)
        x += dw
    if b_col:
        spB = sprite('B', EN_BLACK, size, b_col, base='L')
        lay.paste(spB, (x + (bw - spB.width) // 2, (ch_ - spB.height) // 2), spB)
    return lay


def polyline_progress(d, pts, frac, color, width):
    """Draw a polyline revealed up to frac (0..1) on a PIL ImageDraw."""
    if frac <= 0:
        return
    segs = []
    total = 0.0
    for i in range(len(pts) - 1):
        l = math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1])
        segs.append(l); total += l
    want = total * cl(frac)
    acc = 0.0
    c = rgb(color)
    for i, l in enumerate(segs):
        if acc + l <= want:
            d.line([pts[i], pts[i + 1]], fill=c, width=width)
            acc += l
        else:
            k = (want - acc) / l if l > 0 else 0
            if k > 0:
                px = pts[i][0] + (pts[i + 1][0] - pts[i][0]) * k
                py = pts[i][1] + (pts[i + 1][1] - pts[i][1]) * k
                d.line([pts[i], (px, py)], fill=c, width=width)
            break
