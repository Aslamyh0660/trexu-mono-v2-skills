# External skill bundle · yihui-dev/skillry-skills

| | |
|---|---|
| Source | https://github.com/yihui-dev/skillry-skills (branch `main`) |
| Licence | MIT |
| Copyright | Copyright (c) 2026 Skillry (https://skillry.dev) |
| Fetched | 2026-12-26 (shallow clone) |
| Pipeline step | Motion beats for creator videos (chapter stamps, keyword captions, diagrams, comparisons, spotlights) + paper-cutout story video |
| Mode | vendored text, unmodified, under the licence above |

> **Precedence:** `STYLE_MONO_V2.md`, `TASTE.md`, `CHANNEL.md` and Hossein's rules always override anything below. Use this for technique, process, QA and code — never to change the look (strictly 2D paper/ink, ONE accent, no 3D/shaders/glow, Persian RTL, voice-first audio, real licensed music only, thumbnail §0.6).

## Contents

- `skills/bs-creatormotion-cards-action-checklist` — https://github.com/yihui-dev/skillry-skills/tree/main/skills/bs-creatormotion-cards-action-checklist
- `skills/bs-creatormotion-cards-card-counter` — https://github.com/yihui-dev/skillry-skills/tree/main/skills/bs-creatormotion-cards-card-counter
- `skills/bs-creatormotion-cards-chat-stack` — https://github.com/yihui-dev/skillry-skills/tree/main/skills/bs-creatormotion-cards-chat-stack
- `skills/bs-creatormotion-chapter-character-reveal` — https://github.com/yihui-dev/skillry-skills/tree/main/skills/bs-creatormotion-chapter-character-reveal
- `skills/bs-creatormotion-chapter-title-stamp` — https://github.com/yihui-dev/skillry-skills/tree/main/skills/bs-creatormotion-chapter-title-stamp
- `skills/bs-creatormotion-collage-evidence-summary` — https://github.com/yihui-dev/skillry-skills/tree/main/skills/bs-creatormotion-collage-evidence-summary
- `skills/bs-creatormotion-comparison-calculation-roi` — https://github.com/yihui-dev/skillry-skills/tree/main/skills/bs-creatormotion-comparison-calculation-roi
- `skills/bs-creatormotion-comparison-feature-matrix` — https://github.com/yihui-dev/skillry-skills/tree/main/skills/bs-creatormotion-comparison-feature-matrix
- `skills/bs-creatormotion-comparison-line-trend` — https://github.com/yihui-dev/skillry-skills/tree/main/skills/bs-creatormotion-comparison-line-trend
- `skills/bs-creatormotion-comparison-paired-swap` — https://github.com/yihui-dev/skillry-skills/tree/main/skills/bs-creatormotion-comparison-paired-swap
- `skills/bs-creatormotion-diagram-cycle-build` — https://github.com/yihui-dev/skillry-skills/tree/main/skills/bs-creatormotion-diagram-cycle-build
- `skills/bs-creatormotion-diagram-decompose-scan` — https://github.com/yihui-dev/skillry-skills/tree/main/skills/bs-creatormotion-diagram-decompose-scan
- `skills/bs-creatormotion-diagram-timeline-nodes` — https://github.com/yihui-dev/skillry-skills/tree/main/skills/bs-creatormotion-diagram-timeline-nodes
- `skills/bs-creatormotion-pip-chat-response` — https://github.com/yihui-dev/skillry-skills/tree/main/skills/bs-creatormotion-pip-chat-response
- `skills/bs-creatormotion-split-chart-swap` — https://github.com/yihui-dev/skillry-skills/tree/main/skills/bs-creatormotion-split-chart-swap
- `skills/bs-creatormotion-split-phone-callouts` — https://github.com/yihui-dev/skillry-skills/tree/main/skills/bs-creatormotion-split-phone-callouts
- `skills/bs-creatormotion-spotlight-metric-to-detail` — https://github.com/yihui-dev/skillry-skills/tree/main/skills/bs-creatormotion-spotlight-metric-to-detail
- `skills/bs-creatormotion-spotlight-region-callout` — https://github.com/yihui-dev/skillry-skills/tree/main/skills/bs-creatormotion-spotlight-region-callout
- `skills/bs-creatormotion-transition-polygon-wipe` — https://github.com/yihui-dev/skillry-skills/tree/main/skills/bs-creatormotion-transition-polygon-wipe
- `skills/bs-creatormotion-type-copy-correction` — https://github.com/yihui-dev/skillry-skills/tree/main/skills/bs-creatormotion-type-copy-correction
- `skills/bs-creatormotion-type-keyword-caption` — https://github.com/yihui-dev/skillry-skills/tree/main/skills/bs-creatormotion-type-keyword-caption
- `skills/bs-creatormotion-type-question-bubble` — https://github.com/yihui-dev/skillry-skills/tree/main/skills/bs-creatormotion-type-question-bubble
- `skills/bs-creatormotion-type-title-takeover` — https://github.com/yihui-dev/skillry-skills/tree/main/skills/bs-creatormotion-type-title-takeover
- `skills/bs-creatormotion-type-topic-cloud` — https://github.com/yihui-dev/skillry-skills/tree/main/skills/bs-creatormotion-type-topic-cloud
- `skills/bs-paper-cutout-story-video` — https://github.com/yihui-dev/skillry-skills/tree/main/skills/bs-paper-cutout-story-video


---

## SKILL `skills/bs-creatormotion-cards-action-checklist`
Source: https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-cards-action-checklist/SKILL.md

---
name: bs-creatormotion-cards-action-checklist
description: Track a screen demonstration with a checklist that completes at matching moments. Keep the checklist and media aligned in one composition.
---

### Synchronized Action Checklist

Use this Skill when the explanation benefits from this exact visual relationship: visible task list + screen media → timed checks → completed state.

Preserve the defining sequence. Read `references/motion-spec.md` before editing the composition. Keep labels concise enough for the canvas in every aspect ratio; keep supporting labels at least 24 px. Use the same content and timing across the four supplied styles.

#### Content controls

- `tasks`: default `[{"label": "Review the notes", "at": 1.4}, {"label": "Choose one action", "at": 3.1}, {"label": "Try it this week", "at": 4.8}]`.
- `screenTitle`: default `"Session checklist"`.
- `presenter`: default `false`.

- `screenMediaKey`: key in `images` for a real local screen recording; default `screen-recording`. Without it, the example reuses the bundled generated mobileScreen image. The editable checklist shows demonstration timing; the still image is not a synchronized screen recording. When a recording is supplied, set each task `at` value from the actual recording.

The renderer accepts local `images` and presenter `media` where the composition uses them. Reuse the bundled generated image defaults when no reference is supplied; explicit user images override the named slots. Photos, covers, content imagery and chat avatars must remain real raster images, never HTML placeholder drawings. Read `references/image-policy.md` and `references/default-image-slots.md` for material selection and replacement keys.

#### Build and review

From the extracted Skill directory, create a composition with a JSON content file:

```sh
node scripts/create.mjs --out ./output/my-video --style white-yellow --data ./content.json --aspect 16:9 --resolution 4k
```

For presenter scenes, add `--media ./presenter.mp4` when required. Image defaults are automatic; add `--images ./images.json` only to replace or extend named image slots. Its local paths resolve relative to the image JSON file. The other styles are `charcoal-lime` and `midnight-ice`.

Then inspect and render the created composition:

```sh
npx --yes hyperframes@0.8.30 inspect ./output/my-video --json
npx --yes hyperframes@0.8.30 render ./output/my-video --output ./output/my-video.mp4 --fps 30 --quality high --strict
```

Use the package renderer with local content, a selected style and any required local media. Preserve the module's deterministic GSAP timeline. Check the first visible state, each relationship change and the final reading hold. Inspect the rendered video for cropping, overlapping labels and incorrect connector endpoints. A presenter take must cover its entire visible interval; the default media window is at most 6.8 seconds.

#### Scope

Rows already exist; state updates are tied to demonstrated actions and cannot be replaced by arbitrary entrance staggering.


#### Reference-led shot treatment

The list is now a compact paper note beside a more physical phone frame, with plain square boxes and stroke-drawn checks. Supplied screen video still replaces the neutral example. Check timing remains driven by the actual task at values; no fabricated screen metrics are introduced. Follow the authored direction and timing in `references/motion-spec.md`. Keep replacement text within the same visual hierarchy.

#### Typography

Smiley Sans (Deyi Hei) sets titles, copy and labels in every language, Latin and Chinese alike. It is one slanted display weight, so hierarchy comes from size, colour and spacing rather than weight. IBM Plex Mono sets axis ticks, ordinals, counters and small labels so numbers keep a stable width. Noto Sans SC stays behind Smiley Sans for rare Chinese characters; pass `--zh-font noto-sans-sc` to set Chinese content in Noto Sans SC instead. A supplied `--font` always wins. `build.json` records the choice under `typography`.

#### Image material contract

`mobileScreen` supplies the default raster screen image. A user-supplied key named by `screenMediaKey` (default `screen-recording`) takes priority and may hold a local screenshot or recording. Keep the left-hand checkbox timing editable; align task `at` values to actual user recordings instead of implying that a still image contains a real timed interaction.

Follow [the image policy](references/image-policy.md) before adapting visual content. Photos, covers, document imagery and chat avatars use actual raster assets. Without user references, reuse the generated defaults in [the slot map](references/default-image-slots.md); do not ask for every image. User-specified images replace the corresponding slots first. Keep typography, vector diagrams, masks and movement editable in HyperFrames. New image subjects require the available image-generation tool (image2 when exposed), with actual provider/model provenance; no silent HTML substitute. Required presenter video and aligned alpha mattes remain separate inputs.

#### Aspect ratio, resolution and caption safe area

Settle these with the user before the first build and keep them for the whole series.

- **Aspect ratio**: `--aspect 16:9`, `9:16`, `4:3` or `3:4`. Each has its own native layout. With footage, read its size with ffprobe and use its ratio when it is one of the four; otherwise propose the nearest one (the footage is centre-cropped) and ask the user to confirm. Without footage, ask the user to choose.
- **Resolution**: always ask, recommending 4K. `--resolution 4k` (default, short side 2160), `2k` (1440) or `1080p` (1080): a 4K 9:16 segment is 2160×3840, a 4K 4:3 segment 2880×2160.
- **Caption safe area**: the bottom of the frame is kept free for the creator's subtitles (and the platform's captions and buttons on Shorts, Reels and TikTok). The effect places its text and graphics above it; do not move them into that band.

---

#### Part of Skillry · CreatorMotion

