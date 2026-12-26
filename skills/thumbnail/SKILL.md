---
name: thumbnail
description: Design the YouTube thumbnail (16:9 1920×1080) and Shorts cover (9:16 1080×1920) for a Hossein Trexu video in the "TREXU MONO v2" 2D editorial style: tactile paper with dot grid, a bold halftone hero silhouette plus ONE solid accent disc/block, a giant Vazirmatn Black Persian setup line in ink, the punchline in white on a tilted solid accent offset-shadow block, optional stamp + marker underline + tracked English tech tag. The accent is ALWAYS asked from Hossein at the start or derived from the thumbnail via tools/accent_from_thumb.py, and the video and its thumbnail share the exact same accent hex. Use whenever a video needs a thumbnail, a Shorts cover, or thumbnail options.
---

# Thumbnail Skill · TREXU MONO v2 (2D Editorial)

Read `../../CHANNEL.md` and `../../STYLE_MONO_V2.md` first. Titles and thumbnails are the channel's main lever (Browse traffic, CTR), so this step deserves real care.

The example in `examples/trexu-mono-v2/` (`thumb-16x9.png`, source `examples/trexu-mono-v2/engine/thumbs.py`) exists **only to remove ambiguity about the style**. Never copy its idea, its layout or its accent; every video gets its own invention.

---

## 0 · ACCENT — mandatory pre-flight (the same rule as the video)

**The accent is a variable per film, never hardcoded and never assumed.**

1. **Ask Hossein at the start of every project what the single accent colour of this film should be** — one short Persian line. If a thumbnail draft exists he may say «از تامبنیل», or you may offer it.
2. To derive the accent from a thumbnail, run:
   ```bash
   python tools/accent_from_thumb.py thumbnail.jpg
   ```
   It prints the strongest saturated "punch" colour as a hex; use that hex everywhere.
3. **The video and its thumbnail ALWAYS share the exact same `ACCENT` hex** — one value in the engine config (`template/src/style.ts → ACCENT`, or `ACC` in the Python reference engine), never typed in two places.
4. **Never silently pick `#E11D48` or any default.** `#E11D48` is strictly the accent of the **example film** in `examples/trexu-mono-v2/` (Japan AI). A new film gets whatever Hossein answers or the thumbnail yields.
5. Write the chosen hex at the top of the thumbnail's source file (and in its beat sheet note).

---

## 0.5 · [v2.1] Hossein's fixed rules (from the 16:9 Japan review)

