# -*- coding: utf-8 -*-
"""TREXU MONO v2 · scenes 01–10 (vertical 1080x1920, 2D editorial print-motion)."""
import sys, math
sys.path.insert(0, '/workspace/work/trexu-mono-v2')
from v2lib import *


# ================================================================ 01 · 0.00–4.42  HOOK · ژاپن
def s01(t):
    img = bg_paper(big_text='JAPAN', big_font=EN_BLACK, big_size=430, big_color='#ECE8E0',
                   big_pos=(540, 1590), pitch=26, dot_col='#E3DED4', dot_r=2.0)
    header_tag(img, 'UNIT 01 · ROBOT NATION', t, -0.40)
    # crimson sun disc (flat, crisp)
    disc = cached('sun', lambda: (lambda L: (L.circle((270, 270), 208, ACC), L.out())[1])(Layer(540, 540, 1)))
    e = p_in(t, -0.18, 0.45)
    if e > 0.004:
        paste(img, disc, 540, 690, scale=lerp(0.55, 1.0, e), alpha=min(1, e * 3))
    # halftone torii gate
    tr = torii_layer(INK, 760, 560, 15)
    e2 = p_in(t, -0.22, 0.5)
    if e2 > 0.004:
        paste(img, tr, 540, 1020 + (1 - e2) * 70, alpha=min(1, e2 * 2.6))
    # dotted baseline under the gate
    if e2 > 0.5:
        df = cached('b1line', lambda: dot_field(820, 14, pitch=18, r=3.2, color=INK, alpha=0.9))
        paste(img, df, 540, 1312, alpha=cl((e2 - 0.5) * 2))
    # giant title
    e3 = p_in(t, -0.26, 0.34)
    if e3 > 0.004:
        text(img, 'ژاپن', FA_BLACK, 224, INK, 540, 380 + (1 - e3) * 64, align='center', alpha=min(1, e3 * 3), scale=lerp(1.07, 1.0, e3))
    # subtitle + marker underline (2.10 «رباتهای» ... 3.14 «دنیا»)
    sub = [('ربات‌های صنعتی دنیا', FA_BLACK, 86, INK)]
    wsub = headline(img, sub, 540, 1432, t, 2.08, align='c', dur=0.42)
    if t >= 2.62:
        fr = E_IN(cl((t - 2.62) / 0.62))
        hw = wsub * 0.5
        draw_brush_stroke(img, (540 + hw + 14, 1502), (540 - hw - 14, 1492), fr, color=ACC, wmax=26, seed='b1u')
    # stamp «می‌سازد!» on «میسازه» (3.86)
    stamp_hit(img, ['می‌سازد!'], 742, 1578, t, 3.86, rot=-7, size=92)
    # gentle push-in
    zoom = 1 + 0.022 * E_IO(cl(t / 4.42))
    img = camera(img, t, [0.34, 3.90], amp=9, zoom=zoom)
    return finish(img, t, grain=3.4, fiber=0.026)


# ================================================================ 02 · 4.42–8.66  تویوتا · سونی
def s02(t):
    img = bg_paper(PAPER_D, pitch=24, dot_col='#DAD5CB', dot_r=2.2)
    header_tag(img, 'UNIT 02 · TOYOTA / SONY', t, 4.50, bgcol=PAPER_D)
    # two slamming name cards
    for i, (nm, mono, t0, rot) in enumerate([('تویوتا', 'TOYOTA · 1937', 4.72, -1.6), ('سونی', 'SONY · 1946', 5.34, 1.2)]):
        cy = 470 + i * 300
        e = p_in(t, t0, 0.30)
        if e <= 0.004:
            continue
        sc = lerp(1.16, 1.0, e)
        a = min(1, e * 3.2)
        flat(img, 540, cy, 880, 250, WHITE, shadow=INK, off=(12, 14), rot=rot, scale=sc, alpha=a)
        if e > 0.25:
            aa = cl((e - 0.25) / 0.5)
            text(img, nm, FA_BLACK, 152, INK, 952, cy + 4, align='r', alpha=aa)
            text(img, mono, MONO_BOLD, 30, GRAY, 104, cy - 78, align='l', base='L', alpha=aa)
            # small crimson index chip
            ImageDraw.Draw(img).rectangle([104, cy + 52, 104 + 54, cy + 52 + 14], fill=rgb(ACC) if i == 0 else rgb(INK))
    # robot arm (halftone) enters 5.76
    arm = robot_arm_layer(INK, 700, 600, pitch=13)
    e = p_in(t, 5.74, 0.55)
    if e > 0.004:
        paste(img, arm, 330, 1310 + (1 - e) * 40, scale=0.70, alpha=min(1, e * 2.5))
    # clock / metronome dial (crimson second hand ticks each second)
    dial = cached('b2dial', lambda: _b2_dial())
    e = p_in(t, 6.05, 0.45)
    if e > 0.004:
        paste(img, dial, 800, 1130, scale=lerp(0.8, 1.0, e), alpha=min(1, e * 2.5))
        if e > 0.6:
            ang = (t - 6.38) * 360.0 * 0.55 if t >= 6.38 else 0.0
            rr = 118
            th = math.radians(ang - 90)
            cx, cy = 800, 1130
            ImageDraw.Draw(img).line([(cx, cy), (cx + math.cos(th) * rr, cy + math.sin(th) * rr)], fill=rgb(ACC), width=7)
            ImageDraw.Draw(img).ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=rgb(ACC))
    # caption + underline
    w = headline(img, [('با ثانیه تنظیم می‌شن', FA_BLACK, 76, INK)], 540, 1600, t, 7.00, align='c', dur=0.4)
    if t >= 7.52:
        fr = E_IN(cl((t - 7.52) / 0.45))
        draw_brush_stroke(img, (540 + w * 0.5 + 10, 1668), (540 - w * 0.5 - 10, 1658), fr, color=ACC, wmax=22, seed='b2u')
    img = camera(img, t, [4.78, 5.40, 6.36], amp=8)
    return finish(img, t, grain=3.4, fiber=0.026)


