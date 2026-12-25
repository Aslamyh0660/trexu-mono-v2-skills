# -*- coding: utf-8 -*-
"""TREXU MONO v2 · scenes 11–19 (vertical 1080x1920, 2D editorial print-motion)."""
import sys, math
sys.path.insert(0, '/workspace/work/trexu-mono-v2')
from v2lib import *
from scenes_a import _dash_png


# ================================================================ 11 · 51.36–58.48  13% gauge → BUILD 0% (INK)
def _gauge_base():
    def fn():
        L = Layer(760, 520, 2)
        cx, cy = 380, 420
        L.arc((cx, cy), 320, 320, 180, 360, '#34312E', th=40)
        for i in range(0, 21):
            a = math.radians(180 + 180 * i / 20)
            r0 = 372 if i % 5 else 392
            L.line((cx + math.cos(a) * r0, cy + math.sin(a) * r0),
                   (cx + math.cos(a) * r0, cy + math.sin(a) * r0) if False else
                   (cx + math.cos(a) * (r0 + (26 if i % 5 == 0 else 12)) + (0), cy + math.sin(a) * (r0 + (26 if i % 5 == 0 else 12))),
                   '#8A857D' if i % 5 == 0 else '#4A4640', th=5 if i % 5 == 0 else 3)
        return L.out()
    return cached('gaugebase', fn)


def s11(t):
    img = bg_ink(INK, pitch=54, dot_col='#1B1A18', dot_r=2.2, big_text='%', big_size=820, big_color='#151513', big_pos=(540, 1500))
    header_tag(img, 'UNIT 08 · STAKE · 13%', t, 51.44, color='#A9A6A0', bgcol=INK)
    if t < 54.70:
        # ---------- phase 1 : the 13% gauge
        out_a = 1.0 - E_OUT(cl((t - 54.40) / 0.28))
        dy = -(1 - out_a) * 70
        headline(img, [('سهمِ سافت‌بانک در OpenAI', FA_BLACK, 66, PAPER)], 540, 262 + dy, t, 51.86, align='c', dur=0.4)
        paste(img, _gauge_base(), 540, 880 + dy, alpha=cl(out_a))
        if t >= 52.20:
            eq = E_IN(cl((t - 52.64) / 1.15))
            v = 13.0 * eq
            cx, cy = 540, 880 - 100 + dy + 100
            cy = 900 + dy
            d = ImageDraw.Draw(img)
            a1 = 180 + 180 * (v / 100.0)
            if eq > 0.002:
                d.arc([cx - 320, cy - 320, cx + 320, cy + 320], 180, a1, fill=rgb(ACC), width=40)
            # needle
            th = math.radians(a1)
            d.line([(cx, cy), (cx + math.cos(th) * 280, cy + math.sin(th) * 280)], fill=rgb(PAPER), width=10)
            d.ellipse([cx - 22, cy - 22, cx + 22, cy + 22], fill=rgb(ACC))
            # value
            vs = '%d%%' % int(round(v))
            text(img, vs, EN_BLACK, 186, PAPER, 540, 775 + dy, align='center', base='L', alpha=cl(out_a))
            text(img, '0', MONO_BOLD, 30, '#8A857D', 190, 935 + dy, align='center', base='L')
            text(img, '100', MONO_BOLD, 30, '#8A857D', 890, 935 + dy, align='center', base='L')
            text(img, 'سهم‌شون به حدود', FA_BOLD, 54, '#B9B4AB', 540, 1060 + dy, align='center', alpha=min(1, (t - 52.3) * 3))
            if t >= 53.50:
                ep = E_POP(cl((t - 53.50) / 0.16))
                sc = lerp(1.35, 1.0, ep)
                put(img, sprite('13%', EN_BLACK, 186, ACC), 540, 775 + dy, alpha=cl((t - 53.50) / 0.05), scale=sc)
                text(img, '13% · CONFIRMED', MONO_BOLD, 28, ACC, 540, 1120 + dy, align='center', base='L', alpha=cl((t - 53.5) / 0.15))
    else:
        # ---------- phase 2 : BUILD 0%
        headline(img, [('به‌جای اینکه...', FA_BOLD, 62, '#B9B4AB')], 540, 262, t, 55.0, align='c', dur=0.4)
        e = p_in(t, 55.86, 0.36)
        if e > 0.004:
            cy = 700
            flat(img, 540, cy + (1 - e) * 44, 920, 430, PAPER, shadow='#000000', off=(14, 16), rot=-1.2, scale=lerp(1.1, 1.0, e), alpha=min(1, e * 3))
            if e > 0.3:
                aa = cl((e - 0.3) / 0.5)
                text(img, 'BUILD · IN-HOUSE', MONO_BOLD, 30, GRAY, 128, cy - 152, align='l', base='L', alpha=aa)
                text(img, '۰ از ۱۳٪', FA_BOLD, 40, GRAY, 952, cy - 150, align='r', alpha=aa)
                text(img, 'ساختن', FA_BLACK, 150, INK, 952, cy - 24, align='r', alpha=aa)
                text(img, '0%', EN_BLACK, 196, INK, 122, cy + 60, align='l', base='L', alpha=aa)
                hairline(img, 128, cy + 178, 952, cy + 178, '#D8D3CA', 3)
            # crimson X across the card at 57.60 «بسازه»
            if t >= 57.58:
                xm = p_in(t, 57.58, 0.40)
                d = ImageDraw.Draw(img)
                w = 40
                cx, cyy = 540, 700
                hx, hy = 400, 150
                f1 = cl(xm / 0.5); f2 = cl((xm - 0.5) / 0.5)
                d.line([(cx - hx, cyy - hy), (cx - hx + 2 * hx * f1, cyy - hy + 2 * hy * f1)], fill=rgb(ACC), width=w)
                if f2 > 0:
                    d.line([(cx + hx, cyy - hy), (cx + hx - 2 * hx * f2, cyy - hy + 2 * hy * f2)], fill=rgb(ACC), width=w)
        headline(img, [('قوی‌ترین مدل هوش مصنوعیِ خودش رو', FA_BOLD, 46, '#B9B4AB')], 540, 1010, t, 55.6, align='c', dur=0.4)
        headline(img, [('از صفر بسازد', FA_BLACK, 84, PAPER)], 540, 1130, t, 57.5, align='c', dur=0.4)
        text(img, 'BUILD · 0%', MONO_BOLD, 34, ACC, 540, 1230, align='center', base='L', alpha=appear(t, 57.9, 0.3))
    img = camera(img, t, [57.62], amp=9)
    return finish(img, t, grain=3.4, fiber=0.020)