1. **Text ALWAYS on the RIGHT, images / symbols / objects ALWAYS on the LEFT.** Every thumbnail, every variant. (Persian reads right→left: the eye lands on the words first, then the picture.)
2. **Real things, Vox collage style.** The left side is built from real items tied to the video: the real flag (e.g. Japan's Hinomaru, from Wikimedia `Flag_of_Japan.svg`), real company logos (Simple Icons / Wikimedia), real photos of the people / objects / places (cut out, halftone or duotone, paper sticker border, tape, hard ink shadow — `tools/vox_photo.py`). A drawn generic coin or a primitive robot is not enough.
3. **Accurate objects.** Anything drawn must be structurally right and recognisable (the Japan film's robot arm was not). Prefer a real cut-out photo; see `STYLE_MONO_V2.md` §2b.
4. **No noise:** no tiny English captions in corners, no bleed-off word cut in half at the edge.
5. **Direct headline.** Say the claim plainly in the viewer's words, not a clever indirect riddle.

## 0.6 · [v2.2] APPROVED THUMBNAIL FORMULA (Hossein, 2026-12-26 — binding)

Reference: `examples/thumbnail-v2.2/` → `final-thumbnail-16x9.jpg` (approved), `evolution-board.jpg` (every rejected version and why), `thumb_samurai.py` (standalone template — swap hero / logo / flag / words / accent).

### Fonts (exact — exactly TWO families, render with Pillow `Layout.RAQM`, `direction='rtl'`)
| Role | Font | Size @1920 | Colour / treatment |
|---|---|---|---|
| **Main headline (line 1)** | **Lalezar Regular** (`fonts/Lalezar-Regular.ttf`, OFL) | **250 px** | ink `#0E0E0E` + **stepped hard print shadow** in `#CFC8BC`, three copies offset 14 / 9 / 5 px down-right (2D, never blurred) |
| **Punchline (line 2)** | **Lalezar Regular** | **230 px** | white on a solid `ACCENT` block, padding 56 × 26 px, tilted **−2.6°**, hard ink shadow 16 / 18 px |
| **Subtitle (small title)** | **Vazirmatn Black** (`fonts/Vazirmatn-Black.ttf`) | **70 px**, **two lines**, line gap 90 px | ink, right-aligned to the same axis (x = 1830) |
- Thick and readable, never strange. **Rejected:** Reem Kufi (geometric Kufi — "I don't like it at all"), thin fonts (Parastoo, Nahid, Gandom), calligraphic Ruqaa/Nastaliq, a headline with no structure (plain Vazirmatn with no shadow looked "too simple").

### Ink brush underline (the film's marker language)
- Under the **1–2 most important words of the subtitle** (e.g. «جا موند»), one hand-made **ink brush stroke** in `ACCENT`: tapered ends, ragged edges, 5–7 dry-brush streak gaps, ~20 px thick, rotated −1.5°, sitting **below the baseline** (never covering letters). One per thumbnail.

### Words
- Line 1 + punchline = the blunt claim in 2 + 1 words (e.g. «پول دادن» / «خریدن!»). Subtitle = the plain consequence in ≤ 7 words (e.g. «ژاپن کلاً از رقابت / هوش مصنوعی جا موند»). ~10 words total, no tags, no tiny English, no stamp when the subtitle already says it.

### Layout
- **Text RIGHT** (right edge on x = 1830, 90 px margin) · **visuals LEFT** (x 0–1000). Keep the bottom-right badge zone free.

### Hero (left) — one bespoke illustrated character that fuses the video's two ideas
- E.g. **robot samurai** = Japan + AI: humanoid robot face (metal faceplate, mechanical jaw, cables) wearing a samurai **kabuto** with crescent crest and armor. Bust, three-quarter view **facing the text**, ~118 % of frame height so it is cropped at the bottom, anchored bottom-left.
- **Style:** crisp black ink line art + fine halftone dot shading, white highlights, black/white/grey only, `ACCENT` on 1 tiny detail (the eye glow). A generated illustration is fine (prompt pattern in `examples/thumbnail-v2.2/README.md`), on chroma green → transparent.
- Paper **sticker border 14 px** (`#FAF8F4`) + hard ink shadow 14 px.
- **Rejected:** real photos of machines pushed through halftone / cut-out ("deformed and ugly"), primitive or icon vectors ("ugly", "empty"), a halftone coin, a disembodied robot hand paying cash on a dark torn panel ("awful").

### Behind the hero — real marks
- The **real flag** of the country (official proportions; Japan: white, disc Ø = 3/5 of height, disc in `ACCENT`) as a big **torn-paper sheet** (~900 px wide, −5°), thin ink print edge, two masking-tape strips, hard 16 px shadow, **partly hidden** behind the hero's head.
- The **real logo** of the other side of the story (e.g. OpenAI / ChatGPT, Simple Icons, ink) on a **torn white sticker card** (~300 px, +9°, hard 12 px shadow) overlapping the flag's corner, between hero and text.

### Background — uniform but never empty
- One tone of paper `#F4F2EE` covered edge to edge by a **culture-specific pattern** at low contrast — for Japan **seigaiha waves** (radius 60 px, 4 concentric arcs, 4 px lines in `#E2DDD3`). Plain dot grids or flat colour read as "too simple / empty". Light grain 2.6 on top.

### Theme
- **Light** is the default (Hossein chose it). A dark variant (ink background, white text, luminance-inverted hero keeping the accent hue) is optional.

### Accent budget for this formula
- Punchline block · flag disc · hero eye glow · brush underline — all the same `ACCENT` hex, nothing else coloured.

## 1 · Style DNA (the only fixed thing)

> *A single printed editorial poster: tactile bone-white paper with a subtle dot grid and fibre grain, a bold real halftone silhouette as the hero, ONE solid accent disc or block behind/under it (crushed by a hard ink offset shadow), a giant Vazirmatn Black Persian setup line in ink, and the punchline in white on a tilted (−2° to −3°) solid accent block. Optional: one crisp rubber stamp, one red marker underline, one tiny tracked uppercase English tech tag.*

Signature traits:

- **Paper + ink + ONE accent.** Paper `#F4F2EE` (fibre + dot grid `#E3DED4`), ink `#0E0E0E`, greys `#E5E1D9` / `#6B6660` for captions and hairlines, the film's `ACCENT` on the disc/block and at most one small detail (a brush underline, a tiny square, the stamp).
- **Hero (left side):** a **Vox-style collage of 2–3 real things** — a real photo cut-out (halftone / duotone), a real flag or logo, plus ONE bold solid accent disc/block — e.g. a halftone cut-out of a real industrial robot in front of the real Japanese flag's disc, the real OpenAI logo taped beside it. Halftone dots are real dots (pitch ~13–18 px at 1920 width), ink on paper, never a blur filter.
- **Typography:** Vazirmatn Black 900 Persian, RTL. Line 1 (setup, 2–4 words) in ink, 220–240 px at 1920 wide. Line 2 (punchline, 1–3 words) in white on a **tilted (−2° to −3°) solid accent block** with a hard ink offset shadow (`14–16 px`), 190–210 px.
- **Optional editorial details (max two):** one crisp **rubber stamp** (italic, accent or ink, rotated −6° to +10°, worn texture) · one **red marker underline** (hand-drawn, stroke ends uneven) · one tiny tracked uppercase English tech tag (`JAPAN · AI ARCHITECTURE`, `INDUSTRIAL ROBOTICS · NO.1`) with a small accent square and a hairline rule · a bleed-off low-contrast background word (`JAPAN`).
- **Strictly 2D.** No 3D renders, no glossy bevels, no soft glows, no gradients, no rounded pills.
- **Real things only:** real logos (shape untouched, in ink / white / accent), real people as B&W halftone photos, real objects as halftone silhouettes.
- **The title is the punchline, not the topic.**

---

## 2 · Canvas & layout

### 16:9 YouTube thumbnail — `1920×1080` (build at 1920 and export PNG/JPG; JPG < 2 MB)

- **LEFT side (~42–45 %): the hero collage** — real photo cut-out(s) + real flag/logo + the accent disc (e.g. disc centred at x≈470, y≈540). **[v2.1] Always left.**
- **RIGHT side (~55 %): the text block** — **[v2.1] always right**, right-aligned (RTL) to a clean vertical axis at x≈1830 (90 px margin):
  - tag line (tracked mono uppercase + accent square) and a hairline rule;
  - **line 1** — setup in ink, Vazirmatn Black 220–240 px;
  - **line 2** — white on the tilted accent block with hard offset shadow;
  - **subtitle** — 70–80 px, ink with the last power word in accent;
  - a **marker underline** under the subtitle's power word;
  - optional small tracked English translation line in grey;
  - optional **rubber stamp** inside the text column or overlapping the collage edge, rotated — never in the bottom-right badge zone.
- **Keep the bottom-right corner (~280×120 px at 1280 width, i.e. ~420×180 at 1920) empty** — YouTube's duration badge sits there.
- Safe margin: 60–90 px from every edge for anything important.
- Test at **320 px wide** (phone feed): the headline reads, the hero is recognisable, the accent block pops.

### 9:16 Shorts cover — `1080×1920`

- Re-compose, don't crop: hero disc + halftone silhouette centred in the upper-middle (y≈560–1000), title lines stacked centred/right-aligned below (setup ink, punchline on the tilted accent block), subtitle + marker underline, stamp near the bottom.
- Keep the **top ~160 px and bottom ~420 px** clear of important text (Shorts UI overlays); same 60–80 px side margins.

---

## 3 · Background and texture

- Paper `#F4F2EE` with a low-frequency paper fibre (`fiber ≈ 0.024`, multiply) and fine grain (`≈ 2.6`) on top; subtle dot grid (`pitch ≈ 30 px`, `r ≈ 2.2`, `#E3DED4`).
- A bleed-off giant word (`JAPAN`, `CHINA`, `LLM`) at ~4–6 % contrast, running off the edge, optional.
- No ink panels unless the story wants a split; no gradients; no registration marks, crop marks, corner crosshairs, frame lines around the image, colour swatch strips.

---

## 4 · Hero and props

- **Hero**: one silhouette — Torii gate, industrial robotic arm, chip, globe, mount, rocket, tower — rendered as a **halftone dot layer** (ink dots on paper), 500–800 px wide at 1920, paired with ONE solid accent disc (circle, radius ≈ 200–240 px) or solid accent block behind it.
- Hard offset shadows: `10–16 px` solid ink at 45° down-right, never blurred.
- Optional dotted baseline (`dot_field` 860×14, pitch 18) under the hero.
- **Props: max two** (one stamp, one marker underline / tiny caption). If it feels busy, remove something: **one place to look**.

---

## 5 · Title & the anti-duplication rule

- **Font: Vazirmatn Black 900.** Latin words/numbers in Inter Black or JetBrains Mono Bold, in their own `ltr` box.
- **Line 1** — the setup (2–4 words), ink, 220–240 px at 1920.
- **Line 2** — the punchline (1–3 words, often ending in `؟` or `!`), white on a **tilted (−2° to −3°) solid `ACCENT` block** (padding `0 46px`, square corners, hard ink offset shadow `14px 16px`).
- Total ≤ ~6 words. Latin names inside the title only when they are the point (e.g. `AI`).
- **Anti-duplication rule (never break):** **never repeat the exact same phrase in both the subtitle and the stamp** (nor in the tag line). If the stamp says «بدون مغز!», the subtitle must say something else — e.g. «کشورِ ربات‌ها، بدونِ مغز» carries the idea, the stamp must add a new word or be dropped. One phrase, one place.
- **Title ≠ thumbnail text**: the YouTube title is the clear question; the thumbnail is the punchline. Never repeat the title word for word.
- RTL: set `direction: rtl` on Persian; numbers and Latin in their own `ltr` box.

---

## 6 · Real logos (mandatory)

Same rule as the motion graphics (`../../SKILL.md`):

1. **Simple Icons**: `curl -A 'Mozilla/5.0' https://cdn.jsdelivr.net/npm/simple-icons@latest/icons/<slug>.svg` (verified: `openai`, `google`, `googlegemini`, `claude`, `anthropic`, `deepseek`, `qwen`, `toyota`, `sony`).
2. The brand's own press / media kit, then Wikimedia Commons SVG (check the file history is current), then `lobehub/lobe-icons` for AI labs/models.
3. Save to `public/logos/<slug>.svg`, log name + URL + date in `public/logos/SOURCES.md`, open the file to verify it is the right, current logo.
4. Colour monochrome SVGs with a CSS mask, in ink, white or the film's `ACCENT`:

   ```tsx
   <div style={{width: s*0.64, height: s*0.64, background: ACCENT,
     WebkitMaskImage: `url(${staticFile('logos/deepseek.svg')})`, WebkitMaskSize: 'contain',
     WebkitMaskRepeat: 'no-repeat', WebkitMaskPosition: 'center'}} />
   ```

   In PIL: load the SVG (or a high-res PNG), use its alpha as the mask and paste the accent/ink colour through it.
5. Never redraw, stretch or fake a logo. If no trustworthy logo exists, use the name on a neutral chip and note it in SOURCES.md.

---

## 7 · Workflow

1. Read the script and the YouTube title. Write the punchline (line 2) first, then the setup (line 1).
2. **Step 0 — accent:** ask Hossein which single accent colour this film gets, or derive it from the thumbnail (`python tools/accent_from_thumb.py thumbnail.jpg`). The video and thumbnail share the exact hex.
3. List the real things in the story (companies, products, one number). Fetch their real logos.
4. Invent the hero collage (left side): 2–3 real things + the accent disc that make someone curious. Fetch the real photos (Wikimedia Commons / press kits, licence logged) and run them through `tools/vox_photo.py`. Write one sentence on why it makes them click.
5. Build at 1920×1080 (16:9) and 1080×1920 (9:16) — Python/PIL like `examples/trexu-mono-v2/engine/thumbs.py`, or Remotion / any vector tool — then export PNG + JPG (quality 90+).
6. Run the checklist; make **2 variants** (different hero or different line 2) for a CTR test.

---

## 8 · Quality checklist

- [ ] Accent chosen at Step 0 (asked from Hossein or derived with `tools/accent_from_thumb.py`) and **identical** to the video's accent hex.
- [ ] Paper `#F4F2EE` + dot grid + fibre/grain; ink `#0E0E0E`; greys; ONE accent — no other hue.
- [ ] One bold halftone hero silhouette + ONE solid accent disc/block, hard ink offset shadow (10–16 px), square corners.
- [ ] Vazirmatn 900; line 1 ink; line 2 white on a tilted (−2° to −3°) solid accent block.
- [ ] ≤ 2 optional details (stamp / marker underline / tracked English tag); bleed-off word subtle.
- [ ] **Anti-duplication:** no phrase repeated between subtitle and stamp (or tag).
- [ ] No registration/crop marks, corner crosshairs, frame lines, swatch strips, 3D, gradients, rounded pills.
- [ ] Every brand is its **real logo**, sourced and logged; shape untouched.
- [ ] Title reads at 320 px; nothing overlaps the title; one obvious place to look.
- [ ] Bottom-right corner (`280×120` at 1280 width) free for the duration badge.
- [ ] Thumbnail text differs from the YouTube title.
- [ ] No channel logo (no T), no borders/frames around the whole image, no small unreadable text, no clutter.
- [ ] Ideas are new for this video (not copied from `examples/trexu-mono-v2/`).
- [ ] **[v2.1]** Text on the RIGHT, images/symbols on the LEFT.
- [ ] **[v2.1]** The left collage uses real things (photo cut-out, real flag, real logos), sourced and logged.
- [ ] **[v2.1]** Every drawn object is accurate and recognisable at 320 px; no tiny English corner captions; no half-cut bleed word.

---

## 9 · Common mistakes

- **Hardcoding an accent** (e.g. copying `#E11D48` from the example) instead of asking at Step 0 / deriving from the thumbnail.
- Repeating the same phrase in subtitle and stamp («بدون مغز» twice) — pick one place for it.
- Too many ornaments (marks, captions, rules, stamps) → clutter; keep only what tells the story.
- Accent on several things → it stops meaning anything; one disc/block + one small detail max.
- Hero halftone too light or too dark: adjust the dot pitch/tone until the silhouette reads at 320 px.
- Logo chip without a real logo / a look-alike icon.
- Two numbers competing; keep one — and only a verified one.
- Copying the Torii gate + sun layout into a different video's thumbnail.
- **[v2.1]** Putting the hero on the right and the text on the left.
- **[v2.1]** A generic drawn coin / primitive robot instead of real cut-out photos, flags and logos.

---

## 10 · Hand-off

- PNG/JPG (16:9 and 9:16) + editable source → `upload-publishing`.
- The alternate variant → `analytics-review` for the CTR test after the first 48 hours.
