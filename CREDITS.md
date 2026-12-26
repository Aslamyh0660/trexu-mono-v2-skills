# CREDITS.md · Every skill, repo and asset this system was built from

This repo (`TREXU MONO v2` skill package) was assembled by reusing, studying and remixing open skill repositories. This file lists **every one of them** with its exact link, grouped by **how** it was used.

- **Section 1 — Directly used / applied** in building this repo and the approved example film.
- **Section 2 — Studied / optional ecosystem references** (read during exploration; not executed in the v2 2D render).
- **Section 3 — Bundled assets, fonts and libraries.**

All links were checked and resolve publicly (HTTP 200) on 2026-12-25.

---

## 1 · Directly used (applied in this system)

### Base repo & assets

- **[Aslamyh0660/one-take-motion-mono-skills](https://github.com/Aslamyh0660/one-take-motion-mono-skills)**
  What was taken: the repository structure; the channel workflow skills kept unchanged here (`skills/topic-ideas`, `skills/narration-script`, `skills/voice-audio-prep`, `skills/music-sfx`, `skills/title-description`, `skills/upload-publishing`, `skills/analytics-review`); the channel documents `CHANNEL.md`, `TASTE.md`, `FROM_HARK.md`, `BEHIND_THE_SCENES.md`; the Remotion `template/` kit and its fonts; `assets/sfx/` (MIT, reelcn); `tools/` (`accent_from_thumb.py`, `transcribe.py`, `contact_sheet.py`, `mix_music.py`, `stills.sh`, `tighten_silences.py`). The `STYLE_MONO.md` monochrome visual law was superseded by `STYLE_MONO_V2.md`, and the motion + thumbnail skills were rewritten as TREXU MONO v2 (2D editorial print-motion).

- **[Aslamyh0660/one-take-motion-skills](https://github.com/Aslamyh0660/one-take-motion-skills)**
  The parent (colour) edition of the same channel skill set: source of the original channel workflow, brand rules, tone and production pipeline that the mono edition and v2 inherit.

### Motion direction & easing — directly applied

- **[iart-ai/motion-skills](https://github.com/iart-ai/motion-skills)**
  Skills used: `skills/motion-art-direction` and `skills/animation-principles`.
  Applied in `STYLE_MONO_V2.md § 5` and `SKILL.md § D`:
  - the **`Premium / Calm-Sharp`** motion personality (easing family, base timing unit, stagger rhythm, motion intensity, hold discipline);
  - easing curves — enter `cubic-bezier(0.22, 1, 0.36, 1)`, exit `cubic-bezier(0.7, 0, 0.84, 0)`, travel `cubic-bezier(0.65, 0, 0.35, 1)`, and the single `cubic-bezier(0.34, 1.56, 0.64, 1)` punch reserved for rubber stamps;
  - base timing unit **0.4 s**; **40–80 ms** stagger capped at ~700 ms for a group;
  - the **1/3 rule** (distance: no element travels more than ~1/3 of the screen without an intermediate keyframe; simultaneity: no more than ~1/3 of 3+ elements in active motion at once);
  - hold discipline (**≥ 0.3–0.6 s** clean hold after a major reveal), the **three motion layers** (hero / support / texture), and "no looping text the viewer is still reading".

### RTL Persian typography & QA loop — directly applied

- **[aminghaseminia/blender-animation-skill](https://github.com/aminghaseminia/blender-animation-skill)**
  Skill used: `motion-design`.
  Applied: RTL Persian typography rules (correct shaping, ZWNJ, Latin digits in an LTR box), the single-accent discipline (one accent per beat, never two competing hues), and the **preview → inspect → fix → validate** QA loop that became `SKILL.md § Step 7` (render stills, open them, fix, re-render).

### Educational framing — directly applied

- **[zeative/motion-educator](https://github.com/zeative/motion-educator)**
  Applied: the **"explains itself on mute"** test (a viewer with the sound off must understand the subject in 1 second) and the fact-checked-visuals rule (every number/diagram must match the narration; no invented figures — see the "no unverified numerical claims" rule in `STYLE_MONO_V2.md § 7–8`).

### Visual craft & beat-by-beat QA — directly applied

- **[aicodedecode/awesome-muse-skills](https://github.com/aicodedecode/awesome-muse-skills)**
  Skills used: `3d-designer` (silhouette-first thinking, contrast & post-grade principles — applied here to **2D halftone silhouettes**, hard offset shadows and tonal contrast, never to 3D geometry) and `ai-video-prompts` (the **beat-by-beat visual check** rule: evaluate every beat, not just the overall video — `SKILL.md § Step 7` scoring table).

---

## 2 · Studied / optional ecosystem references (NOT run directly in the v2 2D render)

These were read for pacing, pipeline or ecosystem ideas; none of their code or tooling runs in the v2 2D render.

- **[Swarzox/explainer-3d](https://github.com/Swarzox/explainer-3d)** — studied for cutaway/explainer pacing during exploration; its 3D direction is **rejected** for this style.
- **[Curated thread by @MatinSenPai](https://x.com/MatinSenPai/status/2127343462731116701)** — curated reading/links thread studied while exploring motion skills.
- **[CloudAI-X/threejs-skills](https://github.com/CloudAI-X/threejs-skills)** — three.js/WebGL skill collection; studied as the 3D alternative we explicitly did not use.
- **[m-bain/whisperX](https://github.com/m-bain/whisperX)** — word-level transcription/alignment; documented as an **alternative** to `faster-whisper` for word timestamps.
- **[snakers4/silero-vad](https://github.com/snakers4/silero-vad)** — voice activity detection; studied for whisper VAD / silence handling.
- **[AgriciDaniel/claude-shorts](https://github.com/AgriciDaniel/claude-shorts)** — short-form pipeline patterns studied for Shorts structure.
- **[kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill)** — ffmpeg workflow recipes studied for encode/checks.

---

## 3 · Bundled assets, fonts and libraries

| Item | Where in this repo | Source / licence |
|---|---|---|
| Soft SFX pack (pops, ticks, clicks, chimes, sparkles, swishes, whooshes, risers, impacts, coins, typing, each with `-alt`) | `assets/sfx/` | reelcn — https://reelcn.dev — MIT (inherited from the base repo) |
| **Vazirmatn** (Black, ExtraBold, Bold, Medium, Regular) — Persian | `template/public/fonts/*.woff2`, `examples/trexu-mono-v2/fonts/Vazirmatn-*.ttf` | Saber Rastikerdar — https://github.com/rastikerdar/vazirmatn — SIL Open Font License 1.1 |
| **Inter** (Black, ExtraBold, Bold, SemiBold, Medium) — Latin | `template/public/fonts/Inter.ttf`, `examples/trexu-mono-v2/fonts/Inter-*.ttf` | Rasmus Andersson — https://rsms.me/inter/ — SIL Open Font License 1.1 |
| **JetBrains Mono** (Bold, Medium, Regular) — code / tracked tags | `template/public/fonts/JetBrainsMono.ttf`, `examples/trexu-mono-v2/fonts/JetBrainsMono-*.ttf` | JetBrains — https://github.com/JetBrains/JetBrainsMono — SIL Open Font License 1.1 |
| Remotion template kit | `template/` | from the base repo (Remotion 4.0.548, React 19) |
| Python engine libraries | `examples/trexu-mono-v2/engine/` | Pillow (MIT-CMU), OpenCV (Apache-2.0), NumPy (BSD-3), arabic-reshaper (MIT), python-bidi (LGPL), faster-whisper (MIT), ffmpeg |
| `tools/accent_from_thumb.py` | `tools/` | from the base repo — derives the film's accent hex from a thumbnail |

---

## 4 · External skills bundled in `external/` (v2.3, fetched 2026-12-26)

Read before each step per the routing in `SKILL.md` → *External skills — read the matching ones before each step*. They supply technique, process, QA and code only; `STYLE_MONO_V2.md`, `TASTE.md`, `CHANNEL.md` and Hossein's rules always override them. Licence notices: `external/README.md`.

| Repo | Licence | Mode | Pipeline step | Bundle |
|---|---|---|---|---|
| [iart-ai/motion-skills](https://github.com/iart-ai/motion-skills) | MIT | vendored | Motion (art direction, easing, Remotion, charts, infographics, lower thirds, b-roll) | `external/iart-ai__motion-skills.md` |
| [iart-ai/awesome-motion-skills](https://github.com/iart-ai/awesome-motion-skills) | CC0-1.0 | vendored | Motion (catalogue of motion skills) | `external/iart-ai__awesome-motion-skills.md` |
| [unclejobs-ai/motion-video-skill](https://github.com/unclejobs-ai/motion-video-skill) | MIT | vendored | Motion (plan → build → verify; reference analysis; QA) | `external/unclejobs-ai__motion-video-skill.md` |
| [skillandhq/creative-skills](https://github.com/skillandhq/creative-skills) | Apache-2.0 | vendored | Motion + thumbnail layout (kinetic type, marker emphasis, editorial/Swiss/data posters) | `external/skillandhq__creative-skills.md` |
| [Mort1d/motion-graphics-skills](https://github.com/Mort1d/motion-graphics-skills) | MIT | vendored | Motion (code-rendered motion graphics, scene cookbook, story-and-motion, sound design) | `external/Mort1d__motion-graphics-skills.md` |
| [Hmzbo/animation-skills](https://github.com/Hmzbo/animation-skills) | MIT | vendored | Motion (Remotion, GSAP, Motion Canvas, Manim — 2D engines only) | `external/Hmzbo__animation-skills.md` |
| [Darkshanu/motion-graphics-skills](https://github.com/Darkshanu/motion-graphics-skills) | MIT | vendored | Motion (storyboard, kinetic typography, spring physics, Lottie, broadcast export QA) | `external/Darkshanu__motion-graphics-skills.md` |
| [VasiniDevi/motion-skills](https://github.com/VasiniDevi/motion-skills) | MIT (declared in README; no LICENSE file in repo) | vendored | Motion (Python scene/timeline engine, keyframe engine, templates) | `external/VasiniDevi__motion-skills.md` |
| [charetterat/awesome-agent-motion-skills](https://github.com/charetterat/awesome-agent-motion-skills) | CC BY 4.0 | vendored | Motion (curated catalogue of agent motion skills) | `external/charetterat__awesome-agent-motion-skills.md` |
| [greg-prospyr/thumbcraft-skills](https://github.com/greg-prospyr/thumbcraft-skills) | MIT | vendored | Thumbnail | `external/greg-prospyr__thumbcraft-skills.md` |
| [charlie947/social-media-skills](https://github.com/charlie947/social-media-skills) | MIT | vendored | Thumbnail | `external/charlie947__social-media-skills.md` |
| [ArnavPuri/designskills](https://github.com/ArnavPuri/designskills) | MIT | vendored | Thumbnail + design QA (thumbnail, type, colour, layout, critique, motion design, infographic) | `external/ArnavPuri__designskills.md` |
| [yihui-dev/skillry-skills](https://github.com/yihui-dev/skillry-skills) | MIT | vendored | Motion beats for creator videos (chapter stamps, keyword captions, diagrams, comparisons, spotlights) + paper-cutout story video | `external/yihui-dev__skillry-skills.md` |
| [eachlabs/skills](https://github.com/eachlabs/skills) | MIT (declared in README and package.json; no LICENSE file) | vendored | Audio (TTS/STT/voice processing, music) + image edit for thumbnail cut-outs | `external/eachlabs__skills.md` |
| [MengTo/Skills](https://github.com/MengTo/Skills) | MIT | vendored | Audio (ElevenLabs TTS) + video QA + shot-transition motion | `external/MengTo__Skills.md` |
| [ericporres/voice-as-a-skill](https://github.com/ericporres/voice-as-a-skill) | Apache-2.0 | vendored | Narration voice (writing voice / tone skill scaffold — NOT audio) | `external/ericporres__voice-as-a-skill.md` |
| [ravsau/youtuber-skills](https://github.com/ravsau/youtuber-skills) | MIT | vendored | Script, packaging, title/description, tags, retention, analytics, pre-publish gate | `external/ravsau__youtuber-skills.md` |
| [Jakeschincariol/youtube-agent-skill](https://github.com/Jakeschincariol/youtube-agent-skill) | MIT | vendored | Script, packaging, SEO, chapters, retention, audit | `external/Jakeschincariol__youtube-agent-skill.md` |
| [michaelboeding/skills](https://github.com/michaelboeding/skills) | MIT | vendored | Script/production orchestration + voice/music/audio generation | `external/michaelboeding__skills.md` |
| [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills) | MIT | vendored | Pipeline: video strategy, YouTube data/transcripts, video direction, beat board (VO timing), animatic, conform/loudness, humanizing copy | `external/alirezarezvani__claude-skills.md` |
| [anthropics/skills](https://github.com/anthropics/skills) | Apache-2.0 (per-skill LICENSE.txt) | vendored | Design craft + skill maintenance (canvas/poster design, frontend/React craft, skill authoring) | `external/anthropics__skills.md` |
| [NoizAI/skills](https://github.com/NoizAI/skills) | None found (no LICENSE file, no licence statement) | link-only | Audio (TTS, sound FX, speech-to-text, characteristic voice) | `external/NoizAI__skills.md` |
| [vibe-motion/skills](https://github.com/vibe-motion/skills) | None found (no LICENSE file; some preview media CC BY-NC 4.0; printed-curtain engine CC BY-SA 4.0) | link-only | Motion (procedural render recipes) | `external/vibe-motion__skills.md` |

---

## Where each link lives in this repo

- `STYLE_MONO_V2.md § 5` cites the iart-ai motion-skills motion language as the source of `Premium / Calm-Sharp`.
- `SKILL.md § I` and `README.md` repeat the short credit list and point here.
- `external/README.md` indexes the 23 v2.3 external skill bundles; `SKILL.md` and each `skills/<step>/SKILL.md` route to them.
- `examples/trexu-mono-v2/README.md` lists the specific inputs and tools of the approved example film.
