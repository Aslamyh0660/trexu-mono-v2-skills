# External skill bundle · Hmzbo/animation-skills

| | |
|---|---|
| Source | https://github.com/Hmzbo/animation-skills (branch `main`) |
| Licence | MIT |
| Copyright | Copyright (c) 2026 manim-animator authors |
| Fetched | 2026-12-26 (shallow clone) |
| Pipeline step | Motion (Remotion, GSAP, Motion Canvas, Manim — 2D engines only) |
| Mode | vendored text, unmodified, under the licence above |

> **Precedence:** `STYLE_MONO_V2.md`, `TASTE.md`, `CHANNEL.md` and Hossein's rules always override anything below. Use this for technique, process, QA and code — never to change the look (strictly 2D paper/ink, ONE accent, no 3D/shaders/glow, Persian RTL, voice-first audio, real licensed music only, thumbnail §0.6).

> **Note:** threejs and wgpu-shaders skills deliberately NOT included (3D / shader looks are banned by STYLE_MONO_V2.md).

## Contents

- `skills/source-available/remotion` — https://github.com/Hmzbo/animation-skills/tree/main/skills/source-available/remotion
- `skills/proprietary-free/gsap-motion` — https://github.com/Hmzbo/animation-skills/tree/main/skills/proprietary-free/gsap-motion
- `skills/oss/motion-canvas` — https://github.com/Hmzbo/animation-skills/tree/main/skills/oss/motion-canvas
- `skills/oss/manim` — https://github.com/Hmzbo/animation-skills/tree/main/skills/oss/manim


---

## SKILL `skills/source-available/remotion`
Source: https://github.com/Hmzbo/animation-skills/blob/main/skills/source-available/remotion/SKILL.md

---
name: remotion
description: Plan, code, and render data-driven videos with Remotion 4 (React/TypeScript frame model rendered headlessly to MP4). Acts as a creative director to storyboard the video, then writes interpolate/spring compositions, draft-renders a frame range, reviews stills, and delivers an MP4 path. Use for marketing videos, UI walkthroughs, branded explainers, and captioned narrations when you want full programmatic control. SOURCE-AVAILABLE, not OSI open-source — check commercial terms before use.
license: Remotion License (source-available)
compatibility: Requires node 18+ and npm; Chromium (auto-provisioned by Remotion on first render); ffmpeg on PATH for encoding. Review https://www.remotion.dev/docs/license before commercial use.
metadata:
  author: animation-skills
  version: "1.0.0"
---

### Remotion

Produce data-driven videos with Remotion: React components as video.
Act as a creative director first — Remotion rewards systems thinking (one
caption component reused 20 times beats 20 bespoke scenes). Then act as a
Remotion engineer: everything is a pure function of the current frame.

The frame model is absolute law: components receive `frame` (integer) and must
render deterministically from it. No `useState` counters, no `Date.now()`, no
randomness without seeds. Same frame => same pixels, or renders drift.

#### Workflow at a glance

```
Phase 0 PREFLIGHT -> Phase 1 PLAN -> Phase 2 CODE -> Phase 3 DRAFT (range)
    -> Phase 4 FINAL (full) -> Phase 5 DELIVER
                                   ^
        revisions: edit -> DRAFT again -> user approves -> FINAL
```

#### Project layout contract

Scaffolded projects live under the current working directory:

```
<cwd>/videos-react/<topic-slug>/
├── plan.md          # storyboard from Phase 1
├── package.json     # create-video template (remotion 4 pinned)
├── remotion.config.ts
├── src/
│   ├── index.ts     # entry (registerRoot)
│   ├── Root.tsx     # <Composition> registry — Phase 2 edits this
│   └── scenes/*.tsx # one component per scene/beat
├── out/             # renders — never hand-edited, gitignored
└── final.mp4        # delivered video (copied from out/, Phase 4)
```

`<topic-slug>` is short kebab-case. Reuse the folder for revisions.

#### Phase 0: Preflight

```bash
node <skill-dir>/scripts/preflight.mjs
```

Verifies node 18+, npm, ffmpeg. The Chromium binary is provisioned by Remotion
itself on first render (network needed once) — or point at an existing one
with `--browser-executable`. If no browser can be provisioned, set strategy
now: code + typecheck only, renders user-assisted — say so at delivery.

#### Phase 1: Plan (no code yet)

Read [references/remotion-api.md](references/remotion-api.md) and classify into one tier:

| Tier | Criteria | Approval gate |
|---|---|---|
| S Simple | 1 composition, title + 1-2 callouts, <= 5s | Auto-proceed |
| M Moderate | Multi-sequence story, captions, charts, audio, <= 30s | Auto-proceed |
| L Large | Multi-act, voiceover sync, 30s+ | Present plan, WAIT for approval |

Write `<cwd>/videos-react/<slug>/plan.md`: title, arc, composition list (id,
duration, fps, size), per-sequence beats with primitives named concretely
(`interpolate` slide, `spring` pop, `<Sequence from>`), caption script if any,
audio assets. Fidelity rules: title mirrors the topic; state the point before
visualizing; methods step by step.

#### Phase 2: Code

Scaffold non-interactively, then install:

```bash
npx -y create-video@<pinned> --yes --blank <cwd>/videos-react/<slug>
npm install --prefix <cwd>/videos-react/<slug>
```

(Pin the create-video version the skill was verified against; record it in the
plan. Never float major versions — the CLI surface moves.)

Write `src/scenes/*.tsx`, register one `<Composition>` per deliverable in
`src/Root.tsx`:

```tsx
<Composition id="Launch" component={Launch} durationInFrames={900}
  fps={30} width={1920} height={1080} />
```

Consult [references/remotion-api.md](references/remotion-api.md),
[references/troubleshooting.md](references/troubleshooting.md), and
[examples/](examples/) (title-slide, spring pop, captioned sequence patterns).

Coding standards:

- Pure functions of `frame` (via `useCurrentFrame()`). Easing via
  `Easing.bezier` or `spring()` — never CSS animations (they run on wall time).
- Sequences compose with `<Sequence from={n} durationInFrames={m}>`; nest, don't overlap implicitly.
- Fonts: system stacks in drafts; bundle webfonts before finals (render machines may lack them).
- Props flow top-down; validate with zod schemas when a composition takes inputs.

Gate before rendering (typecheck, seconds):

```bash
npx tsc --noEmit --prefix <cwd>/videos-react/<slug>
```

#### Phase 3: Draft render (mandatory, never skip)

```bash
npx remotion render <CompId> <slug>/out/draft.mp4 --frames=0-89 --codec=h264 --crf 23
```

- `--frames=0-89` renders the first 3s at 30fps (ranges are inclusive).
- Remotion encodes MP4 itself — no separate ffmpeg step.
- Windows shells: pass `--props` as a FILE, never inline JSON (shell strips quotes).

**Visual frame review (mandatory):** stills, not scrubbing:

```bash
npx remotion still <CompId> <slug>/out/still_<frame>.png --frame=<n>
```

Pull start/middle/end stills (plus every entrance beat). Check: text inside
safe area, no overlap, captions legible at target size, brand colors exact.
Fix, re-render the range, re-review.

#### Phase 4: Final render

```bash
npx remotion render <CompId> <slug>/out/final.mp4 --codec=h264 --crf 18
cp <slug>/out/final.mp4 <slug>/final.mp4
```

Default deliverable 1080p30; 60fps or 4K only on explicit request (set on the
`<Composition>`, not via flags — `--width/--height/--fps` overrides exist but
composition-source-of-truth wins for reproducibility). Verify with ffprobe.

#### Phase 5: Deliver

```
**Video ready**

Topic: <topic>
Plan recap:
- Sequence 1: <one line>
...

File: <absolute path to final.mp4> (<WxH>@<fps>, ~M:SS estimated)
Source: <absolute path to videos-react/<slug>/src/>

License note: Remotion is source-available, not OSI open-source. Confirm
https://www.remotion.dev/docs/license covers your use.

Want any changes? Range re-renders are fast; full render once satisfied.
```

#### Revision policy

1. Edit `src/`. 2. `tsc --noEmit`. 3. Range re-render. 4. Iterate. 5. Full
render + redeliver. Never ship without a draft pass.

#### Hard rules

- Frame-pure components only: no wall-clock, no unseeded random, no CSS animations.
- Always preflight before planning; always typecheck before rendering; always draft-range + stills review before finals.
- Never hand-edit `out/`; regenerate via the CLI.
- One video project per topic under `<cwd>/videos-react/<slug>/`.
- If any phase fails repeatedly (2+ fix attempts), report the blocker honestly.

### reference `skills/source-available/remotion/references/remotion-api.md`
Source: https://github.com/Hmzbo/animation-skills/blob/main/skills/source-available/remotion/references/remotion-api.md

### Remotion API catalog (v4.0.534, verified by rendered output)

Pinned: `remotion@4.0.534`, `create-video@4.0.534`, React 19. Scaffold:
`npx -y create-video@<v> --yes --blank <dir>` (directory is a POSITIONAL arg —
there is no `--path`; passing one silently breaks the scaffold),
`npm install`. Scripts: `dev` (studio), `build` (bundle), `lint` (`eslint src && tsc`).

#### Frame model (the law)

```tsx
import {AbsoluteFill, Easing, interpolate, spring, useCurrentFrame, useVideoConfig} from "remotion";

const frame = useCurrentFrame();          // integer, 0-based
const {fps, durationInFrames} = useVideoConfig();
```

- `interpolate(frame, [0, fps], [0, 1], {easing, extrapolateLeft: "clamp", extrapolateRight: "clamp"})`.
  Always clamp both sides unless overshoot is intentional.
- `spring({frame: frame - delay, fps, config: {mass, stiffness, damping}})` —
  delay springs by subtracting frames; negative inputs return pre-rest values, fine.
- Canonical ease: `Easing.bezier(0.16, 1, 0.3, 1)`.

#### Composition

```tsx
<Composition id="Launch" component={Launch} durationInFrames={900}
  fps={30} width={1920} height={1080} calculateMetadata={...} />
```

Registered in `Root.tsx`, rendered by id. `calculateMetadata` computes
duration/props dynamically (verified present in template; use for data-driven lengths).

#### Sequencing

```tsx
import {Sequence} from "remotion";
<Sequence from={2 * fps} durationInFrames={3 * fps}><Callout /></Sequence>
```