# ================================================================ 12 · 58.48–63.90  خرید، نه ساخت · تصادفی نیست (PAPER)
def s12(t):
    img = bg_paper(PAPER, pitch=30, dot_col='#E6E1D8', dot_r=1.8, big_text='BUY', big_font=EN_BLACK, big_size=560, big_color='#EFEBE3', big_pos=(540, 1720))
    header_tag(img, 'UNIT 08 · BUY, NOT BUILD', t, 58.56)
    # BUY card
    e = p_in(t, 58.56, 0.32)
    if e > 0.004:
        cy = 430
        flat(img, 540, cy + (1 - e) * 40, 920, 340, WHITE, shadow=INK, off=(12, 14), rot=1.0, scale=lerp(1.13, 1.0, e), alpha=min(1, e * 3))
        if e > 0.3:
            aa = cl((e - 0.3) / 0.5)
            text(img, 'BUY · STAKE', MONO_BOLD, 30, GRAY, 130, cy - 108, align='l', base='L', alpha=aa)
            text(img, 'خرید', FA_BLACK, 158, INK, 952, cy - 10, align='r', alpha=aa)
            text(img, '13%', EN_BLACK, 158, ACC, 122, cy - 44, align='l', base='L', alpha=aa)
            check_mark(img, 196, cy + 104, 86, ACC, frac=E_IN(cl((t - 58.86) / 0.3)))
            text(img, 'به‌جای ساخت', FA_BOLD, 40, GRAY, 952, cy + 118, align='r', alpha=aa)
    # crimson arrow down into US model card
    if t >= 59.30:
        fr = E_IN(cl((t - 59.30) / 0.42))
        d = ImageDraw.Draw(img)
        x = 540
        d.line([(x, 620), (x, 620 + 180 * fr)], fill=rgb(ACC), width=14)
        if fr > 0.85:
            d.polygon([(x - 30, 796), (x + 30, 796), (x, 850)], fill=rgb(ACC))
    # INK model card
    e2 = p_in(t, 59.52, 0.34)
    if e2 > 0.004:
        cy = 1000
        flat(img, 540, cy + (1 - e2) * 44, 920, 290, INK, shadow=ACC, off=(10, 12), rot=-1.0, scale=lerp(1.12, 1.0, e2), alpha=min(1, e2 * 3))
        if e2 > 0.3:
            aa = cl((e2 - 0.3) / 0.5)
            text(img, 'GPT · GEMINI · CLAUDE', MONO_BOLD, 28, '#A9A6A0', 128, cy - 96, align='l', base='L', alpha=aa)
            text(img, 'قوی‌ترین مدلِ آمریکایی', FA_BLACK, 82, PAPER, 952, cy - 4, align='r', alpha=aa)
            if t >= 60.92:
                eb = p_in(t, 60.92, 0.3)
                text(img, 'خریده شد', FA_BOLD, 42, ACC, 952, cy + 82, align='r', alpha=min(1, eb * 3))
    # stamp «تصادفی نیست!» at 62.05
    stamp_hit(img, ['تصادفی نیست!'], 540, 1320, t, 62.05, rot=-6, size=132)
    text(img, 'NOT AN ACCIDENT', MONO_BOLD, 30, GRAY, 540, 1470, align='center', base='L', alpha=appear(t, 62.45, 0.35))
    img = camera(img, t, [58.60, 62.10], amp=9)
    return finish(img, t, grain=3.4, fiber=0.026)


