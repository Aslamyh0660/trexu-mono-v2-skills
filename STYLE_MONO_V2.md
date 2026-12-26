# STYLE_MONO_V2.md · TREXU MONO v2 — 2D Editorial Paper + Ink (the visual style of this repo, binding)

This repo is the **TREXU MONO v2** edition of the Hossein Trexu channel skill set: the same channel workflow, narration, audio, music/SFX, publishing and review skills as before; **only the motion-graphics look and the thumbnail look change** — into a **pure 2D Swiss / editorial print-motion language** on tactile paper, ink, halftones and ONE accent colour.

Wherever any other file in this repo talks about colour, worlds, transitions, easing or delivery specs, **this file wins** (it supersedes `STYLE_MONO.md`).

> **v2.1 (2026-12-26) — Hossein's review of the 16:9 Japan film.** Binding fixes, marked **[v2.1]** below: real photos in Vox collage style (§2a) · accurate objects (§2b) · 16:9 scale, legibility and variety (§2c) · smooth, bug-free transitions with a mandatory QA pass (§4) · the type-mask word lands on an EMPTY page (§4.4) · real licensed music, never a synthesized bed (§6) · thumbnail: text right, visuals left, real things (`skills/thumbnail`). Full list: `CHANGELOG.md`.

Approved reference: `examples/trexu-mono-v2/` — the 19-beat, 120 s Japan AI film (Vertical 1080×1920), its 16:9 thumbnail `thumb-16x9.png`, and its 4×4 contact sheet `contact-sheet-9x16.jpg`.

> *A printed editorial front page that comes alive: bone-white paper, ink black and a few warm greys, real halftone dots, hard offset shadows, hand-drawn marker strokes, rubber stamps, rolling odometers and technical diagrams — with ONE accent colour that only ever marks the key idea of each beat. Every transition is something paper, ink and print machinery can physically do.*
>
> **Strictly 2D.** No fake 3D, no isometric/CAD boxes, no extruded cubes, no glassmorphism, no glowing gradients.

---

## 0 · ACCENT is a pre-flight VARIABLE — never hardcoded, never assumed

- The whole film uses **one** accent colour, stored in **one** place (`ACCENT` in the engine config — `template/src/style.ts → export const ACCENT` for the Remotion kit, or `ACC` in `examples/trexu-mono-v2/engine/lib.py` for the Python reference engine). Every component imports it; **never type an accent hex anywhere else**.
- **Mandatory Step 0 of every project (before the beat sheet and before any code):**
  1. **ALWAYS ask Hossein at the start of every project what the single accent colour should be** — one short Persian line. Or offer to take it from the video's thumbnail, and if he agrees (or says «از تامبنیل»), run:
     ```bash
     python tools/accent_from_thumb.py thumbnail.jpg
     ```
     which prints the strongest saturated "punch" colour as a hex value. Write that hex at the top of the beat sheet and in the one config value.
  2. **Never assume, and never silently pick an accent for a new film.** No default hex. If the answer has not arrived yet, keep working on everything that does not depend on colour and ask again only when you have a real new question.
