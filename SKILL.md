---
name: trexu-mono-v2-editorial-motion
description: Direct and build a "TREXU MONO v2" 2D editorial print-motion graphic over a Persian narration track for Hossein Trexu's YouTube channel. Pure 2D Swiss/editorial paper-and-ink grammar — tactile paper, real halftone silhouettes, hard offset shadows, marker strokes, rubber stamps, rolling odometers, terminals, gauges, charts, attention arcs — with ONE accent colour per film asked from Hossein at Step 0 or derived from the thumbnail (tools/accent_from_thumb.py), Premium/Calm-Sharp motion language (cubic-bezier(0.22,1,0.36,1), 0.4 s base unit, 40–80 ms stagger, 1/3 rule, 0.3–0.6 s holds), tactile print transitions and word-synced SFX at −14.0 LUFS. Use for Hossein's Persian voice-overs whenever the video should look like TREXU MONO v2. Strictly 2D: no fake 3D, no T logo.
---

# TREXU MONO v2 · Editorial Motion (core skill)

> **Binding visual law = [`STYLE_MONO_V2.md`](STYLE_MONO_V2.md).** Read it first. Where this file and `STYLE_MONO_V2.md` disagree, `STYLE_MONO_V2.md` wins. `STYLE_MONO.md` is superseded.

> *The camera never cuts to nowhere: every world is a printed editorial page whose transition is something paper, ink and print machinery can physically do — press roller, torn paper, ink-bleed, giant type mask, halftone dive, shredder, invert slice, misregistration — and every page is pure 2D: halftone silhouettes, hard offset shadows, marker strokes, rubber stamps and one accent.*

This is a *style DNA*, not a template. Each film is invented fresh for its narration. `examples/trexu-mono-v2/` is one approved film kept as a **technical and quality reference** — copy its technique and its level, never its shots, never its accent.

---

## Reading order (before anything else)

1. `STYLE_MONO_V2.md` — palette, **ACCENT rule**, 2D grammar, transitions, motion language, audio spec, never-list.
2. `examples/trexu-mono-v2/` — `thumb-16x9.png`, `contact-sheet-9x16.jpg`, and the engine source (`engine/v2lib.py`, `scenes_a.py`, `scenes_b.py`, `trans2.py`, `audio_mix.py`, `thumbs.py`).
3. `FROM_HARK.md` — how the approved films were made as a working relationship.
4. `TASTE.md` — how Hossein judges a film.
5. `BEHIND_THE_SCENES.md` — the machine, tools and code.
6. `CHANNEL.md` — channel profile and standing rules.
7. Sub-skills in `skills/` for the steps before and after motion (`topic-ideas` → `narration-script` → `voice-audio-prep` → **this skill** → `music-sfx` → `thumbnail` → `title-description` → `upload-publishing` → `analytics-review`).
8. `CREDITS.md` — every external skill/repo this system was built from, with links.
9. `external/README.md` — the 23 bundled third-party skills and the routing below (read the matching ones before each step).

---

## External skills — read the matching ones before each step

`external/` bundles 23 third-party skill repos (index + licences: [`external/README.md`](external/README.md); full originals: `bash tools/fetch_external_skills.sh` → `external/_cache/`). **Before each task below, open the listed bundle(s) and read the named section(s)** (`## SKILL <path>` headings inside the bundle). Every `skills/<step>/SKILL.md` repeats the list for its step.

> **Precedence (binding, never negotiable):** `STYLE_MONO_V2.md` › `TASTE.md` › `CHANNEL.md` › Hossein's rules › this `SKILL.md` › external skills. External skills supply **technique, process, QA and code only — never the look.** Whatever an external skill says, the film stays strictly 2D paper/ink with ONE accent; no 3D, isometric, shaders, glow, gradients-as-style, neon or glassmorphism; Persian RTL typography; voice-first audio at −14 LUFS; real licensed human-made music only (AI-music skills = API/process reference, never the bed); thumbnails follow `skills/thumbnail §0.6`. If an external skill conflicts with these, ignore that part silently and keep its technique.