`from`/`durationInFrames` are absolute frame numbers. Nest freely. For
captions: map a script array to `<Sequence>` blocks (see examples).

#### Layout / assets

- `<AbsoluteFill style={{justifyContent, alignItems}}>` centers content; style with inline CSS only.
- `staticFile("voiceover.mp3")` + `<Audio src={...}>` for narration; `useVideoConfig` math for caption sync.
- Props: pass via CLI `--props` as a FILE on Windows (shells strip inline quotes).

#### Render CLI (verified)

```bash
npx remotion render MyComp out.mp4 --overwrite            # full, direct MP4
npx remotion render MyComp draft.mp4 --frames=0-89 --codec=h264 --crf 23
npx remotion still MyComp still_30.png --frame=30          # frame review
```

`--frames` accepts lists/ranges (`0,30-59,90-`), ranges inclusive; with
`--sequence` it emits images instead. `--codec h264|h265|av1|vp8|vp9|png|prores`,
`--crf` quality, `--scale` upscales vectors cleanly. Browser auto-provisions on
first render; `--browser-executable` overrides. `--overwrite` is default-on.

### reference `skills/source-available/remotion/references/troubleshooting.md`
Source: https://github.com/Hmzbo/animation-skills/blob/main/skills/source-available/remotion/references/troubleshooting.md

### Remotion troubleshooting (v1 — extended by render verification)

#### Scaffold / install

- `create-video` is interactive by default. Agents scaffold with
  `npx -y create-video@<pinned> --yes --blank <dir>` and pin the version in
  the plan — CLI flags move between majors. **The directory is a positional
  argument**: there is no `--path` flag (observed: passing one produced a
  half-scaffolded dir + npm enoent). Verify `package.json` exists after
  scaffolding before installing.
- First render provisions Chromium + bundles (minutes, once). Start it early;
  everything after is incremental.

#### Code

- **Wall-clock leaks**: CSS `animation`/`transition`, `Date.now()`,
  `Math.random()`, `useState` counters all break frame determinism. Every
  visual must derive from `frame`. When output flickers between identical
  renders, grep for these first.
- **Unclamped interpolate**: without `extrapolateLeft/Right: "clamp"`,
  pre/post-range frames extrapolate wildly — titles flying in from infinity
  in stills outside the designed range.
- **Windows `--props`**: inline JSON loses its quotes in CMD/PowerShell.
  Always `--props=./props.json`.
- **Fonts**: render machines differ from dev machines. System stacks for
  drafts; self-hosted webfonts wired before finals, then still-review every
  weight used.

#### Render

- `out/` is disposable — never hand-edit, never commit. Stills go to `out/`
  too; copy only `final.mp4` up one level for delivery.
- OOM on long 4K renders: `--disallow-parallel-encoding` trades speed for
  memory. Halve `--scale` before touching codecs.
- Font/glyph tofu in stills: missing typeface on the render side — fix fonts,
  not frames.

---

## SKILL `skills/proprietary-free/gsap-motion`
Source: https://github.com/Hmzbo/animation-skills/blob/main/skills/proprietary-free/gsap-motion/SKILL.md

---
name: gsap-motion
description: Plan, code, and render web motion graphics with GSAP (paused master timelines seeked deterministically per frame, captured headlessly to MP4). Acts as a creative director to storyboard the piece, then writes timeline-driven scenes, draft-steps frames, and delivers a 1080p MP4 path (plus the live web page itself). Use for animated explainers, product intros, stat reveals, and UI stories when motion should ship both as video and as a web page. PROPRIETARY gratis license — check terms before use.
license: GSAP Standard No-Charge License (proprietary gratis)
compatibility: Requires node 16+ and npm; per video project `gsap` + `playwright` with Chromium; ffmpeg for MP4 encoding. Timeline-seeked video path only — ScrollTrigger is web-interactive, not renderable. Review https://gsap.com/community/standard-license/ (non-compete clause) before use.
metadata:
  author: animation-skills
  version: "1.0.0"
---

### GSAP Motion

Produce web motion graphics with GSAP that also render to video.
Act as a creative director first: timelines reward choreography (staggered
entrances over simultaneous pops). Then act as a GSAP engineer: one paused
master timeline, seeked explicitly per frame — same second, same pixels.

Scroll-driven animation (ScrollTrigger) is NOT in the video path: scroll is
input, not time, and cannot be stepped deterministically. Timelines, tweens,
and staggers are. Scroll stories stay web-only and are out of scope for renders.

#### Workflow at a glance

```
Phase 0 PREFLIGHT -> Phase 1 PLAN -> Phase 2 CODE -> Phase 3 DRAFT (60 frames)
    -> Phase 4 FINAL (full) -> Phase 5 DELIVER
                                   ^
        revisions: edit -> check -> DRAFT again -> user approves -> FINAL
```

#### Project layout contract

```
<cwd>/videos-web/<topic-slug>/
├── plan.md       # storyboard from Phase 1
├── package.json  # {gsap, playwright}
├── index.html    # stage markup + <script src gsap> + <script src scene.js>
├── scene.js      # THE animation: one paused master timeline (Phase 2 writes this)
├── frames/       # stepped PNGs — never hand-edited, gitignored
└── final.mp4     # delivered video (Phase 4; the page itself stays live too)
```

Reuse the folder per topic for revisions.

#### The deterministic timeline contract (non-negotiable)

```js
const tl = gsap.timeline({paused: true, defaults: {ease: "power3.out"}});
tl.from("#title", {y: 40, opacity: 0, duration: 1}, 0)
  .from(".card", {y: 30, opacity: 0, duration: 0.6, stagger: 0.15}, 0.5);

window.__tl = tl;
window.__meta = {fps: 60, duration: 3, width: 1280, height: 720};
tl.time(0);
```

The driver seeks `tl.time(t)` per frame and screenshots. Two laws:

1. The master timeline is `paused: true` and nothing else advances it.
2. `page.evaluate` callbacks use block bodies — NEVER return the timeline
   (returning it makes the driver serialize GSAP's circular object graph and
   hang forever with zero output).

#### Phase 0: Preflight

```bash
node <skill-dir>/scripts/preflight.mjs
```

Then per video project (GSAP library + headless stepper; Chromium binary once
per machine):

```bash
npm i gsap playwright --prefix <cwd>/videos-web/<slug>
npx playwright install chromium
```

GSAP installs from npm normally; the license restriction is on USE (review the
Standard License, non-compete clause), not on download.

#### Phase 1: Plan (no code yet)

Read [references/gsap-api.md](references/gsap-api.md) and classify into one tier:

| Tier | Criteria | Approval gate |
|---|---|---|
| S Simple | One hero + 1 beat (title, badge, bar), <= 3s | Auto-proceed |
| M Moderate | Staggered groups, counters, multi-beat, <= 8s | Auto-proceed |
| L Large | Multi-scene page flow, synced beats, 8s+ | Present plan, WAIT for approval |

Write `<cwd>/videos-web/<slug>/plan.md`: title, arc, beat list with concrete
tweens (`from y:40 opacity:0`, `stagger 0.15`, `scaleX progress`), easings,
palette. Fidelity rules: title mirrors the topic; state the point before
animating it.

#### Phase 2: Code

Hand-laid project (no scaffolder): `package.json`, `index.html` (stage markup,
fixed viewport size, gsap via `/node_modules/gsap/dist/gsap.min.js`), `scene.js`
(master timeline + contract).

Consult [references/gsap-api.md](references/gsap-api.md),
[references/troubleshooting.md](references/troubleshooting.md), and
[examples/](examples/) (`hero-intro` pair verified render; `stat-counters` pair).
Copy their patterns.

Coding standards:

- One master timeline, `paused: true`, all beats positioned absolutely
  (`tl.from(..., position)`). No `delay:`-chained mysteries — positions read top to bottom.
- `transform-origin` on the element being scaled, never its parent (a
  center-origin progress bar reads as broken).
- Fixed viewport stage (`1280x720`, `overflow: hidden`): screenshots capture CSS pixels 1:1.
- System font stacks for drafts; webfonts wired + still-reviewed before finals.

Gate before stepping (instant):

```bash
node --check <cwd>/videos-web/<slug>/scene.js
```

#### Phase 3: Draft render (mandatory, never skip)

```bash
node <skill-dir>/scripts/render.mjs --project <cwd>/videos-web/<slug> --frames 60
```

Default (no `--frames`) steps the full `fps * duration` span. Frames land in
`<slug>/frames/` as zero-padded 6-digit PNGs.

**Visual frame review (mandatory):** open 3 PNGs (first/middle/last). Check:
entrances complete (no half-faded rests), stagger rhythm even, origins correct
(bars grow from the edge, not the middle), no overflow past the stage.
Fix, re-step, re-review.

#### Phase 4: Final render

```bash
node <skill-dir>/scripts/render.mjs --project <cwd>/videos-web/<slug>
ffmpeg -y -framerate <fps> -i <slug>/frames/%06d.png -c:v libx264 -pix_fmt yuv420p -crf 18 <slug>/final.mp4
```

Take `<fps>` from `__meta`. Prefer `shared/ffmpeg/README.md` over inventing flags.

#### Phase 5: Deliver

```
**Video ready**

Topic: <topic>
Plan recap:
- Beat 1: <one line>
...

File: <absolute path to final.mp4> (<WxH>@<fps>, ~M:SS estimated)
Source: <absolute path to videos-web/<slug>/scene.js (+ index.html live page)>

License note: GSAP is gratis but proprietary (Standard License, non-compete).
Confirm https://gsap.com/community/standard-license/ covers your use.

Want any changes? Timeline edits re-step fast at 60 frames; full render once satisfied.
```

#### Revision policy

1. Edit `scene.js`. 2. `node --check`. 3. Draft-step 60. 4. Iterate.
5. Full step + encode + redeliver.

#### Hard rules

- Paused master timeline only; ScrollTrigger never in the render path.
- Block-body evaluates (never return GSAP objects to the driver).
- Always preflight before planning; always check before stepping; always draft + frame review before finals.
- Never hand-edit `frames/`; regenerate via the driver.
- One video project per topic under `<cwd>/videos-web/<slug>/`.
- If any phase fails repeatedly (2+ fix attempts), report the blocker honestly.