def _b2_dial():
    L = Layer(360, 360, 2)
    c = (180, 180)
    L.circle(c, 150, WHITE)
    L.circle(c, 152, INK, th=10, fill=False)
    for i in range(12):
        a = math.radians(i * 30)
        r0, r1 = (118, 140) if i % 3 == 0 else (128, 140)
        L.line((c[0] + math.cos(a) * r0, c[1] + math.sin(a) * r0),
               (c[0] + math.cos(a) * r1, c[1] + math.sin(a) * r1), INK, th=8 if i % 3 == 0 else 5)
    L.line(c, (c[0] + 74, c[1] - 66), INK, th=11)
    L.circle(c, 14, INK)
    return L.out()


# ================================================================ 03 · 8.66–14.82  فهرست مدل‌ها · ژاپن نیست
def s03(t):
    img = bg_paper(PAPER, pitch=30, dot_col='#E6E1D8', dot_r=1.8)
    header_tag(img, 'UNIT 03 · THE LIST', t, 8.76)
    headline(img, [('بهترین مدل‌های', FA_BLACK, 94, INK)], 540, 300, t, 9.60, align='c', dur=0.42)
    w2 = headline(img, [('هوش مصنوعیِ دنیا', FA_BLACK, 94, INK)], 540, 418, t, 10.66, align='c', dur=0.42)
    if t >= 11.06:
        fr = E_IN(cl((t - 11.06) / 0.5))
        draw_brush_stroke(img, (540 + w2 * 0.5, 478), (540 - w2 * 0.5, 470), fr, color=ACC, wmax=18, seed='b3u')
    # table card
    cx, cy = 540, 962
    e = p_in(t, 9.10, 0.45)
    if e > 0.004:
        sc = lerp(0.94, 1.0, e)
        flat(img, cx, cy + (1 - e) * 40, 940, 880, WHITE, shadow=INK, off=(12, 16), rot=-0.5, scale=sc, alpha=min(1, e * 2.6))
    if e > 0.5:
        # header bar
        x0, y0, x1 = 70, 560, 1010
        ImageDraw.Draw(img).rectangle([x0 + 14, 560, x1 - 14, 560 + 76], fill=rgb(INK))
        text(img, 'TOP MODELS · 2026', MONO_BOLD, 30, WHITE, x0 + 40, 598, align='l', base='L')
        text(img, 'رتبه‌بندی', FA_BOLD, 38, WHITE, x1 - 40, 600, align='r')
        rows = [('ChatGPT', 'OPENAI', 'US', 9.94), ('Gemini', 'GOOGLE', 'US', 10.30),
                ('Claude', 'ANTHROPIC', 'US', 10.66), ('Qwen', 'ALIBABA', 'CN', 11.02)]
        for i, (nm, org, cc, t0) in enumerate(rows):
            er = p_in(t, t0, 0.30)
            if er <= 0.004:
                continue
            ry = 636 + 76 + i * 132
            aa = min(1, er * 3)
            dx = (1 - er) * 46
            text(img, '0%d' % (i + 1), MONO_BOLD, 34, GRAY, 116 + dx, ry + 66, align='l', base='L', alpha=aa)
            text(img, nm, EN_BLACK, 78, INK, 190 + dx, ry + 62, align='l', base='L', alpha=aa)
            # country chip
            colr = ACC if cc == 'US' else INK
            flat(img, 900 + dx, ry + 66, 116, 58, WHITE, outline=colr, ow=5, alpha=aa)
            text(img, cc, MONO_BOLD, 30, colr, 900 + dx, ry + 66, align='center', base='L', alpha=aa)
            hairline(img, 104, ry + 130, 976, ry + 130, '#DDD8CF', 2)
        # Japan row — dashed, missing (12.52 «اسم ژاپن»)
        ej = p_in(t, 12.52, 0.32)
        if ej > 0.004:
            ry = 636 + 76 + 4 * 132 - 6
            aa = min(1, ej * 3)
            dy = (1 - ej) * 30
            # paper knock-out to hide behind
            ImageDraw.Draw(img).rectangle([92, ry + 8, 988, ry + 134], fill=rgb(PAPER_HI))
            tmp = Image.new('RGBA', (900, 140), (0, 0, 0, 0))
            hsl = cached('b3dash', lambda: _dash_png(900, 140, GRAY, 6, 24, 16))
            paste(img, hsl, 540, ry + 72 + dy, alpha=aa)
            text(img, 'ژاپن', FA_BLACK, 76, INK, 944, ry + 66 + dy, align='r', alpha=aa)
            text(img, '—', EN_BLACK, 90, ACC, 240, ry + 58 + dy, align='l', base='L', alpha=aa)
            text(img, 'NOT IN THE RANKING', MONO_MED, 22, GRAY, 240, ry + 110 + dy, align='l', base='L', alpha=aa * 0.95)
            stamp_hit(img, ['نیست!'], 470, ry + 70 + dy, t, 13.62, rot=-8, size=68, shade=False, dur=0.11)
    headline(img, [('اسمِ ', FA_BLACK, 66, INK), ('ژاپن', FA_BLACK, 66, INK), (' تقریباً ', FA_BLACK, 66, INK), ('هیچ جایی نیست', FA_BLACK, 66, ACC)], 540, 1490, t, 13.04, align='c', dur=0.4)
    img = camera(img, t, [9.14, 12.56, 13.66], amp=8)
    return finish(img, t, grain=3.4, fiber=0.026)