| Task | Read (bundle in `external/` → section) |
|---|---|
| Motion art direction, motion personality, beat intent | `iart-ai__motion-skills.md` → `skills/motion-art-direction`; `Mort1d__motion-graphics-skills.md` → `motion-graphics` (refs `direction.md`, `story-and-motion.md`) |
| Easing, timing, spacing, 12 principles, springs | `iart-ai__motion-skills.md` → `skills/animation-principles` (+ refs `easing-curves`, `easing-graph-editor`, `twelve-principles`); `Darkshanu__motion-graphics-skills.md` → `physics-spring-choreography`; Disney rules summary in `vibe-motion__skills.md` |
| Storyboard / beat sheet / VO-fits-time check | `Darkshanu__motion-graphics-skills.md` → `storyboard-timeline-director`; `alirezarezvani__claude-skills.md` → `video-beat-board`, `video-director`; `iart-ai__motion-skills.md` → `explainer-video` (ref `script-to-screen-workflow`) |
| Remotion build (`template/`) | `iart-ai__motion-skills.md` → `skills/remotion-video` (ref `api-and-patterns`); `Hmzbo__animation-skills.md` → `source-available/remotion` |
| Frame-drawn JS / GSAP / Motion Canvas / Manim (2D only) | `iart-ai__motion-skills.md` → `javascript-animation`; `Hmzbo__animation-skills.md` → `gsap-motion`, `motion-canvas`, `manim`; `alirezarezvani__claude-skills.md` → `video-animatic` |
| Python / keyframe engines (our engine is Python) | `VasiniDevi__motion-skills.md` → `motion_engine`, `lottie_engine`, `motion_templates`; `Mort1d__motion-graphics-skills.md` → refs `pipeline.md`, `scene-cookbook.md` |
| Kinetic typography, keyword captions, title takeovers | `Darkshanu__motion-graphics-skills.md` → `kinetic-typography`; `skillandhq__creative-skills.md` → `kinetic-type-carousel-video`, `kinetic-type-event-teaser`; `yihui-dev__skillry-skills.md` → `bs-creatormotion-type-*` |
| Marker strokes, hand-drawn emphasis, circles/underlines | `skillandhq__creative-skills.md` → `short-video-motion-marker-emphasis-pack`, `social-content-marker-sketch-ig-carousel`, `social-content-chalkboard-mechanism-cards` |
| Charts, odometers, data beats | `iart-ai__motion-skills.md` → `skills/chart-animation` (refs `data-pipeline`, `bar-chart-race`); `yihui-dev__skillry-skills.md` → `bs-creatormotion-comparison-*`, `split-chart-swap`, `spotlight-metric-to-detail`; `skillandhq__creative-skills.md` → `year-in-data-poster` |
| Diagrams, timelines, infographics | `iart-ai__motion-skills.md` → `animated-infographic`; `yihui-dev__skillry-skills.md` → `bs-creatormotion-diagram-*`; `ArnavPuri__designskills.md` → `infographic` |
| Editorial / Swiss-grid page layout | `skillandhq__creative-skills.md` → `editorial-magazine-event-poster`, `swiss-grid-talk-deck`; `ArnavPuri__designskills.md` → `layout-composition`, `typography`; `anthropics__skills.md` → `canvas-design` |
| Chapter cards, intros/outros, lower thirds, subscribe bugs | `yihui-dev__skillry-skills.md` → `bs-creatormotion-chapter-*`; `skillandhq__creative-skills.md` → `show-intro-outro-kit`; `iart-ai__motion-skills.md` → `lower-thirds` |
| Paper-cutout scenes | `yihui-dev__skillry-skills.md` → `bs-paper-cutout-story-video` |
| Transitions (match cuts, wipes) — restyle as print transitions | `MengTo__Skills.md` → `design-motion-for-shot-transitions`; `yihui-dev__skillry-skills.md` → `bs-creatormotion-transition-polygon-wipe` |
| Reference-film analysis, whole-film plan → build → verify | `unclejobs-ai__motion-video-skill.md` → `motion-video-production` (refs `reference-analysis`, `verification`, `gotchas`, `licensing`); `michaelboeding__skills.md` → `video-producer-agent` |
| Lottie / SVG morph, raster logo → SVG | `Darkshanu__motion-graphics-skills.md` → `svg-lottie-morph`; `pixel2motion` summary in `vibe-motion__skills.md` |
| Sound design & SFX sync | `Mort1d__motion-graphics-skills.md` → ref `sound-design.md`; then `skills/music-sfx` list |
| Scene QA (Step 7) | `MengTo__Skills.md` → `review-video-scenes`; `iart-ai__motion-skills.md` → `javascript-animation` ref `qc.md`; `ArnavPuri__designskills.md` → `design-critique`; `unclejobs-ai__motion-video-skill.md` → ref `verification.md` |
| Export, loudness & delivery QA (Step 8) | `Darkshanu__motion-graphics-skills.md` → `broadcast-export-qa`; `alirezarezvani__claude-skills.md` → `video-conform` |
| Finding more motion skills | `iart-ai__awesome-motion-skills.md`; `charetterat__awesome-agent-motion-skills.md` |
| Editing / adding skills in this repo | `anthropics__skills.md` → `skill-creator` |
| Topic ideas, script, voice, music, thumbnail, title, upload, analytics | see the **External skills to read for this step** block at the top of each `skills/<step>/SKILL.md` |