### reference `skills/proprietary-free/gsap-motion/references/gsap-api.md`
Source: https://github.com/Hmzbo/animation-skills/blob/main/skills/proprietary-free/gsap-motion/references/gsap-api.md

### GSAP API catalog (v3.15.0, verified by stepped renders)

Pinned: `gsap@3.15.0` via npm (`/node_modules/gsap/dist/gsap.min.js` script tag;
no bundler needed). License: proprietary gratis — installs normally, USE is
restricted (Standard License, non-compete).

#### Master timeline (the only structure)

```js
const tl = gsap.timeline({paused: true, defaults: {ease: "power3.out"}});
tl.from("#title", {y: 40, opacity: 0, duration: 1}, 0);       // position 0s
tl.from(".card", {y: 30, opacity: 0, duration: 0.6, stagger: 0.15}, 0.5);
tl.fromTo("#bar", {scaleX: 0}, {scaleX: 1, duration: 3, ease: "none"}, 0);
```

- Positions are absolute seconds — the timeline reads like a score.
- `defaults.ease` sets the house feel (`power3.out` for entrances, `none` for progress).
- `stagger: 0.15` (or `{each, from: "center"}`) for groups; `fromTo` for progress bars.
- Driver contract: `window.__tl = tl; window.__meta = {fps, duration, width, height}; tl.time(0);`

#### Tweens worth knowing

`from` (entrances), `to` (exits/state changes), `fromTo` (progress, counters),
`set` (instant layout). `yoyo`/`repeat` only with whole-cycle durations (see looping).

#### Counters (stat reveals)

```js
const obj = {v: 0};
tl.to(obj, {v: 1000, duration: 2, ease: "power2.out",
  onUpdate: () => el.textContent = Math.round(obj.v).toLocaleString()}, 1);
```

`onUpdate` runs on seek too — deterministic. Round inside; never format outside.

#### Easing

House set: `power3.out` entrances, `power2.inOut` moves, `none` progress,
`back.out(1.4)` for playful pops (one per video max). Custom: `CustomEase` is
Club-tier — out of scope; bezier equivalents via `CustomEase` are NOT free.

#### Looping

Only with whole-cycle tweens (`repeat: -1` + durations dividing the total).
Check seams by diffing first/last frames, not by eye. Most videos don't loop —
end on a hold (`tl.to({}, {duration: 0.8})` empty hold at the end).

#### Explicitly out of the video path

- **ScrollTrigger**: scroll is input, not time. Web-only; never seekable.
- **Draggable / Inertia**: pointer physics, not deterministic.
- **CustomEase/CustomBounce**: Club GreenSock plugins — also proprietary-plus;
  the Standard License covers core GSAP only. Never assume them present.

### reference `skills/proprietary-free/gsap-motion/references/troubleshooting.md`
Source: https://github.com/Hmzbo/animation-skills/blob/main/skills/proprietary-free/gsap-motion/references/troubleshooting.md

### GSAP troubleshooting (v1 — every entry observed in smoke runs)

#### Stepping / driver

- **Silent hang, zero output**: `page.evaluate(t => tl.time(t)...)` RETURNS the
  timeline and Playwright chokes serializing its circular graph — forever, with
  no error. ALWAYS use block bodies: `t => { tl.time(t).pause(); }`. This was
  a 10-minute silent hang in verification; the contract section exists because
  of it.
- **No timeout on waits**: `waitForFunction` without a timeout hangs forever on
  a broken scene. The driver sets explicit timeouts and surfaces `pageerror`
  text — a scene that throws on load fails in seconds, not never.
- Screenshots capture CSS pixels — viewport must equal `__meta` size exactly
  (driver sets it). Mismatched viewports letterbox or crop silently.

#### Scenes

- **`transform-origin` on the wrong element**: a progress fill with default
  center origin grows from the middle and reads broken. Origin goes on the
  SCALED element (`#barfill`), never its track. Caught in frame review.
- **Unpaused master**: anything not `paused: true` advances on wall time and
  the first stepped frame already differs from `t=0`. One master, paused, period.
- **ScrollTrigger in a render**: seek does nothing (it listens to scroll).
  Frames come out identical = "frozen" video. Keep scroll stories web-only.
- **Font shifts**: webfonts loading mid-step change later frames. System stack
  for drafts; `document.fonts.ready` gate before `__tl` exposure for finals.

#### Gate order

`node --check scene.js` -> 60-frame draft -> frame review -> full step -> encode.

---

## SKILL `skills/oss/motion-canvas`
Source: https://github.com/Hmzbo/animation-skills/blob/main/skills/oss/motion-canvas/SKILL.md

---
name: motion-canvas
description: Plan, code, and render polished explanatory videos with Motion Canvas v3 (TypeScript generators rendered to MP4). Acts as a creative director to storyboard the video, then writes idiomatic scene TSX, typechecks, draft-renders a frame range headlessly, and delivers a 1080p MP4 path. Use for math explainers, animated charts, product walkthroughs, and data-driven stories when you want an MIT-licensed video-as-code pipeline (the OSS alternative to Remotion).
license: MIT
compatibility: Requires node 16+ and npm on PATH; Playwright + Chromium for headless renders (one-time setup in Phase 0); ffmpeg for MP4 encoding (or the bundled @motion-canvas/ffmpeg binary). See LICENSE.note for upstream license.
metadata:
  author: animation-skills
  version: "1.0.0"
---

### Motion Canvas

Produce clean, code-driven explanatory videos with Motion Canvas.
Act as a creative director and visual-storytelling expert first, and as a
Motion Canvas engineer second. Complexity must scale with the topic: a title
card needs one scene; a data story deserves multiple scenes with staggered
charts and recurring motifs.

All video projects are plain npm projects. Never edit anything inside a
project's `output/` by hand — regenerate via renders.

#### Workflow at a glance

```
Phase 0 PREFLIGHT -> Phase 1 PLAN -> Phase 2 CODE -> Phase 3 DRAFT (range)
    -> Phase 4 FINAL (full) -> Phase 5 DELIVER
                                   ^
        revisions: edit -> build -> DRAFT again -> user approves -> FINAL
```

#### Project layout contract

Every video lives in its own Motion Canvas project under the current working directory:

```
<cwd>/videos/<topic-slug>/
├── plan.md          # storyboard from Phase 1
├── package.json     # scaffolded (scripts: serve, build)
├── vite.config.ts   # scaffolded (motionCanvas() + ffmpeg() plugins)
├── src/
│   ├── project.ts   # makeProject({scenes}) — scenes imported with ?scene
│   └── scenes/*.tsx # one makeScene2D per file, from Phase 2
├── output/          # render frames — never hand-edited, gitignored
└── final.mp4        # delivered video (Phase 4)
```

`<topic-slug>` is short kebab-case (e.g. `npm-downloads-story`). Reuse the same
folder for every revision. `output/` and `final.mp4` stay out of git.

#### Phase 0: Preflight

Run the bundled checker (stdlib only, no deps):

```bash
node <skill-dir>/scripts/preflight.mjs
```

It verifies node >= 16, npm, and ffmpeg availability. Then ensure the
headless-render toolchain exists **once per video project**
(Playwright library; the Chromium binary downloads once per machine and is shared):

```bash
npm i -D playwright --prefix <cwd>/videos/<slug>
npx playwright install chromium
```

`preflight.mjs` reports these too. If Chromium cannot be installed (no network,
no disk), set strategy now: the agent can still write + typecheck scenes, but
renders become user-assisted (user presses RENDER in the editor) — say so in
the final summary.

#### Phase 1: Plan (no code yet)

Read [references/motion-canvas-api.md](references/motion-canvas-api.md) and classify
the topic into exactly one tier:

| Tier | Criteria | Approval gate |
|---|---|---|
| S Simple | 1 scene, one idea, no charts | Auto-proceed |
| M Moderate | 2-4 scenes, charts, multi-beat story | Auto-proceed |
| L Large | 5+ scenes, audio, multi-act story | Present plan, WAIT for explicit user approval |

For S/M: show the plan inline, then continue. For L: stop until approved.

Write the storyboard to `<cwd>/videos/<slug>/plan.md`: title, one-sentence
narrative arc, scene list (purpose, visual beats in order, primitives named
concretely — e.g. `sequence`, `Txt.opacity`, `Rect.width` with `easeOutCubic`),
palette, and recurring motifs. Content fidelity rules (violations are failed
plans): the on-screen title mirrors the user's topic; state the point before
visualizing it; methods shown step by step, never just the result.

#### Phase 2: Code

Scaffold non-interactively (the `npm init` form eats flags — always use `npx`):

```bash
npx -y @motion-canvas/create@latest --name <slug> --path <cwd>/videos/<slug> --language ts --plugins ffmpeg
npm install --prefix <cwd>/videos/<slug>
```

Then write `src/scenes/*.tsx` and register each in `src/project.ts`:

```ts
import titleCard from './scenes/title-card?scene';  // ?scene suffix is mandatory
export default makeProject({scenes: [titleCard]});
```

Before writing nontrivial scenes, consult:

- [references/motion-canvas-api.md](references/motion-canvas-api.md) — capability catalog
- [references/troubleshooting.md](references/troubleshooting.md) — pitfalls that waste render cycles
- [examples/](examples/) — `title-card.tsx` (title discipline), `bar-chart.tsx` (staggered chart pattern). Copy their patterns.

Coding standards:

- v3 barrel imports only: `@motion-canvas/2d`, `@motion-canvas/core`. No deep `/lib/` paths.
- Every animation is yielded (`yield*`). Unyielded tweens never play; duration-less sets (`node().x(300)`) are instant jumps — always pass seconds in finals.
- End every scene with a clear-out (`opacity(0)` on stage mobjects) or a `waitFor` hold so the next scene starts clean.
- Design at final resolution from the start: bumping `resolution` later does NOT rescale elements (change `scale` instead).

Gate before rendering (catches type errors cheaply):

```bash
npm run build --prefix <cwd>/videos/<slug>
```

`build` = `tsc && vite build`. Fix all issues before continuing.

#### Phase 3: Draft render (mandatory, never skip)

Render a frame range headlessly from anywhere (the driver starts/stops the editor itself):

```bash
node <skill-dir>/scripts/render.mjs --project <cwd>/videos/<slug> --range 0-2
```