- `#E11D48` (Signal Crimson) is **not a default**: it is strictly the accent of the example film **`examples/trexu-mono-v2/`** (the Japan AI film). A new film may use any single accent — whatever Hossein answers, or whatever `tools/accent_from_thumb.py` derives from its thumbnail.
- **The thumbnail and the video of one topic share the exact same accent hex.**
- **Accent budget:** on screen the accent marks **one thing per beat** (the stress word's tag, the stamp, the underline, the highlighter, the key bar, the one hot node). If two things are accent at once, one is wrong.
- Inversion flashes use `invert(1) hue-rotate(180deg)` (or a grayscale invert) so the accent stays the accent.

## 1 · Palette (fixed, except the accent)

| Role | Value |
|---|---|
| Paper | `#F4F2EE` |
| Paper shade / highlight | `#E5E1D9` / `#FAF8F4` |
| Ink | `#0E0E0E` |
| Ink panel greys | `#1C1B19` / `#2A2825` |
| Mid grey (captions, hairlines, secondary) | `#6B6660` |
| Dot-grid greys | `#E3DED4` (paper) / `#1B1A18` (ink) |
| Accent | `ACCENT` — **one per film, asked or derived at Step 0** |
| White | `#FFFFFF` |

No other hues. No gradients, no neon, no pastel pills.

## 2 · 2D Swiss / Editorial print grammar (the look)

Every frame should look like a page designed by an editorial art director and printed on real stock:

- **Tactile paper** — low-frequency paper fibre noise (multiply, ~0.02–0.03) + fine film grain (~2.5–3.5) on every world, paper and ink both.
- **Subtle dot grid** — an evenly pitched radial dot field (pitch 22–56 px, low contrast) behind content; never loud, always present.
- **Halftone silhouettes** — real halftone dots (not a filter blur): Torii gate, industrial robotic arm, chip, globe/network nodes, book/article/site/code/chat icons, charts. Use them as big hero shapes and small pictograms (`torii_layer`, `robot_arm_layer`, `icon_layer` in the reference engine).
- **Hard offset shadows** — sharp, unblurred `6–10 px` (up to `12–14 px` for large blocks), 45° down-right, solid ink. Never soft glows. Square corners, never rounded pills.
- **Bleed-off background typography** — **[v2.1] optional and rare** (≤ 1 per minute): one giant low-contrast word or numeral (`JAPAN`, `$`, `%`) at ~4–7 % contrast that still reads as a whole word. Never chopped so that only half-letters show, never stacked behind every beat — it read as clutter in the 16:9 film.
- **Hairline rules** for editorial hierarchy. **[v2.1] No per-scene kicker tags** (`UNIT 03 · THE LIST` in the corner of every scene): the viewer can't read them and they add noise. One small tracked tag is allowed only where it carries real information (a source, a date).
- **Live stroke-by-stroke marker strokes** — an accent underline, circle or strikethrough that draws on in ~0.4–0.6 s right on the stress word or the thing being dismissed.
- **Rubber stamps** — worn accent (or ink) stamp boxes (`نیست!`, `ندارد!`, `تصادفی نیست!`, `بدون مغز!`) that slam down with a tiny physical punch, slight rotation (−7° to +10°) and a shade layer.
- **Terminal blocks, rolling odometers, gauges, bar charts, comparison split-screens, flow diagrams, Persian token attention arc graphs** — the explanatory objects. Numbers and words are Latin digits in Inter/JetBrains Mono, Persian labels in Vazirmatn.
- **One focal object per beat**, on a clear axis; the rest is support.

## 2a · [v2.1] Real photos — Vox-style collage (mandatory)

Type + pictograms alone tire the eye over a long video. Every film mixes in **real images**, Vox-style, printed in the house palette:

- **What:** real photos of the real things the narrator names — places (Tokyo, a factory floor), objects (Shinkansen, an industrial robot, a GPU), people (founders, ministers), events, documents, headlines, screenshots. Aim for **one real image at least every ~15–20 s**, and in at least a third of the beats.
- **Source & licence:** Wikimedia Commons (check the licence on the file page), the company's press kit, official government photos. Log each one in `public/photos/SOURCES.md` (file, URL, author, licence, date). Never AI-generated stand-ins for real things, never random stock that only looks similar.
- **Treatment (`tools/vox_photo.py`):** halftone ink print (default), ink→paper duotone for faces/detail, or ink→ACCENT duotone for the ONE hero image of a beat. Two shapes: **torn-paper rectangle** with an optional masking-tape strip (scenes, places, events) or **subject cut-out with a paper sticker border** (objects, people). Hard ink offset shadow, slight tilt (−4° … +4°). No colour photos, no soft shadows, no rounded frames.
- **Collage grammar:** layer 2–3 pieces (photo + label + marker circle/arrow/highlighter on the key detail), the marker drawing on at the stress word. Photos enter like paper being placed on the desk (slide + settle, `0.4–0.6 s`, enter curve) and may drift ≤ 2 % while held (parallax), never wobble.
- **Still strictly 2D** — paper cut-outs, not 3D. Blender / 3D renders are not part of this style.

## 2b · [v2.1] Objects drawn accurately

Every object must be recognisable at a glance and structurally right — the 16:9 film's robot (thumbnail and video) and its Shinkansen (drawn like a bus) failed this.

- **Order of preference:** (1) a real photo cut-out (§2a); (2) a halftone silhouette **traced from a real photo's alpha** (`vox_photo.py --cut subject` → threshold → halftone), so proportions are real; (3) a proper icon from a professional set (Tabler / Phosphor / Lucide, MIT) recoloured in ink; (4) only then a hand-built drawing — and it must follow a reference photo: correct joints, base, proportions, silhouette.
- **No primitive stand-ins** (a rectangle with circles for a train, a square head for a robot). If you can't make it accurate, use the photo.
- Check each object alone at 320 px wide: if a stranger couldn't name it, redo it.

## 2c · [v2.1] 16:9 scale, legibility and variety

- **Fill the frame.** The hero object takes **45–65 % of frame height** in 16:9; no scene where the content sits in a small island with half the frame empty. Groups of cards scale up to use the width.
- **Minimum type sizes at 1920×1080:** headline ≥ 64 px, labels ≥ 36 px, small data words ≥ 30 px. Nothing smaller than that, ever — if a table has too many rows to fit, show fewer rows. Test the contact sheet on a phone.
- **Layout variety:** never the same layout twice in a row (e.g. "white cards centred on a dot grid"). Keep a layout ledger next to the transition ledger: cards · full-bleed photo collage · giant number · diagram · split screen · timeline · single word · map …
- **Something meaningful moves at least every 2–2.5 s** (a marker draws, a label lands, a photo is placed, a number rolls). No 4–5 s static holds.

## 3 · Material & backgrounds (tone alternation)

Neighbours never look the same, and never by hue: alternate **paper ↔ ink**, paper ↔ paper-shade (`#E5E1D9`), tiny type ↔ giant type, flat ↔ halftone texture, dense diagram ↔ single giant word. The beat sheet's "Tone" column reads `PAPER` / `PAPER_D` / `INK` + texture.

Backgrounds are part of the show: dot grid, bleed-off word, paper fibre, ink panel with dark dot grid, dotted baseline, dashed selection box, terminal window.

## 4 · Tactile print-motion transitions

Rotate through them — **never the same kind twice in a row, at least 5 kinds per minute**; keep a transition ledger while building. Reference implementations: `examples/trexu-mono-v2/engine/trans2.py` (Python engine) and `template/src/trans3.tsx` (Remotion kit).

**[v2.1] Smoothness and correctness rules (binding):**
- **Smooth, never dry.** Element enter/exit animations stay as they are; the *pass between scenes* must glide. Every transition is run through `trans2.run()`, which adds a soft camera carry (outgoing page eases forward ≤ 3 %, incoming page settles 103 % → 100 %) and time-stretches the effect to its window. **Total window ≥ 0.8 s** (typically 1.0–1.6 s), in-out ease on travel, no hard cuts.
- **No sparks, no flicker, no random scatter frames, no invert flashes.** The old "hard invert slice" is now a clean staggered band slide.
- **No backtracking.** Once a transition starts covering the outgoing scene, the outgoing scene must never reappear (the 16:9 film's misregistration bug showed $64.6B again after the cover, then snapped). Every effect must end exactly on the incoming scene at the end of its window.
- **Mandatory QA before every full render:** `python tools/check_transitions.py <engine_dir> <composer_module>` — it flags BACKTRACK, SNAP (an isolated big frame jump), non-landing and windows < 0.8 s, and writes `qa/transition_*.jpg` strips. Fix every FAIL, then look at the strips yourself.

1. **Press roller sweep** — a metallic print roller rolls top→bottom, printing the next page under it with a thin accent kiss line.
2. **Torn paper reveal** — the old page tears along a jagged edge and its two halves fly off to opposite sides.
3. **Hard Ink ↔ Paper invert slice** — a hard cut with 2–4 frames of sliced, scattered and grayscale-inverted bands; a visual punch on pivot lines.
4. **Giant Persian type-mask reveal** — **[v2.1]** in three phases: (a) the old page clears into **one blank field** (paper or ink — the opposite tone of the next world), nothing of the old scene left around the word; (b) the word sits alone on that empty page with a hard offset shadow, the next world visible **only inside its letters**, held ~0.3 s; (c) it travels to camera with an exponential, softly landing zoom until it fills the frame. Never let the old scene's elements show around a growing word.
5. **Halftone dot zoom dive** — the camera dives into a dot of a halftone field; a circular halftone mask opens onto the next world.
6. **Paper shredder wipe** — the old page is cut into vertical strips that drop away in alternating directions with slight rotation.
7. **Ink bleed** — an organic ink blot expands with a dark ink ring until it covers the page and reveals the next world.
8. **Misregistration snap** — ink plate and accent plate slide apart and re-register; an accent seam travels across.

Invent new ones in the same material (fold, crumple, stamp, cut-out, carbon copy, photocopy zoom) — never a plain crossfade, never a 3D flip or cube.

## 5 · Motion language — `Premium / Calm-Sharp`

Sourced from **`iart-ai/motion-skills`** (`motion-art-direction` + `animation-principles`) and locked here:

| Property | Choice |
|---|---|
| Enter / landing curve | `cubic-bezier(0.22, 1, 0.36, 1)` — fast crisp start, silky damped settle, ~0 % overshoot |
| Exit curve | `cubic-bezier(0.7, 0, 0.84, 0)` |
| In-out travel (camera, wipes) | `cubic-bezier(0.65, 0, 0.35, 1)` |
| Stamp punch (only exception) | `cubic-bezier(0.34, 1.56, 0.64, 1)` — physical micro-punch, **stamps only** |
| Base timing unit | `0.4 s` (micro `0.2 s`, big moves `0.8 s`) |
| Stagger | `40–80 ms` per item, **capped ~700 ms** for a group (`count × offset ≤ ~700 ms`) |
| 1/3 rule — distance | No element travels more than ~1/3 of the screen without an intermediate keyframe or a scale/opacity change |
| 1/3 rule — simultaneity | With 3+ elements, **no more than ~1/3 are in active motion at once**; the rest hold or move as ambient |
| Hold discipline | ≥ `0.3–0.6 s` clean hold after every major reveal before the next move |
| Three motion layers | Hero (boldest, lands on the word) · Support (smaller, faster, gets out of the way) · Texture (grain, drift — subliminal only) |
| Reading text | **Zero wobble, zero loop** on any text the viewer is still reading |
| Two eases max | One enter curve + one exit curve; a third curve must justify itself (the stamp curve does) |

- Exactly **one hero per frame**; if two elements compete for the eye, demote one.
- **Baseline safe**: keep a 70–90 px safe margin for text on 1080-wide vertical and 60–80 px on 1920-wide.
- Ambient life comes from grain, a very slow camera push-in (≤ 2–3 %), and a faint halftone drift — never from wiggling text.

## 6 · Audio & mastering

- **Word timestamps first:** transcribe the voice with `faster-whisper` (`tools/transcribe.py`, word timestamps) or `whisperX`. Every stress word, stamp slam, odometer tick and transition is keyed to those numbers. Fix ASR misspellings in the on-screen text only (`جاپون`→`ژاپن`, `سیزه`→`سیزده`, …).
- **Voice front-and-centre.** Clean it, trim jingles, tighten silences (`tools/tighten_silences.py`).
- **SFX:** real paper / stamp / typewriter / UI sounds from `assets/sfx/` — one sound per meaningful action, on the exact frame of the action, with `-alt` variants for repeats. No repetitive whooshes.
- **Music:** **[v2.1] real, licensed, human-made music only — never a synthesized pad / tick / sub-pulse bed** (the 16:9 film's generated bed was rejected as awful). Follow `skills/music-sfx`: calm, distinctive tracks with a clear YouTube-monetization licence (YouTube Audio Library, Kevin MacLeod CC BY with credit, Pixabay Music, paid libraries), mood-matched to the topic (e.g. koto / shakuhachi / soft piano for Japan), **several tracks per video changing at section boundaries** with 2–4 s crossfades (for ≤ 2 min, 1–2 tracks), fresh tracks every video, logged in `used-tracks.md`. Mix with `tools/mix_music.py` ~**20–22 dB under the active voice**, ducked under speech. No pounding beats, no epic hits.
- **Master:** target **−14.0 LUFS** integrated (±0.3 LU), **True Peak ≤ −1.0 dBTP**, AAC-LC 48 kHz stereo.
- **Video encode:** H.264 High, `yuv420p`, `+faststart`, **30 fps**, exact duration (e.g. 120.000 s), `crf 21–23` with a sane maxrate/bufsize to keep 120 s files around 20–35 MB; razor-sharp text and vectors, no muddy grain blobs.

## 7 · Real things in this style

- **People:** real photos only (press photo / Wikimedia with a reuse licence), rendered as B&W halftone print. Never cartoon stand-ins.
- **Logos:** the real mark, shape never altered, shown in ink, white or the accent (see `SKILL.md` § Real logos). Never redraw or fake a logo.
- **Apps / UI:** the real interface researched and rebuilt, in ink and greys, with the accent on the element being talked about.
- **Diagrams & facts:** ink shapes, technical lines, hatching, dimension arrows; the accent highlights exactly the part being explained at that word. Every number shown is the narrator's number — **never an unverified numerical claim** (if a spoken figure is garbled by ASR or cannot be verified, show the qualitative label instead of inventing a number).

## 8 · Never, ever (explicit never-list)

- **No fake 3D / CAD / isometric boxes, no extruded cubes, no perspective pseudo-3D.**
- **No secondary accent colours** — one accent hex per film, asked or derived at Step 0 (never silently `#E11D48` or any other default).
- **No T logo / watermark / channel mark anywhere** (not in the body, not on the end card).
- **No registration marks, crop marks, corner crosshair circles, frame lines or page borders around the frame.**
- **No colour swatch / palette strips.**
- **No duplicate repeated words between the thumbnail subtitle and the stamp** (one says it, the other says something new).
- **No unverified numerical claims.**
- No rounded pastel pills, no gradients, no neon, no glassmorphism, no bright multi-colour worlds.
- No kinetic-typography storytelling (text is labels only, ≤ 6 words).
- No plain crossfades, no zoom-in/zoom-out-only transitions, no same transition twice in a row.
- No filler: fake body-text bars, decorative captions, moving background tapes, more than one tag per world.
- No schematic grey wireframes in place of a real app; no cartoon stand-ins for real people; no fake or redrawn logos.
- No soft glowing shadows, no letterbox bars, no SFX on every micro-motion.
- **[v2.1]** No synthesized music beds. No transition with sparks / flicker / flashback of the old scene. No transition under 0.8 s. No growing type-mask word over the old scene. No per-scene `UNIT xx` kicker tags. No text below the minimum sizes (§2c). No primitive-shape stand-ins for real objects. No Blender / 3D.

## 9 · Self-test additions (add to `TASTE.md`'s list)

10. Was the accent asked from Hossein or derived from the thumbnail at Step 0 — and is it the only accent hex in the film?
11. Is there exactly one accent thing per beat, and is it the stress word?
12. Is there one obvious place to look in every frame?
13. Zero fake 3D, zero T logo, zero registration/crop marks, zero frame lines, zero swatch strips?
14. Zero duplicate wording between thumbnail subtitle and stamp, and zero unverified numbers?
15. Does every transition differ from its neighbour, and is every reveal followed by a clean hold?
16. **[v2.1]** Did `tools/check_transitions.py` pass with zero FAIL, and did you eyeball every `qa/transition_*.jpg` strip?
17. **[v2.1]** Is there a real photo at least every ~15–20 s, sourced and logged, in the house print treatment?
18. **[v2.1]** Would a stranger name every object at 320 px wide? Is every text ≥ the minimum size? Does the hero fill 45–65 % of frame height?
19. **[v2.1]** Is the music real, licensed, logged — and is there no synthesized bed?

## 10 · Example film (the only place `#E11D48` is "finished")

`examples/trexu-mono-v2/` — the 120 s Japan AI explainer (19 beats, 18 print transitions across 18 boundaries / 8 kinds, 1080×1920 vertical, 30 fps). Its accent is `#E11D48` because that is what this film was made with. **Copy the technique, never the accent and never the shots.**

## 11 · [v2.4] Viewer feedback — guidance, not law (follower review of the 16:9 Japan film, 2026-12-26)

> Hossein: use this feedback as **help, not as rules to follow blindly**. It is one viewer's opinion. Weigh each point against the film, the narration and Hossein's own rules (which always win); apply it where it makes the film better, ignore it where it doesn't. Numbers below are starting points, not limits.

- **"Looks AI-made."** Worth watching for: template sameness, perfect symmetry, evenly spaced everything, generic icons. Prefer choices that feel designed for *this* sentence (real photos/UI, hand-made imperfection) — without losing the MONO v2 look.
- **"Transitions and SFX repeat a lot."** Ask per scene whether a transition is earned; often keeping the page and changing what's on it reads better. Vary transition kinds and samples. (Starting point: transitions at real section changes.)
- **"SFX channel too loud."** Check the SFX bus against the voice on phone speakers; lower it if it competes with the narration (try ~−6 dB and listen).
- **"Animation rhythm too fast for an explainer."** Check readability: does the viewer have time to read each reveal? Slow down where they don't; keep energy where the narration is fast.
- **"Sudden moves / shake / glitch only for emphasis synced to narration."** Good default: tie these to a stressed word; keep them rare so they stay strong.
