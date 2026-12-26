# External skill bundle · Darkshanu/motion-graphics-skills

| | |
|---|---|
| Source | https://github.com/Darkshanu/motion-graphics-skills (branch `main`) |
| Licence | MIT |
| Copyright | Copyright (c) 2026 Darkshanu |
| Fetched | 2026-12-26 (shallow clone) |
| Pipeline step | Motion (storyboard, kinetic typography, spring physics, Lottie, broadcast export QA) |
| Mode | vendored text, unmodified, under the licence above |

> **Precedence:** `STYLE_MONO_V2.md`, `TASTE.md`, `CHANNEL.md` and Hossein's rules always override anything below. Use this for technique, process, QA and code — never to change the look (strictly 2D paper/ink, ONE accent, no 3D/shaders/glow, Persian RTL, voice-first audio, real licensed music only, thumbnail §0.6).

> **Note:** shader-procedural-bg deliberately NOT included (shader backdrops banned by STYLE_MONO_V2.md). The SKILL.md files are thin wrappers over the repo's Python CLI (cli.py / src/); the README documents the commands.

## Contents

- `skills/storyboard-timeline-director` — https://github.com/Darkshanu/motion-graphics-skills/tree/main/skills/storyboard-timeline-director
- `skills/kinetic-typography` — https://github.com/Darkshanu/motion-graphics-skills/tree/main/skills/kinetic-typography
- `skills/physics-spring-choreography` — https://github.com/Darkshanu/motion-graphics-skills/tree/main/skills/physics-spring-choreography
- `skills/svg-lottie-morph` — https://github.com/Darkshanu/motion-graphics-skills/tree/main/skills/svg-lottie-morph
- `skills/broadcast-export-qa` — https://github.com/Darkshanu/motion-graphics-skills/tree/main/skills/broadcast-export-qa
- `README.md` — https://github.com/Darkshanu/motion-graphics-skills/blob/main/README.md


---

## FILE `README.md`
Source: https://github.com/Darkshanu/motion-graphics-skills/blob/main/README.md

### motion-graphics-skills