This skill is a free individual motion effect from **CreatorMotion** on [Skillry](https://skillry.dev).

- Looking for the full **CreatorMotion** master collection (122+ motion effects, automatic scene selection, and multi-clip assembly)? Explore [skillry.dev](https://skillry.dev).
- Connect Skillry MCP or browse all 87 free skills: `npx --yes skillry-cli@latest mcp` · [github.com/yihui-dev/skillry-skills](https://github.com/yihui-dev/skillry-skills)

---

## SKILL `skills/bs-creatormotion-cards-card-counter`
Source: https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-cards-card-counter/SKILL.md

---
name: bs-creatormotion-cards-card-counter
description: Add repeated cards while updating a total in lockstep. Resolve the accumulation with a summary badge.
---

### Accumulating Cards and Counter

Use this Skill when the explanation benefits from this exact visual relationship: new cards accumulate → linked count/value steps → summary.

Preserve the defining sequence. Read `references/motion-spec.md` before editing the composition. Keep labels concise enough for the canvas in every aspect ratio; keep supporting labels at least 24 px. Use the same content and timing across the four supplied styles.

#### Content controls

- `items`: default `["Session 1", "Session 2", "Session 3", "Session 4", "Session 5", "Session 6"]`.
- `valuePerItem`: default `25`.
- `unit`: default `"minutes"`.
- `summary`: default `"Six small sessions add up"`.

The renderer accepts local `images` and presenter `media` where the composition uses them. Reuse the bundled generated image defaults when no reference is supplied; explicit user images override the named slots. Photos, covers, content imagery and chat avatars must remain real raster images, never HTML placeholder drawings. Read `references/image-policy.md` and `references/default-image-slots.md` for material selection and replacement keys.

#### Build and review

From the extracted Skill directory, create a composition with a JSON content file:

```sh
node scripts/create.mjs --out ./output/my-video --style white-yellow --data ./content.json --aspect 16:9 --resolution 4k
```

For presenter scenes, add `--media ./presenter.mp4` when required. Image defaults are automatic; add `--images ./images.json` only to replace or extend named image slots. Its local paths resolve relative to the image JSON file. The other styles are `charcoal-lime` and `midnight-ice`.

Then inspect and render the created composition:

```sh
npx --yes hyperframes@0.8.30 inspect ./output/my-video --json
npx --yes hyperframes@0.8.30 render ./output/my-video --output ./output/my-video.mp4 --fps 30 --quality high --strict
```

Use the package renderer with local content, a selected style and any required local media. Preserve the module's deterministic GSAP timeline. Check the first visible state, each relationship change and the final reading hold. Inspect the rendered video for cropping, overlapping labels and incorrect connector endpoints. A presenter take must cover its entire visible interval; the default media window is at most 6.8 seconds.

#### Scope

Here the number changes because new objects accumulate; ratio bridge leaves endpoint objects static and changes the relation between them.


#### Reference-led shot treatment

The entry cards become small receipt strips with a document mark and supplied per-item value. A vertical counter sheet gives count and aggregate separate visual levels; synchronized numbers change on each arrival, then a plain concluding line resolves the sequence. Follow the authored direction and timing in `references/motion-spec.md`. Keep replacement text within the same visual hierarchy.

#### Typography

Smiley Sans (Deyi Hei) sets titles, copy and labels in every language, Latin and Chinese alike. It is one slanted display weight, so hierarchy comes from size, colour and spacing rather than weight. IBM Plex Mono sets axis ticks, ordinals, counters and small labels so numbers keep a stable width. Noto Sans SC stays behind Smiley Sans for rare Chinese characters; pass `--zh-font noto-sans-sc` to set Chinese content in Noto Sans SC instead. A supplied `--font` always wins. `build.json` records the choice under `typography`.

#### Image material contract

`itemImage1` through `itemImage8` supply the item images (six are used by the default content). Keep each item label and the accumulated count editable; do not replace the item imagery with generic HTML card filler.

Follow [the image policy](references/image-policy.md) before adapting visual content. Photos, covers, document imagery and chat avatars use actual raster assets. Without user references, reuse the generated defaults in [the slot map](references/default-image-slots.md); do not ask for every image. User-specified images replace the corresponding slots first. Keep typography, vector diagrams, masks and movement editable in HyperFrames. New image subjects require the available image-generation tool (image2 when exposed), with actual provider/model provenance; no silent HTML substitute. Required presenter video and aligned alpha mattes remain separate inputs.

#### Aspect ratio, resolution and caption safe area

Settle these with the user before the first build and keep them for the whole series.

- **Aspect ratio**: `--aspect 16:9`, `9:16`, `4:3` or `3:4`. Each has its own native layout. With footage, read its size with ffprobe and use its ratio when it is one of the four; otherwise propose the nearest one (the footage is centre-cropped) and ask the user to confirm. Without footage, ask the user to choose.
- **Resolution**: always ask, recommending 4K. `--resolution 4k` (default, short side 2160), `2k` (1440) or `1080p` (1080): a 4K 9:16 segment is 2160×3840, a 4K 4:3 segment 2880×2160.
- **Caption safe area**: the bottom of the frame is kept free for the creator's subtitles (and the platform's captions and buttons on Shorts, Reels and TikTok). The effect places its text and graphics above it; do not move them into that band.

---

#### Part of Skillry · CreatorMotion

This skill is a free individual motion effect from **CreatorMotion** on [Skillry](https://skillry.dev).

- Looking for the full **CreatorMotion** master collection (122+ motion effects, automatic scene selection, and multi-clip assembly)? Explore [skillry.dev](https://skillry.dev).
- Connect Skillry MCP or browse all 87 free skills: `npx --yes skillry-cli@latest mcp` · [github.com/yihui-dev/skillry-skills](https://github.com/yihui-dev/skillry-skills)

---

## SKILL `skills/bs-creatormotion-cards-chat-stack`
Source: https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-cards-chat-stack/SKILL.md

---
name: bs-creatormotion-cards-chat-stack
description: Add chat messages into a stable conversation shell. Preserve message wrapping and the shared input area as the stack grows.
---

### Chat Message Stack

Use this Skill when the explanation benefits from this exact visual relationship: shell → message one → message two → wrapped final message.

Preserve the defining sequence. Read `references/motion-spec.md` before editing the composition. Keep labels concise enough for the canvas in every aspect ratio; keep supporting labels at least 24 px. Use the same content and timing across the four supplied styles.

#### Content controls

- `messages`: default `["What should I work on today?", "Choose one task that would make tomorrow easier.", "Make the first step small enough to finish in fifteen minutes."]`.
- `placeholder`: default `"Write the next question"`.

The renderer accepts local `images` and presenter `media` where the composition uses them. Reuse the bundled generated image defaults when no reference is supplied; explicit user images override the named slots. Photos, covers, content imagery and chat avatars must remain real raster images, never HTML placeholder drawings. Read `references/image-policy.md` and `references/default-image-slots.md` for material selection and replacement keys.

#### Build and review

From the extracted Skill directory, create a composition with a JSON content file:

```sh
node scripts/create.mjs --out ./output/my-video --style white-yellow --data ./content.json --aspect 16:9 --resolution 4k
```

For presenter scenes, add `--media ./presenter.mp4` when required. Image defaults are automatic; add `--images ./images.json` only to replace or extend named image slots. Its local paths resolve relative to the image JSON file. The other styles are `charcoal-lime` and `midnight-ice`.

Then inspect and render the created composition:

```sh
npx --yes hyperframes@0.8.30 inspect ./output/my-video --json
npx --yes hyperframes@0.8.30 render ./output/my-video --output ./output/my-video.mp4 --fps 30 --quality high --strict
```

Use the package renderer with local content, a selected style and any required local media. Preserve the module's deterministic GSAP timeline. Check the first visible state, each relationship change and the final reading hold. Inspect the rendered video for cropping, overlapping labels and incorrect connector endpoints. A presenter take must cover its entire visible interval; the default media window is at most 6.8 seconds.

#### Scope

Messages have variable height inside a fixed conversation shell; equal list rows omit that layout responsibility.


#### Reference-led shot treatment

The thick rounded application panel is removed. A broad conversation canvas contains compact dark speech balloons with matching solid tails, one speaker marker and a quiet input line; message widths and heights follow the supplied copy instead of identical large cards. Follow the authored direction and timing in `references/motion-spec.md`. Keep replacement text within the same visual hierarchy.

#### Typography

Smiley Sans (Deyi Hei) sets titles, copy and labels in every language, Latin and Chinese alike. It is one slanted display weight, so hierarchy comes from size, colour and spacing rather than weight. IBM Plex Mono sets axis ticks, ordinals, counters and small labels so numbers keep a stable width. Noto Sans SC stays behind Smiley Sans for rare Chinese characters; pass `--zh-font noto-sans-sc` to set Chinese content in Noto Sans SC instead. A supplied `--font` always wins. `build.json` records the choice under `typography`.

#### Image material contract

`chatAvatar` supplies the real portrait in the conversation speaker marker. The bundled generated portrait is automatic; replace this slot when the user names a person or provides an avatar. Keep the speech balloons, message wrapping and input line editable.

Follow [the image policy](references/image-policy.md) before adapting visual content. Photos, covers, document imagery and chat avatars use actual raster assets. Without user references, reuse the generated defaults in [the slot map](references/default-image-slots.md); do not ask for every image. User-specified images replace the corresponding slots first. Keep typography, vector diagrams, masks and movement editable in HyperFrames. New image subjects require the available image-generation tool (image2 when exposed), with actual provider/model provenance; no silent HTML substitute. Required presenter video and aligned alpha mattes remain separate inputs.

#### Aspect ratio, resolution and caption safe area

Settle these with the user before the first build and keep them for the whole series.

- **Aspect ratio**: `--aspect 16:9`, `9:16`, `4:3` or `3:4`. Each has its own native layout. With footage, read its size with ffprobe and use its ratio when it is one of the four; otherwise propose the nearest one (the footage is centre-cropped) and ask the user to confirm. Without footage, ask the user to choose.
- **Resolution**: always ask, recommending 4K. `--resolution 4k` (default, short side 2160), `2k` (1440) or `1080p` (1080): a 4K 9:16 segment is 2160×3840, a 4K 4:3 segment 2880×2160.
- **Caption safe area**: the bottom of the frame is kept free for the creator's subtitles (and the platform's captions and buttons on Shorts, Reels and TikTok). The effect places its text and graphics above it; do not move them into that band.

---

#### Part of Skillry · CreatorMotion

This skill is a free individual motion effect from **CreatorMotion** on [Skillry](https://skillry.dev).

- Looking for the full **CreatorMotion** master collection (122+ motion effects, automatic scene selection, and multi-clip assembly)? Explore [skillry.dev](https://skillry.dev).
- Connect Skillry MCP or browse all 87 free skills: `npx --yes skillry-cli@latest mcp` · [github.com/yihui-dev/skillry-skills](https://github.com/yihui-dev/skillry-skills)

---

## SKILL `skills/bs-creatormotion-chapter-character-reveal`
Source: https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-chapter-character-reveal/SKILL.md

---
name: bs-creatormotion-chapter-character-reveal
description: A chapter label introduces a headline that becomes readable one character at a time. The completed phrase holds on a quiet full-screen stage.
---

### Chapter Character Reveal

Use this Skill when the brief needs chapter character reveal. Read `references/motion-spec.md` and `references/DESIGN.md` before adapting it. Ask only for essential missing content or media; use the included original example to demonstrate an unspecified detail.

#### Create an editable project

1. Put the replacement content in a JSON object using the input names below.
2. Choose `white-yellow` by default, or `charcoal-lime` or `midnight-ice`. The three styles preserve the same motion and content.
3. Run `node scripts/create.mjs --out /absolute/output/path --data /absolute/content.json --style white-yellow --aspect 16:9 --resolution 4k`.
4. Render with the command printed by the generator, then inspect the start, main change and settled hold.

This is a graphic-only composition; a presenter file is not required.

#### Aspect ratio, resolution and caption safe area

Settle these with the user before the first build and keep them for the whole series.

- **Aspect ratio**: `--aspect 16:9`, `9:16`, `4:3` or `3:4`. Each has its own native layout. With footage, read its size with ffprobe and use its ratio when it is one of the four; otherwise propose the nearest one (the footage is centre-cropped) and ask the user to confirm. Without footage, ask the user to choose.
- **Resolution**: always ask, recommending 4K. `--resolution 4k` (default, short side 2160), `2k` (1440) or `1080p` (1080): a 4K 9:16 segment is 2160×3840, a 4K 4:3 segment 2880×2160.
- **Caption safe area**: the bottom of the frame is kept free for the creator's subtitles (and the platform's captions and buttons on Shorts, Reels and TikTok). The effect places its text and graphics above it; do not move them into that band.

#### Inputs

The effect exports the following complete original example. Change values rather than modifying animation selectors:

```json
{
  "label": "PART 03",
  "title": "Make feedback visible"
}
```

Title glyphs darken at fixed positions. A space is retained as a nonbreaking glyph to preserve readable word spacing. This is not a whole-headline slide.

#### Motion invariants

The small label is established first; fixed-position headline glyphs change from faint to solid from left to right without moving the whole line.

A changed palette or different wording must not replace this movement with a generic card entrance. Keep the geometry, reveal order and layer persistence described in `references/motion-spec.md`.

#### Validation

Run HyperFrames lint, validate and inspect in the generated project. Check contrast, readable bounds and deterministic seeking. Visually review all three styles in all four aspect ratios when changing the module. Inspect the actual rendered video; a successful HTML build is not visual acceptance. Keep all images, fonts, video and scripts local to the generated project.


#### Reference-led shot treatment

A faint oversized diagonal typographic backdrop gives depth without a panel. The label is a hard-edged print strip and the 150px headline resolves rapidly in its final positions, followed by a completely stable reading hold. Follow the authored direction and timing in `references/motion-spec.md`. Keep replacement text within the same visual hierarchy.

#### Typography

Smiley Sans (Deyi Hei) sets titles, copy and labels in every language, Latin and Chinese alike. It is one slanted display weight, so hierarchy comes from size, colour and spacing rather than weight. IBM Plex Mono sets axis ticks, ordinals, counters and small labels so numbers keep a stable width. Noto Sans SC stays behind Smiley Sans for rare Chinese characters; pass `--zh-font noto-sans-sc` to set Chinese content in Noto Sans SC instead. A supplied `--font` always wins. `build.json` records the choice under `typography`.

#### Image material contract

Follow [the image policy](references/image-policy.md) before adapting visual content. Photos, covers, document imagery and chat avatars use actual raster assets. Without user references, reuse the generated defaults in [the slot map](references/default-image-slots.md); do not ask for every image. User-specified images replace the corresponding slots first. Keep typography, vector diagrams, masks and movement editable in HyperFrames. New image subjects require the available image-generation tool (image2 when exposed), with actual provider/model provenance; no silent HTML substitute. Required presenter video and aligned alpha mattes remain separate inputs.

---

#### Part of Skillry · CreatorMotion

This skill is a free individual motion effect from **CreatorMotion** on [Skillry](https://skillry.dev).

- Looking for the full **CreatorMotion** master collection (122+ motion effects, automatic scene selection, and multi-clip assembly)? Explore [skillry.dev](https://skillry.dev).
- Connect Skillry MCP or browse all 87 free skills: `npx --yes skillry-cli@latest mcp` · [github.com/yihui-dev/skillry-skills](https://github.com/yihui-dev/skillry-skills)

---

## SKILL `skills/bs-creatormotion-chapter-title-stamp`
Source: https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-chapter-title-stamp/SKILL.md

---
name: bs-creatormotion-chapter-title-stamp
description: A compact chapter title lands with a slight angular settle, followed by its small ordinal. A geometric aperture connects it to the next scene.
---

### Chapter Title Stamp

Use this Skill when the brief needs chapter title stamp. Read `references/motion-spec.md` and `references/DESIGN.md` before adapting it. Ask only for essential missing content or media; use the included original example to demonstrate an unspecified detail.

#### Create an editable project

1. Put the replacement content in a JSON object using the input names below.
2. Choose `white-yellow` by default, or `charcoal-lime` or `midnight-ice`. The three styles preserve the same motion and content.
3. Run `node scripts/create.mjs --out /absolute/output/path --data /absolute/content.json --style white-yellow --aspect 16:9 --resolution 4k`.
4. Render with the command printed by the generator, then inspect the start, main change and settled hold.

This is a graphic-only composition; a presenter file is not required.

#### Aspect ratio, resolution and caption safe area

Settle these with the user before the first build and keep them for the whole series.

- **Aspect ratio**: `--aspect 16:9`, `9:16`, `4:3` or `3:4`. Each has its own native layout. With footage, read its size with ffprobe and use its ratio when it is one of the four; otherwise propose the nearest one (the footage is centre-cropped) and ask the user to confirm. Without footage, ask the user to choose.
- **Resolution**: always ask, recommending 4K. `--resolution 4k` (default, short side 2160), `2k` (1440) or `1080p` (1080): a 4K 9:16 segment is 2160×3840, a 4K 4:3 segment 2880×2160.
- **Caption safe area**: the bottom of the frame is kept free for the creator's subtitles (and the platform's captions and buttons on Shorts, Reels and TikTok). The effect places its text and graphics above it; do not move them into that band.

#### Inputs

The effect exports the following complete original example. Change values rather than modifying animation selectors:

```json
{
  "title": "Remove the extra step",
  "ordinal": "CHAPTER 02",
  "nextSceneTitle": "Make room for focus",
  "nextSceneBody": "One decision. One action."
}
```

Keep the headline concise, preserve the hierarchy and hold the settled reading state.

#### Motion invariants

A centered title rotates and scales into its reading pose before a separate small ordinal appears; the settled title stage opens through angular corner masks.

A changed palette or different wording must not replace this movement with a generic card entrance. Keep the geometry, reveal order and layer persistence described in `references/motion-spec.md`.

#### Validation

Run HyperFrames lint, validate and inspect in the generated project. Check contrast, readable bounds and deterministic seeking. Visually review all three styles in all four aspect ratios when changing the module. Inspect the actual rendered video; a successful HTML build is not visual acceptance. Keep all images, fonts, video and scripts local to the generated project.


#### Reference-led shot treatment

The title is now an optically condensed uppercase stamp with a fast 7-degree angular settle. The second shot has an editorial document hierarchy and ruled body rather than another identical centered heading. Follow the authored direction and timing in `references/motion-spec.md`. Keep replacement text within the same visual hierarchy.

#### Typography

Smiley Sans (Deyi Hei) sets titles, copy and labels in every language, Latin and Chinese alike. It is one slanted display weight, so hierarchy comes from size, colour and spacing rather than weight. IBM Plex Mono sets axis ticks, ordinals, counters and small labels so numbers keep a stable width. Noto Sans SC stays behind Smiley Sans for rare Chinese characters; pass `--zh-font noto-sans-sc` to set Chinese content in Noto Sans SC instead. A supplied `--font` always wins. `build.json` records the choice under `typography`.

#### Image material contract

Follow [the image policy](references/image-policy.md) before adapting visual content. Photos, covers, document imagery and chat avatars use actual raster assets. Without user references, reuse the generated defaults in [the slot map](references/default-image-slots.md); do not ask for every image. User-specified images replace the corresponding slots first. Keep typography, vector diagrams, masks and movement editable in HyperFrames. New image subjects require the available image-generation tool (image2 when exposed), with actual provider/model provenance; no silent HTML substitute. Required presenter video and aligned alpha mattes remain separate inputs.

#### Default material alignment

The first title scene sits on the light-grey canvas grid in every style. The following scene uses the bundled next-scene-image raster; user imagery replaces that slot while editable titles and the transition remain separate.

---

#### Part of Skillry · CreatorMotion

This skill is a free individual motion effect from **CreatorMotion** on [Skillry](https://skillry.dev).

- Looking for the full **CreatorMotion** master collection (122+ motion effects, automatic scene selection, and multi-clip assembly)? Explore [skillry.dev](https://skillry.dev).
- Connect Skillry MCP or browse all 87 free skills: `npx --yes skillry-cli@latest mcp` · [github.com/yihui-dev/skillry-skills](https://github.com/yihui-dev/skillry-skills)

---

## SKILL `skills/bs-creatormotion-collage-evidence-summary`
Source: https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-collage-evidence-summary/SKILL.md

---
name: bs-creatormotion-collage-evidence-summary
description: A varied wall of source notes stays available behind a concise conclusion. A small speaker appears only after the material is established, preserving the documents as the main evidence.
---

### Evidence Wall Summary

Use this Skill when the explanation benefits from this exact visual relationship: settled evidence grid → bottom summary tag → presenter window.

Preserve the defining sequence. Read `references/motion-spec.md` before editing the composition. Keep labels concise enough for the canvas in every aspect ratio; keep supporting labels at least 24 px. Use the same content and timing across the four supplied styles.

#### Content controls

- `documents`: default `[{"title": "Itinerary", "lines": ["Day 1: Coast walk", "Day 2: Mountain trail", "Day 3: City market"]}, {"title": "City walks", "lines": ["Old town", "Morning light", "Slow streets"]}, {"title": "Photo picks", "lines": ["Best light", "One subject", "No crowds"]}, {"title": "Train route", "lines": ["Coast line", "Mountain pass", "City loop"]}]`.
- `summary`: default `"One trip, many useful notes"`.
- `presenter`: default `true`.

The renderer accepts local `images` and presenter `media` where the composition uses them. Reuse the bundled generated image defaults when no reference is supplied; explicit user images override the named slots. Photos, covers, content imagery and chat avatars must remain real raster images, never HTML placeholder drawings. Read `references/image-policy.md` and `references/default-image-slots.md` for material selection and replacement keys.

#### Local assets

Set `presenter` to false for a document-only composition. When true, `media` supplies the circular presenter window.

#### Build and review

From the extracted Skill directory, create a composition with a JSON content file:

```sh
node scripts/create.mjs --out ./output/my-video --style white-yellow --data ./content.json --aspect 16:9 --resolution 4k
```

For presenter scenes, add `--media ./presenter.mp4` when required. Image defaults are automatic; add `--images ./images.json` only to replace or extend named image slots. Its local paths resolve relative to the image JSON file. The other styles are `charcoal-lime` and `midnight-ice`.

Then inspect and render the created composition:

```sh
npx --yes hyperframes@0.8.30 inspect ./output/my-video --json
npx --yes hyperframes@0.8.30 render ./output/my-video --output ./output/my-video.mp4 --fps 30 --quality high --strict
```

Use the package renderer with local content, a selected style and any required local media. Preserve the module's deterministic GSAP timeline. Check the first visible state, each relationship change and the final reading hold. Inspect the rendered video for cropping, overlapping labels and incorrect connector endpoints. A presenter take must cover its entire visible interval; the default media window is at most 6.8 seconds.

#### Scope

This is a flat labeled grid with a bottom conclusion, not a drifting field at varied depth with a central bar.

#### Film-look direction

Break the equal-card grid into four differently proportioned paper planes and move document labels to small square tabs. Remove the large summary button treatment, enlarge the late presenter slightly, and keep the material visible throughout the concluding line. Use the established bundled fonts and semantic palettes, including the light-grey grid on every canvas. Keep the same image and motion geometry in every palette. Do not add decorative particles, extra glow, global blur or bounce. Supplied original media is the material; default demonstration content is not evidence of a real result.

Build in HyperFrames only. Review actual rendered frames at each change of focus and during the final hold. Frame-edge cropping and media overlap are intentional only where they serve the composition; essential text and interface targets must remain readable.

#### Typography

Smiley Sans (Deyi Hei) sets titles, copy and labels in every language, Latin and Chinese alike. It is one slanted display weight, so hierarchy comes from size, colour and spacing rather than weight. IBM Plex Mono sets axis ticks, ordinals, counters and small labels so numbers keep a stable width. Noto Sans SC stays behind Smiley Sans for rare Chinese characters; pass `--zh-font noto-sans-sc` to set Chinese content in Noto Sans SC instead. A supplied `--font` always wins. `build.json` records the choice under `typography`.

#### Image material contract

Raster slots used by the default scene: `document-1`, `document-2`, `document-3`, `document-4`. They load from the bundled image manifest when the user provides no replacements. Keep presenter video and any aligned alpha matte separate from these still-image defaults.

Follow [the image policy](references/image-policy.md) before adapting visual content. Photos, covers, document imagery and chat avatars use actual raster assets. Without user references, reuse the generated defaults in [the slot map](references/default-image-slots.md); do not ask for every image. User-specified images replace the corresponding slots first. Keep typography, vector diagrams, masks and movement editable in HyperFrames. New image subjects require the available image-generation tool (image2 when exposed), with actual provider/model provenance; no silent HTML substitute. Required presenter video and aligned alpha mattes remain separate inputs.

#### Aspect ratio, resolution and caption safe area

Settle these with the user before the first build and keep them for the whole series.

- **Aspect ratio**: `--aspect 16:9`, `9:16`, `4:3` or `3:4`. Each has its own native layout. With footage, read its size with ffprobe and use its ratio when it is one of the four; otherwise propose the nearest one (the footage is centre-cropped) and ask the user to confirm. Without footage, ask the user to choose.
- **Resolution**: always ask, recommending 4K. `--resolution 4k` (default, short side 2160), `2k` (1440) or `1080p` (1080): a 4K 9:16 segment is 2160×3840, a 4K 4:3 segment 2880×2160.
- **Caption safe area**: the bottom of the frame is kept free for the creator's subtitles (and the platform's captions and buttons on Shorts, Reels and TikTok). The effect places its text and graphics above it; do not move them into that band.

For footage, pass `--focus x,y`: the centre of the presenter's face as fractions of the footage frame (for example `0.52,0.38`). Extract one frame (`ffmpeg -ss 2 -i <take> -frames:v 1 /tmp/frame.png`), look at it and estimate the face centre. The effect uses it to centre the head in the region the presenter occupies. Use landscape footage for 16:9 and 4:3 and portrait footage for 9:16 and 3:4.

---

#### Part of Skillry · CreatorMotion

This skill is a free individual motion effect from **CreatorMotion** on [Skillry](https://skillry.dev).

- Looking for the full **CreatorMotion** master collection (122+ motion effects, automatic scene selection, and multi-clip assembly)? Explore [skillry.dev](https://skillry.dev).
- Connect Skillry MCP or browse all 87 free skills: `npx --yes skillry-cli@latest mcp` · [github.com/yihui-dev/skillry-skills](https://github.com/yihui-dev/skillry-skills)

---

## SKILL `skills/bs-creatormotion-comparison-calculation-roi`
Source: https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-comparison-calculation-roi/SKILL.md

---
name: bs-creatormotion-comparison-calculation-roi
description: A clear multiplication resolves to an exact monetary value. The calculation shifts aside as a second measured view compares that value with the investment and states the return multiple.
---

### Calculation to Return

Use this effect when the requested explanation needs the choreography below. Read `references/motion-spec.md` before adapting it.

#### Aspect ratio, resolution and caption safe area

Settle these with the user before the first build and keep them for the whole series.

- **Aspect ratio**: `--aspect 16:9`, `9:16`, `4:3` or `3:4`. Each has its own native layout. With footage, read its size with ffprobe and use its ratio when it is one of the four; otherwise propose the nearest one (the footage is centre-cropped) and ask the user to confirm. Without footage, ask the user to choose.
- **Resolution**: always ask, recommending 4K. `--resolution 4k` (default, short side 2160), `2k` (1440) or `1080p` (1080): a 4K 9:16 segment is 2160×3840, a 4K 4:3 segment 2880×2160.
- **Caption safe area**: the bottom of the frame is kept free for the creator's subtitles (and the platform's captions and buttons on Shorts, Reels and TikTok). The effect places its text and graphics above it; do not move them into that band.

#### Inputs

- `unitAmount` (number).
- `quantity` (number).
- `investment` (number).
- `currency` (string).
- `labels` (string[]).
- `conclusion` (string).

The current `references/defaults.json` is the complete example input schema. The first result is `unitAmount` multiplied by `quantity`; the return multiple is that result divided by positive `investment`. `labels` describes the three calculation rows, and `currency` formats amounts. Set `conclusion` to agree with the computed result. Inspect the second-card expansion and both proportional bars.

#### Create

1. Save caller content as a JSON file.
2. Run `node scripts/create.mjs --out ./output --data ./content.json --style white-yellow --aspect 16:9 --resolution 4k`.
3. Inspect the editable output at entry, development, and final hold.
4. Render using the command printed by the create script.

The additional styles are `charcoal-lime` and `midnight-ice`. Use identical content and animation when comparing the three styles. All styles share the supplied fonts.

#### Required choreography

1. Show a unit amount and reveal its quantity or frequency underneath.
2. Draw the calculation separator and count the product into the result row.
3. Expand an adjacent comparison card with input and return tracks.
4. Grow the tracks and update the return multiple, then reveal the conclusion label.

#### Verification

Check values against the supplied data, labels against the visible objects, and every terminal state against the brief. Keep at least 1.2 seconds for final reading. Do not clip text or replace the defining motion with a generic fade.

#### Film-look renovation

Added a deliberate focal handoff: the calculation begins nearer the center, then slides into its final left position as the return comparison reveals at right. Increased the monetary hierarchy and removed soft card styling. Values and bar widths still derive from the same supplied unit, quantity and investment.

Preserve the supplied data schema and reading holds. Render all three palettes with the same content, then inspect every motion handoff.

#### Typography

Smiley Sans (Deyi Hei) sets titles, copy and labels in every language, Latin and Chinese alike. It is one slanted display weight, so hierarchy comes from size, colour and spacing rather than weight. IBM Plex Mono sets axis ticks, ordinals, counters and small labels so numbers keep a stable width. Noto Sans SC stays behind Smiley Sans for rare Chinese characters; pass `--zh-font noto-sans-sc` to set Chinese content in Noto Sans SC instead. A supplied `--font` always wins. `build.json` records the choice under `typography`.

#### Image material contract

Follow [the image policy](references/image-policy.md) before adapting visual content. Photos, covers, document imagery and chat avatars use actual raster assets. Without user references, reuse the generated defaults in [the slot map](references/default-image-slots.md); do not ask for every image. User-specified images replace the corresponding slots first. Keep typography, vector diagrams, masks and movement editable in HyperFrames. New image subjects require the available image-generation tool (image2 when exposed), with actual provider/model provenance; no silent HTML substitute. Required presenter video and aligned alpha mattes remain separate inputs.

---

#### Part of Skillry · CreatorMotion

This skill is a free individual motion effect from **CreatorMotion** on [Skillry](https://skillry.dev).

- Looking for the full **CreatorMotion** master collection (122+ motion effects, automatic scene selection, and multi-clip assembly)? Explore [skillry.dev](https://skillry.dev).
- Connect Skillry MCP or browse all 87 free skills: `npx --yes skillry-cli@latest mcp` · [github.com/yihui-dev/skillry-skills](https://github.com/yihui-dev/skillry-skills)

---

## SKILL `skills/bs-creatormotion-comparison-feature-matrix`
Source: https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-comparison-feature-matrix/SKILL.md

---
name: bs-creatormotion-comparison-feature-matrix
description: Fixed option headings establish a common comparison grid. Each dimension appears first, followed by a left-to-right reveal of both values on the same baseline.
---

### Feature Matrix Reveal

Use this effect when the requested explanation needs the choreography below. Read `references/motion-spec.md` before adapting it.

#### Aspect ratio, resolution and caption safe area

Settle these with the user before the first build and keep them for the whole series.

- **Aspect ratio**: `--aspect 16:9`, `9:16`, `4:3` or `3:4`. Each has its own native layout. With footage, read its size with ffprobe and use its ratio when it is one of the four; otherwise propose the nearest one (the footage is centre-cropped) and ask the user to confirm. Without footage, ask the user to choose.
- **Resolution**: always ask, recommending 4K. `--resolution 4k` (default, short side 2160), `2k` (1440) or `1080p` (1080): a 4K 9:16 segment is 2160×3840, a 4K 4:3 segment 2880×2160.
- **Caption safe area**: the bottom of the frame is kept free for the creator's subtitles (and the platform's captions and buttons on Shorts, Reels and TikTok). The effect places its text and graphics above it; do not move them into that band.

#### Inputs

- `options` (string[]).
- `rows` (matrixRow[]).

The current `references/defaults.json` is the complete example input schema. `options` contains two column headers. Each `rows` item has one dimension and exactly two values. Reveal complete aligned rows so the dimension label always belongs to both values.

#### Create

1. Save caller content as a JSON file.
2. Run `node scripts/create.mjs --out ./output --data ./content.json --style white-yellow --aspect 16:9 --resolution 4k`.
3. Inspect the editable output at entry, development, and final hold.
4. Render using the command printed by the create script.

The additional styles are `charcoal-lime` and `midnight-ice`. Use identical content and animation when comparing the three styles. All styles share the supplied fonts.

#### Required choreography

1. Establish the two option headers and a blank comparison grid.
2. Introduce the first dimension label and its two corresponding cells.
3. Repeat the row reveal without moving prior rows, allowing different text lengths to remain aligned.
4. Hold the completed matrix with the option headers still visible.

#### Verification

Check values against the supplied data, labels against the visible objects, and every terminal state against the brief. Keep at least 1.2 seconds for final reading. Do not clip text or replace the defining motion with a generic fade.

#### Film-look renovation

Rebuilt the matrix as a flat editorial comparison with solid heading strips, open ruled rows and narrow indexed dimensions. Dimension labels precede cell wipes. The active row draws an accent edge once, while prior completed rows remain fully readable.

Preserve the supplied data schema and reading holds. Render all three palettes with the same content, then inspect every motion handoff.

#### Typography

Smiley Sans (Deyi Hei) sets titles, copy and labels in every language, Latin and Chinese alike. It is one slanted display weight, so hierarchy comes from size, colour and spacing rather than weight. IBM Plex Mono sets axis ticks, ordinals, counters and small labels so numbers keep a stable width. Noto Sans SC stays behind Smiley Sans for rare Chinese characters; pass `--zh-font noto-sans-sc` to set Chinese content in Noto Sans SC instead. A supplied `--font` always wins. `build.json` records the choice under `typography`.

#### Image material contract

Follow [the image policy](references/image-policy.md) before adapting visual content. Photos, covers, document imagery and chat avatars use actual raster assets. Without user references, reuse the generated defaults in [the slot map](references/default-image-slots.md); do not ask for every image. User-specified images replace the corresponding slots first. Keep typography, vector diagrams, masks and movement editable in HyperFrames. New image subjects require the available image-generation tool (image2 when exposed), with actual provider/model provenance; no silent HTML substitute. Required presenter video and aligned alpha mattes remain separate inputs.

---

#### Part of Skillry · CreatorMotion

This skill is a free individual motion effect from **CreatorMotion** on [Skillry](https://skillry.dev).

- Looking for the full **CreatorMotion** master collection (122+ motion effects, automatic scene selection, and multi-clip assembly)? Explore [skillry.dev](https://skillry.dev).
- Connect Skillry MCP or browse all 87 free skills: `npx --yes skillry-cli@latest mcp` · [github.com/yihui-dev/skillry-skills](https://github.com/yihui-dev/skillry-skills)

---

## SKILL `skills/bs-creatormotion-comparison-line-trend`
Source: https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-comparison-line-trend/SKILL.md

---
name: bs-creatormotion-comparison-line-trend
description: Observed data draws across a full-shot plot, with each point landing at its measured position. A separate dashed trend follows, then a restrained conclusion strip resolves the graph.
---

### Line and Trend Draw

Use this effect when the requested explanation needs the motion described below. Read `references/motion-spec.md` before adapting the composition.

#### Aspect ratio, resolution and caption safe area

Settle these with the user before the first build and keep them for the whole series.

- **Aspect ratio**: `--aspect 16:9`, `9:16`, `4:3` or `3:4`. Each has its own native layout. With footage, read its size with ffprobe and use its ratio when it is one of the four; otherwise propose the nearest one (the footage is centre-cropped) and ask the user to confirm. Without footage, ask the user to choose.
- **Resolution**: always ask, recommending 4K. `--resolution 4k` (default, short side 2160), `2k` (1440) or `1080p` (1080): a 4K 9:16 segment is 2160×3840, a 4K 4:3 segment 2880×2160.
- **Caption safe area**: the bottom of the frame is kept free for the creator's subtitles (and the platform's captions and buttons on Shorts, Reels and TikTok). The effect places its text and graphics above it; do not move them into that band.

For footage, pass `--focus x,y`: the centre of the presenter's face as fractions of the footage frame (for example `0.52,0.38`). Extract one frame (`ffmpeg -ss 2 -i <take> -frames:v 1 /tmp/frame.png`), look at it and estimate the face centre. The effect uses it to centre the head in the region the presenter occupies. Use landscape footage for 16:9 and 4:3 and portrait footage for 9:16 and 3:4.

#### Inputs

- `title` (string).
- `points` (point[]).
- `trend` (point[]).
- `axisLabels` (string[]).
- `conclusion` (string).

`points` and `trend` are arrays of [x, y] values on the same numerical scale. The module derives both axes from their combined extent; use positive extents and at least two ordered observed points. `axisLabels` contains x then y. The trend must remain a separate dashed path, and `conclusion` appears only after the plot develops. An optional presenter is supplied with `--media`; it is not a content JSON field.

#### Create and render

1. Save the requested content as JSON.
2. Run `node scripts/create.mjs --out ./output --data ./content.json --style white-yellow --aspect 16:9 --resolution 4k`. Add `--media presenter.mp4` for optional footage.
3. Open the editable output and check the full timeline before rendering.
4. Render with the command printed by the create script.

The other styles are `charcoal-lime` and `midnight-ice`. Keep content, fonts, and motion identical when comparing styles. Use custom semantic color tokens only when their contrast remains readable.

#### Required choreography

1. Start with the report heading and chart frame visible.
2. Move the viewport toward the chart while revealing observed data points and connecting segments in x order.
3. Extend a separately styled trend line as the observed path completes.
4. Hold the full plot with labels and one short conclusion; a presenter inset may remain fixed.

#### Delivery checks

Confirm the numerical values and supplied content, inspect the entry, intermediate state, and final reading hold, and confirm no text clips in any of the four aspect ratios. A real presenter input must have enough footage for its visible interval; do not loop a short take.

#### Film-look renovation

Removed the redundant eyebrow and enlarged the chart heading and drawable span. The chart establishes through a measured push from a slightly smaller reading plane; the observed series reveals linearly across the actual x range, then the dashed trend follows. Thin grid lines, larger point markers and a final conclusion strip preserve the measured data story.

Preserve the supplied data schema and reading holds. Render all three palettes with the same content, then inspect every motion handoff.

#### Typography

Smiley Sans (Deyi Hei) sets titles, copy and labels in every language, Latin and Chinese alike. It is one slanted display weight, so hierarchy comes from size, colour and spacing rather than weight. IBM Plex Mono sets axis ticks, ordinals, counters and small labels so numbers keep a stable width. Noto Sans SC stays behind Smiley Sans for rare Chinese characters; pass `--zh-font noto-sans-sc` to set Chinese content in Noto Sans SC instead. A supplied `--font` always wins. `build.json` records the choice under `typography`.

#### Image material contract

Follow [the image policy](references/image-policy.md) before adapting visual content. Photos, covers, document imagery and chat avatars use actual raster assets. Without user references, reuse the generated defaults in [the slot map](references/default-image-slots.md); do not ask for every image. User-specified images replace the corresponding slots first. Keep typography, vector diagrams, masks and movement editable in HyperFrames. New image subjects require the available image-generation tool (image2 when exposed), with actual provider/model provenance; no silent HTML substitute. Required presenter video and aligned alpha mattes remain separate inputs.

---

#### Part of Skillry · CreatorMotion

This skill is a free individual motion effect from **CreatorMotion** on [Skillry](https://skillry.dev).

- Looking for the full **CreatorMotion** master collection (122+ motion effects, automatic scene selection, and multi-clip assembly)? Explore [skillry.dev](https://skillry.dev).
- Connect Skillry MCP or browse all 87 free skills: `npx --yes skillry-cli@latest mcp` · [github.com/yihui-dev/skillry-skills](https://github.com/yihui-dev/skillry-skills)

---

## SKILL `skills/bs-creatormotion-comparison-paired-swap`
Source: https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-comparison-paired-swap/SKILL.md

---
name: bs-creatormotion-comparison-paired-swap
description: Fixed before-and-after labels anchor a rapid sequence of complete visual pairs. Each pair changes together in a clean editorial cut, preserving the viewer's point of comparison.
---

### Paired Result Swap

Use this effect when the requested explanation needs the choreography below. Read `references/motion-spec.md` before adapting it.

#### Aspect ratio, resolution and caption safe area

Settle these with the user before the first build and keep them for the whole series.

- **Aspect ratio**: `--aspect 16:9`, `9:16`, `4:3` or `3:4`. Each has its own native layout. With footage, read its size with ffprobe and use its ratio when it is one of the four; otherwise propose the nearest one (the footage is centre-cropped) and ask the user to confirm. Without footage, ask the user to choose.
- **Resolution**: always ask, recommending 4K. `--resolution 4k` (default, short side 2160), `2k` (1440) or `1080p` (1080): a 4K 9:16 segment is 2160×3840, a 4K 4:3 segment 2880×2160.
- **Caption safe area**: the bottom of the frame is kept free for the creator's subtitles (and the platform's captions and buttons on Shorts, Reels and TikTok). The effect places its text and graphics above it; do not move them into that band.

#### Inputs

- `leftLabel` (string).
- `rightLabel` (string).
- `pairs` (imagePair[]).
- `stepCaption` (string).

The current `references/defaults.json` is the complete example input schema. Each `pairs` entry is [leftImageKey, rightImageKey]. Both members must change at the same time beneath fixed `leftLabel` and `rightLabel`. If no image is supplied, the example renders editable document diagrams; provide real images for photographic comparisons. Keep the final `stepCaption` separate from the pair frames.

#### Create

1. Save caller content as a JSON file.
2. Run `node scripts/create.mjs --out ./output --data ./content.json --style white-yellow --aspect 16:9 --resolution 4k`. Bundled image defaults are automatic. Add `--images images.json` only for replacements or additional slots; relative paths resolve beside that JSON file.
3. Inspect the editable output at entry, development, and final hold.
4. Render using the command printed by the create script.

The additional styles are `charcoal-lime` and `midnight-ice`. Use identical content and animation when comparing the three styles. All styles share the supplied fonts.

#### Required choreography

1. Reveal two equally sized result frames with fixed comparison labels.
2. Place the first synchronized image pair into the frames.
3. Replace both images together through two or more pairs while preserving alignment and label positions.
4. Hold the final pair with an optional persistent step caption.

#### Verification

Check values against the supplied data, labels against the visible objects, and every terminal state against the brief. Keep at least 1.2 seconds for final reading. Do not clip text or replace the defining motion with a generic fade.

#### Film-look renovation

Rebuilt the presentation as two large widescreen inspection windows with high-contrast stamped labels and a persistent plain caption. Pair changes are synchronized short cuts, not independent fades. Each pair gets a settled reading slot and the final example holds longer.

Preserve the supplied data schema and reading holds. Render all three palettes with the same content, then inspect every motion handoff.

Three bundled raster pairs demonstrate notes becoming a clear presentation, a planning table becoming a working brief, and research becoming a workshop cover. User images replace the corresponding before/after slots directly.

#### Typography

Smiley Sans (Deyi Hei) sets titles, copy and labels in every language, Latin and Chinese alike. It is one slanted display weight, so hierarchy comes from size, colour and spacing rather than weight. IBM Plex Mono sets axis ticks, ordinals, counters and small labels so numbers keep a stable width. Noto Sans SC stays behind Smiley Sans for rare Chinese characters; pass `--zh-font noto-sans-sc` to set Chinese content in Noto Sans SC instead. A supplied `--font` always wins. `build.json` records the choice under `typography`.

#### Image material contract

Default raster slots: `draft-1`, `draft-2`, `draft-3`, `refined-1`, `refined-2`, `refined-3`. The default generator loads these automatically; user replacements override the named slots. Image values in content may retain a filename suffix, while the image-map key uses its extension-free basename.

Follow [the image policy](references/image-policy.md) before adapting visual content. Photos, covers, document imagery and chat avatars use actual raster assets. Without user references, reuse the generated defaults in [the slot map](references/default-image-slots.md); do not ask for every image. User-specified images replace the corresponding slots first. Keep typography, vector diagrams, masks and movement editable in HyperFrames. New image subjects require the available image-generation tool (image2 when exposed), with actual provider/model provenance; no silent HTML substitute. Required presenter video and aligned alpha mattes remain separate inputs.

---

#### Part of Skillry · CreatorMotion

This skill is a free individual motion effect from **CreatorMotion** on [Skillry](https://skillry.dev).

- Looking for the full **CreatorMotion** master collection (122+ motion effects, automatic scene selection, and multi-clip assembly)? Explore [skillry.dev](https://skillry.dev).
- Connect Skillry MCP or browse all 87 free skills: `npx --yes skillry-cli@latest mcp` · [github.com/yihui-dev/skillry-skills](https://github.com/yihui-dev/skillry-skills)

---

## SKILL `skills/bs-creatormotion-diagram-cycle-build`
Source: https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-diagram-cycle-build/SKILL.md

---
name: bs-creatormotion-diagram-cycle-build
description: Add nodes around a ring and complete the loop with a final return connection. Keep the closing edge as the payoff.
---

### Cycle Build and Close

Use this Skill when the explanation benefits from this exact visual relationship: partial ring → remaining nodes and arcs → closing arc → complete loop.

Preserve the defining sequence. Read `references/motion-spec.md` before editing the composition. Keep labels concise enough for the canvas in every aspect ratio; keep supporting labels at least 24 px. Use the same content and timing across the four supplied styles.

#### Content controls

- `nodes`: default `["Observe", "Plan", "Practice", "Reflect"]`.

The renderer accepts local `images` and presenter `media` where the composition uses them. Reuse the bundled generated image defaults when no reference is supplied; explicit user images override the named slots. Photos, covers, content imagery and chat avatars must remain real raster images, never HTML placeholder drawings. Read `references/image-policy.md` and `references/default-image-slots.md` for material selection and replacement keys.

#### Build and review

From the extracted Skill directory, create a composition with a JSON content file:

```sh
node scripts/create.mjs --out ./output/my-video --style white-yellow --data ./content.json --aspect 16:9 --resolution 4k
```

For presenter scenes, add `--media ./presenter.mp4` when required. Image defaults are automatic; add `--images ./images.json` only to replace or extend named image slots. Its local paths resolve relative to the image JSON file. The other styles are `charcoal-lime` and `midnight-ice`.

Then inspect and render the created composition:

```sh
npx --yes hyperframes@0.8.30 inspect ./output/my-video --json
npx --yes hyperframes@0.8.30 render ./output/my-video --output ./output/my-video.mp4 --fps 30 --quality high --strict
```

Use the package renderer with local content, a selected style and any required local media. Preserve the module's deterministic GSAP timeline. Check the first visible state, each relationship change and the final reading hold. Inspect the rendered video for cropping, overlapping labels and incorrect connector endpoints. A presenter take must cover its entire visible interval; the default media window is at most 6.8 seconds.

#### Scope

Build changes topology from an open route to a closed loop; traversal only changes state on an already complete loop.## Motion invariants

Large icon nodes build around an elliptical path. Every new node follows its incoming arc; the closing arc completes the loop before a quiet confirmation mark appears.

Use HyperFrames for the complete shot. Match reference proportions, layer order and reading pauses before adding movement. Avoid a uniform UI-card treatment or an all-purpose fade. See references/motion-spec.md for the revised shot contract.

#### Typography

Smiley Sans (Deyi Hei) sets titles, copy and labels in every language, Latin and Chinese alike. It is one slanted display weight, so hierarchy comes from size, colour and spacing rather than weight. IBM Plex Mono sets axis ticks, ordinals, counters and small labels so numbers keep a stable width. Noto Sans SC stays behind Smiley Sans for rare Chinese characters; pass `--zh-font noto-sans-sc` to set Chinese content in Noto Sans SC instead. A supplied `--font` always wins. `build.json` records the choice under `typography`.

#### Image material contract

Follow [the image policy](references/image-policy.md) before adapting visual content. Photos, covers, document imagery and chat avatars use actual raster assets. Without user references, reuse the generated defaults in [the slot map](references/default-image-slots.md); do not ask for every image. User-specified images replace the corresponding slots first. Keep typography, vector diagrams, masks and movement editable in HyperFrames. New image subjects require the available image-generation tool (image2 when exposed), with actual provider/model provenance; no silent HTML substitute. Required presenter video and aligned alpha mattes remain separate inputs.

#### Aspect ratio, resolution and caption safe area

Settle these with the user before the first build and keep them for the whole series.

- **Aspect ratio**: `--aspect 16:9`, `9:16`, `4:3` or `3:4`. Each has its own native layout. With footage, read its size with ffprobe and use its ratio when it is one of the four; otherwise propose the nearest one (the footage is centre-cropped) and ask the user to confirm. Without footage, ask the user to choose.
- **Resolution**: always ask, recommending 4K. `--resolution 4k` (default, short side 2160), `2k` (1440) or `1080p` (1080): a 4K 9:16 segment is 2160×3840, a 4K 4:3 segment 2880×2160.
- **Caption safe area**: the bottom of the frame is kept free for the creator's subtitles (and the platform's captions and buttons on Shorts, Reels and TikTok). The effect places its text and graphics above it; do not move them into that band.

---

#### Part of Skillry · CreatorMotion

This skill is a free individual motion effect from **CreatorMotion** on [Skillry](https://skillry.dev).

- Looking for the full **CreatorMotion** master collection (122+ motion effects, automatic scene selection, and multi-clip assembly)? Explore [skillry.dev](https://skillry.dev).
- Connect Skillry MCP or browse all 87 free skills: `npx --yes skillry-cli@latest mcp` · [github.com/yihui-dev/skillry-skills](https://github.com/yihui-dev/skillry-skills)

---

## SKILL `skills/bs-creatormotion-diagram-decompose-scan`
Source: https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-diagram-decompose-scan/SKILL.md

---
name: bs-creatormotion-diagram-decompose-scan
description: Split a main question into smaller parts, then scan them one at a time. Resolve the scan with a final question or takeaway.
---

### Decompose and Scan

Use this Skill when the explanation benefits from this exact visual relationship: parent + child tags → serial highlight sweep → concluding bubble.

Preserve the defining sequence. Read `references/motion-spec.md` before editing the composition. Keep labels concise enough for the canvas in every aspect ratio; keep supporting labels at least 24 px. Use the same content and timing across the four supplied styles.

#### Content controls

- `problem`: default `"What makes a launch work?"`.
- `parts`: default `["Audience", "Promise", "Proof", "Channel", "Timing"]`.
- `question`: default `"Which part needs attention first?"`.

The renderer accepts local `images` and presenter `media` where the composition uses them. Reuse the bundled generated image defaults when no reference is supplied; explicit user images override the named slots. Photos, covers, content imagery and chat avatars must remain real raster images, never HTML placeholder drawings. Read `references/image-policy.md` and `references/default-image-slots.md` for material selection and replacement keys.

#### Build and review

From the extracted Skill directory, create a composition with a JSON content file:

```sh
node scripts/create.mjs --out ./output/my-video --style white-yellow --data ./content.json --aspect 16:9 --resolution 4k
```

For presenter scenes, add `--media ./presenter.mp4` when required. Image defaults are automatic; add `--images ./images.json` only to replace or extend named image slots. Its local paths resolve relative to the image JSON file. The other styles are `charcoal-lime` and `midnight-ice`.

Then inspect and render the created composition:

```sh
npx --yes hyperframes@0.8.30 inspect ./output/my-video --json
npx --yes hyperframes@0.8.30 render ./output/my-video --output ./output/my-video.mp4 --fps 30 --quality high --strict
```

Use the package renderer with local content, a selected style and any required local media. Preserve the module's deterministic GSAP timeline. Check the first visible state, each relationship change and the final reading hold. Inspect the rendered video for cropping, overlapping labels and incorrect connector endpoints. A presenter take must cover its entire visible interval; the default media window is at most 6.8 seconds.

#### Scope

The focus scan and final question are defining later stages; a branching reveal alone does not reproduce the effect.## Motion invariants

One strong question breaks into numbered typographic parts. A precise traveling outline scans them, followed by a continuous filled question balloon.

Use HyperFrames for the complete shot. Match reference proportions, layer order and reading pauses before adding movement. Avoid a uniform UI-card treatment or an all-purpose fade. See references/motion-spec.md for the revised shot contract.

#### Typography

Smiley Sans (Deyi Hei) sets titles, copy and labels in every language, Latin and Chinese alike. It is one slanted display weight, so hierarchy comes from size, colour and spacing rather than weight. IBM Plex Mono sets axis ticks, ordinals, counters and small labels so numbers keep a stable width. Noto Sans SC stays behind Smiley Sans for rare Chinese characters; pass `--zh-font noto-sans-sc` to set Chinese content in Noto Sans SC instead. A supplied `--font` always wins. `build.json` records the choice under `typography`.

#### Image material contract

Default raster slots for this scene: `thinking-character`. These slots replace image-bearing node content while keeping labels, connector geometry and the existing scene timing editable.

Follow [the image policy](references/image-policy.md) before adapting visual content. Photos, covers, document imagery and chat avatars use actual raster assets. Without user references, reuse the generated defaults in [the slot map](references/default-image-slots.md); do not ask for every image. User-specified images replace the corresponding slots first. Keep typography, vector diagrams, masks and movement editable in HyperFrames. New image subjects require the available image-generation tool (image2 when exposed), with actual provider/model provenance; no silent HTML substitute. Required presenter video and aligned alpha mattes remain separate inputs.

#### Aspect ratio, resolution and caption safe area

Settle these with the user before the first build and keep them for the whole series.

- **Aspect ratio**: `--aspect 16:9`, `9:16`, `4:3` or `3:4`. Each has its own native layout. With footage, read its size with ffprobe and use its ratio when it is one of the four; otherwise propose the nearest one (the footage is centre-cropped) and ask the user to confirm. Without footage, ask the user to choose.
- **Resolution**: always ask, recommending 4K. `--resolution 4k` (default, short side 2160), `2k` (1440) or `1080p` (1080): a 4K 9:16 segment is 2160×3840, a 4K 4:3 segment 2880×2160.
- **Caption safe area**: the bottom of the frame is kept free for the creator's subtitles (and the platform's captions and buttons on Shorts, Reels and TikTok). The effect places its text and graphics above it; do not move them into that band.

---

#### Part of Skillry · CreatorMotion

This skill is a free individual motion effect from **CreatorMotion** on [Skillry](https://skillry.dev).

- Looking for the full **CreatorMotion** master collection (122+ motion effects, automatic scene selection, and multi-clip assembly)? Explore [skillry.dev](https://skillry.dev).
- Connect Skillry MCP or browse all 87 free skills: `npx --yes skillry-cli@latest mcp` · [github.com/yihui-dev/skillry-skills](https://github.com/yihui-dev/skillry-skills)

---

## SKILL `skills/bs-creatormotion-diagram-timeline-nodes`
Source: https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-diagram-timeline-nodes/SKILL.md

---
name: bs-creatormotion-diagram-timeline-nodes
description: Reveal milestones in order along a shared horizontal track. Leave a clear settled interval after the final label.
---

### Timeline Node Reveal

Use this Skill when the explanation benefits from this exact visual relationship: track → date + caption pairs left-to-right → hold.

Preserve the defining sequence. Read `references/motion-spec.md` before editing the composition. Keep labels concise enough for the canvas in every aspect ratio; keep supporting labels at least 24 px. Use the same content and timing across the four supplied styles.

#### Content controls

- `milestones`: default `[{"date": "Week 1", "caption": "A rough prototype"}, {"date": "Week 3", "caption": "A small pilot"}, {"date": "Week 6", "caption": "A public release"}]`.
- `presenter`: default `false`.

The renderer accepts local `images` and presenter `media` where the composition uses them. Reuse the bundled generated image defaults when no reference is supplied; explicit user images override the named slots. Photos, covers, content imagery and chat avatars must remain real raster images, never HTML placeholder drawings. Read `references/image-policy.md` and `references/default-image-slots.md` for material selection and replacement keys.

#### Build and review

From the extracted Skill directory, create a composition with a JSON content file:

```sh
node scripts/create.mjs --out ./output/my-video --style white-yellow --data ./content.json --aspect 16:9 --resolution 4k
```

For presenter scenes, add `--media ./presenter.mp4` when required. Image defaults are automatic; add `--images ./images.json` only to replace or extend named image slots. Its local paths resolve relative to the image JSON file. The other styles are `charcoal-lime` and `midnight-ice`.

Then inspect and render the created composition:

```sh
npx --yes hyperframes@0.8.30 inspect ./output/my-video --json
npx --yes hyperframes@0.8.30 render ./output/my-video --output ./output/my-video.mp4 --fps 30 --quality high --strict
```

Use the package renderer with local content, a selected style and any required local media. Preserve the module's deterministic GSAP timeline. Check the first visible state, each relationship change and the final reading hold. Inspect the rendered video for cropping, overlapping labels and incorrect connector endpoints. A presenter take must cover its entire visible interval; the default media window is at most 6.8 seconds.

#### Scope

No active-node detail list is required; the chronological sequence itself is the movement.## Motion invariants

A full-width timeline aligns large dates, small endpoints and supporting captions. Each milestone settles completely before the next; optional presenter media stays out of the text area.

Use HyperFrames for the complete shot. Match reference proportions, layer order and reading pauses before adding movement. Avoid a uniform UI-card treatment or an all-purpose fade. See references/motion-spec.md for the revised shot contract.

#### Typography

Smiley Sans (Deyi Hei) sets titles, copy and labels in every language, Latin and Chinese alike. It is one slanted display weight, so hierarchy comes from size, colour and spacing rather than weight. IBM Plex Mono sets axis ticks, ordinals, counters and small labels so numbers keep a stable width. Noto Sans SC stays behind Smiley Sans for rare Chinese characters; pass `--zh-font noto-sans-sc` to set Chinese content in Noto Sans SC instead. A supplied `--font` always wins. `build.json` records the choice under `typography`.

#### Image material contract

Follow [the image policy](references/image-policy.md) before adapting visual content. Photos, covers, document imagery and chat avatars use actual raster assets. Without user references, reuse the generated defaults in [the slot map](references/default-image-slots.md); do not ask for every image. User-specified images replace the corresponding slots first. Keep typography, vector diagrams, masks and movement editable in HyperFrames. New image subjects require the available image-generation tool (image2 when exposed), with actual provider/model provenance; no silent HTML substitute. Required presenter video and aligned alpha mattes remain separate inputs.

#### Aspect ratio, resolution and caption safe area

Settle these with the user before the first build and keep them for the whole series.

- **Aspect ratio**: `--aspect 16:9`, `9:16`, `4:3` or `3:4`. Each has its own native layout. With footage, read its size with ffprobe and use its ratio when it is one of the four; otherwise propose the nearest one (the footage is centre-cropped) and ask the user to confirm. Without footage, ask the user to choose.
- **Resolution**: always ask, recommending 4K. `--resolution 4k` (default, short side 2160), `2k` (1440) or `1080p` (1080): a 4K 9:16 segment is 2160×3840, a 4K 4:3 segment 2880×2160.
- **Caption safe area**: the bottom of the frame is kept free for the creator's subtitles (and the platform's captions and buttons on Shorts, Reels and TikTok). The effect places its text and graphics above it; do not move them into that band.

---

#### Part of Skillry · CreatorMotion

This skill is a free individual motion effect from **CreatorMotion** on [Skillry](https://skillry.dev).

- Looking for the full **CreatorMotion** master collection (122+ motion effects, automatic scene selection, and multi-clip assembly)? Explore [skillry.dev](https://skillry.dev).
- Connect Skillry MCP or browse all 87 free skills: `npx --yes skillry-cli@latest mcp` · [github.com/yihui-dev/skillry-skills](https://github.com/yihui-dev/skillry-skills)

---

## SKILL `skills/bs-creatormotion-pip-chat-response`
Source: https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-pip-chat-response/SKILL.md

---
name: bs-creatormotion-pip-chat-response
description: A page and circular speaker establish context before a short exchange unfolds. The question, waiting beat and answer expansion have separate timing, with a restrained camera push during the reading hold.
---

### Chat Response Presenter

Use this Skill when the brief needs chat response presenter. Read `references/motion-spec.md` and `references/DESIGN.md` before adapting it. Ask only for essential missing content or media; use the included original example to demonstrate an unspecified detail.

#### Create an editable project

1. Put the replacement content in a JSON object using the input names below.
2. Choose `white-yellow` by default, or `charcoal-lime` or `midnight-ice`. The three styles preserve the same motion and content.
3. Run `node scripts/create.mjs --out /absolute/output/path --data /absolute/content.json --style white-yellow --media /absolute/presenter.mp4 --aspect 16:9 --resolution 4k`.
4. Render with the command printed by the generator, then inspect the start, main change and settled hold.

Supply a continuous local presenter/background take at least 6.8 seconds long with `--media`. Never loop a shorter take. Keep videos muted; narration is a separate asset.

#### Aspect ratio, resolution and caption safe area

Settle these with the user before the first build and keep them for the whole series.

- **Aspect ratio**: `--aspect 16:9`, `9:16`, `4:3` or `3:4`. Each has its own native layout. With footage, read its size with ffprobe and use its ratio when it is one of the four; otherwise propose the nearest one (the footage is centre-cropped) and ask the user to confirm. Without footage, ask the user to choose.
- **Resolution**: always ask, recommending 4K. `--resolution 4k` (default, short side 2160), `2k` (1440) or `1080p` (1080): a 4K 9:16 segment is 2160×3840, a 4K 4:3 segment 2880×2160.
- **Caption safe area**: the bottom of the frame is kept free for the creator's subtitles (and the platform's captions and buttons on Shorts, Reels and TikTok). The effect places its text and graphics above it; do not move them into that band.

For footage, pass `--focus x,y`: the centre of the presenter's face as fractions of the footage frame (for example `0.52,0.38`). Extract one frame (`ffmpeg -ss 2 -i <take> -frames:v 1 /tmp/frame.png`), look at it and estimate the face centre. The effect uses it to centre the head in the region the presenter occupies. Use landscape footage for 16:9 and 4:3 and portrait footage for 9:16 and 3:4.

#### Inputs

The effect exports the following complete original example. Change values rather than modifying animation selectors:

```json
{
  "pageTitle": "Weekly review",
  "question": "What should I improve next week?",
  "reply": "Protect one focused hour. Review the result before adding another task."
}
```

Keep question and reply short. Waiting dots use a finite pulse sequence between messages. The circular presenter stays clear of the reply text.

#### Motion invariants

Page and circular presenter stay anchored while question bubble appears, waiting dots pulse in sequence and the answer expands below it; the page drifts subtly.

A changed palette or different wording must not replace this movement with a generic card entrance. Keep the geometry, reveal order and layer persistence described in `references/motion-spec.md`.

#### Validation

Run HyperFrames lint, validate and inspect in the generated project. Check contrast, readable bounds and deterministic seeking. Visually review all three styles in all four aspect ratios when changing the module. Inspect the actual rendered video; a successful HTML build is not visual acceptance. Keep all images, fonts, video and scripts local to the generated project.

#### Film-look direction

Pull the browser page into an editorial stage with restrained square corners, enlarge the speaker crop and retain page context. Replace the reply float with a top-to-bottom reveal after the dots stop; the surrounding page makes one gentle camera push. Use the established bundled fonts and semantic palettes, including the light-grey grid on every canvas. Keep the same image and motion geometry in every palette. Do not add decorative particles, extra glow, global blur or bounce. Supplied original media is the material; default demonstration content is not evidence of a real result.

Build in HyperFrames only. Review actual rendered frames at each change of focus and during the final hold. Frame-edge cropping and media overlap are intentional only where they serve the composition; essential text and interface targets must remain readable.

#### Typography

Smiley Sans (Deyi Hei) sets titles, copy and labels in every language, Latin and Chinese alike. It is one slanted display weight, so hierarchy comes from size, colour and spacing rather than weight. IBM Plex Mono sets axis ticks, ordinals, counters and small labels so numbers keep a stable width. Noto Sans SC stays behind Smiley Sans for rare Chinese characters; pass `--zh-font noto-sans-sc` to set Chinese content in Noto Sans SC instead. A supplied `--font` always wins. `build.json` records the choice under `typography`.

#### Image material contract

Raster slots used by the default scene: `page-image`, `chat-avatar`. They load from the bundled image manifest when the user provides no replacements. Keep presenter video and any aligned alpha matte separate from these still-image defaults.

Follow [the image policy](references/image-policy.md) before adapting visual content. Photos, covers, document imagery and chat avatars use actual raster assets. Without user references, reuse the generated defaults in [the slot map](references/default-image-slots.md); do not ask for every image. User-specified images replace the corresponding slots first. Keep typography, vector diagrams, masks and movement editable in HyperFrames. New image subjects require the available image-generation tool (image2 when exposed), with actual provider/model provenance; no silent HTML substitute. Required presenter video and aligned alpha mattes remain separate inputs.

---

#### Part of Skillry · CreatorMotion

This skill is a free individual motion effect from **CreatorMotion** on [Skillry](https://skillry.dev).

- Looking for the full **CreatorMotion** master collection (122+ motion effects, automatic scene selection, and multi-clip assembly)? Explore [skillry.dev](https://skillry.dev).
- Connect Skillry MCP or browse all 87 free skills: `npx --yes skillry-cli@latest mcp` · [github.com/yihui-dev/skillry-skills](https://github.com/yihui-dev/skillry-skills)

---

## SKILL `skills/bs-creatormotion-split-chart-swap`
Source: https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-split-chart-swap/SKILL.md

---
name: bs-creatormotion-split-chart-swap
description: A large graph owns the main field while the speaker occupies a narrow edge. Short positional exchanges reframe the comparison, and the two strokes draw in distinct reading intervals.
---

### Chart Presenter Swap

Use this Skill when the brief needs chart presenter swap. Read `references/motion-spec.md` and `references/DESIGN.md` before adapting it. Ask only for essential missing content or media; use the included original example to demonstrate an unspecified detail.

#### Create an editable project

1. Put the replacement content in a JSON object using the input names below.
2. Choose `white-yellow` by default, or `charcoal-lime` or `midnight-ice`. The three styles preserve the same motion and content.
3. Run `node scripts/create.mjs --out /absolute/output/path --data /absolute/content.json --style white-yellow --media /absolute/presenter.mp4 --aspect 16:9 --resolution 4k`.
4. Render with the command printed by the generator, then inspect the start, main change and settled hold.

Supply a continuous local presenter/background take at least 6.8 seconds long with `--media`. Never loop a shorter take. Keep videos muted; narration is a separate asset.

#### Aspect ratio, resolution and caption safe area

Settle these with the user before the first build and keep them for the whole series.

- **Aspect ratio**: `--aspect 16:9`, `9:16`, `4:3` or `3:4`. Each has its own native layout. With footage, read its size with ffprobe and use its ratio when it is one of the four; otherwise propose the nearest one (the footage is centre-cropped) and ask the user to confirm. Without footage, ask the user to choose.
- **Resolution**: always ask, recommending 4K. `--resolution 4k` (default, short side 2160), `2k` (1440) or `1080p` (1080): a 4K 9:16 segment is 2160×3840, a 4K 4:3 segment 2880×2160.
- **Caption safe area**: the bottom of the frame is kept free for the creator's subtitles (and the platform's captions and buttons on Shorts, Reels and TikTok). The effect places its text and graphics above it; do not move them into that band.

For footage, pass `--focus x,y`: the centre of the presenter's face as fractions of the footage frame (for example `0.52,0.38`). Extract one frame (`ffmpeg -ss 2 -i <take> -frames:v 1 /tmp/frame.png`), look at it and estimate the face centre. The effect uses it to centre the head in the region the presenter occupies. Use landscape footage for 16:9 and 4:3 and portrait footage for 9:16 and 3:4.

#### Inputs

The effect exports the following complete original example. Change values rather than modifying animation selectors:

```json
{
  "series": [
    [
      16,
      24,
      32,
      49,
      54,
      72
    ],
    [
      14,
      16,
      24,
      31,
      36,
      45
    ]
  ],
  "axisLabels": [
    "W1",
    "W2",
    "W3",
    "W4",
    "W5",
    "W6"
  ]
}
```

series accepts two arrays of up to six values from 0–100; axisLabels contains up to six labels. The actual chart and presenter regions exchange sides twice. Line drawing must happen in the settled intervals.

#### Motion invariants

Chart viewport and narrow presenter region translate across each other between left/right allocations; data strokes draw during the settled intervals.

A changed palette or different wording must not replace this movement with a generic card entrance. Keep the geometry, reveal order and layer persistence described in `references/motion-spec.md`.

#### Validation

Run HyperFrames lint, validate and inspect in the generated project. Check contrast, readable bounds and deterministic seeking. Visually review all three styles in all four aspect ratios when changing the module. Inspect the actual rendered video; a successful HTML build is not visual acceptance. Keep all images, fonts, video and scripts local to the generated project.

#### Film-look direction

Keep the chart as a near-full-height evidence plane, increase its grid and stroke presence, and close-crop the narrow speaker. Shorten both coordinated swaps so they read as edits rather than floating panels; draw each data stroke only after its framing is settled. Use the established bundled fonts and semantic palettes, including the light-grey grid on every canvas. Keep the same image and motion geometry in every palette. Do not add decorative particles, extra glow, global blur or bounce. Supplied original media is the material; default demonstration content is not evidence of a real result.

Build in HyperFrames only. Review actual rendered frames at each change of focus and during the final hold. Frame-edge cropping and media overlap are intentional only where they serve the composition; essential text and interface targets must remain readable.

#### Typography

Smiley Sans (Deyi Hei) sets titles, copy and labels in every language, Latin and Chinese alike. It is one slanted display weight, so hierarchy comes from size, colour and spacing rather than weight. IBM Plex Mono sets axis ticks, ordinals, counters and small labels so numbers keep a stable width. Noto Sans SC stays behind Smiley Sans for rare Chinese characters; pass `--zh-font noto-sans-sc` to set Chinese content in Noto Sans SC instead. A supplied `--font` always wins. `build.json` records the choice under `typography`.

#### Image material contract

Follow [the image policy](references/image-policy.md) before adapting visual content. Photos, covers, document imagery and chat avatars use actual raster assets. Without user references, reuse the generated defaults in [the slot map](references/default-image-slots.md); do not ask for every image. User-specified images replace the corresponding slots first. Keep typography, vector diagrams, masks and movement editable in HyperFrames. New image subjects require the available image-generation tool (image2 when exposed), with actual provider/model provenance; no silent HTML substitute. Required presenter video and aligned alpha mattes remain separate inputs.

---

#### Part of Skillry · CreatorMotion

This skill is a free individual motion effect from **CreatorMotion** on [Skillry](https://skillry.dev).

- Looking for the full **CreatorMotion** master collection (122+ motion effects, automatic scene selection, and multi-clip assembly)? Explore [skillry.dev](https://skillry.dev).
- Connect Skillry MCP or browse all 87 free skills: `npx --yes skillry-cli@latest mcp` · [github.com/yihui-dev/skillry-skills](https://github.com/yihui-dev/skillry-skills)

---

## SKILL `skills/bs-creatormotion-split-phone-callouts`
Source: https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-split-phone-callouts/SKILL.md

---
name: bs-creatormotion-split-phone-callouts
description: A tall presenter crop sits beside an oversized phone demonstration. Two short capability labels land decisively inside the device after the main message is established.
---

### Phone Feature Callouts

Use this Skill when the brief needs phone feature callouts. Read `references/motion-spec.md` and `references/DESIGN.md` before adapting it. Ask only for essential missing content or media; use the included original example to demonstrate an unspecified detail.

#### Create an editable project

1. Put the replacement content in a JSON object using the input names below.
2. Choose `white-yellow` by default, or `charcoal-lime` or `midnight-ice`. The three styles preserve the same motion and content.
3. Run `node scripts/create.mjs --out /absolute/output/path --data /absolute/content.json --style white-yellow --media /absolute/presenter.mp4 --aspect 16:9 --resolution 4k`.
4. Render with the command printed by the generator, then inspect the start, main change and settled hold.

Supply a continuous local presenter/background take at least 6.8 seconds long with `--media`. Never loop a shorter take. Keep videos muted; narration is a separate asset.

#### Aspect ratio, resolution and caption safe area

Settle these with the user before the first build and keep them for the whole series.

- **Aspect ratio**: `--aspect 16:9`, `9:16`, `4:3` or `3:4`. Each has its own native layout. With footage, read its size with ffprobe and use its ratio when it is one of the four; otherwise propose the nearest one (the footage is centre-cropped) and ask the user to confirm. Without footage, ask the user to choose.
- **Resolution**: always ask, recommending 4K. `--resolution 4k` (default, short side 2160), `2k` (1440) or `1080p` (1080): a 4K 9:16 segment is 2160×3840, a 4K 4:3 segment 2880×2160.
- **Caption safe area**: the bottom of the frame is kept free for the creator's subtitles (and the platform's captions and buttons on Shorts, Reels and TikTok). The effect places its text and graphics above it; do not move them into that band.

For footage, pass `--focus x,y`: the centre of the presenter's face as fractions of the footage frame (for example `0.52,0.38`). Extract one frame (`ffmpeg -ss 2 -i <take> -frames:v 1 /tmp/frame.png`), look at it and estimate the face centre. The effect uses it to centre the head in the region the presenter occupies. Use landscape footage for 16:9 and 4:3 and portrait footage for 9:16 and 3:4.

#### Inputs

The effect exports the following complete original example. Change values rather than modifying animation selectors:

```json
{
  "phoneTitle": "Quick capture",
  "message": "Keep a good idea before it disappears.",
  "callouts": [
    "Works offline",
    "Organizes later"
  ]
}
```

Use at most two short callouts. Keep the small presenter region and dominant fixed-size phone. The highlighted callouts appear inside the phone rather than beside it.

#### Motion invariants

Small speaker column and dominant phone column remain fixed; phone text progresses, then two accent labels appear inside the device viewport with a short pop.

A changed palette or different wording must not replace this movement with a generic card entrance. Keep the geometry, reveal order and layer persistence described in `references/motion-spec.md`.

#### Validation

Run HyperFrames lint, validate and inspect in the generated project. Check contrast, readable bounds and deterministic seeking. Visually review all three styles in all four aspect ratios when changing the module. Inspect the actual rendered video; a successful HTML build is not visual acceptance. Keep all images, fonts, video and scripts local to the generated project.

#### Film-look direction

Replace the landscape presenter window with a tall close crop. Enlarge the phone until it deliberately crosses the lower edge, use stronger display text, and stamp two nearly square labels with a quick settle after the message reveal. Use the established bundled fonts and semantic palettes, including the light-grey grid on every canvas. Keep the same image and motion geometry in every palette. Do not add decorative particles, extra glow, global blur or bounce. Supplied original media is the material; default demonstration content is not evidence of a real result.

Build in HyperFrames only. Review actual rendered frames at each change of focus and during the final hold. Frame-edge cropping and media overlap are intentional only where they serve the composition; essential text and interface targets must remain readable.

#### Typography

Smiley Sans (Deyi Hei) sets titles, copy and labels in every language, Latin and Chinese alike. It is one slanted display weight, so hierarchy comes from size, colour and spacing rather than weight. IBM Plex Mono sets axis ticks, ordinals, counters and small labels so numbers keep a stable width. Noto Sans SC stays behind Smiley Sans for rare Chinese characters; pass `--zh-font noto-sans-sc` to set Chinese content in Noto Sans SC instead. A supplied `--font` always wins. `build.json` records the choice under `typography`.

#### Image material contract

Raster slots used by the default scene: `mobile-screen`, `chat-avatar`. They load from the bundled image manifest when the user provides no replacements. Keep presenter video and any aligned alpha matte separate from these still-image defaults.

Follow [the image policy](references/image-policy.md) before adapting visual content. Photos, covers, document imagery and chat avatars use actual raster assets. Without user references, reuse the generated defaults in [the slot map](references/default-image-slots.md); do not ask for every image. User-specified images replace the corresponding slots first. Keep typography, vector diagrams, masks and movement editable in HyperFrames. New image subjects require the available image-generation tool (image2 when exposed), with actual provider/model provenance; no silent HTML substitute. Required presenter video and aligned alpha mattes remain separate inputs.

---

#### Part of Skillry · CreatorMotion

This skill is a free individual motion effect from **CreatorMotion** on [Skillry](https://skillry.dev).

- Looking for the full **CreatorMotion** master collection (122+ motion effects, automatic scene selection, and multi-clip assembly)? Explore [skillry.dev](https://skillry.dev).
- Connect Skillry MCP or browse all 87 free skills: `npx --yes skillry-cli@latest mcp` · [github.com/yihui-dev/skillry-skills](https://github.com/yihui-dev/skillry-skills)

---

## SKILL `skills/bs-creatormotion-spotlight-metric-to-detail`
Source: https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-spotlight-metric-to-detail/SKILL.md

---
name: bs-creatormotion-spotlight-metric-to-detail
description: A large circular figure temporarily overlays a moving interface. Once the camera reaches the evidence, the figure clears and precise frames identify the supporting details in place.
---

### Metric to Interface Detail

Use this effect when the requested explanation needs the choreography below. Read `references/motion-spec.md` before adapting it.

#### Aspect ratio, resolution and caption safe area

Settle these with the user before the first build and keep them for the whole series.

- **Aspect ratio**: `--aspect 16:9`, `9:16`, `4:3` or `3:4`. Each has its own native layout. With footage, read its size with ffprobe and use its ratio when it is one of the four; otherwise propose the nearest one (the footage is centre-cropped) and ask the user to confirm. Without footage, ask the user to choose.
- **Resolution**: always ask, recommending 4K. `--resolution 4k` (default, short side 2160), `2k` (1440) or `1080p` (1080): a 4K 9:16 segment is 2160×3840, a 4K 4:3 segment 2880×2160.
- **Caption safe area**: the bottom of the frame is kept free for the creator's subtitles (and the platform's captions and buttons on Shorts, Reels and TikTok). The effect places its text and graphics above it; do not move them into that band.

#### Inputs

- `interface` (image).
- `metric` (number).
- `metricLabel` (string).
- `cameraTarget` (rectangle).
- `detailRegions` (rectangle[]).

The current `references/defaults.json` is the complete example input schema. `interface` names an optional screenshot. `metric` is a percentage from 0 to 100 with its `metricLabel`. `cameraTarget` and each `detailRegions` entry are normalized [x, y, width, height] rectangles within the 1600 by 780 interface. Set boxes on the actual evidence, then inspect the metric overlay removal and camera destination.

#### Create

1. Save caller content as a JSON file.
2. Run `node scripts/create.mjs --out ./output --data ./content.json --style white-yellow --aspect 16:9 --resolution 4k`. Bundled image defaults are automatic. Add `--images images.json` only for replacements or additional slots; relative paths resolve beside that JSON file.
3. Inspect the editable output at entry, development, and final hold.
4. Render using the command printed by the create script.

The additional styles are `charcoal-lime` and `midnight-ice`. Use identical content and animation when comparing the three styles. All styles share the supplied fonts.

#### Required choreography

1. Show the supplied interface and begin a smooth camera move toward its content area.
2. Overlay a translucent metric card whose ring arc and percentage grow together.
3. Continue the viewport move while fading out the metric card.
4. Draw individual borders around the selected values or detail regions and hold the enlarged evidence.

#### Verification

Check values against the supplied data, labels against the visible objects, and every terminal state against the brief. Keep at least 1.2 seconds for final reading. Do not clip text or replace the defining motion with a generic fade.

#### Film-look direction

Use one coordinated camera move toward the supplied target and a compact neutral metric overlay. Speed the count to finish before the camera settles, clear the overlay cleanly, then reveal sharp-corner detail frames in reading order without pulses. Use the established bundled fonts and semantic palettes, including the light-grey grid on every canvas. Keep the same image and motion geometry in every palette. Do not add decorative particles, extra glow, global blur or bounce. Supplied original media is the material; default demonstration content is not evidence of a real result.

Build in HyperFrames only. Review actual rendered frames at each change of focus and during the final hold. Frame-edge cropping and media overlap are intentional only where they serve the composition; essential text and interface targets must remain readable.

#### Typography

Smiley Sans (Deyi Hei) sets titles, copy and labels in every language, Latin and Chinese alike. It is one slanted display weight, so hierarchy comes from size, colour and spacing rather than weight. IBM Plex Mono sets axis ticks, ordinals, counters and small labels so numbers keep a stable width. Noto Sans SC stays behind Smiley Sans for rare Chinese characters; pass `--zh-font noto-sans-sc` to set Chinese content in Noto Sans SC instead. A supplied `--font` always wins. `build.json` records the choice under `typography`.

#### Image material contract

Follow [the image policy](references/image-policy.md) before adapting visual content. Photos, covers, document imagery and chat avatars use actual raster assets. Without user references, reuse the generated defaults in [the slot map](references/default-image-slots.md); do not ask for every image. User-specified images replace the corresponding slots first. Keep typography, vector diagrams, masks and movement editable in HyperFrames. New image subjects require the available image-generation tool (image2 when exposed), with actual provider/model provenance; no silent HTML substitute. Required presenter video and aligned alpha mattes remain separate inputs.

#### Default material alignment

The default overlay reads 100 percent, Collection reviewed, over an illustrative generated content collection. The camera destination [0.06, 0.47, 0.88, 0.38] and detail regions match that raster. Use current defaults.json for exact rectangle sizes, and update coordinates and metrics together when replacing the image.

---

#### Part of Skillry · CreatorMotion

This skill is a free individual motion effect from **CreatorMotion** on [Skillry](https://skillry.dev).

- Looking for the full **CreatorMotion** master collection (122+ motion effects, automatic scene selection, and multi-clip assembly)? Explore [skillry.dev](https://skillry.dev).
- Connect Skillry MCP or browse all 87 free skills: `npx --yes skillry-cli@latest mcp` · [github.com/yihui-dev/skillry-skills](https://github.com/yihui-dev/skillry-skills)

---

## SKILL `skills/bs-creatormotion-spotlight-region-callout`
Source: https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-spotlight-region-callout/SKILL.md

---
name: bs-creatormotion-spotlight-region-callout
description: A document is framed as a single evidence plane, then a precise region becomes the reading focus. A connected margin note explains its significance before the full context returns.
---

### Region Callout

Use this effect when the requested explanation needs the motion described below. Read `references/motion-spec.md` before adapting the composition.

#### Aspect ratio, resolution and caption safe area

Settle these with the user before the first build and keep them for the whole series.

- **Aspect ratio**: `--aspect 16:9`, `9:16`, `4:3` or `3:4`. Each has its own native layout. With footage, read its size with ffprobe and use its ratio when it is one of the four; otherwise propose the nearest one (the footage is centre-cropped) and ask the user to confirm. Without footage, ask the user to choose.
- **Resolution**: always ask, recommending 4K. `--resolution 4k` (default, short side 2160), `2k` (1440) or `1080p` (1080): a 4K 9:16 segment is 2160×3840, a 4K 4:3 segment 2880×2160.
- **Caption safe area**: the bottom of the frame is kept free for the creator's subtitles (and the platform's captions and buttons on Shorts, Reels and TikTok). The effect places its text and graphics above it; do not move them into that band.

#### Inputs

- `region` (rectangle).
- `callout` (string).
- `step` (string).
- `documentTitle`, `sectionTitle` and `rules` retain their legacy input shape for compatibility. They do not rewrite text inside a raster document; replace the document image when its content must change.

The included raster document is automatic. To replace it, pass the canonical `document` slot through `--images`. `region` is [x, y, width, height] normalized to that displayed document. `callout` changes the connected note and `step` changes the footer. Inspect all four scrim edges, the leader endpoint, and the full-view restoration.

#### Create and render

1. Save the requested content as JSON.
2. Run `node scripts/create.mjs --out ./output --data ./content.json --style white-yellow --aspect 16:9 --resolution 4k`.
3. Open the editable output and check the full timeline before rendering.
4. Render with the command printed by the create script.

The other styles are `charcoal-lime` and `midnight-ice`. Keep content, fonts, and motion identical when comparing styles. Use custom semantic color tokens only when their contrast remains readable.

#### Required choreography

1. Establish a full interface or document image.
2. Fade a scrim over everything outside the target rectangle while drawing its border.
3. Draw a leader from the target to a short callout; retain the separate step footer.
4. Hold the evidence, then remove the scrim and callout to restore the full interface.

#### Delivery checks

Confirm the numerical values and supplied content, inspect the entry, intermediate state, and final reading hold, and confirm no text clips in any of the four aspect ratios. A real presenter input must have enough footage for its visible interval; do not loop a short take.

#### Film-look direction

Use restrained document edges and two compact explanatory labels. Move the entire source-and-annotation system together in one short camera push so the connector remains registered; restore context cleanly after the reading hold. Use the established bundled fonts and semantic palettes, including the light-grey grid on every canvas. Keep the same image and motion geometry in every palette. Do not add decorative particles, extra glow, global blur or bounce. Supplied original media is the material; default demonstration content is not evidence of a real result.

Build in HyperFrames only. Review actual rendered frames at each change of focus and during the final hold. Frame-edge cropping and media overlap are intentional only where they serve the composition; essential text and interface targets must remain readable.

#### Typography

Smiley Sans (Deyi Hei) sets titles, copy and labels in every language, Latin and Chinese alike. It is one slanted display weight, so hierarchy comes from size, colour and spacing rather than weight. IBM Plex Mono sets axis ticks, ordinals, counters and small labels so numbers keep a stable width. Noto Sans SC stays behind Smiley Sans for rare Chinese characters; pass `--zh-font noto-sans-sc` to set Chinese content in Noto Sans SC instead. A supplied `--font` always wins. `build.json` records the choice under `typography`.

#### Image material contract

Follow [the image policy](references/image-policy.md) before adapting visual content. Photos, covers, document imagery and chat avatars use actual raster assets. Without user references, reuse the generated defaults in [the slot map](references/default-image-slots.md); do not ask for every image. User-specified images replace the corresponding slots first. Keep typography, vector diagrams, masks and movement editable in HyperFrames. New image subjects require the available image-generation tool (image2 when exposed), with actual provider/model provenance; no silent HTML substitute. Required presenter video and aligned alpha mattes remain separate inputs.

#### Default material alignment

The default region [0.274, 0.225, 0.49, 0.21] aligns with the generated working brief. Keep the document as a complete raster plane; recalibrate the normalized rectangle when replacing its screenshot. Input strings cannot edit words already embedded in the raster.

---

#### Part of Skillry · CreatorMotion

This skill is a free individual motion effect from **CreatorMotion** on [Skillry](https://skillry.dev).

- Looking for the full **CreatorMotion** master collection (122+ motion effects, automatic scene selection, and multi-clip assembly)? Explore [skillry.dev](https://skillry.dev).
- Connect Skillry MCP or browse all 87 free skills: `npx --yes skillry-cli@latest mcp` · [github.com/yihui-dev/skillry-skills](https://github.com/yihui-dev/skillry-skills)

---

## SKILL `skills/bs-creatormotion-transition-polygon-wipe`
Source: https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-transition-polygon-wipe/SKILL.md

---
name: bs-creatormotion-transition-polygon-wipe
description: Large angular planes cover one scene and open onto a brief title. A second geometric pass reveals the next scene with a clear editing boundary.
---

### Polygon Scene Wipe

Use this Skill when the brief needs polygon scene wipe. Read `references/motion-spec.md` and `references/DESIGN.md` before adapting it. Ask only for essential missing content or media; use the included original example to demonstrate an unspecified detail.

#### Create an editable project

1. Put the replacement content in a JSON object using the input names below.
2. Choose `white-yellow` by default, or `charcoal-lime` or `midnight-ice`. The three styles preserve the same motion and content.
3. Run `node scripts/create.mjs --out /absolute/output/path --data /absolute/content.json --style white-yellow --aspect 16:9 --resolution 4k`.
4. Render with the command printed by the generator, then inspect the start, main change and settled hold.

This is a graphic-only composition; a presenter file is not required.

#### Aspect ratio, resolution and caption safe area

Settle these with the user before the first build and keep them for the whole series.

- **Aspect ratio**: `--aspect 16:9`, `9:16`, `4:3` or `3:4`. Each has its own native layout. With footage, read its size with ffprobe and use its ratio when it is one of the four; otherwise propose the nearest one (the footage is centre-cropped) and ask the user to confirm. Without footage, ask the user to choose.
- **Resolution**: always ask, recommending 4K. `--resolution 4k` (default, short side 2160), `2k` (1440) or `1080p` (1080): a 4K 9:16 segment is 2160×3840, a 4K 4:3 segment 2880×2160.
- **Caption safe area**: the bottom of the frame is kept free for the creator's subtitles (and the platform's captions and buttons on Shorts, Reels and TikTok). The effect places its text and graphics above it; do not move them into that band.

#### Inputs

The effect exports the following complete original example. Change values rather than modifying animation selectors:

```json
{
  "beforeTitle": "Too many moving parts",
  "interstitialTitle": "Make it simpler",
  "ordinal": "ONE CHANGE",
  "afterTitle": "One clear next action"
}
```

Two large complementary corner polygons cover each edit. The middle title and next scene become visible only while the masks cover their switch. Keep all three supplied text stages.

#### Motion invariants

Full-frame black and light polygon masks expand from edges across the old scene, expose a centered interstitial title, then reverse their cover-and-reveal sequence over the next scene.

A changed palette or different wording must not replace this movement with a generic card entrance. Keep the geometry, reveal order and layer persistence described in `references/motion-spec.md`.

#### Validation

Run HyperFrames lint, validate and inspect in the generated project. Check contrast, readable bounds and deterministic seeking. Visually review all three styles in all four aspect ratios when changing the module. Inspect the actual rendered video; a successful HTML build is not visual acceptance. Keep all images, fonts, video and scripts local to the generated project.


#### Reference-led shot treatment

Both diagonal passes are shortened to decisive cover/open edits. The interstitial is condensed uppercase with an angular stamp and separate ordinal; before and after remain broad calm statements without a slow generic entrance. Follow the authored direction and timing in `references/motion-spec.md`. Keep replacement text within the same visual hierarchy.

#### Typography

Smiley Sans (Deyi Hei) sets titles, copy and labels in every language, Latin and Chinese alike. It is one slanted display weight, so hierarchy comes from size, colour and spacing rather than weight. IBM Plex Mono sets axis ticks, ordinals, counters and small labels so numbers keep a stable width. Noto Sans SC stays behind Smiley Sans for rare Chinese characters; pass `--zh-font noto-sans-sc` to set Chinese content in Noto Sans SC instead. A supplied `--font` always wins. `build.json` records the choice under `typography`.

#### Image material contract

Follow [the image policy](references/image-policy.md) before adapting visual content. Photos, covers, document imagery and chat avatars use actual raster assets. Without user references, reuse the generated defaults in [the slot map](references/default-image-slots.md); do not ask for every image. User-specified images replace the corresponding slots first. Keep typography, vector diagrams, masks and movement editable in HyperFrames. New image subjects require the available image-generation tool (image2 when exposed), with actual provider/model provenance; no silent HTML substitute. Required presenter video and aligned alpha mattes remain separate inputs.

---

#### Part of Skillry · CreatorMotion

This skill is a free individual motion effect from **CreatorMotion** on [Skillry](https://skillry.dev).

- Looking for the full **CreatorMotion** master collection (122+ motion effects, automatic scene selection, and multi-clip assembly)? Explore [skillry.dev](https://skillry.dev).
- Connect Skillry MCP or browse all 87 free skills: `npx --yes skillry-cli@latest mcp` · [github.com/yihui-dev/skillry-skills](https://github.com/yihui-dev/skillry-skills)

---

## SKILL `skills/bs-creatormotion-type-copy-correction`
Source: https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-type-copy-correction/SKILL.md

---
name: bs-creatormotion-type-copy-correction
description: An incorrect phrase is crossed out, then replaced with a stronger version on a fresh card. Clear symbols make the correction readable even without narration.
---

### Copy Card Correction

Use this Skill when the brief needs copy card correction. Read `references/motion-spec.md` and `references/DESIGN.md` before adapting it. Ask only for essential missing content or media; use the included original example to demonstrate an unspecified detail.

#### Create an editable project

1. Put the replacement content in a JSON object using the input names below.
2. Choose `white-yellow` by default, or `charcoal-lime` or `midnight-ice`. The three styles preserve the same motion and content.
3. Run `node scripts/create.mjs --out /absolute/output/path --data /absolute/content.json --style white-yellow --aspect 16:9 --resolution 4k`.
4. Render with the command printed by the generator, then inspect the start, main change and settled hold.

This is a graphic-only composition; a presenter file is not required.

#### Aspect ratio, resolution and caption safe area

Settle these with the user before the first build and keep them for the whole series.

- **Aspect ratio**: `--aspect 16:9`, `9:16`, `4:3` or `3:4`. Each has its own native layout. With footage, read its size with ffprobe and use its ratio when it is one of the four; otherwise propose the nearest one (the footage is centre-cropped) and ask the user to confirm. Without footage, ask the user to choose.
- **Resolution**: always ask, recommending 4K. `--resolution 4k` (default, short side 2160), `2k` (1440) or `1080p` (1080): a 4K 9:16 segment is 2160×3840, a 4K 4:3 segment 2880×2160.
- **Caption safe area**: the bottom of the frame is kept free for the creator's subtitles (and the platform's captions and buttons on Shorts, Reels and TikTok). The effect places its text and graphics above it; do not move them into that band.

#### Inputs

The effect exports the following complete original example. Change values rather than modifying animation selectors:

```json
{
  "before": "Do more.",
  "after": "Finish one useful thing."
}
```

Use a short before and after phrase. The old card receives a strike and cross, then rotates away; the replacement arrives at the same reading position and receives a check.

#### Motion invariants

Offset-shadow text card is struck by a drawn line and receives a rejection badge; it rotates down and leaves, then a replacement card enters the same position with an approval badge.

A changed palette or different wording must not replace this movement with a generic card entrance. Keep the geometry, reveal order and layer persistence described in `references/motion-spec.md`.

#### Validation

Run HyperFrames lint, validate and inspect in the generated project. Check contrast, readable bounds and deterministic seeking. Visually review all three styles in all four aspect ratios when changing the module. Inspect the actual rendered video; a successful HTML build is not visual acceptance. Keep all images, fonts, video and scripts local to the generated project.


#### Reference-led shot treatment

The tall generic panel becomes a compact paper strip with a strong offset print shadow. A fast drawn rejection precedes a gravity-like tilted discard; the corrected strip lands into the same reading position and receives one clear approval stamp. Follow the authored direction and timing in `references/motion-spec.md`. Keep replacement text within the same visual hierarchy.

#### Typography

Smiley Sans (Deyi Hei) sets titles, copy and labels in every language, Latin and Chinese alike. It is one slanted display weight, so hierarchy comes from size, colour and spacing rather than weight. IBM Plex Mono sets axis ticks, ordinals, counters and small labels so numbers keep a stable width. Noto Sans SC stays behind Smiley Sans for rare Chinese characters; pass `--zh-font noto-sans-sc` to set Chinese content in Noto Sans SC instead. A supplied `--font` always wins. `build.json` records the choice under `typography`.

#### Image material contract

Follow [the image policy](references/image-policy.md) before adapting visual content. Photos, covers, document imagery and chat avatars use actual raster assets. Without user references, reuse the generated defaults in [the slot map](references/default-image-slots.md); do not ask for every image. User-specified images replace the corresponding slots first. Keep typography, vector diagrams, masks and movement editable in HyperFrames. New image subjects require the available image-generation tool (image2 when exposed), with actual provider/model provenance; no silent HTML substitute. Required presenter video and aligned alpha mattes remain separate inputs.

---

#### Part of Skillry · CreatorMotion

This skill is a free individual motion effect from **CreatorMotion** on [Skillry](https://skillry.dev).

- Looking for the full **CreatorMotion** master collection (122+ motion effects, automatic scene selection, and multi-clip assembly)? Explore [skillry.dev](https://skillry.dev).
- Connect Skillry MCP or browse all 87 free skills: `npx --yes skillry-cli@latest mcp` · [github.com/yihui-dev/skillry-skills](https://github.com/yihui-dev/skillry-skills)

---

## SKILL `skills/bs-creatormotion-type-keyword-caption`
Source: https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-type-keyword-caption/SKILL.md

---
name: bs-creatormotion-type-keyword-caption
description: A compact caption builds with the spoken idea while key words use the accent color. Two balanced lines keep it readable over the presenter.
---

### Keyword Caption Build

Use this Skill when the brief needs keyword caption build. Read `references/motion-spec.md` and `references/DESIGN.md` before adapting it. Ask only for essential missing content or media; use the included original example to demonstrate an unspecified detail.

#### Create an editable project

1. Put the replacement content in a JSON object using the input names below.
2. Choose `white-yellow` by default, or `charcoal-lime` or `midnight-ice`. The three styles preserve the same motion and content.
3. Run `node scripts/create.mjs --out /absolute/output/path --data /absolute/content.json --style white-yellow --media /absolute/presenter.mp4 --aspect 16:9 --resolution 4k`.
4. Render with the command printed by the generator, then inspect the start, main change and settled hold.

Supply a continuous local presenter/background take at least 6.8 seconds long with `--media`. Never loop a shorter take. Keep videos muted; narration is a separate asset.

#### Aspect ratio, resolution and caption safe area

Settle these with the user before the first build and keep them for the whole series.

- **Aspect ratio**: `--aspect 16:9`, `9:16`, `4:3` or `3:4`. Each has its own native layout. With footage, read its size with ffprobe and use its ratio when it is one of the four; otherwise propose the nearest one (the footage is centre-cropped) and ask the user to confirm. Without footage, ask the user to choose.
- **Resolution**: always ask, recommending 4K. `--resolution 4k` (default, short side 2160), `2k` (1440) or `1080p` (1080): a 4K 9:16 segment is 2160×3840, a 4K 4:3 segment 2880×2160.
- **Caption safe area**: the bottom of the frame is kept free for the creator's subtitles (and the platform's captions and buttons on Shorts, Reels and TikTok). The effect places its text and graphics above it; do not move them into that band.

For footage, pass `--focus x,y`: the centre of the presenter's face as fractions of the footage frame (for example `0.52,0.38`). Extract one frame (`ffmpeg -ss 2 -i <take> -frames:v 1 /tmp/frame.png`), look at it and estimate the face centre. The effect uses it to centre the head in the region the presenter occupies. Use landscape footage for 16:9 and 4:3 and portrait footage for 9:16 and 3:4.

#### Inputs

The effect exports the following complete original example. Change values rather than modifying animation selectors:

```json
{
  "lines": [
    "Small steps create",
    "visible progress."
  ],
  "accentWords": [
    "Small",
    "visible"
  ]
}
```

Use one or two short lines and exact accentWords tokens. Selected words use heavier pale accent text and a fine underline over the lower-third footage shade; there are no word tiles. Words reveal in place without changing line geometry.

#### Motion invariants

Words reveal consecutively in a pre-laid two-line caption; selected tokens retain a different color while previous words stay in place.

A changed palette or different wording must not replace this movement with a generic card entrance. Keep the geometry, reveal order and layer persistence described in `references/motion-spec.md`.

#### Validation

Run HyperFrames lint, validate and inspect in the generated project. Check contrast, readable bounds and deterministic seeking. Visually review all three styles in all four aspect ratios when changing the module. Inspect the actual rendered video; a successful HTML build is not visual acceptance. Keep all images, fonts, video and scripts local to the generated project.


#### Reference-led shot treatment

Removed every word tile. Plain 58px broadcast-style captions sit together on a quiet lower-third shade, while selected words gain weight and a fine underline so monochrome remains meaningful. Words appear in place without bouncing. Follow the authored direction and timing in `references/motion-spec.md`. Keep replacement text within the same visual hierarchy.

#### Typography

Smiley Sans (Deyi Hei) sets titles, copy and labels in every language, Latin and Chinese alike. It is one slanted display weight, so hierarchy comes from size, colour and spacing rather than weight. IBM Plex Mono sets axis ticks, ordinals, counters and small labels so numbers keep a stable width. Noto Sans SC stays behind Smiley Sans for rare Chinese characters; pass `--zh-font noto-sans-sc` to set Chinese content in Noto Sans SC instead. A supplied `--font` always wins. `build.json` records the choice under `typography`.

#### Image material contract

Follow [the image policy](references/image-policy.md) before adapting visual content. Photos, covers, document imagery and chat avatars use actual raster assets. Without user references, reuse the generated defaults in [the slot map](references/default-image-slots.md); do not ask for every image. User-specified images replace the corresponding slots first. Keep typography, vector diagrams, masks and movement editable in HyperFrames. New image subjects require the available image-generation tool (image2 when exposed), with actual provider/model provenance; no silent HTML substitute. Required presenter video and aligned alpha mattes remain separate inputs.

---

#### Part of Skillry · CreatorMotion

This skill is a free individual motion effect from **CreatorMotion** on [Skillry](https://skillry.dev).

- Looking for the full **CreatorMotion** master collection (122+ motion effects, automatic scene selection, and multi-clip assembly)? Explore [skillry.dev](https://skillry.dev).
- Connect Skillry MCP or browse all 87 free skills: `npx --yes skillry-cli@latest mcp` · [github.com/yihui-dev/skillry-skills](https://github.com/yihui-dev/skillry-skills)

---

## SKILL `skills/bs-creatormotion-type-question-bubble`
Source: https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-type-question-bubble/SKILL.md

---
name: bs-creatormotion-type-question-bubble
description: A solid speech balloon lands quickly. It holds an oversized question beside a dimensional thinking mark.
---

### Question Bubble Pause

Use this Skill when the brief needs question bubble pause. Read `references/motion-spec.md` and `references/DESIGN.md` before adapting it. Ask only for essential missing content or media; use the included original example to demonstrate an unspecified detail.

#### Create an editable project

1. Put the replacement content in a JSON object using the input names below.
2. Choose `white-yellow` by default, or `charcoal-lime` or `midnight-ice`. The three styles preserve the same motion and content.
3. Run `node scripts/create.mjs --out /absolute/output/path --data /absolute/content.json --style white-yellow --aspect 16:9 --resolution 4k`.
4. Render with the command printed by the generator, then inspect the start, main change and settled hold.

This is a graphic-only composition; a presenter file is not required.

#### Aspect ratio, resolution and caption safe area

Settle these with the user before the first build and keep them for the whole series.

- **Aspect ratio**: `--aspect 16:9`, `9:16`, `4:3` or `3:4`. Each has its own native layout. With footage, read its size with ffprobe and use its ratio when it is one of the four; otherwise propose the nearest one (the footage is centre-cropped) and ask the user to confirm. Without footage, ask the user to choose.
- **Resolution**: always ask, recommending 4K. `--resolution 4k` (default, short side 2160), `2k` (1440) or `1080p` (1080): a 4K 9:16 segment is 2160×3840, a 4K 4:3 segment 2880×2160.
- **Caption safe area**: the bottom of the frame is kept free for the creator's subtitles (and the platform's captions and buttons on Shorts, Reels and TikTok). The effect places its text and graphics above it; do not move them into that band.

#### Inputs

The effect exports the following complete original example. Change values rather than modifying animation selectors:

```json
{
  "question": "What would make this easier to repeat?"
}
```

Keep question to 1–110 characters. The image key `thinker` selects the actual thinking-face raster; it defaults to the bundled generated image. The complete question appears as one phrase.

#### Motion invariants

Introduce a solid speech balloon quickly, reveal the complete phrase, then hold beside the thinking mark. The final reading frame remains visible for an editorial cut. Avoid character typing, repeated floating and UI-style outlines.

A changed palette or different wording must not replace this movement with a generic card entrance. Keep the geometry, reveal order and layer persistence described in `references/motion-spec.md`.

#### Validation

Run HyperFrames lint, validate and inspect in the generated project. Check contrast, readable bounds and deterministic seeking. Visually review all three styles in all four aspect ratios when changing the module. Inspect the actual rendered video; a successful HTML build is not visual acceptance. Keep all images, fonts, video and scripts local to the generated project.

#### Typography

Smiley Sans (Deyi Hei) sets titles, copy and labels in every language, Latin and Chinese alike. It is one slanted display weight, so hierarchy comes from size, colour and spacing rather than weight. IBM Plex Mono sets axis ticks, ordinals, counters and small labels so numbers keep a stable width. Noto Sans SC stays behind Smiley Sans for rare Chinese characters; pass `--zh-font noto-sans-sc` to set Chinese content in Noto Sans SC instead. A supplied `--font` always wins. `build.json` records the choice under `typography`.

#### Image material contract

`thinker` supplies the generated raster thinking face. The continuous balloon body and tail remain one editable SVG path, while the character is an actual image. Do not substitute a text glyph or embedded SVG for the character image.

Follow [the image policy](references/image-policy.md) before adapting visual content. Photos, covers, document imagery and chat avatars use actual raster assets. Without user references, reuse the generated defaults in [the slot map](references/default-image-slots.md); do not ask for every image. User-specified images replace the corresponding slots first. Keep typography, vector diagrams, masks and movement editable in HyperFrames. New image subjects require the available image-generation tool (image2 when exposed), with actual provider/model provenance; no silent HTML substitute. Required presenter video and aligned alpha mattes remain separate inputs.

---

#### Part of Skillry · CreatorMotion

This skill is a free individual motion effect from **CreatorMotion** on [Skillry](https://skillry.dev).

- Looking for the full **CreatorMotion** master collection (122+ motion effects, automatic scene selection, and multi-clip assembly)? Explore [skillry.dev](https://skillry.dev).
- Connect Skillry MCP or browse all 87 free skills: `npx --yes skillry-cli@latest mcp` · [github.com/yihui-dev/skillry-skills](https://github.com/yihui-dev/skillry-skills)

---

## SKILL `skills/bs-creatormotion-type-title-takeover`
Source: https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-type-title-takeover/SKILL.md

---
name: bs-creatormotion-type-title-takeover
description: An oversized condensed headline punches in behind a presenter. A clean edit removes the presenter while the same lettering holds its scale and position.
---

### Title Scene Takeover

Use this Skill for a short statement that starts behind a foreground presenter and then takes over the whole frame. This is a 5.4-second HyperFrames composition, built as two edited shots with one persistent title layer. Read `references/motion-spec.md` and `references/DESIGN.md` before adapting it. The reference-specific display typography and timing in the motion specification take precedence over generic small-title defaults.

#### Create an editable project

1. Put replacement content in a JSON object using the input names below.
2. Choose `white-yellow` by default, or `charcoal-lime` or `midnight-ice` (Black & White). Dark styles retain fine static grid lines.
3. Run `node scripts/create.mjs --out /absolute/output/path --data /absolute/content.json --style midnight-ice --media /absolute/presenter.mp4 --images /absolute/images.json --aspect 16:9 --resolution 4k`.
4. Render through HyperFrames using the command printed by the generator. Inspect the punch, exact cut and final reading hold.

Supply a continuous presenter/background take at least 1.8 seconds long with `--media`; its aligned cutout follows the Presenter cutout rules below. The generator copies media into the editable project. Never loop shorter footage; keep video muted and provide narration separately if required.

#### Aspect ratio, resolution and caption safe area

Settle these with the user before the first build and keep them for the whole series.

- **Aspect ratio**: `--aspect 16:9`, `9:16`, `4:3` or `3:4`. Each has its own native layout. With footage, read its size with ffprobe and use its ratio when it is one of the four; otherwise propose the nearest one (the footage is centre-cropped) and ask the user to confirm. Without footage, ask the user to choose.
- **Resolution**: always ask, recommending 4K. `--resolution 4k` (default, short side 2160), `2k` (1440) or `1080p` (1080): a 4K 9:16 segment is 2160×3840, a 4K 4:3 segment 2880×2160.
- **Caption safe area**: the bottom of the frame is kept free for the creator's subtitles (and the platform's captions and buttons on Shorts, Reels and TikTok). The effect places its text and graphics above it; do not move them into that band.

For footage, pass `--focus x,y`: the centre of the presenter's face as fractions of the footage frame (for example `0.52,0.38`). Extract one frame (`ffmpeg -ss 2 -i <take> -frames:v 1 /tmp/frame.png`), look at it and estimate the face centre. The effect uses it to centre the head in the region the presenter occupies. Use landscape footage for 16:9 and 4:3 and portrait footage for 9:16 and 3:4.

#### Inputs

```json
{
  "title": "BUILD WITH US",
  "supportingLine": "One small project every week"
}
```

Prefer 2–4 short English words or 4–8 Chinese characters. The headline is capped at 32 characters. Keep the support concise enough for one line. Change input values rather than animation selectors. If reframing different media, adjust the base and alpha matte together.

#### Motion invariants

- A tall, condensed Google-font headline occupies most of the frame width.
- A fast punch and small settle establish the title behind the presenter; there is no slow generic fade-in.
- At 1.8 seconds the presenter shot cuts away. The same headline element remains exactly in place and at the same size.
- A plain subordinate supporting line appears after the cut. It must not become a rounded UI button.
- The final statement has a stable reading hold. Do not add decorative motion to fill the hold.

All type, compositing and motion render inside HyperFrames. No AE, Fusion or external compositing stage is required. A different palette must not turn this movement into a generic card entrance.

#### Validation

Run HyperFrames lint, validate and inspect in the generated project. Review exact frames immediately before, on and after the 1.8-second cut. Verify the alpha matte aligns, replacement text remains readable, fonts are local, and the final frame is not empty. Inspect an actual rendered video; technical checks do not replace the user's visual acceptance. See the motion specification for the current SVG text-bounds inspection limitation.

#### Presenter cutout

This effect uses a transparent presenter cutout (`presenter-matte`) that shares the frames, duration and framing of the `--media` take. The cutout is required for the first shot, where the headline sits behind the presenter.

1. If the user already has a cutout of the same take, generate directly: pass it with `--matte /absolute/presenter-matte.webm` (or the `presenter-matte` key in `--images`). Footage that already carries an alpha channel (VP9 alpha WebM or ProRes 4444) is detected and used as its own cutout.
2. Otherwise keep the default `--matte auto`. Before building, the generator cuts the presenter out of the `--media` take with HyperFrames: `npx --yes hyperframes@0.8.30 remove-background /absolute/presenter.mp4 -o /absolute/presenter-matte.webm --quality best`. It runs a local human-segmentation model (CoreML on Apple silicon, otherwise CPU or CUDA), downloads the model weights once on first use, and needs roughly 0.1–0.6 seconds per frame depending on resolution. The cutout keeps the source resolution and is cached by source checksum, so other palettes of the same take reuse it. Run the command yourself first when you want to review the cutout, then pass the result with `--matte`.
3. `--matte off` disables automatic cutting.

`build.json` and `image-assets.json` record whether the cutout came from the user, from alpha footage or from `remove-background`, with checksums. Inspect hair, hands and fast motion in the rendered frames; if the automatic edge is not clean enough, supply a better cutout. Output is 4K by default; supply 4K footage so a 4K result stays sharp.

#### Typography

Smiley Sans (Deyi Hei) sets titles, copy and labels in every language, Latin and Chinese alike. It is one slanted display weight, so hierarchy comes from size, colour and spacing rather than weight. IBM Plex Mono sets axis ticks, ordinals, counters and small labels so numbers keep a stable width. Noto Sans SC stays behind Smiley Sans for rare Chinese characters; pass `--zh-font noto-sans-sc` to set Chinese content in Noto Sans SC instead. A supplied `--font` always wins. `build.json` records the choice under `typography`.

#### Image material contract

Follow [the image policy](references/image-policy.md) before adapting visual content. Photos, covers, document imagery and chat avatars use actual raster assets. Without user references, reuse the generated defaults in [the slot map](references/default-image-slots.md); do not ask for every image. User-specified images replace the corresponding slots first. Keep typography, vector diagrams, masks and movement editable in HyperFrames. New image subjects require the available image-generation tool (image2 when exposed), with actual provider/model provenance; no silent HTML substitute. Presenter video remains a separate input; its aligned cutout is supplied or generated as described in Presenter cutout.

---

#### Part of Skillry · CreatorMotion

This skill is a free individual motion effect from **CreatorMotion** on [Skillry](https://skillry.dev).

- Looking for the full **CreatorMotion** master collection (122+ motion effects, automatic scene selection, and multi-clip assembly)? Explore [skillry.dev](https://skillry.dev).
- Connect Skillry MCP or browse all 87 free skills: `npx --yes skillry-cli@latest mcp` · [github.com/yihui-dev/skillry-skills](https://github.com/yihui-dev/skillry-skills)

---

## SKILL `skills/bs-creatormotion-type-topic-cloud`
Source: https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-type-topic-cloud/SKILL.md

---
name: bs-creatormotion-type-topic-cloud
description: A large topic title appears behind the presenter as related terms gather around it. Varied text sizes communicate a growing field of ideas while the face stays clear.
---

### Topic Cloud Behind Presenter

Use this Skill when the brief needs topic cloud behind presenter. Read `references/motion-spec.md` and `references/DESIGN.md` before adapting it. Ask only for essential missing content or media; use the included original example to demonstrate an unspecified detail.

#### Create an editable project

1. Put the replacement content in a JSON object using the input names below.
2. Choose `white-yellow` by default, or `charcoal-lime` or `midnight-ice`. The three styles preserve the same motion and content.
3. Run `node scripts/create.mjs --out /absolute/output/path --data /absolute/content.json --style white-yellow --media /absolute/presenter.mp4 --images /absolute/images.json --aspect 16:9 --resolution 4k`.
4. Render with the command printed by the generator, then inspect the start, main change and settled hold.

Supply a continuous local presenter/background take at least 6.8 seconds long with `--media`. Never loop a shorter take. Keep videos muted; narration is a separate asset. Image-map keys used by this effect: `presenter-matte`. Replacement image-map values are local file paths; relative paths resolve beside the supplied image JSON. Unspecified raster slots retain their bundled defaults. The generator copies them into the editable project.

#### Aspect ratio, resolution and caption safe area

Settle these with the user before the first build and keep them for the whole series.

- **Aspect ratio**: `--aspect 16:9`, `9:16`, `4:3` or `3:4`. Each has its own native layout. With footage, read its size with ffprobe and use its ratio when it is one of the four; otherwise propose the nearest one (the footage is centre-cropped) and ask the user to confirm. Without footage, ask the user to choose.
- **Resolution**: always ask, recommending 4K. `--resolution 4k` (default, short side 2160), `2k` (1440) or `1080p` (1080): a 4K 9:16 segment is 2160×3840, a 4K 4:3 segment 2880×2160.
- **Caption safe area**: the bottom of the frame is kept free for the creator's subtitles (and the platform's captions and buttons on Shorts, Reels and TikTok). The effect places its text and graphics above it; do not move them into that band.

For footage, pass `--focus x,y`: the centre of the presenter's face as fractions of the footage frame (for example `0.52,0.38`). Extract one frame (`ffmpeg -ss 2 -i <take> -frames:v 1 /tmp/frame.png`), look at it and estimate the face centre. The effect uses it to centre the head in the region the presenter occupies. Use landscape footage for 16:9 and 4:3 and portrait footage for 9:16 and 3:4.

#### Inputs

The effect exports the following complete original example. Change values rather than modifying animation selectors:

```json
{
  "topic": "CREATIVE PRACTICE",
  "terms": [
    "Curiosity",
    "Notes",
    "Experiments",
    "Drafts",
    "Feedback",
    "Repetition",
    "Questions",
    "Attention"
  ]
}
```

The same-frame presenter cutout is required (see Presenter cutout). Use a short topic and up to eight short terms. All typography remains behind the real foreground; the subject and headline persist throughout.

#### Motion invariants

Headline is placed behind a separately masked subject; smaller free-position terms grow into a typographic cloud at staggered times, preserving the headline and subject throughout.

A changed palette or different wording must not replace this movement with a generic card entrance. Keep the geometry, reveal order and layer persistence described in `references/motion-spec.md`.

#### Validation

Run HyperFrames lint, validate and inspect in the generated project. Check contrast, readable bounds and deterministic seeking. Visually review all three styles in all four aspect ratios when changing the module. Inspect the actual rendered video; a successful HTML build is not visual acceptance. Keep all images, fonts, video and scripts local to the generated project.


#### Reference-led shot treatment

The camera crop and oversized white anchor make the presenter part of the lettering. Related terms now form uneven upper/side/lower clusters with stronger size contrast, instead of uniformly sized labels in a loose frame. Every entered word stays fixed. Follow the authored direction and timing in `references/motion-spec.md`. Keep replacement text within the same visual hierarchy.

#### Presenter cutout

This effect uses a transparent presenter cutout (`presenter-matte`) that shares the frames, duration and framing of the `--media` take. The cutout is required: every term stays behind the real foreground.

1. If the user already has a cutout of the same take, generate directly: pass it with `--matte /absolute/presenter-matte.webm` (or the `presenter-matte` key in `--images`). Footage that already carries an alpha channel (VP9 alpha WebM or ProRes 4444) is detected and used as its own cutout.
2. Otherwise keep the default `--matte auto`. Before building, the generator cuts the presenter out of the `--media` take with HyperFrames: `npx --yes hyperframes@0.8.30 remove-background /absolute/presenter.mp4 -o /absolute/presenter-matte.webm --quality best`. It runs a local human-segmentation model (CoreML on Apple silicon, otherwise CPU or CUDA), downloads the model weights once on first use, and needs roughly 0.1–0.6 seconds per frame depending on resolution. The cutout keeps the source resolution and is cached by source checksum, so other palettes of the same take reuse it. Run the command yourself first when you want to review the cutout, then pass the result with `--matte`.
3. `--matte off` disables automatic cutting.

`build.json` and `image-assets.json` record whether the cutout came from the user, from alpha footage or from `remove-background`, with checksums. Inspect hair, hands and fast motion in the rendered frames; if the automatic edge is not clean enough, supply a better cutout. Output is 4K by default; supply 4K footage so a 4K result stays sharp.

#### Typography

Smiley Sans (Deyi Hei) sets titles, copy and labels in every language, Latin and Chinese alike. It is one slanted display weight, so hierarchy comes from size, colour and spacing rather than weight. IBM Plex Mono sets axis ticks, ordinals, counters and small labels so numbers keep a stable width. Noto Sans SC stays behind Smiley Sans for rare Chinese characters; pass `--zh-font noto-sans-sc` to set Chinese content in Noto Sans SC instead. A supplied `--font` always wins. `build.json` records the choice under `typography`.

#### Image material contract

Follow [the image policy](references/image-policy.md) before adapting visual content. Photos, covers, document imagery and chat avatars use actual raster assets. Without user references, reuse the generated defaults in [the slot map](references/default-image-slots.md); do not ask for every image. User-specified images replace the corresponding slots first. Keep typography, vector diagrams, masks and movement editable in HyperFrames. New image subjects require the available image-generation tool (image2 when exposed), with actual provider/model provenance; no silent HTML substitute. Presenter video remains a separate input; its aligned cutout is supplied or generated as described in Presenter cutout.

---

#### Part of Skillry · CreatorMotion

This skill is a free individual motion effect from **CreatorMotion** on [Skillry](https://skillry.dev).

- Looking for the full **CreatorMotion** master collection (122+ motion effects, automatic scene selection, and multi-clip assembly)? Explore [skillry.dev](https://skillry.dev).
- Connect Skillry MCP or browse all 87 free skills: `npx --yes skillry-cli@latest mcp` · [github.com/yihui-dev/skillry-skills](https://github.com/yihui-dev/skillry-skills)

---

## SKILL `skills/bs-paper-cutout-story-video`
Source: https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-paper-cutout-story-video/SKILL.md

---
name: bs-paper-cutout-story-video
description: "Turn any story, lesson or brand message into a paper-cutout storybook video with soft clay-and-felt pieces, layered green hills, a warm sun and props that pop, grow and slide into place like a child's collage. Give it your own topic, script or notes; it plans the scenes, builds the props around your subject and adds an optional music bed. You get an MP4 in 1080p, 2K or 4K plus an editable film you can preview in the browser."
---

### Paper Cutout Story Video

Make a short animated video that looks like a children's paper collage come
to life. Every piece is a flat cut-out with a soft, slightly puffy clay or
felt surface and a wobbly hand-cut edge; landscapes are layers of paper
hills under a paper sun; words pop on one by one; small props bounce, grow
and slide in. The look stays the same whatever the subject: a book summary,
a science lesson for kids, a brand story, a product explainer or a family
announcement.

The style is the constant. **The content always comes from the user's
topic.** Never reuse the example films' wording, scenes or props unless the
user's subject calls for them.


#### Approve the Skillry budget

For Skillry execution, check access and permissions with `prepare_skill_execution`. Verify the model and reference support with `list_media_models`. Upload local reference images with image permission. Quote each final specification using `quote_media` or `skillry media --quote-only`. Show the planned steps, their estimated or maximum credits, and the exact combined budget. Wait for the user to confirm that amount in chat.

After confirmation, use the same credential and API base to create one shared run with `start_skill_run`, or `skillry run start --name "Media task" --skill bs-paper-cutout-story-video --budget-points <confirmed-total> --run-id <uuid>`. API-key clients can instead POST `id`, `name`, `skill_slug`, and `budget_points` to `/api/relay/runs`. Set `SKILLRY_RUN_ID` to that registered UUID when running bundled scripts, or pass `--run-id` on CLI media commands. Record one request ID per step and use it to recover interrupted jobs. Report settled credits from the job or run status, including any settlement at the approved ceiling when usage evidence is unavailable.

#### Generation provider (ask first)

Before generating any new images, present these 3 options upfront and confirm the user's choice:

1. **Skillry API Key (Default)**: Use Skillry (`--provider skillry`, default when omitted) with `SKILLRY_API_KEY`, a logged-in `skillry` CLI session, or Skillry MCP tools (`upload_image_reference`, `quote_media`, `start_skill_run`, `generate_media`, `media_status`, `download_media`).
2. **Codex Built-in Image Generation (Recommended in Codex)**: When running inside a Codex client (`CODEX_THREAD_ID`, `CODEX_SESSION_ID`, or native `image_gen` tool detected), use Codex's built-in `image_gen` tool directly with this Skill's exact prompt, aspect ratio, and reference rules instead of an API key.
3. **Custom FAL API Key (`FAL_KEY`)**: Generate directly through FAL using `--provider fal` and the user's own `FAL_KEY`.
#### What you deliver

- `film/` - an editable, previewable HTML film (open `index.html`, press
  space to play, use the scrubber or `[` `]` to jump between scenes).
- `film.mp4` - 30 fps H.264 at **1080p** (default), **2K** or **4K**, with
  the music bed when the user wants one. No sound effects, no voiceover.
- A short report: the scene list, facts used and their sources, music route,
  duration, and anything the user should check.

#### Inputs

Any of these: a topic or question ("Why should we save water?"), a script,
lesson notes, a book or article to summarise, a brand or product
description, a logo, photos of real objects to use as stickers.

Ask only for what blocks the film: the topic, and the language if it is not
obvious. Everything else has a sensible default: English, about 35-50 s,
1080p, the green meadow world.

#### Requirements

- Node.js 20+, FFmpeg on PATH.
- `npm install playwright-core` in the project folder, plus Google Chrome
  (preferred) or `npx playwright install chromium`.
- Optional music, one of (see `references/music.md`): **Skillry API Key** (`--provider skillry`, default), **FAL** (`--provider fal`, `FAL_KEY`), **ElevenLabs** (`ELEVENLABS_API_KEY`), or a track the user owns.
  Without music the film renders silent.
- Custom paper stickers (`scripts/sticker.mjs`) default to `--provider skillry` and also support `--provider fal` (`FAL_KEY`).

Run scripts with the project folder as the working directory, e.g.
`cd <project> && node <skill>/scripts/build.mjs --storyboard storyboard.json --out film`.

#### Workflow

1. **Set up** `<project>/`, install `playwright-core`, and confirm topic,
   language, length and resolution. Music and stickers are paid jobs: name
   the provider and wait for a yes before submitting.
2. **Write the story** - follow `references/story-writing.md`. Turn the
   topic into 7-11 scenes, one idea each: a title, a hook, the explanation
   in plain steps, the meaning or lesson, a closing line, an end card. For
   facts (science, health, history), use well-established facts only and
   keep numbers conservative; list each fact in the report.
3. **Cast the props** - pick props from `references/props.md` that show
   *this* subject (a fox and wheat for a story about taming, a tap and pipes
   for water, soap and germs for hand washing). When the library lacks
   something important, draw a custom SVG prop following the rules in
   `references/props.md`, or generate a sticker with `scripts/sticker.mjs`.
4. **Write the storyboard** - schema in `references/storyboard-schema.md`;
   complete examples in `references/examples/` and
   `references/example-storyboard.json`. Default world: green hills, a
   sun, clouds, trees. Change the theme only when the story asks for it
   (`desert` for a desert, `seaside` for a beach, `snow` for winter,
   `autumn`, `spring`, `dusk` for an evening or reflective close). Never
   use a dark night palette.
5. **Build and review**

   ```bash
   node <skill>/scripts/build.mjs --storyboard storyboard.json --out film
   node <skill>/scripts/qa.mjs film --out qa --per-scene 2
   node <skill>/scripts/serve.mjs film      # optional live preview
   ```

   Read every QA sheet and fix: props too small or floating above the
   ground, text running into a prop or off the frame, scenes that look
   empty, two scenes in a row with the same layout, words still animating
   at the end of a scene (lengthen `dur`).
6. **Music (optional)** - only when the user wants it (`references/music.md`):

   ```bash
   node <skill>/scripts/music.mjs --seconds 50 --out assets/music.mp3 [--provider skillry|fal|elevenlabs]
   ```

   One continuous track that fades out at the end; never splice two pieces.
   Never add sound effects.
7. **Render**

   ```bash
   node <skill>/scripts/render.mjs film --out film.mp4 --resolution 1080p --workers 6 \
        [--audio assets/music.mp3 --audio-fade 2]
   ```

8. **Verify and deliver** - `ffprobe` the MP4, make a 1 fps contact sheet,
   look at it once more, then deliver the MP4, the `film/` folder and the
   report.

#### Style rules

- Light and warm only: cream paper, pale mint or peach skies, green hills.
  No dark backgrounds, no neon, no gradients beyond the sky.
- Clean paper: the engine adds a soft paper grain and the clay surface on
  every piece. Do not add speckles, dirt, stains or noise overlays.
- One idea per scene, at most about 20 words on screen; headlines of one or
  two short lines; highlight one key phrase with `**double asterisks**`.
- Props are big and readable (people 200-300 px tall, buildings 250-450 px)
  and stand on the ground; sky props float. Leave the headline side clear.
- Vary the rhythm: alternate landscape scenes with paper scenes, cards,
  steps and title strips. Do not copy the order of any example.
- Motion is playful but calm: pieces pop, grow, drop, slide or walk in; the
  camera drifts slowly; hard cuts between landscape scenes, `push` or
  `wipe` into paper scenes, `fade` into the close.
- Icons are props or Lucide line icons, never emoji.
- Text language follows the user. CJK text uses the system's CJK font
  automatically.

#### Rights and limits

- Built-in props, fonts (Nunito, Caveat, SIL OFL) and icons (Lucide, ISC)
  are bundled with their licences. Generated music and stickers follow the
  provider's terms.
- When summarising a book or film, retell it in your own words and quote at
  most one short line; draw characters as original paper figures, not
  copies of an illustrator's artwork.
- For health and science topics, keep advice general and accurate; do not
  give medical instructions beyond common public guidance.

---

#### More from Skillry

This skill is part of the open-source free skills collection from [Skillry](https://skillry.dev).

- Get a Skillry API key for one-click media generation or explore the full catalog at [skillry.dev](https://skillry.dev).
- Connect Skillry MCP or browse all 87 free skills: `npx --yes skillry-cli@latest mcp` · [github.com/yihui-dev/skillry-skills](https://github.com/yihui-dev/skillry-skills)

---

## Not vendored (size cap / reference docs) — read via links or `external/_cache/`
- `skills/bs-creatormotion-cards-action-checklist/references/DESIGN.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-cards-action-checklist/references/DESIGN.md- `skills/bs-creatormotion-cards-action-checklist/references/default-image-slots.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-cards-action-checklist/references/default-image-slots.md- `skills/bs-creatormotion-cards-action-checklist/references/image-policy.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-cards-action-checklist/references/image-policy.md- `skills/bs-creatormotion-cards-action-checklist/references/motion-spec.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-cards-action-checklist/references/motion-spec.md- `skills/bs-creatormotion-cards-action-checklist/references/third-party-notices.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-cards-action-checklist/references/third-party-notices.md- `skills/bs-creatormotion-cards-card-counter/references/DESIGN.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-cards-card-counter/references/DESIGN.md- `skills/bs-creatormotion-cards-card-counter/references/default-image-slots.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-cards-card-counter/references/default-image-slots.md- `skills/bs-creatormotion-cards-card-counter/references/image-policy.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-cards-card-counter/references/image-policy.md- `skills/bs-creatormotion-cards-card-counter/references/motion-spec.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-cards-card-counter/references/motion-spec.md- `skills/bs-creatormotion-cards-card-counter/references/third-party-notices.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-cards-card-counter/references/third-party-notices.md- `skills/bs-creatormotion-cards-chat-stack/references/DESIGN.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-cards-chat-stack/references/DESIGN.md- `skills/bs-creatormotion-cards-chat-stack/references/default-image-slots.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-cards-chat-stack/references/default-image-slots.md- `skills/bs-creatormotion-cards-chat-stack/references/image-policy.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-cards-chat-stack/references/image-policy.md- `skills/bs-creatormotion-cards-chat-stack/references/motion-spec.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-cards-chat-stack/references/motion-spec.md- `skills/bs-creatormotion-cards-chat-stack/references/third-party-notices.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-cards-chat-stack/references/third-party-notices.md- `skills/bs-creatormotion-chapter-character-reveal/references/DESIGN.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-chapter-character-reveal/references/DESIGN.md- `skills/bs-creatormotion-chapter-character-reveal/references/default-image-slots.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-chapter-character-reveal/references/default-image-slots.md- `skills/bs-creatormotion-chapter-character-reveal/references/image-policy.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-chapter-character-reveal/references/image-policy.md- `skills/bs-creatormotion-chapter-character-reveal/references/motion-spec.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-chapter-character-reveal/references/motion-spec.md- `skills/bs-creatormotion-chapter-character-reveal/references/third-party-notices.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-chapter-character-reveal/references/third-party-notices.md- `skills/bs-creatormotion-chapter-title-stamp/references/DESIGN.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-chapter-title-stamp/references/DESIGN.md- `skills/bs-creatormotion-chapter-title-stamp/references/default-image-slots.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-chapter-title-stamp/references/default-image-slots.md- `skills/bs-creatormotion-chapter-title-stamp/references/image-policy.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-chapter-title-stamp/references/image-policy.md- `skills/bs-creatormotion-chapter-title-stamp/references/motion-spec.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-chapter-title-stamp/references/motion-spec.md- `skills/bs-creatormotion-chapter-title-stamp/references/third-party-notices.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-chapter-title-stamp/references/third-party-notices.md- `skills/bs-creatormotion-collage-evidence-summary/references/DESIGN.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-collage-evidence-summary/references/DESIGN.md- `skills/bs-creatormotion-collage-evidence-summary/references/default-image-slots.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-collage-evidence-summary/references/default-image-slots.md- `skills/bs-creatormotion-collage-evidence-summary/references/image-policy.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-collage-evidence-summary/references/image-policy.md- `skills/bs-creatormotion-collage-evidence-summary/references/motion-spec.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-collage-evidence-summary/references/motion-spec.md- `skills/bs-creatormotion-collage-evidence-summary/references/third-party-notices.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-collage-evidence-summary/references/third-party-notices.md- `skills/bs-creatormotion-comparison-calculation-roi/references/DESIGN.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-comparison-calculation-roi/references/DESIGN.md- `skills/bs-creatormotion-comparison-calculation-roi/references/default-image-slots.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-comparison-calculation-roi/references/default-image-slots.md- `skills/bs-creatormotion-comparison-calculation-roi/references/image-policy.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-comparison-calculation-roi/references/image-policy.md- `skills/bs-creatormotion-comparison-calculation-roi/references/motion-spec.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-comparison-calculation-roi/references/motion-spec.md- `skills/bs-creatormotion-comparison-calculation-roi/references/third-party-notices.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-comparison-calculation-roi/references/third-party-notices.md- `skills/bs-creatormotion-comparison-feature-matrix/references/DESIGN.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-comparison-feature-matrix/references/DESIGN.md- `skills/bs-creatormotion-comparison-feature-matrix/references/default-image-slots.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-comparison-feature-matrix/references/default-image-slots.md- `skills/bs-creatormotion-comparison-feature-matrix/references/image-policy.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-comparison-feature-matrix/references/image-policy.md- `skills/bs-creatormotion-comparison-feature-matrix/references/motion-spec.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-comparison-feature-matrix/references/motion-spec.md- `skills/bs-creatormotion-comparison-feature-matrix/references/third-party-notices.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-comparison-feature-matrix/references/third-party-notices.md- `skills/bs-creatormotion-comparison-line-trend/references/DESIGN.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-comparison-line-trend/references/DESIGN.md- `skills/bs-creatormotion-comparison-line-trend/references/default-image-slots.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-comparison-line-trend/references/default-image-slots.md- `skills/bs-creatormotion-comparison-line-trend/references/image-policy.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-comparison-line-trend/references/image-policy.md- `skills/bs-creatormotion-comparison-line-trend/references/motion-spec.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-comparison-line-trend/references/motion-spec.md- `skills/bs-creatormotion-comparison-line-trend/references/third-party-notices.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-comparison-line-trend/references/third-party-notices.md- `skills/bs-creatormotion-comparison-paired-swap/references/DESIGN.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-comparison-paired-swap/references/DESIGN.md- `skills/bs-creatormotion-comparison-paired-swap/references/default-image-slots.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-comparison-paired-swap/references/default-image-slots.md- `skills/bs-creatormotion-comparison-paired-swap/references/image-policy.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-comparison-paired-swap/references/image-policy.md- `skills/bs-creatormotion-comparison-paired-swap/references/motion-spec.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-comparison-paired-swap/references/motion-spec.md- `skills/bs-creatormotion-comparison-paired-swap/references/third-party-notices.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-comparison-paired-swap/references/third-party-notices.md- `skills/bs-creatormotion-diagram-cycle-build/references/DESIGN.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-diagram-cycle-build/references/DESIGN.md- `skills/bs-creatormotion-diagram-cycle-build/references/default-image-slots.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-diagram-cycle-build/references/default-image-slots.md- `skills/bs-creatormotion-diagram-cycle-build/references/image-policy.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-diagram-cycle-build/references/image-policy.md- `skills/bs-creatormotion-diagram-cycle-build/references/motion-spec.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-diagram-cycle-build/references/motion-spec.md- `skills/bs-creatormotion-diagram-cycle-build/references/third-party-notices.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-diagram-cycle-build/references/third-party-notices.md- `skills/bs-creatormotion-diagram-decompose-scan/references/DESIGN.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-diagram-decompose-scan/references/DESIGN.md- `skills/bs-creatormotion-diagram-decompose-scan/references/default-image-slots.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-diagram-decompose-scan/references/default-image-slots.md- `skills/bs-creatormotion-diagram-decompose-scan/references/image-policy.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-diagram-decompose-scan/references/image-policy.md- `skills/bs-creatormotion-diagram-decompose-scan/references/motion-spec.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-diagram-decompose-scan/references/motion-spec.md- `skills/bs-creatormotion-diagram-decompose-scan/references/third-party-notices.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-diagram-decompose-scan/references/third-party-notices.md- `skills/bs-creatormotion-diagram-timeline-nodes/references/DESIGN.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-diagram-timeline-nodes/references/DESIGN.md- `skills/bs-creatormotion-diagram-timeline-nodes/references/default-image-slots.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-diagram-timeline-nodes/references/default-image-slots.md- `skills/bs-creatormotion-diagram-timeline-nodes/references/image-policy.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-diagram-timeline-nodes/references/image-policy.md- `skills/bs-creatormotion-diagram-timeline-nodes/references/motion-spec.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-diagram-timeline-nodes/references/motion-spec.md- `skills/bs-creatormotion-diagram-timeline-nodes/references/third-party-notices.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-diagram-timeline-nodes/references/third-party-notices.md- `skills/bs-creatormotion-pip-chat-response/references/DESIGN.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-pip-chat-response/references/DESIGN.md- `skills/bs-creatormotion-pip-chat-response/references/default-image-slots.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-pip-chat-response/references/default-image-slots.md- `skills/bs-creatormotion-pip-chat-response/references/image-policy.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-pip-chat-response/references/image-policy.md- `skills/bs-creatormotion-pip-chat-response/references/motion-spec.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-pip-chat-response/references/motion-spec.md- `skills/bs-creatormotion-pip-chat-response/references/third-party-notices.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-pip-chat-response/references/third-party-notices.md- `skills/bs-creatormotion-split-chart-swap/references/DESIGN.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-split-chart-swap/references/DESIGN.md- `skills/bs-creatormotion-split-chart-swap/references/default-image-slots.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-split-chart-swap/references/default-image-slots.md- `skills/bs-creatormotion-split-chart-swap/references/image-policy.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-split-chart-swap/references/image-policy.md- `skills/bs-creatormotion-split-chart-swap/references/motion-spec.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-split-chart-swap/references/motion-spec.md- `skills/bs-creatormotion-split-chart-swap/references/third-party-notices.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-split-chart-swap/references/third-party-notices.md- `skills/bs-creatormotion-split-phone-callouts/references/DESIGN.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-split-phone-callouts/references/DESIGN.md- `skills/bs-creatormotion-split-phone-callouts/references/default-image-slots.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-split-phone-callouts/references/default-image-slots.md- `skills/bs-creatormotion-split-phone-callouts/references/image-policy.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-split-phone-callouts/references/image-policy.md- `skills/bs-creatormotion-split-phone-callouts/references/motion-spec.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-split-phone-callouts/references/motion-spec.md- `skills/bs-creatormotion-split-phone-callouts/references/third-party-notices.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-split-phone-callouts/references/third-party-notices.md- `skills/bs-creatormotion-spotlight-metric-to-detail/references/DESIGN.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-spotlight-metric-to-detail/references/DESIGN.md- `skills/bs-creatormotion-spotlight-metric-to-detail/references/default-image-slots.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-spotlight-metric-to-detail/references/default-image-slots.md- `skills/bs-creatormotion-spotlight-metric-to-detail/references/image-policy.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-spotlight-metric-to-detail/references/image-policy.md- `skills/bs-creatormotion-spotlight-metric-to-detail/references/motion-spec.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-spotlight-metric-to-detail/references/motion-spec.md- `skills/bs-creatormotion-spotlight-metric-to-detail/references/third-party-notices.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-spotlight-metric-to-detail/references/third-party-notices.md- `skills/bs-creatormotion-spotlight-region-callout/references/DESIGN.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-spotlight-region-callout/references/DESIGN.md- `skills/bs-creatormotion-spotlight-region-callout/references/default-image-slots.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-spotlight-region-callout/references/default-image-slots.md- `skills/bs-creatormotion-spotlight-region-callout/references/image-policy.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-spotlight-region-callout/references/image-policy.md- `skills/bs-creatormotion-spotlight-region-callout/references/motion-spec.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-spotlight-region-callout/references/motion-spec.md- `skills/bs-creatormotion-spotlight-region-callout/references/third-party-notices.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-spotlight-region-callout/references/third-party-notices.md- `skills/bs-creatormotion-transition-polygon-wipe/references/DESIGN.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-transition-polygon-wipe/references/DESIGN.md- `skills/bs-creatormotion-transition-polygon-wipe/references/default-image-slots.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-transition-polygon-wipe/references/default-image-slots.md- `skills/bs-creatormotion-transition-polygon-wipe/references/image-policy.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-transition-polygon-wipe/references/image-policy.md- `skills/bs-creatormotion-transition-polygon-wipe/references/motion-spec.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-transition-polygon-wipe/references/motion-spec.md- `skills/bs-creatormotion-transition-polygon-wipe/references/third-party-notices.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-transition-polygon-wipe/references/third-party-notices.md- `skills/bs-creatormotion-type-copy-correction/references/DESIGN.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-type-copy-correction/references/DESIGN.md- `skills/bs-creatormotion-type-copy-correction/references/default-image-slots.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-type-copy-correction/references/default-image-slots.md- `skills/bs-creatormotion-type-copy-correction/references/image-policy.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-type-copy-correction/references/image-policy.md- `skills/bs-creatormotion-type-copy-correction/references/motion-spec.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-type-copy-correction/references/motion-spec.md- `skills/bs-creatormotion-type-copy-correction/references/third-party-notices.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-type-copy-correction/references/third-party-notices.md- `skills/bs-creatormotion-type-keyword-caption/references/DESIGN.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-type-keyword-caption/references/DESIGN.md- `skills/bs-creatormotion-type-keyword-caption/references/default-image-slots.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-type-keyword-caption/references/default-image-slots.md- `skills/bs-creatormotion-type-keyword-caption/references/image-policy.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-type-keyword-caption/references/image-policy.md- `skills/bs-creatormotion-type-keyword-caption/references/motion-spec.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-type-keyword-caption/references/motion-spec.md- `skills/bs-creatormotion-type-keyword-caption/references/third-party-notices.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-type-keyword-caption/references/third-party-notices.md- `skills/bs-creatormotion-type-question-bubble/references/DESIGN.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-type-question-bubble/references/DESIGN.md- `skills/bs-creatormotion-type-question-bubble/references/default-image-slots.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-type-question-bubble/references/default-image-slots.md- `skills/bs-creatormotion-type-question-bubble/references/image-policy.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-type-question-bubble/references/image-policy.md- `skills/bs-creatormotion-type-question-bubble/references/motion-spec.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-type-question-bubble/references/motion-spec.md- `skills/bs-creatormotion-type-question-bubble/references/third-party-notices.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-type-question-bubble/references/third-party-notices.md- `skills/bs-creatormotion-type-title-takeover/references/DESIGN.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-type-title-takeover/references/DESIGN.md- `skills/bs-creatormotion-type-title-takeover/references/default-image-slots.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-type-title-takeover/references/default-image-slots.md- `skills/bs-creatormotion-type-title-takeover/references/image-policy.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-type-title-takeover/references/image-policy.md- `skills/bs-creatormotion-type-title-takeover/references/motion-spec.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-type-title-takeover/references/motion-spec.md- `skills/bs-creatormotion-type-title-takeover/references/third-party-notices.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-type-title-takeover/references/third-party-notices.md- `skills/bs-creatormotion-type-topic-cloud/references/DESIGN.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-type-topic-cloud/references/DESIGN.md- `skills/bs-creatormotion-type-topic-cloud/references/default-image-slots.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-type-topic-cloud/references/default-image-slots.md- `skills/bs-creatormotion-type-topic-cloud/references/image-policy.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-type-topic-cloud/references/image-policy.md- `skills/bs-creatormotion-type-topic-cloud/references/motion-spec.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-type-topic-cloud/references/motion-spec.md- `skills/bs-creatormotion-type-topic-cloud/references/third-party-notices.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-creatormotion-type-topic-cloud/references/third-party-notices.md- `skills/bs-paper-cutout-story-video/references/music.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-paper-cutout-story-video/references/music.md- `skills/bs-paper-cutout-story-video/references/props.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-paper-cutout-story-video/references/props.md- `skills/bs-paper-cutout-story-video/references/story-writing.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-paper-cutout-story-video/references/story-writing.md- `skills/bs-paper-cutout-story-video/references/storyboard-schema.md` — https://github.com/yihui-dev/skillry-skills/blob/main/skills/bs-paper-cutout-story-video/references/storyboard-schema.md