---

## A · The style DNA (the only fixed thing)

> *A 2D editorial front page printed on tactile paper: ink and greys with one accent, real halftone silhouettes, hard offset shadows, hairline rules, giant bleed-off words, marker strokes, rubber stamps, rolling odometers, terminals, gauges, bar charts and arc diagrams that act out each sentence of the narration at word-exact timing; pages change by tone (paper ↔ ink ↔ paper-shade) and print transitions connect them; text is short labels only; sound is crisp paper/print SFX under a voice-first mix.*

Signature traits:

- **Strictly 2D.** Vector layers supersampled with OpenCV, PIL compositing, real halftone dot fields. **No 3D, no isometric boxes, no cubes, no extrusion.**
- **Tactile print materiality.** Paper fibre + fine grain everywhere, subtle dot grid, hard unblurred offset shadows (`6–10 px`), square corners.
- **Editorial hierarchy.** A tracked uppercase mono tag + hairline at the top-left (`UNIT 03 · THE LIST`), a giant bleed-off word behind, one headline, one supporting line, one accent event.
- **One accent colour per film** — **asked from Hossein at Step 0 or derived from the thumbnail** (`tools/accent_from_thumb.py`). It marks one thing per beat.
- **Physical metaphors in 2D.** Every idea is acted out by an object: a table row crossed out, a stamp slammed, an odometer rolling to `$6.4B`, a gauge needle to `13%`, a `BUILD 0%` card slashed with a marker, chips wiring into a model, attention arcs over Persian tokens, a bar chart rising.
- **Word-exact timing.** Events land on the stress word's start (`s` in the word timestamps), not near it.
- **Print transitions, rotated.** ≥ 5 kinds per minute, never the same kind twice back-to-back.
- **Calm-Sharp motion.** Crisp decelerating enters, clean holds, zero wobble on reading text.

---

## B · Step 0 — ACCENT pre-flight (MANDATORY, before the beat sheet)

**The accent is a variable, not a constant.** For every new project:

1. **Ask Hossein in one short Persian line what the single accent colour of this film should be**, and offer to take it from the video's thumbnail.
2. If he names a colour → use that hex. If he says «از تامبنیل» / the thumbnail already exists → run:
   ```bash
   python tools/accent_from_thumb.py thumbnail.jpg
   ```
   and use the printed hex.