[![CI](https://github.com/Darkshanu/motion-graphics-skills/actions/workflows/ci.yml/badge.svg)](https://github.com/Darkshanu/motion-graphics-skills/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-3776AB.svg)](https://www.python.org/)
[![MCP Compatible](https://img.shields.io/badge/MCP-2024--11--05-10b981.svg)](https://modelcontextprotocol.io/)
[![Agent Skills](https://img.shields.io/badge/Agent_Skills-6_SKILL.md-8b5cf6.svg)](skills/)

Open-standard **Motion Graphics Agent Skills (`SKILL.md`)** + zero-dependency **Physics, Lottie JSON, Kinetic SVG, GLSL Shader & Storyboard MCP Server** — built for **Claude Code**, **Cursor**, **Gemini CLI**, and **Antigravity**.

> **Zero `npm` bloat. Zero paid SaaS keys. Zero guessed keyframes.**  
> Most AI motion packs only ship vague prompt text. `motion-graphics-skills` pairs **6 domain-expert `SKILL.md` skills** with a **deterministic Python 3.9+ compiler** that solves real RK4 spring differential equations, outputs valid Bodymovin `v5.9.0` Lottie JSON, compiles 60fps CSS-animated SVGs, generates GLSL ES 3.00 WebGL2 shaders, and snaps multi-scene storyboards to exact musical BPM.

---

#### Why This Beats Prompt-Only & Heavy Motion Tools

| Capability | Typical Prompt Packs | Heavy Video Frameworks | `motion-graphics-skills` |
|---|---|---|---|
| **Open-Standard `SKILL.md`** | Static text only | None | **6 cross-agent `SKILL.md` workflows** |
| **Spring & Easing Curves** | LLM guesses random numbers | Runtime-locked | **Exact RK4 ODE + Newton-Raphson Bezier solver** |
| **Framework Exports** | Manual rewrite | Single framework | **CSS `linear()`, Framer Motion, Remotion & GSAP** |
| **Vector Assets** | Often broken JSON | Requires AE/Bodymovin | **Valid Bodymovin `v5.9.0` Lottie JSON + 60fps SVG** |
| **GPU Backdrops** | None | Heavy WebGL deps | **Pure GLSL ES 3.00 + standalone WebGL2 HTML** |
| **Dependencies & Setup** | Manual | 500MB+ `node_modules` | **0 pip dependencies · 1-line install** |

---

#### Included Agent Skills & MCP Compiler Tools

| Skill | Purpose | Bundled MCP Tool(s) |
|---|---|---|
| [`kinetic-typography`](skills/kinetic-typography/SKILL.md) | Beat-synced title reveals, hook-first Reels/Shorts pacing & accessible 60fps SVGs | `generate_kinetic_typography_svg` |
| [`physics-spring-choreography`](skills/physics-spring-choreography/SKILL.md) | Exact RK4 damped spring physics & cubic-bezier frame sampling | `solve_spring_physics`, `compile_cubic_bezier_frames` |
| [`svg-lottie-morph`](skills/svg-lottie-morph/SKILL.md) | Procedural Bodymovin `v5.9.0` Lottie JSON with bezier tangents & trim paths | `compile_lottie_json` |
| [`shader-procedural-bg`](skills/shader-procedural-bg/SKILL.md) | GLSL ES 3.00 fragment shaders + WebGL2 previews (`aurora-mesh`, `cyber-grid`, `liquid-chrome`, `noir-grain`) | `compile_shader_backdrop` |
| [`storyboard-timeline-director`](skills/storyboard-timeline-director/SKILL.md) | BPM-locked scene graphs (`9:16`, `16:9`, `1:1`, `4:5`) with frame ranges & camera moves | `build_motion_storyboard` |
| [`broadcast-export-qa`](skills/broadcast-export-qa/SKILL.md) | FFmpeg H.264/VP9-alpha/ProRes-4444/GIF-palettegen pipelines & `prefers-reduced-motion` QA | `generate_ffmpeg_render_plan` |

---

#### 1-Line Install (Skills + Local MCP Compiler)

Installs all 6 `SKILL.md` packages into `~/.claude/skills`, `~/.cursor/skills`, `~/.gemini/skills`, and `~/.gemini/antigravity/skills`, and stages the zero-dependency MCP server in `~/.motion-graphics-skills`:

##### macOS / Linux
```bash
curl -fsSL https://raw.githubusercontent.com/Darkshanu/motion-graphics-skills/main/install.sh | bash
```

##### Windows (PowerShell)
```powershell
irm https://raw.githubusercontent.com/Darkshanu/motion-graphics-skills/main/install.ps1 | iex
```

---

#### MCP JSON Config Examples

Add `motion-graphics-skills` to your agent's MCP config (replace `/ABS/PATH/TO/motion-graphics-skills` with `~/.motion-graphics-skills` or your clone path):

##### Claude Code (`.mcp.json` or CLI)
```bash
claude mcp add motion-graphics-skills -- python /ABS/PATH/TO/motion-graphics-skills/cli.py --mcp
```
```json
{
  "mcpServers": {
    "motion-graphics-skills": {
      "command": "python",
      "args": ["/ABS/PATH/TO/motion-graphics-skills/cli.py", "--mcp"]
    }
  }
}
```

##### Cursor (`.cursor/mcp.json`) & Antigravity (`~/.gemini/antigravity/mcp_config.json`)
```json
{
  "mcpServers": {
    "motion-graphics-skills": {
      "command": "python",
      "args": ["/ABS/PATH/TO/motion-graphics-skills/cli.py", "--mcp"]
    }
  }
}
```

---

#### Direct CLI Usage & Demo Outputs

```bash
### 1. Solve exact RK4 spring physics -> CSS linear(), Framer Motion, Remotion & GSAP
python cli.py spring --stiffness 220 --damping 16 --mass 1.0 --fps 60

### 2. Sample a cubic-bezier easing curve with ASCII sparkline
python cli.py bezier 0.16 1 0.3 1 --frames 24

### 3. Compile a beat-synced 60fps Kinetic Typography SVG
python cli.py kinetic-svg "ZERO CONFIG." "RK4 PHYSICS." "SHIP MOTION." \
  --theme cyber-dark --style slam-reveal --bpm 128 --out title.svg

### 4. Generate a valid Bodymovin v5.9.0 Lottie JSON asset
python cli.py lottie --preset loading-orbit --primary "#6366f1" --accent "#22d3ee" --out loader.json

### 5. Generate a GLSL ES 3.00 fragment shader + standalone WebGL2 HTML backdrop
python cli.py shader --preset aurora-mesh --primary "#6366f1" --secondary "#ec4899" --html-out backdrop.html

### 6. Build a BPM-snapped multi-scene storyboard (9:16, 16:9, 1:1, 4:5)
python cli.py storyboard "Launch Reel" "Hook: Stop Guessing Keyframes" "Proof: Real RK4 Physics" "CTA: Star Repo" --bpm 128 --aspect 9:16

### 7. Get broadcast FFmpeg commands (mp4-hq, webm-alpha, prores-alpha, gif-hd)
python cli.py ffmpeg-plan --preset gif-hd --fps 30 --width 800 --height 450
```

<details>
<summary>Sample JSON output from <code>python cli.py spring --stiffness 220 --damping 16</code></summary>

```json
{
  "damping_ratio": 0.5394,
  "regime": "underdamped",
  "settling_frames": 63,
  "duration_s": 1.05,
  "duration_ms": 1050,
  "overshoot_percent": 13.4,
  "exports": {
    "css_linear": "linear(0, 0.04191, 0.1456, 0.2899, 0.4533, ... 1)",
    "framer_motion": {
      "type": "spring",
      "stiffness": 220.0,
      "damping": 16.0,
      "mass": 1.0,
      "velocity": 0.0
    }
  }
}
```

</details>

---

#### Example Workflows & Tests

See [`examples/`](examples/README.md) for runnable pipelines:
- [`examples/build_launch_reel.py`](examples/build_launch_reel.py) — Compiles a full launch kit (`kinetic_title.svg`, `loading_orbit.lottie.json`, `aurora_backdrop.html`, `storyboard.json`)
- [`examples/mcp_stdio_smoke.py`](examples/mcp_stdio_smoke.py) — Verifies MCP `stdio` handshake & all 7 tools

```bash
python -m unittest discover -s tests -v
python examples/mcp_stdio_smoke.py
python examples/build_launch_reel.py --summary-only
```

#### License

MIT License — see [LICENSE](LICENSE).

---

## SKILL `skills/storyboard-timeline-director`
Source: https://github.com/Darkshanu/motion-graphics-skills/blob/main/skills/storyboard-timeline-director/SKILL.md

---
name: storyboard-timeline-director
description: Convert product scripts into BPM-snapped, frame-accurate multi-scene motion storyboards with camera moves, stagger timings, and aspect-ratio framing (9:16, 16:9, 1:1, 4:5). Use when planning launch videos, Reels, or motion reels.
---

### Storyboard & Timeline Director Skill

Use this skill to architect full multi-scene motion graphics sequences before writing animation code or rendering frames.

#### Workflow
1. **Break the narrative into beat-locked scenes:**
   - Hook (`0–3s`): Pattern interrupt + bold kinetic statement
   - Proof / UI Demo: Tight `push-in` or `orbital-tilt` showcase
   - Payoff / CTA: High-contrast lockup
2. **Compile frame-accurate storyboard:**
   - Call `build_motion_storyboard` via MCP, or run:
     ```bash
     python cli.py storyboard "Launch Reel" "Hook: Ship 10x Faster" "Engine: Pure RK4 Physics" "CTA: Star on GitHub" --bpm 128 --aspect 9:16 --fps 60
     ```
3. **Chain with downstream skills:** Feed each scene's `stagger_step_ms` and `start_frame`/`end_frame` into `kinetic-typography`, `physics-spring-choreography`, and `broadcast-export-qa`.

---

## SKILL `skills/kinetic-typography`
Source: https://github.com/Darkshanu/motion-graphics-skills/blob/main/skills/kinetic-typography/SKILL.md

---
name: kinetic-typography
description: Design and compile beat-synced kinetic typography sequences, hook-first title reveals, and self-contained 60fps animated SVGs with accessibility fallbacks. Use when creating promo titles, Reels/Shorts captions, hero headlines, or animated SVG text.
---

### Kinetic Typography Skill

Use this skill whenever the user wants punchy, broadcast-grade kinetic text animations for product launches, Reels/Shorts (`9:16`), or hero sections (`16:9`).

#### Workflow
1. **Determine rhythm & pacing:**
   - Extract 2–5 short, high-contrast lines (3–5 words max per line).
   - Pick a BPM (`110–140` for high-energy launches, `85–105` for editorial/luxury) and choose a style: `slam-reveal`, `wave-stagger`, `blur-focus`, or `type-wipe`.
2. **Compile deterministic 60fps animated SVG:**
   - Call the `generate_kinetic_typography_svg` MCP tool, or run:
     ```bash
     python cli.py kinetic-svg "ZERO CONFIG." "PURE PHYSICS." "SHIP FASTER." --theme cyber-dark --style slam-reveal --bpm 128 --out title.svg
     ```
3. **Verify motion craft & accessibility:**
   - Ensure the final punchline uses the high-contrast accent color.
   - Preserve `@media (prefers-reduced-motion: reduce)` so static readers still see crisp, readable typography.

---

## SKILL `skills/physics-spring-choreography`
Source: https://github.com/Darkshanu/motion-graphics-skills/blob/main/skills/physics-spring-choreography/SKILL.md

---
name: physics-spring-choreography
description: Compute exact RK4 damped spring physics and cubic-bezier easing curves, exporting CSS linear(), Framer Motion, Remotion, and GSAP parameters. Use instead of guessing easing numbers or animation durations.
---

### Physics Spring Choreography Skill

Never guess arbitrary `cubic-bezier` or spring duration numbers. Always solve real damped harmonic motion (`stiffness`, `damping`, `mass`) first.

#### Workflow
1. **Solve exact spring curve:**
   - Call `solve_spring_physics` via MCP, or run:
     ```bash
     python cli.py spring --stiffness 220 --damping 18 --mass 1.0 --fps 60
     ```
   - Inspect `damping_ratio` (`< 1` = snappy overshoot, `~1` = critically damped), `overshoot_percent`, and `duration_ms`.
2. **Sample cubic-bezier curves when strict duration is required:**
   - Call `compile_cubic_bezier_frames` via MCP, or run:
     ```bash
     python cli.py bezier 0.16 1 0.3 1 --frames 30
     ```
3. **Apply exported framework configs directly:**
   - Use `exports.css_linear` for zero-JS CSS transitions, `exports.framer_motion` for React UI, `exports.remotion` for React video, and `exports.gsap` for timeline choreography.

---

## SKILL `skills/svg-lottie-morph`
Source: https://github.com/Darkshanu/motion-graphics-skills/blob/main/skills/svg-lottie-morph/SKILL.md

---
name: svg-lottie-morph
description: Compile valid Bodymovin v5.9.0 Lottie JSON animations with bezier keyframe tangents and trim-path strokes for web, iOS, Android, and Remotion. Use when generating lightweight vector motion assets.
---

### SVG & Lottie Morph Skill

Use this skill to generate deterministic, lightweight Bodymovin `v5.9.0` Lottie JSON animations without external After Effects plugins.

#### Workflow
1. **Choose a vector motion primitive:**
   - `scale-pop` — Elastic badge pop + accent burst ring
   - `slide-up-fade` — Masked card entrance
   - `pulse-ring` — Concentric radar/sonar status rings
   - `kinetic-badge` — Continuous orbital geometric emblem
   - `loading-orbit` — Dual counter-rotating trim-path (`tm`) arcs
2. **Compile valid Lottie JSON:**
   - Call `compile_lottie_json` via MCP, or run:
     ```bash
     python cli.py lottie --preset loading-orbit --primary "#6366f1" --accent "#22d3ee" --fps 60 --duration 1.5 --out loader.json
     ```
3. **Validate structure:** Verify `v == "5.9.0"`, matching `fr`, `ip`/`op` frame bounds, and `layers` before embedding in `lottie-web` or React.

---

## SKILL `skills/broadcast-export-qa`
Source: https://github.com/Darkshanu/motion-graphics-skills/blob/main/skills/broadcast-export-qa/SKILL.md

---
name: broadcast-export-qa
description: Generate deterministic FFmpeg render commands for 60fps H.264 MP4, transparent WebM VP9 alpha, ProRes 4444 alpha, and palettegen HD GIFs, alongside WCAG motion-safety QA. Use when exporting or optimizing rendered motion assets.
---

### Broadcast Export & Motion QA Skill

Use this skill when converting rendered image sequences or animations into social, web, or broadcast-ready deliverables.

#### Workflow
1. **Generate the exact FFmpeg pipeline:**
   - Call `generate_ffmpeg_render_plan` via MCP, or run:
     ```bash
     python cli.py ffmpeg-plan --preset mp4-hq --fps 60 --width 1080 --height 1920
     python cli.py ffmpeg-plan --preset gif-hd --fps 30 --width 800 --height 450
     ```
2. **Choose the right delivery codec:**
   - `mp4-hq`: H.264 `yuv420p` + `+faststart` for X, YouTube Shorts, Instagram Reels, and browsers.
   - `webm-alpha`: Transparent VP9 (`yuva420p`) for web overlays.
   - `prores-alpha`: ProRes 4444 (`yuva444p10le`) for NLE compositing (Premiere/Resolve/Final Cut).
   - `gif-hd`: 2-pass `palettegen` + `paletteuse` with Sierra dithering for crisp GitHub README demos.
3. **Run Motion QA:** Verify `60fps` pacing, no clipped text outside safe margins, and `prefers-reduced-motion` fallbacks on all web exports.