# ================================================================ 13 · 63.90–71.14  سه دلیل بزرگ (PAPER_D)
def s13(t):
    img = bg_paper(PAPER_D, pitch=24, dot_col='#DAD5CB', dot_r=2.2, big_text='3', big_font=EN_BLACK, big_size=900, big_color='#DCD7CD', big_pos=(540, 1360))
    header_tag(img, 'UNIT 09 · THREE REASONS', t, 63.98, bgcol=PAPER_D)
    w = headline(img, [('سه دلیلِ بزرگ', FA_BLACK, 116, INK)], 540, 318, t, 64.30, align='c', dur=0.42)
    if t >= 64.72:
        fr = E_IN(cl((t - 64.72) / 0.45))
        draw_brush_stroke(img, (540 + w * 0.48, 388), (540 - w * 0.48, 380), fr, color=ACC, wmax=20, seed='b13u')
    rows = [('coin', 'پول', 'CAPITAL', '01', 66.02, -0.8), ('building', 'فرهنگ شرکت‌ها', 'CORPORATE CULTURE', '02', 66.76, 0.7),
            ('network', 'قدرت پلتفرم‌ها', 'PLATFORM POWER', '03', 68.02, -0.6)]
    # thin crimson rules hint before cards land (65.04 «بزرگ»)
    for i in range(3):
        if t >= 65.04 + i * 0.07 and t < 66.02 + i * 0.74:
            fr = E_IN(cl((t - (65.04 + i * 0.07)) / 0.3))
            y = 560 + i * 300
            ImageDraw.Draw(img).rectangle([112, y - 3, 112 + 856 * fr, y + 3], fill=rgb('#BDB7AD'))
    for i, (ic, lab, mono, idx, t0, rot) in enumerate(rows):
        e = p_in(t, t0, 0.32)
        if e <= 0.004:
            continue
        cy = 560 + i * 300
        flat(img, 540, cy + (1 - e) * 60, 930, 236, WHITE, shadow=INK, off=(10, 12), rot=rot, scale=lerp(1.1, 1.0, e), alpha=min(1, e * 3))
        if e > 0.3:
            aa = cl((e - 0.3) / 0.5)
            text(img, idx, MONO_BOLD, 34, ACC, 128, cy - 80, align='l', base='L', alpha=aa)
            paste(img, icon_layer(ic, 128, INK, ACC), 196, cy + 30, alpha=aa)
            text(img, lab, FA_BLACK, 92, INK, 960, cy - 12, align='r', alpha=aa)
            text(img, mono, MONO_BOLD, 25, GRAY, 960, cy + 72, align='r', base='L', alpha=aa)
    img = camera(img, t, [66.04, 66.78, 68.04], amp=8)
    return finish(img, t, grain=3.4, fiber=0.026)


