# examples/trexu-mono-v2 · The approved 120 s Japan AI film (reference only)

This folder is the **approved TREXU MONO v2 reference** — the first film built entirely in the new 2D editorial print-motion style. It exists to show the level and the technique: **copy the technique, never the shots, never the accent.**

| | |
|---|---|
| Topic | «چرا ژاپن هوش مصنوعی نداره؟» (Japan AI / SoftBank / OpenAI) |
| Format | 9:16 vertical, **1080×1920**, **30 fps**, **120.000 s** |
| Beats | **19** beats (3.4–13.3 s each; average ~6.3 s) |
| Transitions | **18** boundaries, **8 kinds** (press, tear, invert, typemask, dot, shred, bleed, misreg), never the same twice in a row, 3 giant type masks (`چین`, `13%`, `LLM`) |
| Accent | **`#E11D48` — this film's accent only**, not a default. A new film's accent is asked from Hossein at Step 0 or derived via `tools/accent_from_thumb.py` |
| Palette | Paper `#F4F2EE` / `#E5E1D9`, Ink `#0E0E0E` / `#1C1B19`, greys `#6B6660`, white, accent |
| Audio | voice-first mix, 80 BPM warm pulse bed at **−20 dB** under voice active RMS, paper/print SFX from `assets/sfx/`; master **−14.0 LUFS**, True Peak **−1.3 dBFS** |
| Encode | H.264 High `yuv420p` `+faststart` 30 fps + AAC-LC 48 kHz stereo; **26.0 MB** for 120 s at 1080×1920 |

**Visual samples in this folder**

