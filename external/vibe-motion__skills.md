# External skill bundle · vibe-motion/skills

| | |
|---|---|
| Source | https://github.com/vibe-motion/skills (branch `main`) |
| Licence | None found (no LICENSE file; some preview media CC BY-NC 4.0; printed-curtain engine CC BY-SA 4.0) |
| Copyright | — |
| Fetched | 2026-12-26 (shallow clone) |
| Pipeline step | Motion (procedural render recipes) |
| Mode | link-only (summary in our own words) |

> **Precedence:** `STYLE_MONO_V2.md`, `TASTE.md`, `CHANNEL.md` and Hossein's rules always override anything below. Use this for technique, process, QA and code — never to change the look (strictly 2D paper/ink, ONE accent, no 3D/shaders/glow, Persian RTL, voice-first audio, real licensed music only, thumbnail §0.6).

**Link-only — no repo licence, so no text is copied.** The README also says the project is no longer maintained (moved to motionface.cc). Summary in our own words:

A collection of single-effect render recipes (mostly Remotion, p5.js, Three.js or cloned helper repos rendered headlessly). Relevant to a strictly-2D editorial channel:

- [`disney-animation-rule-skill`](https://github.com/vibe-motion/skills/tree/main/disney-animation-rule-skill) — turns Disney's 12 principles into concrete engineering rules for procedural animation (anticipation, follow-through, squash, arcs, timing). Good as a QA checklist next to iart `animation-principles`.
- [`ruler-progress-render`](https://github.com/vibe-motion/skills/tree/main/ruler-progress-render) — a ruler/progress-bar animation; idea source for 2D progress or timeline objects.
- [`remotion-candlestick`](https://github.com/vibe-motion/skills/tree/main/remotion-candlestick) — animated candlestick/finance chart in Remotion; idea source for market-data beats (restyle in ink + one accent).
- [`light-spotlight-render`](https://github.com/vibe-motion/skills/tree/main/light-spotlight-render) — swinging-spotlight text reveal; glow look is banned for us, only the reveal timing idea is usable.
- [`pixel2motion`](https://github.com/vibe-motion/skills/tree/main/pixel2motion) — raster logo → clean SVG with an edge-smoothness gate; useful when a real logo only exists as PNG (the logo stays the real one).
- Off-style (3D/glow, do not use for the look): `3d-chladni-render`, `threejs-earth-render`, `remotion-3d-ticker`, `perspective-illusion`, `fisheye-motion`, `procedural-fish-render`, `printed-curtain-render`, `colorize`, `brand-launch-video-star`, `claude-typer`, `remotion-vinyl-player`, `wechat-2d-render`.

Read the originals locally after `tools/fetch_external_skills.sh` at `external/_cache/vibe-motion__skills/`.