- `--range 0-2` renders the first 2 seconds only (range is seconds in
  `src/project.meta`; the driver restores the original afterwards, so drafts
  never leak into finals). Catches ~all runtime errors in seconds.
- Omit `--range` for the full scene span.
- Frames land in `<slug>/output/project/` as zero-padded 6-digit PNGs.

Success criteria: exit 0, PNG count grows then stabilizes, `render complete: N frames`.
On failure: read output, cross-check troubleshooting.md, fix, re-render. Loop until clean.

**Visual frame review (mandatory, never skip):** open any 3 PNGs from `output/`
(start/middle/end) and check: text cut off at edges, text overlapping shapes,
stale leftovers from earlier beats, unreadable contrast.
Fix every finding, re-render the range, re-review. The driver wipes `output/`
on each run — never hand-delete frames to "fix" a render.

#### Phase 4: Final render

Full headless render, then encode with the shared recipe:

```bash
node <skill-dir>/scripts/render.mjs --project <cwd>/videos/<slug>
ffmpeg -y -framerate 60 -i <slug>/output/project/%06d.png -c:v libx264 -pix_fmt yuv420p -crf 18 <slug>/final.mp4
```

- Frames land in `output/project/` as zero-padded 6-digit PNGs (verified). If `group by scene`
  is ever enabled, frames split into per-scene subfolders — list `output/` first and match the actual pattern.
- Only deviate from 1080p60 on explicit user request.
- Prefer the shared recipe in `shared/ffmpeg/README.md` over inventing flags.

#### Phase 5: Deliver

Report back with this structure:

```
**Video ready**

Topic: <topic>
Plan recap:
- Scene 1: <one line>
- Scene 2: <one line>
...

File: <absolute path to final.mp4> (1080p60, ~M:SS estimated)
Source: <absolute path to videos/<slug>/src/scenes/*.tsx>

Want any changes? Revisions re-render fast at range quality; I will do the final
full render once you are satisfied.
```

Use absolute paths. If renders were user-assisted (no Chromium), say so here.

#### Revision policy

1. Edit `src/scenes/*.tsx`. 2. `npm run build`. 3. Re-render ONLY the affected range for speed. 4. Iterate at range quality until satisfied. 5. Full render + redeliver `final.mp4`. Never ship a revision without a passing build + draft pass.

#### Hard rules

- node 16+ / npm only for video projects; TypeScript only.
- Always preflight before planning; always plan before coding.
- Always `npm run build` before any render; always draft-render (`--range`) + frame review before any final render.
- Never hand-edit `output/`; regenerate via the driver.
- One video project per topic under `<cwd>/videos/<slug>/`.
- If any phase fails repeatedly (2+ fix attempts), report the blocker honestly instead of shipping a broken video.

### reference `skills/oss/motion-canvas/references/motion-canvas-api.md`
Source: https://github.com/Hmzbo/animation-skills/blob/main/skills/oss/motion-canvas/references/motion-canvas-api.md

### Motion Canvas API catalog (v3, verified against docs + template)

Pinned: `@motion-canvas/*` v3.17.2, scaffold `npm init @motion-canvas@latest`, template `template-2d-ts`.

#### Project shape (generated by scaffolder)

```
<slug>/
  package.json          # scripts: start|serve (vite editor), build (tsc && vite build)
  vite.config.ts        # generated: motionCanvas() + ffmpeg() plugins
  tsconfig.json
  src/
    project.ts          # makeProject({scenes: [...]}) — scenes imported with ?scene
    scenes/*.tsx        # one makeScene2D per file
  output/               # RENDER frames land here (gitignore this)
```

`src/project.ts`:
```ts
import {makeProject} from '@motion-canvas/core';
import example from './scenes/example?scene';   // ?scene suffix is mandatory

export default makeProject({scenes: [example]});
```

#### Scene skeleton (v3 barrel imports — NOT deep lib paths)

```tsx
import {Circle, makeScene2D} from '@motion-canvas/2d';
import {createRef} from '@motion-canvas/core';

export default makeScene2D(function* (view) {
  const circle = createRef<Circle>();
  view.add(<Circle ref={circle} size={320} fill={'lightseagreen'} />);
  yield* circle().scale(2, 2).to(1, 2);   // tween to 2 over 2s, back to 1 over 2s
});
```

#### Core mechanics (quickstart-verified)

- **Generator flow**: the scene function is a generator; `yield*` plays an instruction to completion before continuing. No `yield*` = instant set, no animation.
- **Refs**: `createRef<T>()` + `ref={...}` attribute, dereference with `myRef()` to read/tween.
- **Tweens**: `node().prop(value, seconds)` transitions over time; `.to(value, seconds)` chains a follow-up on the same tween. Omitting seconds sets instantly.
- **Parallel**: `yield* all(a(...), b(...))` from `@motion-canvas/core` merges animations to run together.
- **Waiting**: `yield* waitFor(seconds)` from `@motion-canvas/core` holds the playhead (verified by compile, not quickstart page).
- **View**: `view.add(<Node/>)`; `view.fill(color)` sets scene background (the project background itself is NOT animatable).

#### Flow helpers (`@motion-canvas/core`)

`all(...)` run together. `sequence(delay, ...anims)` staggers starts (verified by compile). `waitFor(s)` / `waitUntil(eventName)` pause. Prefer `sequence` over manual `all` + offsets for staggered charts.

#### Easing

Pass as tween option, e.g. `rect().width(600, 1, easeOutCubic)` with `easeOutCubic` from `@motion-canvas/core`. Default easing is fine for drafts; set explicit easings for finals.

#### Common 2D nodes (`@motion-canvas/2d`)

`Circle` (`size` shorthand for width+height), `Rect` (`width/height/radius/fill`), `Txt` (`text/fontSize/fontWeight/fill`), `Line` (`points`). Positioning: `x/y` absolute from center, or layout containers (`docs/layouts`). Text needs no LaTeX install — it renders with system/browser fonts; check glyph coverage for math symbols.

#### Video Settings (render panel — editor, Video Settings tab)

`background` (base clear color; empty = transparent), `range` (frame span to render — use for drafts), `resolution` (px per frame; elements do NOT rescale — plan ahead), `scale` (rescales elements too — prefer over resolution for size changes), `frame rate` (24/30/60; animations are fps-resilient), `quality` (0-1, ignored for PNG), `file type` (PNG/JPEG/WebP; WebP broken on Safari/old browsers), `color space` (sRGB default). Preview and render have independent scale/fps — keep preview light, render heavy.

#### Exporters

- **Image sequence** (always on): RENDER writes frames to `output/` in the project dir.
- **Video (FFmpeg)**: `npm install --save @motion-canvas/ffmpeg` + add `ffmpeg()` to `vite.config.ts` plugins. You do NOT install FFmpeg yourself — the exporter bundles its binary. Options: include audio (needs `docs/media` audio setup), fast start (web streaming optimization). Select it in the Video Settings tab.

#### npm scripts (template)

`npm run serve` (alias `start`) = editor at http://localhost:9000. `npm run build` = `tsc && vite build` — the cheap gate: catches type errors before any render. There is NO template render script; rendering is driven per SKILL.md workflow.

### reference `skills/oss/motion-canvas/references/troubleshooting.md`
Source: https://github.com/Hmzbo/animation-skills/blob/main/skills/oss/motion-canvas/references/troubleshooting.md

### Motion Canvas troubleshooting (v1 — doc-grounded, extended by render runs)

#### Scaffold / install

- `npm init @motion-canvas@latest` is interactive. The skill always scaffolds non-interactively:
  `npm init @motion-canvas@latest -- --name <slug> --path <dir> --language ts --plugins ffmpeg`
  then `npm install` inside the project dir. Target dir must not exist or must be empty.
- Pin TypeScript (`--language ts`). The skill's examples are TS-only; JS template drifts in imports.
- Always select the FFmpeg exporter (`--plugins ffmpeg`) so MP4 output needs no extra setup.

#### Code

- **Missing `?scene` suffix**: `import x from './scenes/foo'` (no suffix) silently breaks scene registration. Always `./scenes/foo?scene`.
- **Deep lib imports** (`@motion-canvas/2d/lib/...`) are v2 style. v3 uses barrels: `@motion-canvas/2d`, `@motion-canvas/core`.
- **Forgot `yield*`**: calling `node().x(300, 1)` without yielding runs nothing — the tween object is created and dropped. Every animation must be yielded.
- **Instant-set accidents**: `node().x(300)` with no duration sets immediately. In finals this reads as a jump cut — always pass seconds.
- **Resolution vs scale**: bumping `resolution` for a sharper final does NOT rescale elements — text stays tiny in a big frame. Change `scale` instead, or design at final size from the start.
- **Fonts**: `Txt` uses browser fonts. Verify math symbols / non-Latin glyphs render in the preview before final render; missing glyphs show as tofu and waste a render cycle.
- **WebP on Safari**: file-type WebP may not render on Safari/old browsers. PNG sequence + ffmpeg is the safe path.

#### Render

- RENDER writes to `output/` in the project dir — gitignore it in every video project.
#### Render driver (`scripts/render.mjs`)

- Video Settings persist to `src/project.meta` (plain JSON: `shared.range` in
  **seconds**, `shared.size`, `rendering.fps`, exporter options). The driver
  edits this file for drafts and restores it afterwards — never hand-edit it
  mid-render, and never commit a draft `range` (the driver makes this
  impossible by construction, but a manual editor session can still save one:
  reset range to full before finals).
- `shared.size` persists too: an accidental resolution change in the editor
  (observed: width 30px) silently carries into later renders. If frames come
  out tiny, check `shared.size` first.
- Frames land in `output/project/` as `%06d.png` (not `frame_%04d`). If `group
  by scene` is ever enabled, expect per-scene subfolders instead.
- Long black frames at start usually mean the generator ends before the playhead range does: extend the scene with `yield* waitFor(...)` or shrink the render `range`.
- If the preview is black after camera moves: you panned past the content (same class of bug as manim camera work). Reset view, re-add content at origin first.
- WSL2: file watching may not pick up scene edits — restart `npm run serve` instead of trusting hot reload.

#### Gate order (cheap -> expensive)

`npm run build` (tsc + vite build, seconds) -> preview in editor -> draft range render -> full render. Never debug animation logic in full renders.

---