3. Write the chosen hex at the top of the beat sheet and in the **one** config value: `ACCENT` in `template/src/style.ts` (Remotion kit) or `ACC` in `lib.py`/engine config (Python reference engine). Never type an accent hex anywhere else.
4. **Never assume an accent and never silently pick one for a new film.** `#E11D48` (Signal Crimson) is only the accent of the example film in `examples/trexu-mono-v2/` — do not copy it into a new film.
5. The **video and its thumbnail share the exact same accent hex**. The thumbnail is made after (or alongside) the film with the same value.
6. If the answer is still pending, keep working on everything that does not depend on colour and ask again only with a new, concrete question.

> **Pre-flight checklist**
> - [ ] Accent hex chosen: asked from Hossein **or** derived from the thumbnail via `tools/accent_from_thumb.py` → `#______`
> - [ ] Written at the top of the beat sheet and in the single config value
> - [ ] Voice file + word timestamps (`words.jsonl` / `transcript.json`) in hand
> - [ ] Duration and aspect(s) fixed (e.g. 9:16 1080×1920 + 16:9 1920×1080)

---

## C · Workflow (do it in this order)

### Step 1 · Transcript & word timestamps

- Transcribe the cleaned voice with **`faster-whisper`** (`tools/transcribe.py`, model `medium`, int8, word timestamps) or **`whisperX`**.
- Build the breathing timeline: `word@seconds` for every word. This is the only source of timing.
- **Fix ASR misspellings only on screen**, never in the audio: `جاپون` → `ژاپن`, `سیزه` → `سیزده`, `Scaling Law` written properly, etc. Persian shaping + ZWNJ, **Latin digits** (`6.4B`, `13%`, `0%`, `2026`).
- If a spoken figure is garbled beyond verification, **do not invent a number** — show the qualitative label instead (see § F).

### Step 2 · Beat sheet (fill this table before writing code)

| # | Time (s) | Idea (one line) | Tone (PAPER / PAPER_D / INK + texture) | Technique / objects | Stress events (word → visual) | Transition IN | Accent on (one thing) | Wow moment |
|---|---|---|---|---|---|---|---|---|

Rules for the sheet:

- Print the chosen `ACCENT` hex at the top.
- **18–20 beats for 120 s** (average ~6–7 s, never a static page longer than ~8 s; a beat switches on a sentence start).
- Tone column alternates paper ↔ ink ↔ paper-shade; neighbours must never read the same (tone, scale, density).
- "Accent on" is **one** thing per beat.
- Transition IN column: no kind twice in a row; ≥ 5 kinds per minute; the type-mask word must be short (`چین`, `13%`, `LLM`).
- Put the biggest visual idea on the biggest number or the script's twist.
- Write one line per beat: *"Wow moment: …"*. A beat without a real wow moment is rebuilt.

**Approved 19-beat example (Japan AI, 120 s)** — see `examples/trexu-mono-v2/README.md` for the full table.

### Step 3 · 2D art direction per beat

Choose from the editorial object bank (invent beyond it, in the same material):

- **Halftone silhouettes:** Torii gate, industrial robotic arm, chip, globe/network, book / article / site / code / chat pictograms, clock, train, satellite, robot, radar, wave, mountain, arrow.
- **Editorial devices:** table/list with a dashed "missing" row, comparison split-screen cards, terminal window (`$ find model --country jp --type llm` + `> res`), rolling odometer, arc gauge, bar chart with one accent bar, flow diagram with accent connectors, stacked token chips with Persian attention arcs, decision cards (`BUILD 0%` slashed, `BUY 13%` checked), tickets, timeline with four dated icon cards.
- **Stamps & marks:** accent rubber stamp (`نیست!`, `ندارد!`, `تصادفی نیست!`, `بدون مغز!`), marker underline, marker strikethrough, hand-drawn check `✓` and `✗`.
- **Bleed-off word / numeral** behind each beat, in English caps (`JAPAN`, `CHINA`, `USA`, `LLM`) or Latin symbol (`$`, `%`, `0?`, `2026`).

### Step 4 · Build the engine & scenes

**Reference Python engine** (`examples/trexu-mono-v2/engine/`, PIL + OpenCV + NumPy + ffmpeg — the exact engine that built the approved example):