def _dash_png(w, h, col, width, dash, gap):
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = rgb(col)
    def seg(p0, p1):
        L = math.hypot(p1[0] - p0[0], p1[1] - p0[1]); n = int(L // (dash + gap)) + 1
        for i in range(n):
            a = i * (dash + gap); b = min(L, a + dash)
            if a >= L: break
            k0, k1 = a / L, b / L
            d.line([(p0[0] + (p1[0] - p0[0]) * k0, p0[1] + (p1[1] - p0[1]) * k0),
                    (p0[0] + (p1[0] - p0[0]) * k1, p0[1] + (p1[1] - p0[1]) * k1)], fill=c, width=width)
    seg((3, 3), (w - 4, 3)); seg((w - 4, 3), (w - 4, h - 4)); seg((w - 4, h - 4), (3, h - 4)); seg((3, h - 4), (3, 3))
    return im


# ================================================================ 04 · 14.82–19.94  سه غول آمریکایی (INK)
def s04(t):
    img = bg_ink(INK, pitch=54, dot_col='#1B1A18', dot_r=2.2, big_text='USA', big_size=640, big_color='#151513', big_pos=(540, 1660))
    header_tag(img, 'UNIT 04 · AMERICAN MODELS', t, 14.90, color='#A9A6A0', bgcol=INK)
    cards = [('ChatGPT', 'OPENAI · 2022', '01', 15.00, -1.4), ('Gemini', 'GOOGLE · 2023', '02', 16.58, 1.1), ('Claude', 'ANTHROPIC · 2023', '03', 18.22, -1.0)]
    for i, (nm, org, idx, t0, rot) in enumerate(cards):
        cy = 470 + i * 345
        e = p_in(t, t0, 0.32)
        if e <= 0.004:
            continue
        sc = lerp(1.14, 1.0, e); a = min(1, e * 3.2)
        flat(img, 540, cy + (1 - e) * 36, 900, 300, PAPER, shadow='#000000', off=(14, 16), rot=rot, scale=sc, alpha=a)
        if e > 0.3:
            aa = cl((e - 0.3) / 0.45)
            text(img, 'MODEL ' + idx, MONO_BOLD, 28, GRAY, 122, cy - 96, align='l', base='L', alpha=aa)
            text(img, 'UNITED STATES', MONO_BOLD, 28, ACC, 958, cy - 96, align='r', base='L', alpha=aa)
            text(img, nm, EN_BLACK, 132, INK, 116, cy + 18, align='l', base='L', alpha=aa)
            text(img, org, MONO_MED, 30, GRAY, 120, cy + 104, align='l', base='L', alpha=aa)
            text(img, 'آمریکایی', FA_BLACK, 44, ACC, 958, cy + 98, align='r', alpha=aa)
            # crimson bar grows under name
            bw = 330 * cl((e - 0.35) / 0.5)
            if bw > 0:
                ImageDraw.Draw(img).rectangle([120, cy + 66, 120 + bw, cy + 74], fill=rgb(ACC) if i != 1 else rgb(INK))
    img = camera(img, t, [15.02, 16.60, 18.24], amp=8)
    return finish(img, t, grain=3.4, fiber=0.020)


# ================================================================ 05 · 19.94–25.18  چین + هر چند ماه یکی (INK)
def s05(t):
    img = bg_ink(INK, pitch=54, dot_col='#1B1A18', dot_r=2.2, big_text='CHINA', big_size=560, big_color='#151513', big_pos=(540, 1700))
    header_tag(img, 'UNIT 04 · CHINA JOINS', t, 19.98, color='#A9A6A0', bgcol=INK)
    # China card
    e = p_in(t, 19.98, 0.32)
    if e > 0.004:
        sc = lerp(1.14, 1.0, e); a = min(1, e * 3.2)
        flat(img, 540, 350 + (1 - e) * 30, 920, 220, PAPER, shadow='#000000', off=(14, 16), rot=0.8, scale=sc, alpha=a)
        if e > 0.3:
            aa = cl((e - 0.3) / 0.45)
            text(img, 'چین', FA_BLACK, 126, INK, 962, 348, align='r', alpha=aa)
            text(img, 'QWEN · DEEPSEEK · KIMI', MONO_BOLD, 29, GRAY, 120, 310, align='l', base='L', alpha=aa)
            text(img, 'مدل‌های خودش رو داره', FA_BOLD, 44, ACC, 120, 388, align='l', alpha=aa)
    # month grid 4x6 ; every tile = one release month
    gx0, gy0, tw, th, gp = 130, 520, 196, 86, 13
    d = ImageDraw.Draw(img)
    for i in range(24):
        r, c = divmod(i, 4)
        x = gx0 + (3 - c) * (tw + gp)      # fill from right (RTL reading)
        y = gy0 + r * (th + gp)
        t0 = 21.48 + i * 0.105
        if t < t0:
            d.rectangle([x, y, x + tw, y + th], outline=rgb('#35332F'), width=3)
            text(img, 'M%02d' % (i + 1), MONO_MED, 22, '#43403B', x + tw - 14, y + th // 2, align='r', base='L')
        else:
            ek = E_IN(cl((t - t0) / 0.18))
            flat(img, x + tw / 2, y + th / 2, tw, th, PAPER, shadow='#000000', off=(4, 5), scale=lerp(1.15, 1.0, ek))
            text(img, 'M%02d' % (i + 1), MONO_BOLD, 22, INK, x + 14, y + th // 2, align='l', base='L')
            # crimson tick
            px = x + tw - 44; py = y + th // 2
            d.line([(px - 16, py + 2), (px - 4, py + 14), (px + 20, py - 16)], fill=rgb(ACC), width=7)
    # captions
    headline(img, [('هر چند ماه، یکی', FA_BLACK, 74, PAPER)], 540, 1205, t, 21.44, align='c', dur=0.4)
    w = 0
    if t >= 23.44:
        e3 = p_in(t, 23.44, 0.42)
        parts = [('دنیا رو', FA_BLACK, 88, PAPER), ('غافلگیر', FA_BLACK, 88, ACC), ('می‌کنه', FA_BLACK, 88, PAPER)]
        w = draw_parts(img, parts, 540, 1320 + (1 - e3) * 50, align='c', alpha=min(1, e3 * 2.6), gap=16)
    if t >= 23.98:
        # crimson brush underline under the whole phrase
        fr = E_IN(cl((t - 23.98) / 0.45))
        draw_brush_stroke(img, (540 + 420, 1392), (540 - 420, 1382), fr, color=ACC, wmax=16, seed='b5u')
    # pulsing shockwave ring behind text at 24.0
    if t >= 23.98:
        ph = ((t - 23.98) * 1.5) % 1.0
        rr = 100 + 200 * ph
        ImageDraw.Draw(img).ellipse([540 - rr, 1325 - rr * 0.52, 540 + rr, 1325 + rr * 0.52],
                                    outline=mixc(ACC, INK, 0.35 + 0.6 * ph), width=max(1, int(8 * (1 - ph))))
    img = camera(img, t, [20.0, 23.5], amp=8)
    return finish(img, t, grain=3.4, fiber=0.020)


# ================================================================ 06 · 25.18–30.34  تاریخ فناوری ژاپن (PAPER)
def s06(t):
    img = bg_paper(PAPER, big_text='JAPAN', big_font=EN_BLACK, big_size=430, big_color='#EFEBE3', big_pos=(540, 1700), pitch=28, dot_col='#E5E0D6', dot_r=1.9)
    header_tag(img, 'UNIT 05 · THE PARADOX', t, 25.26)
    w = headline(img, [('دهه‌ها، نمادِ فناوری', FA_BLACK, 92, INK)], 540, 300, t, 26.92, align='c', dur=0.42)
    if t >= 28.30:
        fr = E_IN(cl((t - 28.30) / 0.5))
        draw_brush_stroke(img, (540 + w * 0.48, 360), (540 - w * 0.48, 352), fr, color=ACC, wmax=18, seed='b6u')
    cells = [('train', '1964', 'قطار گلوله‌ای'), ('headphones', '1979', 'واکمن سونی'),
             ('robot', '2000', 'ربات آسیمو'), ('target', '2020', 'دقتِ ماشین')]
    pos = [(292, 800), (788, 800), (292, 1172), (788, 1172)]
    for i, (ic, yr, lab) in enumerate(cells):
        t0 = 26.00 + i * 0.26
        e = p_in(t, t0, 0.34)
        if e <= 0.004:
            continue
        cx, cy = pos[i]
        flat(img, cx, cy + (1 - e) * 44, 452, 320, WHITE, shadow=INK, off=(10, 12), rot=(-0.9 if i % 2 == 0 else 0.8), scale=lerp(1.1, 1.0, e), alpha=min(1, e * 3))
        if e > 0.35:
            aa = cl((e - 0.35) / 0.5)
            paste(img, icon_layer(ic, 148, INK, ACC), cx - 118, cy - 18, alpha=aa)
            text(img, yr, MONO_BOLD, 34, GRAY, cx + 196, cy - 112, align='r', base='L', alpha=aa)
            lp = [('ربات', FA_BLACK, 54, ACC if i == 2 else INK)] if i == 2 else [(lab, FA_BLACK, 54, ACC if i == 3 else INK)]
            if i == 3:
                lp = [('دقتِ ', FA_BLACK, 54, ACC), ('ماشین', FA_BLACK, 54, INK)]
            draw_parts(img, lp, cx + 200, cy + 104, align='r', alpha=aa)
    # bottom subline at 29.36 «و ربات و دقت»
    headline(img, [('و ', FA_BOLD, 60, INK), ('ربات', FA_BOLD, 60, INK), (' و ', FA_BOLD, 60, INK), ('دقت', FA_BOLD, 60, INK), (' بوده', FA_BOLD, 60, GRAY)], 540, 1470, t, 29.32, align='c', dur=0.4)
    img = camera(img, t, [26.92, 28.32], amp=8)
    return finish(img, t, grain=3.4, fiber=0.026)


# ================================================================ 07 · 30.34–35.44  مدل هوش مصنوعی ندارد (INK)
def s07(t):
    img = bg_ink(INK, pitch=54, dot_col='#1B1A18', dot_r=2.2, big_text='0?', big_size=700, big_color='#151513', big_pos=(540, 1650))
    header_tag(img, 'UNIT 06 · MISSING MODEL', t, 30.42, color='#A9A6A0', bgcol=INK)
    # terminal window
    e = p_in(t, 30.40, 0.42)
    if e > 0.004:
        ty = 300
        flat(img, 540, ty + 226 + (1 - e) * 40, 940, 452, PAPER, shadow='#000000', off=(14, 16), rot=-0.5, scale=lerp(0.95, 1.0, e), alpha=min(1, e * 2.6))
        if e > 0.5:
            d = ImageDraw.Draw(img)
            d.rectangle([84, ty + 14, 996, ty + 74], fill=rgb(INK2))
            for k in range(3):
                d.ellipse([108 + k * 30, ty + 36, 122 + k * 30, ty + 50], fill=rgb(ACC if k == 0 else '#5A5752'))
            text(img, 'japan-ai — find model', MONO_MED, 25, '#A9A6A0', 540, ty + 44, align='center', base='L')
            lines = ['$ find model --country jp --type llm', '> scanning 12,000 labs ...', '> result: 0 models in daily use']
            tstarts = [(30.62, 31.34), (31.42, 31.96), (32.20, 33.30)]
            for i, ln in enumerate(lines):
                k = typing_state(ln, t, tstarts[i][0], tstarts[i][1])
                if k > 0:
                    part = ln[:k]
                    yy = ty + 126 + i * 82
                    col = (INK if i == 0 else (GRAY if i == 1 else ACC))
                    text(img, part, MONO_BOLD, 33, col, 124, yy, align='l', base='L')
                    if k < len(ln) and i == 2 or (k == len(ln) and int(t * 3) % 2 == 0 and i == 2):
                        pass
            # blinking block cursor after typing
            if t > 30.62 and int(t * 4) % 2 == 0:
                i_cur = 0
                if t >= 32.20: i_cur = 2
                elif t >= 31.42: i_cur = 1
                ln = lines[i_cur]
                k = typing_state(ln, t, tstarts[i_cur][0], tstarts[i_cur][1])
                cx = 124 + font(MONO_BOLD, 33).getlength(ln[:k]) + 6
                d.rectangle([cx, ty + 126 + i_cur * 82 - 18, cx + 16, ty + 126 + i_cur * 82 + 20], fill=rgb(INK))
    # dashed empty model frame
    e2 = p_in(t, 30.62, 0.42)
    if e2 > 0.004:
        aa = min(1, e2 * 2.6)
        d = ImageDraw.Draw(img)
        box = [90, 1090, 990, 1420]
        d.rectangle(box, fill=rgb('#131311'))
        hsl = cached('b7dash', lambda: _dash_png(900, 330, '#6A655E', 5, 24, 16))
        paste(img, hsl, 540, 1255, alpha=aa)
        text(img, 'MODEL · JP · —', MONO_BOLD, 26, '#8A857D', 128, 1128, align='l', base='L', alpha=aa)
        text(img, 'مدل هوش مصنوعیِ ژاپن', FA_BOLD, 58, '#B9B4AB', 540, 1382, align='center', alpha=aa)
        # giant ghost question inside frame
        text(img, '؟', FA_BLACK, 230, '#34312D', 540, 1222, align='center', alpha=aa)
    # crimson stamp «ندارد!» at 32.00
    stamp_hit(img, ['ندارد!'], 540, 1222, t, 32.00, rot=-8, size=150)
    # bottom caption «مردم دنیا هر روز ازش استفاده کنند» 32.60
    w = headline(img, [('مردمِ دنیا ', FA_BLACK, 62, PAPER), ('هر روز', FA_BLACK, 62, ACC), (' ازش استفاده می‌کنند', FA_BLACK, 62, PAPER)], 540, 1560, t, 32.58, align='c', dur=0.42)
    img = camera(img, t, [32.02], amp=10)
    return finish(img, t, grain=3.4, fiber=0.020)


# ================================================================ 08 · 35.44–40.40  سؤال بزرگ (PAPER)
def s08(t):
    img = bg_paper(PAPER, pitch=30, dot_col='#E6E1D8', dot_r=1.8)
    header_tag(img, 'UNIT 06 · THE QUESTION', t, 35.52)
    headline(img, [('سؤالِ اصلی همینه', FA_BOLD, 62, GRAY)], 540, 268, t, 36.16, align='c', dur=0.4)
    # crimson block behind ChatGPT
    e = p_in(t, 38.30, 0.36)
    if e > 0.004:
        flat(img, 540, 838 + (1 - e) * 20, 730, 214, ACC, shadow=INK, off=(12, 12), rot=-2.0, scale=lerp(0.86, 1.0, e), alpha=min(1, e * 3))
    e1 = p_in(t, 38.06, 0.34)
    if e1 > 0.004:
        text(img, 'چرا ژاپن', FA_BLACK, 166, INK, 540, 610 + (1 - e1) * 50, align='center', alpha=min(1, e1 * 3))
        w = fa_w('چرا ژاپن', 166, FA_BLACK)
        if t >= 38.10:
            fr = E_IN(cl((t - 38.10) / 0.4))
            draw_brush_stroke(img, (540 + w * 0.5, 706), (540 - w * 0.5, 698), fr, color=ACC, wmax=20, seed='b8u')
    if e > 0.4:
        text(img, 'ChatGPT', EN_BLACK, 158, WHITE, 540, 832, align='center', base='L', alpha=cl((e - 0.4) / 0.4))
    e3 = p_in(t, 39.30, 0.34)
    if e3 > 0.004:
        text(img, 'ندارد؟', FA_BLACK, 176, INK, 540, 1110 + (1 - e3) * 44, align='center', alpha=min(1, e3 * 3))
    # mono footnote
    # soft halftone band under the question
    band = cached('b8band', lambda: dot_field(1080, 300, pitch=22, r=5.2, color='#DDD8CE', alpha=1.0))
    paste(img, band, 540, 1560, alpha=appear(t, 36.3, 0.5) * 0.9)
    text(img, 'WHY HAS JAPAN NO FRONTIER MODEL ?', MONO_MED, 24, GRAY, 540, 1300, align='center', base='L', alpha=appear(t, 39.4, 0.4))
    # two «چرا؟» crimson flash slams (37.00 & 37.84)
    for t0, dur in [(37.00, 0.56), (37.84, 0.34)]:
        if t0 <= t < t0 + dur:
            k = (t - t0) / dur
            d = ImageDraw.Draw(img)
            d.rectangle([0, 0, W, H], fill=rgb(ACC))
            # halftone corner dots on crimson
            df = cached('b8dots', lambda: dot_field(W, H, pitch=34, r=3.0, color='#F4F2EE', alpha=0.22))
            img.paste(df, (0, 0), df)
            es = E_POP(cl((t - t0) / 0.16))
            sc = lerp(2.3, 1.0, es)
            a = 1.0 if k < 0.8 else 1 - (k - 0.8) / 0.2
            put(img, sprite('چرا؟', FA_BLACK, 320, PAPER), 540, 900, alpha=cl(a), scale=sc)
            hairline(img, 140, 1120, 940, 1120, PAPER, 8)
            text(img, f'0{1 if t0 < 37.5 else 2} / 02', MONO_BOLD, 34, PAPER, 540, 1180, align='center', base='L', alpha=cl(a))
    img = camera(img, t, [38.34, 39.06], amp=9)
    return finish(img, t, grain=3.4, fiber=0.026)


# ================================================================ 09 · 40.40–45.54  6.4B (INK odometer)
def s09(t):
    img = bg_ink(INK, pitch=54, dot_col='#1B1A18', dot_r=2.2, big_text='$', big_size=900, big_color='#161614', big_pos=(540, 1250))
    header_tag(img, 'UNIT 07 · ONE NUMBER', t, 40.48, color='#A9A6A0', bgcol=INK)
    headline(img, [('جواب، یک عدد است', FA_BOLD, 58, PAPER)], 540, 290, t, 40.86, align='c', dur=0.4)
    # hairline
    if t > 40.9:
        fr = E_IN(cl((t - 40.9) / 0.5))
        hairline(img, 540 - 300 * fr, 352, 540 + 300 * fr, 352, '#3F3C38', 3)
    # odometer 0.0 → 6.4
    if t >= 41.0:
        ee = E_IN(cl((t - 41.10) / 3.05))
        V = 6.4 * ee
        if t >= 44.15:
            V = 6.4
        lay = odo_panel(V, 6, tenths=True, size=300, color=PAPER, dot_col=PAPER, b_col=ACC, prefix='$', prefix_col=ACC)
        sc = 1.0 + (0.05 * (1 - p_in(t, 44.15, 0.3)) if t >= 44.15 else 0.0)
        paste(img, lay, 540, 640, scale=sc, alpha=min(1, (t - 41.0) / 0.2))
        # slow rolling tick marks under the number (ruler)
        d = ImageDraw.Draw(img)
        for i in range(41):
            x = 150 + i * 19.5
            hcell = 26 if i % 5 == 0 else 13
            d.line([(x, 800), (x, 800 + hcell)], fill=rgb('#4A4640' if i % 5 else '#8A857D'), width=2)
        # crimson progress pointer
        px = 150 + 39 * ee * 19.5
        d.rectangle([px - 3, 786, px + 3, 838], fill=rgb(ACC))
    # «دلار» + caption
    headline(img, [('دلار', FA_BLACK, 132, PAPER)], 540, 990, t, 44.80, align='c', dur=0.38)
    headline(img, [('سرمایه‌گذاریِ سافت‌بانک در OpenAI', FA_BOLD, 48, '#B9B4AB')], 540, 1130, t, 45.0, align='c', dur=0.4)
    text(img, '6,400,000,000 USD · 2026', MONO_BOLD, 28, ACC, 540, 1215, align='center', base='L', alpha=appear(t, 44.9, 0.4))
    # corner ticks
    a = appear(t, 41.1, 0.4)
    if a > 0:
        d = ImageDraw.Draw(img)
        for sx in (84, 996):
            for sy in (520, 1210):
                d.line([(sx - 18 if sx > 500 else sx + 18, sy), (sx, sy)], fill=rgb('#4A4640'), width=3)
                d.line([(sx, sy), (sx, sy + (-18 if sy < 900 else 18))], fill=rgb('#4A4640'), width=3)
    img = camera(img, t, [44.16], amp=9)
    return finish(img, t, grain=3.4, fiber=0.020)


# ================================================================ 10 · 45.54–51.36  سافت‌بانک → OpenAI (PAPER)
def s10(t):
    img = bg_paper(PAPER, pitch=30, dot_col='#E6E1D8', dot_r=1.8, big_text='BUY', big_font=EN_BLACK, big_size=520, big_color='#EFEBE3', big_pos=(540, 1680))
    header_tag(img, 'UNIT 07 · THE PURCHASE', t, 45.62)
    headline(img, [('این پول رو کی داد؟', FA_BLACK, 68, INK)], 540, 268, t, 45.66, align='c', dur=0.4)
    # SoftBank card (right = source) enters 46.4, name at 47.44
    e = p_in(t, 46.36, 0.36)
    if e > 0.004:
        flat(img, 540, 480 + (1 - e) * 42, 800, 250, WHITE, shadow=INK, off=(12, 14), rot=-1.4, scale=lerp(1.12, 1.0, e), alpha=min(1, e * 3))
        if e > 0.3:
            aa = cl((e - 0.3) / 0.5)
            text(img, 'شرکتِ ژاپنی', FA_BOLD, 38, GRAY, 900, 408, align='r', alpha=aa)
            text(img, 'SOFTBANK · JP', MONO_BOLD, 28, GRAY, 180, 408, align='l', base='L', alpha=aa)
            en = p_in(t, 47.42, 0.3)
            if en > 0.004:
                text(img, 'سافت‌بانک', FA_BLACK, 132, INK, 900, 520 + (1 - en) * 26, align='r', alpha=min(1, en * 3))
                bw = 300 * p_in(t, 47.5, 0.4)
                ImageDraw.Draw(img).rectangle([600, 596, 600 + bw, 606], fill=rgb(ACC))
    # OpenAI card enters 49.84
    e2 = p_in(t, 49.78, 0.34)
    if e2 > 0.004:
        flat(img, 540, 1300 + (1 - e2) * 42, 800, 250, INK, shadow=ACC, off=(12, 14), rot=1.0, scale=lerp(1.12, 1.0, e2), alpha=min(1, e2 * 3))
        if e2 > 0.3:
            aa = cl((e2 - 0.3) / 0.5)
            text(img, 'OpenAI', EN_BLACK, 132, WHITE, 860, 1292, align='r', base='L', alpha=aa)
            text(img, 'US · SAN FRANCISCO', MONO_BOLD, 28, '#A9A6A0', 180, 1232, align='l', base='L', alpha=aa)
            text(img, 'بخشی از', FA_BOLD, 44, ACC, 600, 1372, align='r', alpha=aa)
    # crimson arrow (vertical) growing 48.7 → 49.9, with $ token riding
    if t >= 48.66:
        fr = E_IN(cl((t - 48.66) / 1.05))
        x = 250
        y0, y1 = 660, 1130
        ye = y0 + (y1 - y0) * fr
        d = ImageDraw.Draw(img)
        d.line([(x, y0), (x, ye)], fill=rgb(ACC), width=16)
        if fr > 0.9:
            d.polygon([(x - 34, ye - 10), (x + 34, ye - 10), (x, ye + 46)], fill=rgb(ACC))
        # travelling $ coin
        if t >= 48.9:
            ph = ((t - 48.9) * 1.35) % 1.0
            cy = y0 + (y1 - y0 - 20) * ph
            d.ellipse([x - 40, cy - 40, x + 40, cy + 40], fill=rgb(ACC))
            text(img, '$', EN_BLACK, 52, WHITE, x, cy - 2, align='center', base='L')
        # label «خرید بخشی از»
        if t >= 49.28:
            e3 = p_in(t, 49.28, 0.34)
            text(img, 'خریدِ بخشی از', FA_BLACK, 78, INK, 990, 860 + (1 - e3) * 30, align='r', alpha=min(1, e3 * 3))
            text(img, 'ACQUIRING A STAKE', MONO_BOLD, 26, GRAY, 990, 928, align='r', base='L', alpha=min(1, e3 * 3) * 0.9)
        # check at payment (50.46 «پرداخت کرده»)
        if t >= 50.46:
            check_mark(img, 380, 986, 104, ACC, frac=E_IN(cl((t - 50.46) / 0.3)))
    img = camera(img, t, [47.46, 49.80, 50.48], amp=8)
    return finish(img, t, grain=3.4, fiber=0.026)