# ================================================================ 14 · 71.14–81.02  دو شرط: ربات فیزیکی · کوانتوم (INK)
def s14(t):
    img = bg_ink(INK, pitch=54, dot_col='#1B1A18', dot_r=2.2, big_text='2', big_size=900, big_color='#151513', big_pos=(540, 1560))
    header_tag(img, 'UNIT 10 · TWO BETS', t, 71.22, color='#A9A6A0', bgcol=INK)
    if t < 75.86:
        # ---------- phase 1 : two sealed tickets
        headline(img, [('و دو شرطِ دیگر', FA_BLACK, 118, PAPER)], 540, 330, t, 71.32, align='c', dur=0.42)
        headline(img, [('روی آینده', FA_BOLD, 58, '#B9B4AB')], 540, 452, t, 71.66, align='c', dur=0.4)
        for i, (lab, t0, rot) in enumerate([('شرطِ ۱', 71.62, -1.6), ('شرطِ ۲', 71.84, 1.2)]):
            e = p_in(t, t0, 0.32)
            if e <= 0.004:
                continue
            cy = 720 + i * 310
            flat(img, 540, cy + (1 - e) * 50, 840, 256, PAPER, shadow='#000000', off=(14, 16), rot=rot, scale=lerp(1.12, 1.0, e), alpha=min(1, e * 3))
            if e > 0.3:
                aa = cl((e - 0.3) / 0.5)
                text(img, 'BET 0%d' % (i + 1), MONO_BOLD, 30, ACC, 150, cy - 80, align='l', base='L', alpha=aa)
                text(img, lab, FA_BLACK, 126, INK, 932, cy, align='r', alpha=aa)
                text(img, '؟', FA_BLACK, 150, '#C9C4BA', 250, cy + 4, align='center', alpha=aa)
                # perforation dots
                d = ImageDraw.Draw(img)
                for k in range(9):
                    d.ellipse([400 + k * 0, cy - 96 + k * 24, 412, cy - 84 + k * 24], fill=rgb('#D8D3CA'))
        w = headline(img, [('ممکنه ', FA_BOLD, 58, PAPER), ('همه‌چیز', FA_BOLD, 58, ACC), (' رو عوض کنه', FA_BOLD, 58, PAPER)], 540, 1450, t, 73.80, align='c', dur=0.4)
        if t >= 74.50:
            fr = E_IN(cl((t - 74.50) / 0.45))
            draw_brush_stroke(img, (540 + 330, 1506), (540 - 330, 1498), fr, color=ACC, wmax=14, seed='b14u')
    else:
        # ---------- phase 2 : panels
        headline(img, [('دو شرطی که همه‌چیز رو عوض می‌کنن', FA_BOLD, 46, '#B9B4AB')], 540, 250, t, 75.96, align='c', dur=0.4)
        # panel 1 : physical AI robot
        e = p_in(t, 75.90, 0.36)
        if e > 0.004:
            cy = 520
            flat(img, 540, cy + (1 - e) * 46, 940, 440, PAPER, shadow='#000000', off=(14, 16), rot=-0.8, scale=lerp(1.1, 1.0, e), alpha=min(1, e * 3))
            if e > 0.3:
                aa = cl((e - 0.3) / 0.5)
                text(img, 'BET 01 · EMBODIED', MONO_BOLD, 28, GRAY, 940, cy - 168, align='r', base='L', alpha=aa)
                er = p_in(t, 76.96, 0.4)
                if er > 0.004:
                    paste(img, robot_arm_layer(INK, 700, 600, pitch=11), 245, cy + 62, scale=0.40, alpha=min(1, er * 2.5) * aa)
                text(img, 'ربات +', FA_BLACK, 86, INK, 930, cy - 96, align='r', alpha=aa)
                eh = p_in(t, 77.72, 0.36)
                if eh > 0.004:
                    text(img, 'هوش مصنوعیِ فیزیکی', FA_BLACK, 60, INK, 930, cy + 4, align='r', alpha=min(1, eh * 3))
                    draw_brush_stroke(img, (930, cy + 52), (930 - 520 * E_IN(cl((t - 78.38) / 0.4)), cy + 48), 1.0, color=ACC, wmax=12, seed='b14m1', splatter=False)
                text(img, 'PHYSICAL · AI', MONO_MED, 25, GRAY, 930, cy + 128, align='r', base='L', alpha=aa)
        # panel 2 : quantum computer
        e2 = p_in(t, 78.98, 0.36)
        if e2 > 0.004:
            cy = 1020
            flat(img, 540, cy + (1 - e2) * 46, 940, 440, PAPER_D, shadow='#000000', off=(14, 16), rot=0.7, scale=lerp(1.1, 1.0, e2), alpha=min(1, e2 * 3))
            if e2 > 0.3:
                aa = cl((e2 - 0.3) / 0.5)
                text(img, 'BET 02 · QPU', MONO_BOLD, 28, GRAY, 130, cy - 168, align='l', base='L', alpha=aa)
                _quantum(img, 250, cy + 8, 118, t, aa)
                text(img, 'کامپیوتر', FA_BLACK, 86, INK, 930, cy - 70, align='r', alpha=aa)
                text(img, 'کوانتومی', FA_BLACK, 96, ACC, 930, cy + 40, align='r', alpha=aa)
                text(img, 'QUANTUM · COMPUTING', MONO_MED, 25, GRAY, 930, cy + 138, align='r', base='L', alpha=aa)
    img = camera(img, t, [75.94, 79.02], amp=9)
    return finish(img, t, grain=3.4, fiber=0.020)


def _quantum(img, cx, cy, R, t, alpha=1.0, color=INK, acc=ACC):
    """2D atom-like quantum orbits (concentric ellipses + electrons)."""
    if alpha <= 0.01:
        return
    lay = Image.new('RGBA', (int(R * 2 + 20), int(R * 2 + 20)), (0, 0, 0, 0))
    L = Layer(int(R * 2 + 20), int(R * 2 + 20), 2)
    c = (R + 10, R + 10)
    for i, (rx, ry, ang) in enumerate([(R, R * 0.42, 0), (R, R * 0.42, 60), (R, R * 0.42, 120)]):
        L.ellipse(c, rx, ry, color, th=5, fill=False, ang=ang)
    L.circle(c, 16, acc)
    out = L.out()
    d = ImageDraw.Draw(out)
    for i, (rx, ry, ang) in enumerate([(R, R * 0.42, 0), (R, R * 0.42, 60), (R, R * 0.42, 120)]):
        ph = t * (1.6 + i * 0.5) + i * 2.1
        px = math.cos(ph) * rx
        py = math.sin(ph) * ry
        a = math.radians(ang)
        ex = c[0] + px * math.cos(a) - py * math.sin(a)
        ey = c[1] + px * math.sin(a) + py * math.cos(a)
        d.ellipse([ex - 11, ey - 11, ex + 11, ey + 11], fill=rgb(acc))
    paste(img, out, cx, cy, alpha=alpha)