| File | Role |
|---|---|
| `lib.py` | Base toolkit: palette, fonts (`Vazirmatn-*.ttf`, `Inter-*.ttf`, `JetBrainsMono-*.ttf`), easing helpers, Persian reshaping + bidi text, `draw_brush_stroke`, `stamp_layer`, `sprite`, `cbez` |
| `v2lib.py` | TREXU MONO v2 layer: `Layer` (cv2 supersampled vector), `halftone`, `dot_field`, `paste`, `flat` (hard offset shadow), `stamp_hit`, `torii_layer`, `robot_arm_layer`, `icon_layer(kind)`, `bg_paper`, `bg_ink`, `header_tag`, `headline`, `big_num`, `check_mark`, `x_mark`, `odo_panel`, `draw_brush_stroke`, `camera`, `finish`, `E_IN / E_OUT / E_IO / E_POP` |
| `scenes_a.py` / `scenes_b.py` | 19 scene functions `s01(t) … s19(t)` for 1080×1920 vertical, absolute seconds |
| `trans2.py` | 8 print transitions + the `TWIN` rotation table |
| `scenes.py` | Timeline composer (`BOUNDS`, `compose(t)`), preview mode and parallel frame render (`Pool`) |
| `audio_mix.py` | Voice-first mix: 80 BPM warm pulse bed at −20 dB under voice active RMS, SFX event list `ev(t, name, gain, pan)`, 5-pass loudnorm to −14.0 LUFS / TP ≤ −1.0 |
| `thumbs.py` | 1920×1080 editorial thumbnail + 4×4 vertical contact sheet |
| `montage.py` / `compile` | Preview montage helper |

**Remotion alternative:** `template/` is the inherited Remotion kit (`kit.tsx`, `mono.tsx` with `<Paper>`, `<Halftone>`, `<Tag>`, `<Stamp>`, `<TypeMask>`, `trans3.tsx`). Use it if a film is better served in TSX; the same STYLE_MONO_V2 laws apply (ACCENT as one variable in `template/src/style.ts`).

**Hard rules for the code**

- Every scene is a **pure function of `t`** (seconds): no wall-clock time, no `Math.random()` (deterministic `rnd('seed')` / Remotion `random('seed')`).
- RTL Persian text with correct shaping (`arabic_reshaper` + `bidi` or Remotion `direction: rtl`); Latin digits and Latin words in their own `ltr` box.
- Cache repeated layers (`cached('key', fn)` / `useMemo`).
- Keep the render resolution: 1080×1920 (vertical) or 1920×1080 (horizontal); supersample vector layers ×2 and downscale (Lanczos).
- 70–90 px safe margin for text on 1080-wide vertical; keep the bottom-right `280×120` (at 1280 wide) free on the 16:9 thumbnail for YouTube's duration badge.

### Step 5 · Transitions (rotation ledger)

Maintain one line per boundary: `#k | time | kind | type-mask word`. **No kind twice in a row.**

| Kind | What it does | Reference |
|---|---|---|
| `press` | Print roller sweeps top→bottom, printing the next page under it, accent kiss line | `trans2.t_press` |
| `tear` | Two halves of the old page tear along a jagged edge and fly off | `trans2.t_tear` |
| `invert` | Hard ink↔paper slash: 2–4 frames of sliced, scattered, grayscale-inverted bands | `trans2.t_invert` |
| `typemask` | Next world lives inside one giant word (`چین`, `13%`, `LLM`) that grows to fill the frame | `trans2.t_typemask` |
| `dot` | Halftone-dot zoom dive: camera dives into a dot, circular halftone mask opens | `trans2.t_dot` |
| `shred` | Shredder: old page cut into 10 vertical strips dropping away alternately | `trans2.t_shred` |
| `bleed` | Organic ink blot expands with a dark ink ring, reveals the next world | `trans2.t_bleed` |
| `misreg` | Misregistration: ink and accent plates slide apart, accent seam travels, re-register | `trans2.t_misreg` |

Pre-roll 0.45–0.58 s, post-roll 0.15–0.30 s so the transition lands on the first word of the new beat. The **type-mask word must already be the subject of the incoming beat**.