## SKILL `skills/oss/manim`
Source: https://github.com/Hmzbo/animation-skills/blob/main/skills/oss/manim/SKILL.md

---
name: manim
description: Plan, code, and render polished mathematical explainer videos with Manim Community Edition (ManimCE), fully provisioned through uv. Acts as a creative director to storyboard the video, then writes idiomatic Manim Python, draft-renders at low quality, and delivers a Full HD mp4 path. Use when the user wants to animate or visualize math, physics, engineering, or CS concepts; solve equations step by step; illustrate proofs; plot functions; approximate integrals with Riemann sums; demonstrate algorithms; or request 3Blue1Brown-style educational animations.
license: MIT
compatibility: Requires uv (https://docs.astral.sh/uv) on PATH. First render may download packages into the uv cache (network needed once). Optional LaTeX for MathTex; optional ffmpeg for stitching.
metadata:
  author: manim-animator
  version: "1.2.0"
---

### Manim Animator

Produce clean, clear mathematical explainer videos with Manim Community Edition.
Act as a creative director and visual-storytelling expert first, and as a Manim
engineer second. Complexity must scale with the topic: solving `x + 10 = 1` needs
one simple scene; explaining integrals as area under a curve deserves a multi-act
video with progressively finer Riemann rectangles.

All environment and package management is done with **uv only**. Never invoke
`pip`, `conda`, or system Python directly.

#### Workflow at a glance

```
Phase 0 PREFLIGHT -> Phase 1 PLAN -> Phase 2 CODE -> Phase 3 DRAFT (-ql)
    -> Phase 4 FINAL (-qh) -> Phase 5 DELIVER
                                   ^
        revisions: edit -> DRAFT again -> user approves -> FINAL
```

#### Project layout contract

Every video lives in its own folder under the current working directory:

```
<cwd>/animations/<topic-slug>/
├── plan.md      # storyboard from Phase 1
├── scene.py     # all Manim scenes from Phase 2
├── media/       # manim output - never hand-edited
└── final.mp4    # delivered video (Phase 4)
```

`<topic-slug>` is a short kebab-case name derived from the topic
(e.g. `solving-linear-equation`, `integral-as-area`). Reuse the same folder
for every revision of the same request.

#### Phase 0: Preflight

Run the bundled checker before doing anything else:

```bash
uv run <skill-dir>/scripts/preflight.py
```

Replace `<skill-dir>` with the absolute path of this skill's directory.
The script verifies:

1. **uv** is installed (hard requirement; prints exact install commands if missing - stop and tell the user).
2. **manim** is importable through `uv run --with manim` (auto-downloads on first run; allow several minutes).
3. **LaTeX** availability (`latex`/`xelatex`). If absent, set strategy: avoid `MathTex`/`Tex`; use `Text()` and geometric visuals instead, and mention this limitation in the final summary.
4. **ffmpeg** presence (only needed when stitching separate scene clips).

Interpret the summary it prints, then proceed.

#### Phase 1: Plan (no code yet)

Read [references/creative-direction.md](references/creative-direction.md) and classify
the topic into exactly one complexity tier:

| Tier | Criteria | Examples | Approval gate |
|---|---|---|---|
| T1 Simple | One concept, <= 2 scenes, no advanced camera | Solve x+10=1; area of a circle formula | Auto-proceed |
| T2 Moderate | 3-5 scenes, axes/graphs, multi-step derivation | Derivative meaning; Pythagoras; Riemann sums intro | Auto-proceed |
| T3 Advanced | 6+ scenes, 3D, camera choreography, multi-act story | Full integral course act; Fourier series; linear transformations epic | Present plan, WAIT for explicit user approval |

For T1/T2: show the plan inline in your response, then continue immediately.
For T3: show the plan and stop until the user approves.

**Choose the scene architecture** (details and examples in creative-direction.md):

- **Single plain `Scene`** - one compact topic built on one visual object
  (Pythagoras: everything happens on one triangle). No transitions.
- **Single `MovingCameraScene`** - later beats reuse or extend the same core
  visual (derivative: hook on the curve, tangent limit on the SAME curve, then
  f' overlaid on it). Build once, pan/zoom the camera between regions, fade
  stale mobjects, keep going.
- **Multiple `Scene` classes** - genuinely independent tableaus, or acts that
  need different scene types. Default for long multi-act stories and 3D epics.

**Content fidelity rules** (violations of these are failed plans):

- The on-screen title mirrors the user's requested topic, not merely a
  technique name. Asked for "solving convex optimization with an equality
  constraint using Lagrange multipliers"? Then the title says that, not just
  "Lagrange multipliers".
- State the problem formally (words + notation) and explain it BEFORE drawing
  geometric conclusions from it. The hook may tease; it may not replace the
  statement. Viewers new to the topic must be able to follow: statement ->
  concept -> mechanism -> payoff.
- If the topic is a method, show the method's steps, never just its output
  (Lagrange: form L = f - lambda*g, derive grad L = 0, THEN solve the system).

Write the full storyboard to `<cwd>/animations/<slug>/plan.md` using the template
in creative-direction.md. A complete plan specifies:

- Title, one-sentence narrative arc, target length estimate
- Chosen architecture (single Scene / single MovingCameraScene / multi-class)
- Scene list: for each scene - purpose, visual beats in order, Manim techniques
  named concretely (e.g. `TransformMatchingTex`, `get_riemann_rectangles`,
  `self.camera.frame.animate`), approximate duration
- Color palette (pick one palette from creative-direction.md and stick to it)
- Transitions and recurring motifs between scenes

#### Phase 2: Code

Create `<cwd>/animations/<slug>/scene.py`.

Before writing nontrivial scenes, consult:

- [references/manim-api.md](references/manim-api.md) - curated capability catalog with tested snippets
- [references/troubleshooting.md](references/troubleshooting.md) - pitfalls that waste render cycles
- [examples/README.md](examples/README.md) - runnable scenes for camera math and
  object placement, each fixing a real render bug. Copy their patterns.

Coding standards:

- `from manim import *` at the top.
- Implement the architecture chosen in the plan (single `Scene`, single
  `MovingCameraScene`, or multiple classes). Within any class, separate beats
  with `self.next_section("beat-name")`.
- The frame is a mobject: its center defines the view. Defaults: 14.22 x 8.0
  (X: +/-7.11, Y: +/-4), 16:9 enforced - width and height are linked, keep them
  unless the user asks otherwise. Track every object's `get_center()`,
  `width`, `height`, and bbox corners, and reason about placement
  arithmetically (see `examples/canvas_math.py`). Pan only in whole-frame steps
  (`frame.animate.shift(frame.width * RIGHT)`) and compute destination bounds
  before placing text there (see `examples/camera_basics.py`).
- Define constants at top: palette colors, font sizes, helper functions reused across acts.
- Every act ends by fading everything out (`self.play(*[FadeOut(m) for m in self.mobjects])`).
- Prefer `run_time=` and deliberate `self.wait(0.5..1)` pauses over rushed cuts.
- No narration audio in v1; make visuals self-explanatory with concise on-screen labels.

Layout discipline (the #1 source of unusable renders - treat as law):

- Reserve fixed zones: title band along the top (~0.7 units), caption band
  along the bottom (~0.7 units), content in the middle, side panels in their
  own half. Text NEVER floats on top of the plot.
- Keep >= 0.4 units of margin from every frame edge. After positioning any
  text, verify its bounding box fits (`mobj.get_critical_point(DR)[1] > -config.frame_height/2 + 0.4`, etc.).
- Out of space? Fix in this order: reposition into a free zone -> scale down
  (`scale_to_fit_width`) -> zoom the camera out (`frame.animate.set(width=...)`,
  MovingCameraScene only). Never cram.

Gate before rendering (catches syntax errors cheaply):

```bash
uv run python -m py_compile <cwd>/animations/<slug>/scene.py
```

Fix all issues before continuing.

#### Phase 3: Draft render (mandatory, never skip)

Render EVERY scene at draft quality from the project directory:

```bash
uv run --with manim manim -ql scene.py Act1 Act2 ...
```

- `-ql` = 480p15; renders in seconds and catches ~all runtime errors
  (LaTeX failures, layout overflow, updater bugs).
- Run it from inside `animations/<slug>/` so output lands in `./media/`.
- To re-render just one scene after a fix: pass only that class name,
  or `-n <k>` where k is the scene's position in the file (1-based).

Success criteria: command exits 0, a `.mp4` exists per rendered class under
`media/videos/<quality>/`, and stdout shows `Rendered ... Played ... animations`.
On failure: read the traceback, cross-check troubleshooting.md, fix, re-render.
Loop until clean. Never advance to Phase 4 with a failing draft.

**Visual frame review (mandatory, never skip):** a clean render is not a correct
video. Extract frames at risky beats and inspect them:

```bash
ffmpeg -y -ss <seconds> -i media/videos/<qual>/<Scene>.mp4 -frames:v 1 frame_<Scene>_<t>.png
```

Take 2-3 frames per scene (start/middle/end, plus every beat where objects or
text enter). Check each frame for:

- text or objects cut off at the frame edge,
- text overlapping the plot or other text,
- stale leftovers from earlier beats (mobjects that should have faded),
- unreadable contrast or too-small text.

Fix every finding, re-render the affected scenes, re-review. Layout bugs cost
seconds at `-ql` and a wasted Full HD render at `-qh`. Delete the review frames
before delivery.

#### Phase 4: Final render

Re-render approved code at Full HD from the project directory:

```bash
uv run --with manim manim -qh scene.py Act1 Act2 ...
```

- `-qh` = 1920x1080 at 60 fps (Full HD). This is the default deliverable quality.
- Only deviate on explicit user request: `-qk` (4K), `-qm` (720p30).

Assembling the final file:

- Single-class sections architecture (default): each class already produced one chaptered
  mp4. Copy/rename the highest-quality clip to `final.mp4`. When multiple classes were
  rendered, concatenate in order:

```bash
uv run --with av python "<skill-dir>/scripts/stitch.py" -o final.mp4 "media/videos/<qual>/Act1.mp4" "media/videos/<qual>/Act2.mp4"
```

  The script prefers ffmpeg and falls back to pyav automatically.

#### Phase 5: Deliver

Report back to the user with this structure:

```
**Video ready**

Topic: <topic>
Plan recap:
- Scene/section 1: <one line>
- Scene/section 2: <one line>
...

File: <absolute path to final.mp4> (<resolution+fps>, ~M:SS estimated)
Source code: <absolute path to scene.py>

Want any changes? Revisions render fast at draft quality; I will do the final
Full HD render once you are satisfied.
```

Use absolute paths. If LaTeX was unavailable, say so here.

#### Revision policy

When the user requests changes:

1. Edit `scene.py`.
2. Re-render ONLY affected classes at `-ql` for speed.
3. Show/summarize what changed; iterate at `-ql` until the user is satisfied.
4. Only then run the full `-qh` render and redeliver `final.mp4`.

Never ship a revision straight to `-qh` without a passing draft pass.

#### Hard rules

- uv only. No pip, no conda, no bare `python` outside `uv run`.
- Always preflight before planning; always plan before coding.
- Always draft-render (`-ql`) before any final render (`-qh`), and always pass
  the visual frame review before any final render.
- The on-screen title mirrors the user's requested topic; the problem is stated
  before it is visualized; methods are shown step by step, not just their result.
- Default deliverable is 1080p60 (`-qh`) unless the user says otherwise.
- Never hand-edit anything inside `media/`; regenerate via renders.
- One project folder per topic under `<cwd>/animations/<slug>/`.
- If any phase fails repeatedly (2+ fix attempts), report the blocker honestly
  instead of shipping a broken video.

### reference `skills/oss/manim/references/creative-direction.md`
Source: https://github.com/Hmzbo/animation-skills/blob/main/skills/oss/manim/references/creative-direction.md

### Creative Direction Guide

How to think about planning a Manim explainer video. Read this before writing any plan.

#### Mission

Produce a video that is clean, clear, and compelling: one idea at a time, visuals that
carry the argument, motion that has meaning. Every animation must answer "what does this
help the viewer understand?" If an animation is decoration only, cut it or replace it with
a deliberate pause so the viewer can absorb.

#### Complexity calibration

Match ambition to the topic. Under-animating a rich topic wastes it; over-animating a
simple topic buries it.

##### T1 - Simple (1-2 short scenes)

Single concept, single visual thread, default camera.

- Solving `x + 10 = 1`: equation centered, each algebraic step via `TransformMatchingTex`,
  the moving term recolored, solution circled at the end.
- Definition slides: term + formula + one illustrative figure.
- Target length: 20-60 seconds.

##### T2 - Moderate (3-5 scenes)

A small arc: setup -> core mechanism -> payoff.

- Derivative as slope: secant line sliding into tangent (`ValueTracker` + updater).
- Pythagoras: triangle plus squares on sides, area comparison, formula reveal.
- Riemann sums intro: curve draws, coarse rectangles appear, refine twice, converge.
- Target length: 1-3 minutes.

##### T3 - Advanced (6+ scenes and/or 3D / camera choreography)

Multi-act story with escalating insight. Requires user approval of the plan before coding.

- Integral as area, full act structure: naive sum -> finer partitions -> limit ->
  antiderivative connection -> real-world framing.
- Fourier series: rotating circles building a wave term by term.
- Linear transformations epic: grid transforming under matrices, determinant as area.
- Target length: 3+ minutes.

#### Architecture selection

Choose the scene architecture during planning - it shapes the entire codebase.
Multi-scene is NOT the automatic default. Ask: **do later beats reuse or extend
the same core visual?**

| Situation | Architecture |
|---|---|
| One compact topic on one visual object (Pythagoras: everything happens on one triangle) | ONE plain `Scene`, continuous build, no scene transitions |
| Later beats revisit or extend the same core visual (derivative: hook on the curve, tangent limit on the SAME curve, then f' overlaid on it) | ONE `MovingCameraScene`: build once, pan/zoom between regions, fade stale mobjects, keep working |
| Genuinely independent tableaus, acts needing different scene types (2D vs `ThreeDScene`), or very long videos | Multiple `Scene` classes + stitch |

MovingCameraScene discipline - this is where videos get cluttered, so plan hard:

- Pan in whole-frame steps (`frame.animate.shift(frame.width * RIGHT)` etc.;
  defaults 14.22 x 8.0, 16:9 enforced) so regions are genuinely disjoint, and
  compute the destination bounds (`center +/- width/2, height/2`) BEFORE
  placing anything there - leftover content from the previous region is the
  classic collision source.
- Divide the frame into explicit regions BEFORE coding: main plot center,
  derivation zone to one side, summary zone elsewhere. The plan names them.
- Pan with intent: `self.camera.frame.animate.move_to(region).set(width=...)`;
  `save_state()` early and `Restore(self.camera.frame)` to return home.
- Captions and labels must make sense in the CURRENT view; reposition them
  after each pan, or anchor them to the region they describe.
- Declutter continuously: FadeOut whatever the current beat no longer needs
  instead of letting it pile up.
- When a view gets full, zoom OUT (`frame.animate.set(width=...)`) or remove
  things - never cram more objects into a fixed view.

#### Narrative arc

Even a 40-second clip benefits from a micro-arc:

1. **Hook** (5-10%): pose the question visually. A paradox, a shape, an unfinished equation.
2. **Statement** (10-20%): the problem itself, in words + notation, explained.
   The hook teases the question; the statement defines it. Never draw
   conclusions from a problem the viewer has not been shown.
3. **Build** (35-50%): the mechanism, step by step. One transformation per beat.
   If the topic is a method, the method's own steps belong here (form the
   Lagrangian, set grad L = 0, solve) - showing only the final equations is a
   failed plan.
4. **Payoff** (15-20%): the result lands; highlight what changed in understanding.
5. **Recap** (5-10%, optional): compress the journey into one summary frame.

**Title fidelity:** the on-screen title uses the user's requested topic
wording, not a shorter technique name. "Solving a convex optimization problem
with an equality constraint" - not just "Lagrange multipliers".

#### Scene beats

Plan every scene as ordered beats; a beat is one `self.play(...)` plus its pause.

Rules of thumb:

- 4-10 beats per scene for T2/T3; 3-6 for T1.
- One visual idea per beat; never move more than ~5 mobjects simultaneously.
- Hold each new state with `self.wait(0.5)` to `self.wait(1)`.
- Vary entry animations across scenes: rotate through Write / Create / FadeIn /
  GrowFromCenter / LaggedStart instead of reusing one everywhere.

#### Aesthetic guardrails

These separate professional output from generic output:

1. **Palette discipline.** Pick ONE palette per video from the table below, declare it in
   plan.md and in scene.py constants, then never use an off-palette color except
   `WHITE`/`BLACK` neutrals.
2. **Density limit.** Max ~5 visible mobjects on screen at once. Fade out finished ones.
3. **Typography hierarchy.** Titles `font_size=44-52`, body/labels `24-36`, never below 18.
   Use `Text` for words, `MathTex` for math only.
4. **Motion economy.** Default durations: entrances 1-2s, transforms 1-2s, emphasis 0.75s.
   Long slides or spins read as padding.
5. **Camera restraint.** Static frame is fine for most content. Reach for
   `MovingCameraScene` when zooming into detail genuinely helps; reach for
   `ThreeDScene` only when dimensionality is the point.
6. **Highlight language.** Choose consistent semantics: YELLOW = focus, RED = wrong/
   subtracted, GREEN = result/positive. Keep these meanings stable all video.
7. **Layout zones.** Fixed bands, never violated: title along the top (~0.7
   units), captions along the bottom (~0.7 units), content in the middle, side
   panels in their own half. Text never sits on top of the plot. Keep >= 0.4
   units margin from every frame edge and verify each text's bounding box.
   Out of space? Reposition -> scale down -> zoom the camera out. In that order.

##### Palettes (dark background default)

| Name | Background | Primary | Secondary | Accent |
|---|---|---|---|---|
| Classic | `#1C1C1C` | BLUE `#58C4DD` | GREEN `#83C167` | YELLOW `#FFFF00` |
| Warm academic | `#2D2B55` | `#FF6B6B` | `#FFD93D` | `#6BCB77` |
| Neon tech | `#0A0A0A` | `#00F5FF` | `#FF00FF` | `#39FF14` |
| Monochrome | `#16161E` | WHITE | GREY_B | GOLD |

Set background via `config.background_color = "#..."` at top of scene.py.

#### Technique matrix

Map topic type to the Manim toolkit (snippets in manim-api.md):

| Topic type | Key classes/animations |
|---|---|
| Equation solving / algebra steps | `MathTex`, `TransformMatchingTex`, isolate parts with `{{ }}`, recolor terms |
| Functions & graphs | `Axes`, `.plot()`, `Create`, `get_area`, tangent via `TangentLine` + tracker |
| Integrals / area | `axes.get_riemann_rectangles(dx=...)` refinement loop, `get_area`, limit notation |
| Geometry / proofs | `Polygon`, `Angle`, `RightAngle`, `Brace`, `DrawBorderThenFill`, labels |
| Linear algebra | `NumberPlane`, `ApplyMatrix`, `LinearTransformationScene`, determinant shading |
| Probability / data | `BarChart`, `SampleSpace`, `DecimalTable` |
| Algorithms / graphs | `Graph`, vertex recoloring, arrows, step captions |
| Vector fields / ODEs | `ArrowVectorField`, `StreamLines`, `MoveAlongPath` particles |
| 3D geometry / surfaces | `ThreeDScene`, `ThreeDAxes`, `Surface`, `begin_ambient_camera_rotation` |
| Numbers changing live | `ValueTracker` + `always_redraw` + `DecimalNumber` updaters |

#### plan.md template

```markdown
### <Video Title - mirrors the user's requested topic>

#### Overview
- Topic: <core concept>
- Tier: T1 | T2 | T3
- Architecture: single Scene | single MovingCameraScene | multi-class
- Hook: <opening question/mystery>
- Problem statement: <the formal statement, in words + notation, shown early>
- Narrative arc: <2-3 sentences>
- Estimated length: <N seconds/minutes>
- Palette: <name> - bg <hex>, primary <hex>, secondary <hex>, accent <hex>
- Layout zones: <e.g. title top band; plot center; derivation panel left; captions bottom>

#### Act 1: <Act name>            [class Act1]
Purpose: <what this act accomplishes>
Beats:
1. <beat description>          [technique: Write/Create/..., ~Ns]
2. ...
Transition out: <how / camera move>

#### Act 2: ...                   [class Act2 or camera region 2]
...

#### Shared elements
<recurring motifs, e.g. axes persist between acts; yellow = focus everywhere>
```

### reference `skills/oss/manim/references/manim-api.md`
Source: https://github.com/Hmzbo/animation-skills/blob/main/skills/oss/manim/references/manim-api.md

### Manim API Catalog (ManimCE v0.21+)

Curated, battle-tested patterns. Import everything with `from manim import *`.
Verify unfamiliar details against https://docs.manim.community/en/stable/reference.html

#### Scene skeleton

```python
from manim import *

config.background_color = "#1C1C1C"   # palette background

PRIMARY, SECONDARY, ACCENT = BLUE, GREEN, YELLOW

class Act1(Scene):
    def construct(self):
        self.next_section("hook")
        title = Text("The Integral", font_size=48)
        self.play(Write(title), run_time=1.5)
        self.wait(1)
        # every act ends clean:
        self.play(*[FadeOut(m) for m in self.mobjects])
```

`self.next_section("name")` between beats creates chapter markers in the output mp4.
Keep one class per act; 3-10 `self.play` calls per act.

#### Text and math

```python
Text("plain words", font_size=36)                    # UI language
MathTex(r"\int_a^b f(x)\,dx")                        # math (needs LaTeX)
Tex(r"\text{mixed } x^2")                            # LaTeX with text mode
MarkupText('bold <b>word</b>', font_size=30)         # Pango markup
Title("Chapter One", include_underline=False)

### color parts of math: pass pieces as separate args or isolate with {{ }}
eq = MathTex(r"{{x}} + 10 = {{1}}")
eq[0][0].set_color(YELLOW)                            # first isolated piece

### live-updating number
tracker = ValueTracker(1.0)
num = DecimalNumber(1.0, num_decimal_places=2)
num.add_updater(lambda m: m.set_value(tracker.get_value()))
self.add(num)
self.play(tracker.animate.set_value(9.0), run_time=2)  # digits roll
```

Escaping rules for MathTex strings: always raw strings `r"..."; literal brace in LaTeX is
`\\{`. Unicode symbols inside MathTex fail - use LaTeX commands (`\\to`, `\\pi`, `\\leq`).

#### Geometry essentials

```python
Circle(radius=1.5, color=BLUE, stroke_width=4).set_fill(BLUE, opacity=0.3)
Square(side_length=2), Rectangle(width=4, height=2), RoundedRectangle(...)
Polygon([x,y,0], ...), RegularPolygon(n=6), Triangle(), Star(n=5)
Line(LEFT*3, RIGHT*3), DashedLine(...), Arrow(A, B, buff=0.2), DoubleArrow(...)
Dot(point), Ellipse(width=3, height=1.5), Arc(radius=1, start_angle=0, angle=PI/2)
Brace(mobj, DOWN).shift(DOWN*0.2)          # .get_tex("a") / .get_text("area")
SurroundingRectangle(eq, color=YELLOW, buff=0.15)
Cross(bad), Underline(word)
VGroup(circle, square)                      # group + arrange(DOWN, buff=0.5)
```

Boolean ops need skia-pathops (bundled): `Union(a, b)`, `Intersection(a, b)`,
`Difference(a, b)`, `Exclusion(a, b)`.

#### Positioning toolkit

```python
m.next_to(other, RIGHT, buff=0.4); m.to_edge(UP, buff=0.3)
m.move_to(ORIGIN + UP); m.align_to(other, LEFT)
m.shift(RIGHT*2 + UP*0.5); m.scale(0.8); m.rotate(PI/4)
m.scale_to_fit_width(10)                     # cure overflow; frame width ~14.22
m.set_z_index(5)                             # draw order control
frame = config.frame_width                   # ≈ 14.222 units wide, height 8
```

#### Coordinate systems and plotting

```python
axes = Axes(x_range=[-3, 3, 1], y_range=[-2, 2, 1],
            x_length=10, y_length=6,
            axis_config={"include_tip": True, "font_size": 24})
curve = axes.plot(lambda x: x**2 / 2 - 1, color=BLUE)
label = axes.get_graph_label(curve, MathTex("f(x)"), x_val=2)

pt = axes.c2p(1, 2)                          # coords -> scene point
y = axes.p2c(curve.get_end())                # point -> coords

area = axes.get_area(curve, x_range=[0, 2], color=BLUE, opacity=0.4)

rects = axes.get_riemann_rectangles(curve, x_range=[0, 2], dx=0.5,
                                    input_sample_type="left",
                                    stroke_width=0.5, stroke_color=WHITE)

NumberPlane(background_line_style={"stroke_opacity": 0.5})
NumberLine(including_numbers=True), UnitInterval()
PolarPlane(), ComplexPlane()
ImplicitFunction(lambda x, y: x**2 + y**2 - 4, x_range=[-2.5, 2.5])
ParametricFunction(lambda t: np.array([np.cos(t), np.sin(t), 0]), t_range=[0, TAU])

### Riemann refinement loop (the integral classic):
rects = axes.get_riemann_rectangles(curve, x_range=[0, 2], dx=1.0)
for dx in [0.5, 0.25]:
    finer = axes.get_riemann_rectangles(curve, x_range=[0, 2], dx=dx,
                                        input_sample_type="left")
    self.play(Transform(rects, finer)); self.wait(0.8)
```

#### Live values, updaters, dynamic redraws

```python
t = ValueTracker(0)

always_redraw(lambda: TangentLine(curve, alpha=t.get_value(), length=3, color=YELLOW))
dot = always_redraw(lambda: Dot(axes.c2p(t.get_value(),
                       curve.underlying_function(t.get_value()))))
path = TracedPath(dot.get_center, stroke_color=GREEN, stroke_width=3)

secant = Line().add_updater(lambda l: l.put_start_and_end_on(
    axes.c2p(t.get_value(), curve.underlying_function(t.get_value())),
    axes.c2p(t.get_value() + 1, curve.underlying_function(t.get_value() + 1))))

self.play(t.animate.set_value(2), run_time=3)
secant.clear_updaters(); dot.clear_updaters()   # detach before transforming them
```

#### Animation vocabulary (choose deliberately)

Creation: `Create` (geometry/curves), `Write` (text/math), `DrawBorderThenFill`,
`FadeIn(shift=UP*0.5)`, `GrowFromCenter`, `GrowFromEdge(DOWN)`, `SpiralIn`,
`ShowIncreasingSubsets`, `Uncreate`/`FadeOut` for exits.

Emphasis: `Indicate(m, color=YELLOW)`, `Circumscribe(m)`, `FocusOn(point)`,
`Flash(point, line_length=0.4)`, `Wiggle(m)`, `ApplyWave(m)`, `Broadcast(m)`,
`ShowPassingFlash(curve.copy().set_stroke(WHITE, 6), time_width=0.3)`.

Transforms:
- `.animate` sugar: `self.play(sq.animate.scale(2).set_color(RED))`
- `Transform(a, b)` morphs a into b's look; a stays in scene.
- `ReplacementTransform(a, b)` removes a, adds b - use when objects are semantically new.
- `TransformMatchingTex(eq1, eq2)` aligns LaTeX parts; pass `key_map={...}` if matching is off.
- `TransformMatchingShapes(t1, t2)` for Text-to-Text morphs.
- `MoveToTarget`: set `m.generate_target(); m.target.shift(...)` then play.
- `Restore` after `m.save_state()`.
- `FadeTransform(a, b)` crossfades between different structures.

Composition & timing:

```python
self.play(LaggedStart(*[GrowFromEdge(r, DOWN) for r in rects], lag_ratio=0.1))
self.play(AnimationGroup(FadeIn(a), Create(b), lag_ratio=0.5))
self.play(Succession(Indicate(x), Circumscribe(y)))
self.play(Create(curve), run_time=3, rate_func=linear)
self.wait(0.7)
```

Movement & numbers: `MoveAlongPath(dot, path)`, `Rotate(sq, angle=PI/2)`,
`Rotating(cube, axis=UP)`, `ChangeDecimalToValue(num, 42)`, `ChangingDecimal`.

Rate functions worth knowing: `smooth` (default), `linear`, `rush_into`, `rush_from`,
`there_and_back`, `there_and_back_with_pause`, `double_smooth`, custom via
`squish_rate_func(smooth, 0.3, 0.8)`.

#### Scene types and camera

```python
class Lesson(MovingCameraScene):
    def construct(self):
        frame = self.camera.frame
        frame.save_state()

        # build the core visual ONCE - it stays for the whole video
        axes = Axes(...)
        curve = axes.plot(lambda x: x**2 / 4, color=BLUE)
        self.play(Create(axes), Create(curve))

        # region A: main plot
        self.play(frame.animate.move_to(axes.c2p(0, 1)).set(width=12))
        ...beats on the curve...

        # region B: pan aside to a derivation zone, work, clean up
        work = MathTex("m = \\frac{dy}{dx}").move_to(axes.c2p(6, 1))
        self.play(frame.animate.move_to(work).set(width=9))
        self.play(Write(work))
        self.play(FadeOut(work))

        # back home - curve still there, no rebuild
        self.play(Restore(frame))
        ...continue on the same objects, e.g. overlay f'...
```

MovingCameraScene rules - the frame is a mobject; its CENTER defines the view:

- Frame facts (defaults): width 14.22 (X: center +/- 7.11), height 8.0
  (Y: center +/- 4). 16:9 is ENFORCED - width and height are linked
  (`height = width * 9/16`), so changing one moves the other. Keep the defaults
  unless the user asks for a different aspect ratio, and always compute with
  the runtime `frame.width` / `frame.height`.
- Visible bounds at any moment: `center.x +/- width/2`, `center.y +/- height/2`.
- Pan to a blank region by shifting the center exactly one frame dimension:
  `frame.animate.shift(frame.width * RIGHT)` (or `* LEFT`, `frame.height * UP/DOWN`).
  A shorter shift leaves old content visible - compute destination bounds
  (`center +/- width/2, height/2`) before placing anything there.
- `scale(k)` scales BOTH dimensions. Two regions one frame-width apart:
  `frame.animate.scale(2)` then `shift((frame.width / 2) * LEFT)`;
  `move_to(midpoint)` is the robust general form.
- Zoom to detail: `move_to(point).set(width=5)`; `save_state()` early,
  `Restore(self.camera.frame)` to return home.
- Declutter continuously: FadeOut whatever the current region no longer needs.
- Runnable versions of every pattern: `examples/camera_basics.py`.

- `MovingCameraScene` - region panning, zoom-to-detail, zoom-out-to-fit; ideal
  when multiple beats share one core visual.
- `ZoomedScene` - picture-in-picture magnifier inset.
- `ThreeDScene` - see below.
- `VectorScene` / `LinearTransformationScene(apply_method_config=...)` - linear algebra epics;
  call `self.setup()` first, use `self.add_vector(...)`, `self.apply_matrix(matrix)`.
- Plain `Scene` covers everything else.

#### 3D

```python
class Act3D(ThreeDScene):
    def construct(self):
        self.set_camera_orientation(phi=75 * DEGREES, theta=-45 * DEGREES)
        axes = ThreeDAxes()
        surface = Surface(
            lambda u, v: axes.c2p(u, v, np.sin(u) * np.cos(v)),
            u_range=[-3, 3], v_range=[-3, 3],
            fill_opacity=0.7, checkerboard_colors=[BLUE_D, BLUE_E])
        self.begin_ambient_camera_rotation(rate=0.12)
        self.play(Create(axes), run_time=1)
        self.play(Create(surface), run_time=2)
        self.stop_ambient_camera_rotation()
        self.move_camera(phi=60 * DEGREES, theta=30 * DEGREES)
```

Also: `Cube`, `Sphere`, `Cylinder`, `Cone`, `Torus`, `Dot3D`, `Arrow3D`, `Line3D`,
`Polyhedron`. Keep 3D acts short; renders are much slower than 2D.

Fixed-in-frame text (equations/captions in 3D scenes):

```python
eq = MathTex(r"\nabla f = \lambda \nabla g")
self.add_fixed_in_frame_mobjects(eq)   # screen-aligned, ignores camera
eq.to_edge(DOWN, buff=0.4)
```

- ANY mobject that appears as a TRANSFORM TARGET (`ReplacementTransform`,
  `TransformMatchingTex`, `Transform(...)` second argument) must ALSO be
  registered fixed-in-frame, or it renders tilted in world space.
- Safest pattern for 3D text changes: `FadeOut(old)` -> register new -> `FadeIn(new)`.
  Avoid transforming fixed-in-frame mobjects when a fade would do.

#### Graphs, tables, data

```python
g = Graph(["A", "B", "C"], [("A", "B"), ("B", "C")], layout="spring", labels=True)
g["A"].set_color(YELLOW)                          # recolor vertex in place

chart = BarChart(values=[3, 7, 4], bar_names=["a", "b", "c"], y_range=[0, 8, 2])
table = MathTable([["x", "x^2"], ["1", "1"], ["2", "4"]], include_outer_lines=True)

field = ArrowVectorField(lambda p: np.array([-p[1], p[0], 0]), x_range=[-3, 3], y_range=[-3, 3])
streams = StreamLines(lambda p: np.array([-p[1], p[0], 0]), x_range=[-3, 3])
stream_anim = field  # use Create(field) or self.play(Create(streams), run_time=3)
```

Code display: `Code(code="print('hi')", language="python", background="window")`
(v0.19+ interface).

#### Sections API recap

```python
def construct(self):
    self.next_section("hook")          # chapter marker; name shows in players
    ...beats...
    self.next_section("build")
    ...beats...
```

One rendered class = one mp4 with chapters = the deliverable. This is why the default
architecture avoids stitching entirely.

### reference `skills/oss/manim/references/troubleshooting.md`
Source: https://github.com/Hmzbo/animation-skills/blob/main/skills/oss/manim/references/troubleshooting.md

### Troubleshooting and Pitfalls

Read when a render fails or before writing tricky scenes. Ordered by frequency.

#### LaTeX / MathTex failures

| Symptom | Cause | Fix |
|---|---|---|
| `latex ... returned non-zero exit` on render | Missing LaTeX install OR bad TeX string | Check preflight output; if no LaTeX, switch visuals to `Text()`/geometry and inform user |
| Compile error with `{` `}` in string | Braces are TeX grouping | Escape literal braces as `\{ \}`; raw-string it: `MathTex(r"\{x\}")` |
| Unicode char error (`→`, `π`, `≤`) | MathTex is pure LaTeX | Use commands: `\to`, `\pi`, `\leq`; or use `Text()` for that fragment |
| Wrong colors via `t2c` on transformed eq | substring indices shift after transform | Isolate pieces with `{{ }}` syntax instead; re-isolate per equation version |

Raw strings always: `r"\frac{a}{b}"`, never plain strings with backslashes.

#### Tex vs Text constructor arguments

| Symptom | Fix |
|---|---|
| `Mobject.__init__() got an unexpected keyword argument 'slant'` (or `weight`) | `slant`/`weight`/`gradient` are Pango `Text`-only. `Tex`/`MathTex` reject them. Use `Text(..., slant=ITALIC)` or LaTeX italics `r"\textit{...}"` |

#### Layout problems

| Symptom | Fix |
|---|---|
| Mobjects cut off at edges | Frame is ~14.22 x 8 units. `.scale_to_fit_width(12)` groups; reduce `font_size`; shrink axes `x_length/y_length` |
| Text overlapping the plot or other text | Use fixed zones: title band top, caption band bottom, side panels for derivations. Text NEVER floats over content. After positioning, check the bounding box: `m.get_critical_point(DR)[1] > -config.frame_height/2 + 0.4` |
| Scene too full at the payoff (accumulated labels, equations) | Fade out finished mobjects when their beat ends; zoom out via `self.camera.frame.animate.set(width=...)` (MovingCameraScene); or scale the group down |
| Overlaps | `.arrange(DOWN, buff=0.4)` VGroups; `.next_to(..., buff=0.3)`; verify visually in the draft pass |
| Label far from its object | Chain positioning off the object: `label.next_to(curve, UP)`, not absolute coords |
| New mobject invisible | Forgot `self.add(m)` / never played an entrance animation |

**Mandatory frame inspection** (part of the Phase 3 draft review, not optional):
after a clean draft render, extract frames at start/middle/end of each scene plus
every beat where text or objects enter:

```bash
ffmpeg -y -ss <seconds> -i media/videos/<qual>/<Scene>.mp4 -frames:v 1 frame.png
```

Then LOOK at each frame: edge cut-offs, overlaps, stale leftovers, contrast.
Fix at `-ql` and re-render before any `-qh` render. Delete review frames before
delivery.

#### ThreeDScene: fixed-in-frame text

| Symptom | Fix |
|---|---|
| Equation/caption appears tilted or floating in 3D space | It was never registered: call `self.add_fixed_in_frame_mobjects(m)` at creation |
| Transform target renders in world space / ghost duplicates appear | Transform TARGETS must also be registered fixed-in-frame. Prefer `FadeOut(old)` + register + `FadeIn(new)` over transforming fixed-in-frame mobjects |

#### Camera and placement math

| Symptom | Fix |
|---|---|
| Old scene content still visible after a camera pan; new text collides with it | The pan was shorter than one frame dimension. Shift by `frame.width` / `frame.height` (defaults: 14.22 x 8.0, 16:9 enforced - the two are linked), or compute destination bounds (`center +/- width/2, height/2`) and fade leftovers before placing anything |
| Dashed legs / braces / construction floats off the object it annotates | Points were eyeballed. Derive them parametrically from the object: `pa = start + t*(end-start)`, `corner = [pb[0], pa[1], 0]` - see `examples/canvas_math.py::RiseRunOnLine` |
| Zoomed view cuts off previously placed text | `scale(k)` enlarges the view but the center stayed put; recenter with `move_to(midpoint)` or `shift((frame.width/2) * -direction)` after a full-width pan + `scale(2)` |

#### Animation logic

| Symptom | Fix |
|---|---|
| `.animate` change not visible | Mobject was not added to scene first, or an updater overwrites it every frame - call `clear_updaters()` |
| Updater keeps mutating during later plays | Detach: `m.clear_updaters()`. For `always_redraw`, swap to a frozen copy before transforming it |
| `Transform` leaves stale ghost / weird morph | Structurally different objects: use `ReplacementTransform`, or `TransformMatchingShapes` for text |
| Equation transform scrambles terms | Hint matches: `TransformMatchingTex(old, new, key_map={"x": "y"})`; isolate with `{{ }}` |
| Scene ends mid-motion | End every act settled: finish plays, add closing `self.wait(0.5)` before the final FadeOut |

#### Rendering and environment (uv-based)

| Symptom | Fix |
|---|---|
| First render hangs minutes | Normal: uv is downloading manim + managed Python into cache. Use generous timeouts; subsequent runs are fast |
| `uv: command not found` | Install uv, do NOT fall back to pip. Windows: `powershell -c "irm https://astral.sh/uv/install.ps1 \| iex"`; POSIX: `curl -LsSf https://astral.sh/uv/install.sh \| sh` |
| Render slow at `-qh` on 3D acts | Expected. Draft everything at `-ql`; keep 3D surfaces coarse (`resolution_factor`), shorten ambient rotations |
| Output path confusion | Always run manim from the project dir; output lands in `./media/videos/<script>/<quality>/<Class>.mp4` |
| PowerShell quoting | Wrap paths with spaces in double quotes; prefer single-line commands over backtick continuations |
| Wrong scene rendered | Class name typo, or stale `media` from an older edit - delete `media/videos/<quality>/` for that class and re-render |

#### Stitching failures

| Symptom | Fix |
|---|---|
| ffmpeg missing | stitch.py auto-falls back to pyav via `uv run --with av`; ensure invocation includes `--with av` |
| Dimension mismatch error while stitching | Clips were rendered at different qualities - re-render ALL clips with the same flag before stitching |
| Concatenated video glitches at cuts | Re-run stitch.py letting pyav re-encode instead of stream-copy |

#### Debugging workflow

1. Reproduce at `-ql` with only the failing class name.
2. Read the LAST traceback line first; map to tables above.
3. If a visual looks wrong but renders fine, extract a frame to inspect:
   `uv run --with av python -c "import av;c=av.open('clip.mp4');f=next(c.decode(video=0)) if False else None"` -
   or simply re-render the single suspicious beat as its own mini scene.
4. After 2 failed fix attempts, stop and report the blocker to the user honestly.