# ================================================================ 15 · 81.02–87.48  2026: سخت و گران (PAPER)
def s15(t):
    img = bg_paper(PAPER, pitch=30, dot_col='#E6E1D8', dot_r=1.8, big_text='2026', big_font=EN_BLACK, big_size=470, big_color='#ECE8E0', big_pos=(540, 1500))
    header_tag(img, 'UNIT 11 · COST · 2026', t, 81.10)
    headline(img, [('ساختن یک مدل', FA_BLACK, 94, INK)], 540, 282, t, 82.88, align='c', dur=0.4)
    headline(img, [('هوش مصنوعی', FA_BLACK, 94, INK)], 540, 392, t, 84.30, align='c', dur=0.4)
    # chart
    base_y, x0, x1 = 1280, 118, 962
    e0 = p_in(t, 82.2, 0.4)
    if e0 > 0.004:
        hairline(img, x0, base_y, x0 + (x1 - x0) * e0, base_y, INK, 4)
        hairline(img, x0, base_y, x0, base_y - 560 * e0, INK, 4)
        for i in range(6):
            x = x0 + 36 + i * 138
            ticks = [220, 420, 620, 820, 1020, 1220]
            hgt = min(600, ticks[i] * 0.52)
            t0 = 83.50 + i * 0.30
            eb = E_IN(cl((t - t0) / 0.5))
            if eb > 0.002:
                h = hgt * eb
                col = ACC if i == 5 else INK
                ImageDraw.Draw(img).rectangle([x, base_y - h, x + 94, base_y - 2], fill=rgb(col))
                text(img, str(2021 + i), MONO_BOLD, 27, GRAY, x + 47, base_y + 34, align='center', base='L')
        # 2026 tag
        if t >= 85.0:
            et = E_POP(cl((t - 85.10) / 0.16))
            text(img, '2026', MONO_BOLD, 30, ACC, x0 + 36 + 5 * 138 + 47, base_y - 620 * 0.52 * 0.52 - 24, align='center', base='L',
                 alpha=cl((t - 85.0) / 0.1), scale=lerp(1.4, 1.0, et))
        text(img, 'COST TO TRAIN A FRONTIER MODEL · INDEX', MONO_MED, 23, GRAY, 540, 1370, align='center', base='L', alpha=appear(t, 83.6, 0.4))
    # big punchline
    w = headline(img, [('سخت و ', FA_BLACK, 112, INK), ('گران', FA_BLACK, 112, ACC), (' شده', FA_BLACK, 112, INK)], 540, 530, t, 86.50, align='c', dur=0.4)
    if t >= 86.90:
        fr = E_IN(cl((t - 86.90) / 0.3))
        draw_brush_stroke(img, (540 + w * 0.46, 602), (540 - w * 0.46, 594), fr, color=ACC, wmax=22, seed='b15u')
    img = camera(img, t, [86.54], amp=9)
    return finish(img, t, grain=3.4, fiber=0.026)