### Step 6 · Audio & SFX sync

- Mix order: **voice (`voice_proc.npy`/`voice_clean.wav`) + pulse bed (18–22 dB under voice) + SFX bus (normalised to −12 dBFS pre-master) → loudnorm to −14.0 LUFS, TP ≤ −1.0 dBTP**.
- SFX event list from `assets/sfx/` (soft reelcn pack — pops, ticks, clicks, chimes, sparkles, swishes, soft whooshes, risers, impacts, coins, typing; every one has an `-alt`).
- One sound per meaningful action, on the exact frame: transition swish/impact, stamp `impact` (slightly pre-rolled ~0.1 s), odometer `tick-tick-…-ding`, typing for the terminal, `pop` for chips/cards, `coin` for money, `chime/ding` for a final number, `riser-short` before a big reveal.
- **Never** a whoosh on every zoom; never dense ticking; voice always wins.
- Dump SFX events in one place (`EV` list in `audio_mix.py`) so visuals and mix share the same timestamps.

### Step 7 · Beat-by-beat visual QA (mandatory — the part other agents skip)

1. Render stills at the key moment of **every beat** + mid-transition frames (`python scenes.py preview <t> <t> …` → `work/.../preview/p_XX.XX.png`).
2. Build a 4×4 or 4×5 contact sheet (`python thumbs.py` / `python tools/contact_sheet.py`) and **open the image and look at it**.
3. For every frame check: one focus per frame · no overlapping or cut-off text · Persian glyphs shaped and not reversed · Latin digits not flipped · bleed-off type subtle · accent on exactly one thing · tone alternates with the neighbour · no 3D · no registration marks / frame lines / swatch strips · transition differs from its neighbour.
4. Score each beat 1–5 on: **wow moment, clarity (subject understood in 1 s mute), real things, motion never static, tone distinct**. Rebuild any beat under 4 on any line. Two or three rounds per beat is normal.
5. Also **open the final MP4 at several timestamps** (0, 5.5, 20.4, 45, 80.2, 119.9 s) to check the rendered file itself, not just the previews.

### Step 8 · Final encode & loudness check

```bash
# frames: 30 fps × duration, rendered in parallel, then:
ffmpeg -y -framerate 30 -i frames/f_%04d.png -i audio/final_master.wav \
  -c:v libx264 -profile:v high -pix_fmt yuv420p -crf 22 -maxrate 4500k -bufsize 9000k \
  -c:a aac -ar 48000 -ac 2 -b:a 192k -movflags +faststart -shortest out/film.mp4
```

Verify before delivering:

- `ffprobe` — resolution, 30 fps, exact duration, codecs, file size.
- `ffmpeg -i out/film.mp4 -af ebur128=peak=true -f null -` → **Integrated ≈ −14.0 LUFS (±0.3)** and **True Peak ≤ −1.0 dBTP**.
- `+faststart` present (moov at front). Target ~20–35 MB per 120 s at 1080×1920.
- If the brief asks for both aspects, recompose the 9:16 and 16:9 layouts **separately** (never crop the 16:9 to get 9:16).

---

## D · Motion rules (condensed)

```python
# Premium / Calm-Sharp
E_IN  = cbez(0.22, 1, 0.36, 1)     # enters / landings
E_OUT = cbez(0.70, 0, 0.84, 0)     # exits
E_IO  = cbez(0.65, 0, 0.35, 1)     # travel / wipes / camera
E_POP = cbez(0.34, 1.56, 0.64, 1)  # stamp punch ONLY

def p_in(t, t0, d=0.40):  return E_IN(cl((t - t0) / d))      # base unit 0.4 s
def appear(t, t0, d=0.40, out=None, od=0.22): ...            # clean enter + optional exit
# stagger 40–80 ms per item, group total ≤ ~700 ms
# hold ≥ 0.3–0.6 s after every major reveal
# 1/3 rule: travel ≤ 1/3 screen without a keyframe; ≤ 1/3 of 3+ elements in motion at once
```

