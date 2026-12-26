# Changelog

## v2.1 — 2026-12-26 · Hossein's review of the 16:9 Japan film

Every item below is now binding (see `STYLE_MONO_V2.md`, marked **[v2.1]**).

### Transitions
1. **Type-mask word on an EMPTY page.** The flying word (`چین`, `13%`, `LLM`) used to grow over the old scene, so its elements stayed visible around the word until it reached the camera. Now: the old page clears into one blank field (opposite tone of the next world) → the word sits alone with the next world only inside its letters → it travels to camera with a soft-landing exponential zoom. (`engine/trans2.py · t_typemask`)
2. **Transition bug fixed — no flashback of the old scene.** The misregistration slide was inverted (showed the next scene first, then the old one — e.g. `$64.6B` — then snapped). Direction fixed, no more `np.roll` wrap-around. (`t_misreg`)
3. **Smooth passes, not dry jumps.** All transitions go through `trans2.run()`: soft camera carry (outgoing ≤ 3 % push, incoming 103 % → 100 % settle) + time-stretch to the window; all windows ~1.6× longer, minimum 0.8 s. The invert slice no longer flickers, scatters or flashes — it's a clean staggered band slide.
4. **New QA tool** `tools/check_transitions.py` — flags BACKTRACK / SNAP / non-landing / short windows and writes strips to `qa/`. Must pass before every full render.

### Look
5. **Real images, Vox style** (§2a): real photos of what the narrator names, in the house print treatment (halftone / duotone / accent duotone), torn-paper or cut-out sticker shapes, tape, marker callouts. New tool `tools/vox_photo.py` (cut-out via `rembg`, light `u2netp` model). Blender / 3D: **not** adopted.
6. **Accurate objects** (§2b): real photo cut-outs or silhouettes traced from photos; pro icon sets; no primitive stand-ins (the robot and the Shinkansen were wrong).
7. **16:9 scale & legibility** (§2c): hero 45–65 % of frame height, minimum type sizes, layout ledger (no same layout twice in a row), something meaningful moves every ≤ 2.5 s.
8. **Less clutter:** no per-scene `UNIT xx` kicker tags; bleed-off background words optional, rare and never cut into half-letters.

### Audio
9. **No synthesized music bed ever.** Real, licensed, human-made tracks only (`skills/music-sfx`), mixed with `tools/mix_music.py`.

### Thumbnail (`skills/thumbnail`)
10. **Text always RIGHT, images / symbols always LEFT.**
11. **Real things in Vox collage style:** real flag (e.g. Hinomaru), real logos, real photo cut-outs.
12. Accurate objects, no tiny English corner captions, no half-cut bleed word.

## v2.2 — 2026-12-26 · Approved thumbnail formula
- `skills/thumbnail/SKILL.md` §0.6: exact fonts (headline + punchline **Lalezar Regular** 250 / 230 px with stepped hard print shadow; subtitle **Vazirmatn Black** 70 px, two lines), ink brush underline under the key words, direct wording, text right / visuals left, one bespoke illustrated fusion hero (robot samurai) with sticker border, real flag + real logo behind it, uniform patterned background (seigaiha), light theme default.
- Rejected approaches documented: halftoned real machine photos, primitive/icon vectors, Reem Kufi subtitle, plain backgrounds, dark torn panel with robot hand.
- `examples/thumbnail-v2.2/`: approved thumbnail, evolution board, standalone `thumb_samurai.py`, hero prompt pattern. `fonts/Lalezar-Regular.ttf` (+ OFL) added.
- Clarified (Hossein): only the fonts, layout, brush, wording, hero quality bar and background principle are fixed; the samurai / flag / logo / seigaiha are the Japan example and must not be reused.

## v2.3 — 2026-12-26 · External skills bundled + routing

So that any AI reading this repo also uses the best open skills for each step — **without** changing the TREXU MONO v2 look.

1. **`external/`** — one bundle per source repo (`external/<owner>__<repo>.md`) for 23 third-party skill repos: header (source URL, licence + copyright, fetch date, pipeline step) and the selected `SKILL.md` texts plus small essential references, unmodified. Index and licence notices in `external/README.md`. Repos without a licence (NoizAI/skills, vibe-motion/skills) are **link-only** with a summary in our own words.
2. **Routing** — new section *External skills — read the matching ones before each step* near the top of `SKILL.md` (task → bundle → section), and an *External skills to read for this step* block in every `skills/<step>/SKILL.md`.
3. **Precedence rule (binding):** `STYLE_MONO_V2.md` › `TASTE.md` › `CHANNEL.md` › Hossein's rules › `SKILL.md` › external skills. External skills give technique, process, QA and code only — never the look (strictly 2D, one accent, no 3D/shaders/glow, Persian RTL, voice-first audio, real licensed music only, thumbnail §0.6).
4. **`tools/fetch_external_skills.sh`** — clones all 23 originals into `external/_cache/` (gitignored) for full scripts/references.
5. **Deliberately excluded:** 3D / shader / glow skills (Hmzbo threejs & wgpu-shaders, Darkshanu shader-procedural-bg, most of vibe-motion), off-niche commercial templates, LinkedIn-only, avatar/Blender and office-document skills.

## v2.4 — 2026-12-26 · Follower feedback
- STYLE_MONO_V2 §11: follower feedback recorded as guidance to weigh (not hard rules): AI-look, repetition of transitions/SFX, SFX level, explainer rhythm, emphasis-only glitch. music-sfx updated.