# ================================================================ 16 · 87.48–100.74  LLM + داده‌ها وارد مدل (INK)
def s16(t):
    img = bg_ink(INK, pitch=54, dot_col='#1B1A18', dot_r=2.2, big_text='LLM', big_size=640, big_color='#151513', big_pos=(540, 1530))
    header_tag(img, 'UNIT 12 · HOW AN LLM LEARNS', t, 87.56, color='#A9A6A0', bgcol=INK)
    if t < 94.92:
        # ---------- phase 1 : what is an LLM
        headline(img, [('مدل زبانیِ بزرگ', FA_BLACK, 92, PAPER)], 540, 300, t, 88.14, align='c', dur=0.42)
        e = p_in(t, 89.52, 0.36)
        if e > 0.004:
            text(img, 'LLM', EN_BLACK, 300, PAPER, 540, 610 + (1 - e) * 50, align='center', base='L', alpha=min(1, e * 3), scale=lerp(1.14, 1.0, e))
            if t >= 90.0:
                fr = E_IN(cl((t - 90.0) / 0.45))
                ImageDraw.Draw(img).rectangle([540 - 290 * fr, 806, 540 + 290 * fr, 828], fill=rgb(ACC))
            text(img, 'LARGE LANGUAGE MODEL', MONO_BOLD, 38, '#B9B4AB', 540, 880, align='center', base='L', alpha=appear(t, 90.1, 0.4))
        w = headline(img, [('حجم ', FA_BLACK, 62, PAPER), ('عظیمی', FA_BLACK, 62, ACC), (' از متن رو می‌بینه', FA_BLACK, 62, PAPER)], 540, 1010, t, 91.66, align='c', dur=0.4)
        # ambient: training-text flood scrolling down (meaningful: the text stream)
        if t >= 91.0:
            ea = min(1, (t - 91.0) / 0.5)
            d = ImageDraw.Draw(img)
            for i in range(64):
                x = 118 + (i % 5) * 178
                y = 1098 + ((i * 67 + t * 132) % 450)
                ln = 110 + (i * 37) % 44
                c = (rgb('#2C2A26') if i % 9 else rgb('#4A2140'))
                d.rectangle([x, y, x + ln, y + 15], fill=mixc(INK, c, ea))
        text(img, 'TRAINING TEXT', MONO_MED, 24, '#6A655E', 540, 1578, align='center', base='L', alpha=appear(t, 91.4, 0.4) * 0.9)
    else:
        # ---------- phase 2 : data sources fly into the model chip
        headline(img, [('داده‌های آموزشی', FA_BLACK, 86, PAPER)], 540, 300, t, 94.96, align='c', dur=0.42)
        text(img, 'TRAINING CORPUS → MODEL', MONO_BOLD, 28, '#B9B4AB', 540, 378, align='center', base='L', alpha=appear(t, 95.0, 0.35))
        chips = [('book', 'کتاب', 830, 520, 94.96, -1.2), ('article', 'مقاله', 540, 520, 95.74, 0.8), ('site', 'سایت', 250, 520, 96.44, -0.7),
                 ('code', 'کد', 690, 742, 97.18, 1.0), ('chat', 'گفتگو', 390, 742, 98.28, -1.0)]
        cxc, cyc = 540, 1250
        # model chip
        ec = p_in(t, 94.84, 0.42)
        if ec > 0.004:
            # crimson pulse ring
            ph = ((t - 94.84) * 0.9) % 1.0
            rr = 150 + 130 * ph
            ImageDraw.Draw(img).ellipse([cxc - rr, cyc - rr, cxc - rr + 2 * rr, cyc - rr + 2 * rr], outline=mixc(ACC, INK, 0.25 + 0.65 * ph), width=max(1, int(8 * (1 - ph))))
            paste(img, icon_layer('chip', 400, PAPER, ACC), cxc, cyc, scale=lerp(0.7, 1.0, ec), alpha=min(1, ec * 3))
            text(img, 'MODEL', MONO_BOLD, 26, '#A9A6A0', cxc, cyc + 244, align='center', base='L', alpha=ec)
        for i, (ic, lab, x, y, t0, rot) in enumerate(chips):
            e = p_in(t, t0, 0.30)
            if e <= 0.004:
                continue
            # connector from chip to model (draws after it lands)
            fr = E_IN(cl((t - (t0 + 0.28)) / 0.30))
            if fr > 0:
                d = ImageDraw.Draw(img)
                ex, ey = x, y + 92
                ty = cyc - 216
                # vertical then diagonal then vertical — simple 3-point path
                mid_y = ty - 40
                pts = [(ex, ey), (ex, mid_y), (cxc, mid_y + 0), (cxc, ty)]
                seg_tot = 3
                for k in range(3):
                    fk = cl(fr * seg_tot - k)
                    if fk > 0:
                        p0, p1 = pts[k], pts[k + 1]
                        d.line([p0, (p0[0] + (p1[0] - p0[0]) * fk, p0[1] + (p1[1] - p0[1]) * fk)], fill=rgb(ACC), width=5)
            flat(img, x, y + (1 - e) * 26, 272, 176, WHITE, shadow='#000000', off=(10, 12), rot=rot, scale=lerp(1.15, 1.0, e), alpha=min(1, e * 3))
            if e > 0.35:
                aa = cl((e - 0.35) / 0.5)
                paste(img, icon_layer(ic, 92, INK, ACC), x - 62, y, alpha=aa)
                text(img, lab, FA_BLACK, 58, INK, x + 110, y, align='r', alpha=aa)
        w = headline(img, [('وارد مدل می‌شن', FA_BLACK, 74, PAPER)], 540, 1570, t, 99.54, align='c', dur=0.4)
        if t >= 99.88:
            fr = E_IN(cl((t - 99.88) / 0.3))
            draw_brush_stroke(img, (540 + w * 0.48, 1636), (540 - w * 0.48, 1628), fr, color=ACC, wmax=20, seed='b16u')
    img = camera(img, t, [89.54, 95.0, 98.3], amp=8)
    return finish(img, t, grain=3.4, fiber=0.020)


# ================================================================ 17 · 100.74–109.84  توکن‌ها → توجه → جواب (PAPER)
def _tokens():
    def fn():
        toks = ['هوش', 'مصنوعی', 'متن', 'را', 'می‌فهمد']
        out = []
        for s in toks:
            sp = sprite(s, FA_BLACK, 66, INK, base='R')
            out.append((s, sp.width + 60, sp))
        gap = 14
        total = sum(w for _, w, _ in out) + gap * (len(out) - 1)
        xs = []
        x = 540 + total / 2.0
        for _, w, _ in out:
            xs.append(x - w / 2.0)
            x -= w + gap
        return out, xs, total
    return cached('tokens17', fn)