- Headline enters with a short rise + opacity (`dur=0.42`, `rise=52 px`) on the word; marker underline draws in after it lands (~0.4–0.6 s).
- Stamps slam with `E_POP` (dur 0.13 s) + a shade layer + slight rotation; nothing else overshoots.
- Cards/chips appear with `scale 1.15 → 1.0`, `y +26 → 0`, 0.30–0.42 s, staggered 60–90 ms.
- Camera: a slow push-in ≤ 2.5 % across a beat and a very gentle shake (≈9 px amp) — never enough to make text blurry.
- Odometer: digits roll with a tick per step, lock with a `ding`; gauge needle uses `E_IO`.
- **Reading text never wobbles and never loops.**

---

## E · Numbers & explanatory objects (a different spectacle each time)

Every number in the narration is a hero moment; no two numbers in a film are revealed the same way:

- rolling **odometer** panel (`$6.4B`), arc **gauge** (`13%`), **bar chart** with one accent bar (`2021→2026`), **split-screen comparison** (`BUILD 0%` slashed vs `BUY 13%` checked), **flow diagram** (SoftBank → OpenAI), **24-month grid** of check marks, **token chips + attention arcs**, **scaling-law curve**.
- Always: exact value, **Latin digits**, unit and label clear, readable for ≥ 1 s after it lands.
- **No unverified numerical claims.** If the voice's number is unclear or not verified, do not print a number at all: show the qualitative statement («ربات‌های صنعتی دنیا», «هر چند ماه یکی»).

---

## F · Fidelity, real things, logos

- Invent freely in **how** things are shown; never change **what** they are. Real companies, products, people and numbers keep their identity and their real role.
- **One step from literal:** a viewer with the sound off must say in 1 s "this is about X".
- **People:** real photos only, as B&W halftone prints.
- **Logos:** the real mark, sourced and logged (see below), shape never altered, shown in ink, white or the film's accent.
- **Facts stay facts:** direction of relationships, cause/effect, before/after timeline.

### Real logos (always the real thing)

1. **Simple Icons**: `curl -A 'Mozilla/5.0' https://cdn.jsdelivr.net/npm/simple-icons@latest/icons/<slug>.svg` (verified slugs Dec 2026: `openai`, `googlegemini`, `claude`, `anthropic`, `deepseek`, `qwen`, `toyota`, `sony`).
2. The brand's own press / media kit.
3. Wikimedia Commons SVG (check the file history is the current logo).
4. `lobehub/lobe-icons` for AI labs/models (npm `@lobehub/icons-static-svg`).

Save to `public/logos/<slug>.svg`, log name + URL + date in `public/logos/SOURCES.md`, open the file to verify it is the right, current mark. Colour monochrome SVGs with a CSS mask (Remotion) or tint the alpha (PIL). Never redraw, stretch or fake a logo — if no trustworthy logo exists, use the name on a neutral chip and say so in SOURCES.md.

---

## G · Sound design & mastering (quick tables)

| Event | Sound | Gain (pre-master) |
|---|---|---|
| transition (press / tear / invert / shred) | `swish`, `whoosh-soft`, `impact` | 0.18–0.30 |
| stamp slam | `impact` / `transition-hit` | 0.28–0.34 |
| odometer / gauge / counter | `tick` (per step) → `ding` | 0.14–0.22 |
| terminal typing | `typing` | 0.18 |
| chip / card appears | `pop` / `pop-high` | 0.16–0.22 |
| money / purchase | `coin` | 0.26 |
| reveal / accent underline | `sparkle` / `swish` | 0.16–0.22 |
| final number, end card | `ding` / `chime` | 0.20–0.26 |
| before a big reveal | `riser-short` | 0.18 |

- Bed: warm pad (C2/G2 + soft thirds, slow breathing LFO) + very quiet brush tick on 8ths + soft sub pulse every 2 beats + filtered room tone; **20 dB under voice active RMS** (allowed range 18–22 dB).
- Master: 2–5 passes of `loudnorm`/gain to hit **−14.0 LUFS** and **TP ≤ −1.0 dBTP**; verify with `ebur128=peak=true`.
- Encode: H.264 High `yuv420p` `+faststart` 30 fps + AAC-LC 48 kHz stereo 192 kbps.