- [`thumb-16x9.png`](thumb-16x9.png) — the 1920×1080 editorial thumbnail («چرا ژاپن» in ink / «AI نداره؟» in white on the tilted accent block, halftone Torii gate + accent sun disc, «کشورِ ربات‌ها، بدونِ مغز» with a marker underline, stamp «بدون مغز!» — *note: the stamp duplicates the subtitle's phrase, which the v2 thumbnail skill now forbids; do not repeat that mistake*).
- [`contact-sheet-9x16.jpg`](contact-sheet-9x16.jpg) — 4×4 contact sheet spanning 0→120 s with timestamps.
- The finished MP4 (`trexu-mono-v2-9x16.mp4`, 26 MB) is **not committed here** to keep the repo lean; it lives next to the build outputs on the build machine.

---

## Beat sheet (19 beats)

`BOUNDS` in `engine/scenes.py`: `0.0, 4.42, 8.66, 14.82, 19.94, 25.18, 30.34, 35.44, 40.40, 45.54, 51.36, 58.48, 63.90, 71.14, 81.02, 87.48, 100.74, 109.84, 116.48, 120.0`

| # | Time (s) | Idea | Tone | Key 2D objects / accent on | Transition IN |
|---|---|---|---|---|---|
| 01 | 0.00–4.42 | HOOK · ژاپن | PAPER + dot grid | accent sun disc + halftone Torii gate, bleed `JAPAN`, «ربات‌های صنعتی دنیا» + marker underline, stamp «می‌سازد!» | — |
| 02 | 4.42–8.66 | تویوتا · سونی | PAPER | hard-shadow cards «تویوتا 1937» / «سونی 1946», halftone robotic arm, clock face | `press` |
| 03 | 8.66–14.82 | «بهترین مدل‌های هوش مصنوعیِ دنیا» — ژاپن نیست | PAPER | TOP MODELS table 01 ChatGPT US · 02 Gemini US · 03 Claude US · 04 Qwen CN; dashed missing «ژاپن» row; stamp «نیست!»; underline «اسمِ ژاپن تقریباً هیچ جایی نیست» | `tear` |
| 04 | 14.82–19.94 | سه غول آمریکایی | INK | three model cards (ChatGPT/OpenAI, Gemini/Google, Claude) with accent tags, bleed `USA` | `invert` |
| 05 | 19.94–25.18 | چین + «هر چند ماه، یکی» | INK | Qwen/DeepSeek/Kimi chips, 24-month check grid, «دنیا رو غافلگیر می‌کنه» | `typemask` «چین» |
| 06 | 25.18–30.34 | دهه‌ها نمادِ فناوری | PAPER | timeline of four dated icon cards: قطار گلوله‌ای 1964, واکمن سونی 1979, ربات آسیمو 2000, دقتِ ماشین — underline «ربات و دقت» | `dot` |
| 07 | 30.34–35.44 | مدل هوش مصنوعیِ ژاپن ندارد | INK | terminal window `$ find model --country jp --type llm / > scanning 12,000 labs ... / > res`, stamp «ندارد!» | `shred` |
| 08 | 35.44–40.40 | سؤال اصلی همینه: چرا ژاپن؟ | PAPER | «چرا ژاپن» + ChatGPT card, two full-frame accent flash slams «چرا؟» | `bleed` |
| 09 | 40.40–45.54 | جواب، یک عدد است: $6.4B | INK | rolling odometer `$6.4B` with tick marks, progress pointer, «سرمایه‌گذاریِ سافت‌بانک در OpenAI» | `invert` |
| 10 | 45.54–51.36 | این پول رو کی داد؟ | PAPER | «شرکتِ ژاپنی سافت‌بانک» card → accent arrow → OpenAI card, «بخشی از OpenAI را خرید» | `press` |
| 11 | 51.36–58.48 | سهم 13% — ساخت 0% | INK | arc gauge → `13%`, card «ساخت» 0% slashed with a big accent X, «از صفر بسازد» | `typemask` «13%» |
| 12 | 58.48–63.90 | خرید، نه ساخت — تصادفی نیست | PAPER | `BUY 13% ✓` card «خرید به‌جای ساخت», «قوی‌ترین مدلِ آمریکایی خریده شد», stamp «تصادفی نیست!» | `misreg` |
| 13 | 63.90–71.14 | سه دلیلِ بزرگ | PAPER_D | three cards: پول · فرهنگ شرکت‌ها · قدرت پلتفرم‌ها (staggered 70 ms), accent rules | `tear` |
| 14 | 71.14–81.02 | دو شرط دیگر: ربات فیزیکی · کوانتوم | INK | two bet tickets (شرط ۱ / شرط ۲), panelled «ربات + هوش مصنوعیِ فیزیکی» and «کامپیوتر کوانتومی», «همه‌چیز رو عوض کنن» | `press` |
| 15 | 81.02–87.48 | 2026: ساختن مدل «سخت و گران» شده | PAPER | bar chart 2021→2026 with one accent bar, bleed `2026`, accent on «گران» | `invert` |
| 16 | 87.48–100.74 | LLM + داده‌های آموزشی وارد مدل می‌شن | INK | `LARGE LANGUAGE MODEL` + training-text stream, five chips کتاب/مقاله/سایت/کد/گفتگو wired by accent connectors into the model chip | `typemask` «LLM» |
| 17 | 100.74–109.84 | کلمه‌ها → توجه → جواب | PAPER | Persian token chips «هوش مصنوعی متن را می‌فهمد» + accent attention arcs → down arrow → `ANSWER` «جواب» card | `bleed` |
| 18 | 109.84–116.48 | قانونِ مقیاس | INK | scaling-law curve drawing on, accent dot, «یک قانونِ مهم» | `dot` |
| 19 | 116.48–120.00 | هرچه مدل بزرگ‌تر، بهتر. + END CARD | PAPER | «هرچه مدل بزرگ‌تر / بهتر.» with accent, ink end card `@Hossein_trexu` + accent pill `TREXU · MONO` (no T logo) | `tear` |

Transition rotation (`TWIN` in `engine/trans2.py`): press → tear → invert → typemask(چین) → dot → shred → bleed → invert → press → typemask(13%) → misreg → tear → press → invert → typemask(LLM) → bleed → dot → tear.

---

## Engine source (`engine/`)

The exact Python source that produced the film (PIL + OpenCV + NumPy + ffmpeg), copied verbatim from the build workspace:

| File | What it is |
|---|---|
| `lib.py` | Base monochrome-editorial toolkit: palette, font map, easing helpers, Persian reshaping + bidi `text()`, `draw_brush_stroke`, `stamp_layer`, `sprite`, `cbez` |
| `v2lib.py` | TREXU MONO v2 layer: `Layer` (cv2 supersampled vector drawing), `halftone`, `dot_field`, `paste`, `flat` (hard offset shadow), `stamp_hit`, `torii_layer`, `robot_arm_layer`, `icon_layer`, `bg_paper`, `bg_ink`, `header_tag`, `headline`, `big_num`, `check_mark`, `x_mark`, `odo_panel`, `camera`, `finish`, `E_IN / E_OUT / E_IO / E_POP` |
| `scenes_a.py` | Scenes `s01 … s10` (1080×1920, absolute seconds) |
| `scenes_b.py` | Scenes `s11 … s19` |
| `trans2.py` | 8 print transitions (`t_press`, `t_tear`, `t_invert`, `t_typemask`, `t_dot`, `t_shred`, `t_bleed`, `t_misreg`) + the `TWIN` rotation table |
| `scenes.py` | Composer (`BOUNDS`, `compose(t)`), preview mode and parallel frame renderer (`Pool`) |
| `audio_mix.py` | Voice-first mix: 80 BPM warm pulse bed at −20 dB under voice active RMS, SFX event list `ev(t, name, gain, pan)`, 5-pass loudnorm to −14.0 LUFS |
| `thumbs.py` | 1920×1080 thumbnail (`thumb-16x9.png`) + 4×4 vertical contact sheet (`contact-sheet-9x16.jpg`) |
| `montage.py` | Small preview montage helper |

**Paths:** the files are kept exactly as used in the build, so they contain build-time absolute paths (`/workspace/work/trexu-mono-v2`, `/workspace/work/mono-motion`, `/workspace/repos/one-take-motion-mono-skills/assets/sfx/`). To re-run them elsewhere, edit those path constants (`sys.path`, `FDIR`, `SFX_DIR`, `OUT_DIR`, `FRAME_DIR`, `VOICE_NPY`) and provide the voice stem + transcript.

**Fonts** (`fonts/*.ttf`): Vazirmatn (Black / ExtraBold / Bold / Medium / Regular), Inter (Black / ExtraBold / Bold / SemiBold / Medium), JetBrains Mono (Bold / Medium / Regular) — same families as `template/public/fonts/`.

**Python dependencies:** `pillow`, `opencv-python`, `numpy`, `arabic-reshaper`, `python-bidi`, `faster-whisper` (for timestamps), `ffmpeg` on PATH.

**Not included:** the PNG frame sequence (~6.5 GB), intermediate `.wav`/`.npy` audio, the transcript JSON, and the MP4 itself.