def s17(t):
    img = bg_paper(PAPER, pitch=30, dot_col='#E6E1D8', dot_r=1.8)
    header_tag(img, 'UNIT 13 · TOKENS & ATTENTION', t, 100.82)
    band = cached('b17band', lambda: dot_field(1080, 300, pitch=22, r=5.2, color='#DDD8CE', alpha=1.0))
    paste(img, band, 540, 1560, alpha=appear(t, 101.4, 0.5) * 0.9)
    toks, xs, total = _tokens()
    # header text crossfade
    if t < 105.86:
        headline(img, [('مدل یاد می‌گیره...', FA_BLACK, 74, INK)], 540, 288, t, 101.16, align='c', dur=0.4, out=105.62, od=0.22)
    else:
        headline(img, [('کلمه‌ها رو به هم وصل می‌کنه', FA_BLACK, 62, INK)], 540, 288, t, 105.92, align='c', dur=0.38)
    # token chips
    cy = 690
    for i, (s, w, sp) in enumerate(toks):
        t0 = 101.55 + i * 0.17
        e = p_in(t, t0, 0.28)
        if e <= 0.004:
            continue
        cx = xs[i]
        flat(img, cx, cy + (1 - e) * 34, w, 126, WHITE, shadow=INK, off=(8, 10), rot=(-0.8 if i % 2 else 0.6), scale=lerp(1.12, 1.0, e), alpha=min(1, e * 3))
        if e > 0.35:
            aa = cl((e - 0.35) / 0.5)
            put(img, sp, cx, cy, alpha=aa)
            text(img, 'T%02d' % (i + 1), MONO_BOLD, 23, GRAY, cx, cy - 92, align='center', base='L', alpha=aa)
    # phase 1 extra
    if 102.9 < t < 105.2:
        headline(img, [('«یک جمله» = توالیِ توکن‌ها', FA_BOLD, 54, GRAY)], 540, 930, t, 103.42, align='c', dur=0.4, out=104.96, od=0.2)
    if t >= 103.44 and t < 105.2:
        fr = E_IN(cl((t - 103.44) / 0.42))
        xl = 540 - total / 2.0 - 8; xr = 540 + total / 2.0 + 8
        draw_brush_stroke(img, (xr, cy + 96), (xl, cy + 88), fr, color=ACC, wmax=18, seed='b17u')
    # phase 2 : attention arcs
    if t >= 105.0:
        pairs = [(0, 1, 8), (1, 4, 12), (2, 4, 11), (0, 4, 6), (1, 2, 7), (3, 4, 9)]
        d = ImageDraw.Draw(img)
        for k, (i, j, wgt) in enumerate(pairs):
            t0 = 105.30 + k * 0.22
            fr = E_IN(cl((t - t0) / 0.38))
            if fr <= 0:
                continue
            x0, x1 = xs[i], xs[j]
            y0 = cy - 74
            peak = y0 - 90 - abs(i - j) * 34
            n = 40
            pts = []
            for q in range(n + 1):
                u = q / n
                px = x0 + (x1 - x0) * u
                py = (1 - u) ** 2 * y0 + 2 * (1 - u) * u * peak + u * u * y0
                pts.append((px, py))
            polyline_progress(d, pts, fr, ACC if k in (1, 2) else INK, max(4, wgt))
    # phase 2 : answer
    if t >= 107.9:
        fr = E_IN(cl((t - 107.9) / 0.36))
        d = ImageDraw.Draw(img)
        x = 540
        d.line([(x, cy + 104), (x, cy + 104 + 190 * fr)], fill=rgb(ACC), width=14)
        if fr > 0.85:
            d.polygon([(x - 30, cy + 288), (x + 30, cy + 288), (x, cy + 342)], fill=rgb(ACC))
    e2 = p_in(t, 108.32, 0.34)
    if e2 > 0.004:
        cy2 = 1310
        flat(img, 540, cy2 + (1 - e2) * 44, 780, 250, INK, shadow=ACC, off=(10, 12), rot=-1.0, scale=lerp(1.12, 1.0, e2), alpha=min(1, e2 * 3))
        if e2 > 0.3:
            aa = cl((e2 - 0.3) / 0.5)
            text(img, 'ANSWER', MONO_BOLD, 28, '#A9A6A0', 190, cy2 - 82, align='l', base='L', alpha=aa)
            text(img, 'جواب', FA_BLACK, 138, PAPER, 858, cy2, align='r', alpha=aa)
            if t >= 108.64:
                check_mark(img, 245, cy2 + 6, 96, ACC, frac=E_IN(cl((t - 108.64) / 0.32)))
    img = camera(img, t, [108.36], amp=8)
    return finish(img, t, grain=3.4, fiber=0.026)