---

## H · Anti-patterns (never)

- **Fake 3D / CAD / isometric boxes, cubes, extrusion, perspective pseudo-3D.**
- **An accent hardcoded or assumed** (including silently using `#E11D48`) — the accent is asked at Step 0 or derived from the thumbnail.
- Two accent colours; accent on more than one thing per beat.
- **T logo / watermark / channel mark**; letterbox bars; **registration/crop marks, corner crosshairs, frame lines, colour swatch strips**.
- Kinetic typography carrying the story; sentences on screen (labels ≤ 6 words).
- Plain crossfades; zoom-in/zoom-out-only transitions; same transition twice in a row.
- Wobbling/looping reading text; overshoot on non-stamp objects; soft glowing shadows; rounded pastel pills; gradients; neon.
- Filler: fake body-text bars, decorative captions, moving background tapes, several tags per world.
- Schematic grey wireframes instead of a real app; cartoon stand-ins for real people; fake/redrawn logos.
- Duplicate wording between thumbnail subtitle and stamp; **unverified numbers**.
- Repetitive whooshes, a sound on every micro-motion, loud or epic music.

---

## I · Credits & skills used (links)

Full list in [`CREDITS.md`](CREDITS.md). The short version:

- **Directly applied**
  - Base repo & assets — [`Aslamyh0660/one-take-motion-mono-skills`](https://github.com/Aslamyh0660/one-take-motion-mono-skills) (structure, channel pipeline, fonts, `assets/sfx/`, `tools/`) · parent [`Aslamyh0660/one-take-motion-skills`](https://github.com/Aslamyh0660/one-take-motion-skills)
  - Motion direction & easing — [`iart-ai/motion-skills`](https://github.com/iart-ai/motion-skills) (`motion-art-direction`, `animation-principles`: Premium/Calm-Sharp, easing curves, base unit, stagger, 1/3 rule, holds, 3 motion layers)
  - RTL Persian typography & QA loop — [`aminghaseminia/blender-animation-skill`](https://github.com/aminghaseminia/blender-animation-skill) (`motion-design`: RTL typography, single-accent discipline, preview→inspect→fix→validate loop)
  - Educational framing — [`zeative/motion-educator`](https://github.com/zeative/motion-educator) ("explains itself on mute", fact-checked visuals)
  - Visual craft & beat-by-beat QA — [`aicodedecode/awesome-muse-skills`](https://github.com/aicodedecode/awesome-muse-skills) (`3d-designer` silhouette-first, contrast & post-grade principles; `ai-video-prompts` beat-by-beat visual check)
- **Studied / optional ecosystem reference (not run directly in the v2 2D render)** — [`Swarzox/explainer-3d`](https://github.com/Swarzox/explainer-3d) · [`@MatinSenPai` curated thread](https://x.com/MatinSenPai/status/2127343462731116701) · [`CloudAI-X/threejs-skills`](https://github.com/CloudAI-X/threejs-skills) · [`m-bain/whisperX`](https://github.com/m-bain/whisperX) · [`snakers4/silero-vad`](https://github.com/snakers4/silero-vad) · [`AgriciDaniel/claude-shorts`](https://github.com/AgriciDaniel/claude-shorts) · [`kajisho5/ffmpeg-skill`](https://github.com/kajisho5/ffmpeg-skill)

---

## J · Example film

`examples/trexu-mono-v2/` — **Japan AI · 120 s · 19 beats · 1080×1920 · 30 fps · 18 print transitions across 18 boundaries (8 kinds, never repeated back-to-back) · accent `#E11D48` (that film's accent only)**.
Files: `thumb-16x9.png`, `contact-sheet-9x16.jpg`, `engine/*.py`, `fonts/*.ttf`, `README.md` (full beat table + measured stats).