# ================================================================ 18 · 109.84–116.48  قانون مقیاس (INK)
def s18(t):
    img = bg_ink(INK, pitch=54, dot_col='#1B1A18', dot_r=2.2, big_text='SCALE', big_size=400, big_color='#151513', big_pos=(540, 1680))
    header_tag(img, 'UNIT 14 · SCALING LAW', t, 109.92, color='#A9A6A0', bgcol=INK)
    headline(img, [('یک قانونِ مهم', FA_BOLD, 60, '#B9B4AB')], 540, 258, t, 110.20, align='c', dur=0.4)
    # graph axes
    x0, x1, yb, yt = 150, 950, 1150, 660
    e0 = p_in(t, 110.5, 0.45)
    if e0 > 0.004:
        d = ImageDraw.Draw(img)
        d.line([(x0, yb), (x0 + (x1 - x0) * e0, yb)], fill=rgb('#6A655E'), width=5)
        d.line([(x0, yb), (x0, yb - (yb - yt) * e0)], fill=rgb('#6A655E'), width=5)
        for i in range(1, 6):
            xx = x0 + (x1 - x0) * i / 5
            d.line([(xx, yb - 10), (xx, yb + 10)], fill=rgb('#6A655E'), width=4)
        text(img, 'COMPUTE', MONO_BOLD, 24, '#8A857D', x1, yb + 44, align='r', base='L')
        text(img, 'LOSS', MONO_BOLD, 24, '#8A857D', x0 - 18, yt - 6, align='l', base='L')
    # scaling curve (loss falls, then flattens) 111.0 → 113.2
    if t >= 111.0:
        fr = E_IN(cl((t - 111.0) / 2.2))
        pts = []
        n = 60
        for q in range(n + 1):
            u = q / n
            L = 0.16 + 0.84 * math.exp(-3.0 * u)
            pts.append((x0 + 30 + (x1 - x0 - 60) * u, 1120 - 400 * L + 20))
        d = ImageDraw.Draw(img)
        polyline_progress(d, pts, fr, ACC, 14)
        # nodes on the curve
        for k, u in enumerate([0.0, 0.3, 0.6, 1.0]):
            if fr >= u or (u == 1.0 and fr > 0.99):
                px = x0 + 30 + (x1 - x0 - 60) * u
                L = 0.16 + 0.84 * math.exp(-3.0 * u)
                py = 1120 - 400 * L + 20
                d.ellipse([px - 12, py - 12, px + 12, py + 12], fill=rgb(PAPER), outline=rgb(INK), width=4)
                d.ellipse([px - 5, py - 5, px + 5, py + 5], fill=rgb(ACC))
        text(img, 'LOSS ~ N^-0.05', MONO_BOLD, 30, '#B9B4AB', 940, 720, align='r', base='L', alpha=cl(fr * 2))
    # titles
    headline(img, [('Scaling Law', EN_BLACK, 120, PAPER)], 540, 372, t, 112.84, align='c', dur=0.4)
    w = headline(img, [('قانونِ مقیاس', FA_BLACK, 150, PAPER)], 540, 522, t, 114.64, align='c', dur=0.4)
    if t >= 115.06:
        fr = E_IN(cl((t - 115.06) / 0.42))
        draw_brush_stroke(img, (540 + w * 0.48, 612), (540 - w * 0.48, 604), fr, color=ACC, wmax=26, seed='b18u')
    img = camera(img, t, [112.86, 114.66], amp=9)
    return finish(img, t, grain=3.4, fiber=0.020)


# ================================================================ 19 · 116.48–120.00  هرچه بزرگ‌تر، بهتر + END CARD (PAPER)
def s19(t):
    img = bg_paper(PAPER, pitch=30, dot_col='#E6E1D8', dot_r=1.8, big_text='∞', big_font=EN_BLACK, big_size=620, big_color='#EFEBE3', big_pos=(540, 430))
    header_tag(img, 'OUTRO · THE RULE', t, 116.56)
    headline(img, [('هرچه مدل بزرگ‌تر', FA_BLACK, 104, INK)], 540, 300, t, 117.36, align='c', dur=0.4)
    e = p_in(t, 119.12, 0.30)
    if e > 0.004:
        put(img, sprite('بهتر.', FA_BLACK, 196, ACC), 540, 470 + (1 - e) * 44, alpha=min(1, e * 3), scale=lerp(1.16, 1.0, e))
        fr = E_IN(cl((t - 119.30) / 0.35))
        draw_brush_stroke(img, (540 + 210, 588), (540 - 210, 580), fr, color=INK, wmax=20, seed='b19u')
    # editorial ink end card
    ec = p_in(t, 117.55, 0.45)
    if ec > 0.004:
        cy = 1090
        flat(img, 540, cy + (1 - ec) * 150, 920, 470, INK, shadow=ACC, off=(12, 14), alpha=min(1, ec * 2.4))
        if ec > 0.4:
            aa = cl((ec - 0.4) / 0.5)
            # crimson pill
            pill = cached('b19pill', lambda: _pill(330, 66, ACC, 'TREXU · MONO', 30))
            paste(img, pill, 540, cy - 120, alpha=aa)
            text(img, '@Hossein_trexu', EN_BLACK, 96, PAPER, 540, cy + 24, align='center', base='L', alpha=aa)
            hairline(img, 240, cy + 112, 840, cy + 112, '#3F3C38', 3)
            text(img, 'MOTION GRAPHICS · EDITORIAL', MONO_MED, 26, '#A9A6A0', 540, cy + 152, align='center', base='L', alpha=aa)
    img = camera(img, t, [119.16], amp=8)
    return finish(img, t, grain=3.4, fiber=0.026)


def _pill(w, h, col, label, size):
    lay = Image.new('RGBA', (w + 4, h + 4), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle([2, 2, w + 1, h + 1], radius=h // 2, fill=rgb(col))
    sp = sprite(label, MONO_BOLD, size, WHITE, base='L')
    lay.paste(sp, ((w - sp.width) // 2, (h - sp.height) // 2), sp)
    return lay
