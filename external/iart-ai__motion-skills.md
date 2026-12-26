# External skill bundle · iart-ai/motion-skills

| | |
|---|---|
| Source | https://github.com/iart-ai/motion-skills (branch `master`) |
| Licence | MIT |
| Copyright | Copyright (c) 2026 iart.ai |
| Fetched | 2026-12-26 (shallow clone) |
| Pipeline step | Motion (art direction, easing, Remotion, charts, infographics, lower thirds, b-roll) |
| Mode | vendored text, unmodified, under the licence above |

> **Precedence:** `STYLE_MONO_V2.md`, `TASTE.md`, `CHANNEL.md` and Hossein's rules always override anything below. Use this for technique, process, QA and code — never to change the look (strictly 2D paper/ink, ONE accent, no 3D/shaders/glow, Persian RTL, voice-first audio, real licensed music only, thumbnail §0.6).

## Contents

- `skills/motion-art-direction` — https://github.com/iart-ai/motion-skills/tree/master/skills/motion-art-direction
- `skills/animation-principles` — https://github.com/iart-ai/motion-skills/tree/master/skills/animation-principles
- `skills/remotion-video` — https://github.com/iart-ai/motion-skills/tree/master/skills/remotion-video
- `skills/chart-animation` — https://github.com/iart-ai/motion-skills/tree/master/skills/chart-animation
- `skills/animated-infographic` — https://github.com/iart-ai/motion-skills/tree/master/skills/animated-infographic
- `skills/explainer-video` — https://github.com/iart-ai/motion-skills/tree/master/skills/explainer-video
- `skills/javascript-animation` — https://github.com/iart-ai/motion-skills/tree/master/skills/javascript-animation
- `skills/lower-thirds` — https://github.com/iart-ai/motion-skills/tree/master/skills/lower-thirds
- `skills/talking-head-b-roll` — https://github.com/iart-ai/motion-skills/tree/master/skills/talking-head-b-roll


---

## SKILL `skills/motion-art-direction`
Source: https://github.com/iart-ai/motion-skills/blob/master/skills/motion-art-direction/SKILL.md

---
name: motion-art-direction
description: This skill should be used when the user asks to "direct a motion graphics video", "do creative/art direction for a video", "define a motion language", "set the tone and pacing", "make the animation feel consistent", "decide what to animate (and what not to)", "turn a brief/brand into motion choices", or needs the senior creative judgment that sits above specific techniques (gsap/lottie/shader). Covers motion language, tone & energy, pacing/rhythm, motion hierarchy, restraint, and cross-shot consistency.
version: 0.1.0
---

### Motion Direction

Make the creative decisions for a motion piece before anyone animates a frame. Direction is the judgment layer: it turns a brief and a brand into a small, repeatable set of motion rules — one easing vocabulary, one timing scale, one transition family — so every shot feels like it came from the same hand. Good direction is mostly subtraction: deciding what NOT to move.

#### When to use

- Starting any piece — explainer, launch film, UI demo, data story, loop — and the look/feel isn't decided yet.
- Animation feels "busy", "cheap", or "inconsistent" and the cause is decisions, not craft.
- Orchestrating other skills (gsap/lottie/shader/three.js): direction sets the rules they execute.
- Translating a brand or brief into directable, written choices a team (or an agent) can follow.

#### The one rule

**Define the motion language first, then animate to it.** A motion language is a short spec — pick *one* of each: easing family, base timing unit, transition family, stagger rhythm, motion intensity. Everything in the piece obeys it. Consistency reads as confidence; variety reads as noise. When in doubt, reuse, don't invent.

#### Direction workflow

| Step | Decision | Output |
|---|---|---|
| 1. Brief | Audience, one message, platform, duration, mood (3 adjectives) | One-line creative intent |
| 2. Tone & energy | Where it sits on calm↔kinetic and soft↔sharp | A point on the matrix below |
| 3. Motion language | Lock the spec table | The motion-language spec (filled) |
| 4. Hierarchy | Rank what moves: hero / support / texture | Motion hierarchy list |
| 5. Restraint pass | Cut motion that doesn't carry meaning | List of what stays static |
| 6. Shot direction | Note intent per shot, not keyframes | Direction notes (see template) |
| 7. Consistency check | Audit against the spec | Pass/fail per shot |

#### Tone & energy matrix

Place the piece on two axes; the cell dictates the motion language defaults.

| | Soft (organic, eased) | Sharp (precise, snappy) |
|---|---|---|
| **Calm** | Luxury, wellness, editorial — slow, long eases, generous holds, minimal stagger | Premium tech, fintech — deliberate, clean linear-ish moves, tight but unhurried |
| **Kinetic** | Playful, lifestyle, kids — bouncy/overshoot, springy, loose timing | Sports, hype, gaming — fast cuts, hard snaps, aggressive overshoot on beats |

Pick one cell and commit. Mixing cells within a piece is the most common cause of "inconsistent" motion.

#### Motion personality (named presets)

The tone matrix tells you *where* the piece sits; a **motion personality** is the named, numeric preset you hand to whoever animates. Pick ONE per project and apply it everywhere. This is shared vocabulary — other skills (e.g. `gsap-web`, `micro-interaction`, the video packs) can just say "use the Premium personality."

| Personality | Duration | Signature easing | Overshoot | Reads as |
|---|---|---|---|---|
| **Playful** | 150–300ms | `ease-out-back` / `cubic-bezier(0.34,1.56,0.64,1)` | 10–20% | fun, bouncy, whimsical |
| **Premium** | 350–600ms | `cubic-bezier(0.4,0,0.2,1)` | 0% | elegant, minimal, luxury |
| **Corporate** | 200–400ms | `cubic-bezier(0.2,0,0,1)` | 0–3% | clean, professional, trustworthy |
| **Energetic** | 100–250ms | `ease-out-expo` | 15–30% | bold, dynamic, hype |

Default: **Corporate** for UI/product, **Playful** for illustration/lifestyle. Maps onto the matrix — Premium≈calm-soft, Corporate≈calm-sharp, Playful≈kinetic-soft, Energetic≈kinetic-sharp. The personality fills the "easing family / base timing unit / motion intensity" rows of the spec below.

#### The motion-language spec

The core artifact. Fill every row with ONE choice and reuse it everywhere.

| Property | Choose one | Example (calm-sharp / premium tech) |
|---|---|---|
| Easing family | The signature curve for ~90% of moves | `cubic-bezier(0.22, 1, 0.36, 1)` (decelerate, soft landing) |
| Base timing unit | The atomic duration; build others as multiples | 0.4s (enters 0.4s, big moves 0.8s, micro 0.2s) |
| Transition family | How shots connect | Match-cut + crossfade only; no wipes/spins |
| Stagger rhythm | Delay between grouped elements | 60ms cascade, top-to-bottom |
| Motion intensity | Distance/scale/overshoot budget | Travel ≤ 24px, scale 0.96→1.0, overshoot ≤ 2% |
| Hold discipline | Minimum rest between moves | ≥ 0.3s of stillness after each beat |

Two eases maximum: one "in" (exits) and one "out" (entrances/landings). A third curve must justify its existence.

#### Motion hierarchy

Not everything earns motion. Rank every element, then animate down the list — and stop early. These three tiers are the universal **three motion layers** (see `animation-principles`): Hero = **Primary**, Support = **Secondary**, Texture = **Ambient**.

| Tier | What it is | How it moves |
|---|---|---|
| Hero | The one thing the shot is about | Gets the boldest, slowest, most-eased move; lands on the beat |
| Support | Context that helps the hero land | Smaller, faster, eased *out* of the way; never competes |
| Texture | Background, grain, ambient drift | Subliminal only — slow loops, low contrast, no hard cuts |

If two elements compete for the eye in one frame, the direction has failed. Demote one to support.

#### Restraint — what NOT to animate

The senior move. For each element ask: *does the motion carry meaning?* If not, hold it still.

- Don't animate the entire frame at once — stagger or hold a anchor so the eye has a home.
- Don't transition the transition (no animated wipe *and* a spin *and* a fade).
- Don't loop-animate text the viewer is still reading.
- Don't add overshoot to serious/financial content — it reads as toy-like.
- One "wow" moment per piece. A second one cancels the first.

#### Pacing & rhythm

Pacing is the edit's heartbeat. Vary it on purpose: tension (faster, tighter) → release (a hold). Map energy across the timeline before timing individual moves — most pieces want a low-energy open, a build, a peak, and a settled end card. Cut and land key moments on the audio (see launch-video for beat-syncing); silence and stillness are pacing tools, not gaps to fill.

#### Consistency check

Before sign-off, audit every shot against the spec table:

- Same easing family on comparable moves? (No stray `linear` or `ease`.)
- All durations are multiples of the base unit?
- Only the chosen transition family between shots?
- Stagger rhythm identical across grouped reveals?
- Hold discipline respected — no two moves stacked without rest?
- Exactly one hero per frame?

Any "no" is a direction defect, not a craft preference — fix it before polishing.

#### Reference files

- `references/direction-playbook.md` — worked examples of the motion-language spec for five tone cells, a full brief template, a shot-by-shot direction-notes template with example entries, brand→motion translation tables, an easing-vocabulary cheat sheet, and a complete pre-render direction checklist.

### reference `skills/motion-art-direction/references/direction-playbook.md`
Source: https://github.com/iart-ai/motion-skills/blob/master/skills/motion-art-direction/references/direction-playbook.md

### Motion Direction Playbook

Depth behind the SKILL.md frameworks: a brief template, filled motion-language specs for five tone cells, brand→motion translation, a direction-notes template with worked entries, an easing cheat sheet, and a pre-render checklist.

#### Creative brief template

Fill before any other decision. One line per row — if a row can't be answered, the piece isn't ready to direct.

```
PIECE:        <name / working title>
AUDIENCE:     <who, and what they already know>
ONE MESSAGE:  <the single thing they remember after watching>
PLATFORM:     <YouTube / Reels / in-app / landing hero — sets aspect, sound, duration>
DURATION:     <seconds; shorter = fewer ideas, not faster ideas>
MOOD:         <exactly 3 adjectives, e.g. "confident, precise, warm">
BRAND CUES:   <colors, type, logo motion rules, any existing motion system>
CONSTRAINTS:  <must-include / must-avoid; legal supers; localization>
REFERENCE:    <1–3 links + one line on WHAT to borrow from each>
```

The 3 adjectives are load-bearing: they resolve every later judgment call. "Confident, precise, warm" rules out bouncy overshoot (not precise) and cold linear snaps (not warm) on its own.

#### Filled motion-language specs (five tone cells)

Each is internally consistent — copy the closest one and adjust. Easings are CSS `cubic-bezier`; the same curves map to GSAP eases and Lottie keyframe handles.

##### Calm + Soft — luxury / wellness / editorial
| Property | Choice |
|---|---|
| Easing | `cubic-bezier(0.4, 0, 0.2, 1)` in/out, long tails |
| Base unit | 0.6s (micro 0.3s, hero 1.2s) |
| Transition | Slow crossfade + gentle scale; no hard cuts |
| Stagger | 120ms, generous |
| Intensity | Travel ≤ 16px, scale 0.98→1.0, zero overshoot |
| Hold | ≥ 0.6s stillness; let frames breathe |

##### Calm + Sharp — premium tech / fintech
| Property | Choice |
|---|---|
| Easing | `cubic-bezier(0.22, 1, 0.36, 1)` decel; exits `cubic-bezier(0.4, 0, 1, 1)` |
| Base unit | 0.4s |
| Transition | Match-cut + crossfade only |
| Stagger | 60ms cascade |
| Intensity | Travel ≤ 24px, scale 0.96→1.0, overshoot ≤ 2% |
| Hold | ≥ 0.3s |

##### Kinetic + Sharp — sports / hype / gaming / launch
| Property | Choice |
|---|---|
| Easing | `cubic-bezier(0.16, 1, 0.3, 1)` hard-out; snaps near-instant |
| Base unit | 0.25s (micro 0.12s) |
| Transition | Hard cuts on beats; speed-ramp into drops |
| Stagger | 40ms, tight machine-gun |
| Intensity | Big travel, scale 1.18→1.0 overshoot on impact |
| Hold | ≥ 0.2s, brief — energy over rest |

##### Kinetic + Soft — playful / lifestyle / kids
| Property | Choice |
|---|---|
| Easing | Spring / `cubic-bezier(0.34, 1.56, 0.64, 1)` overshoot |
| Base unit | 0.4s, loose |
| Transition | Bouncy pushes, squash-and-stretch wipes |
| Stagger | 80ms, irregular feels human |
| Intensity | Generous bounce, secondary follow-through |
| Hold | ≥ 0.3s |

##### Neutral data-story — explainer / dashboard / report
| Property | Choice |
|---|---|
| Easing | `cubic-bezier(0.25, 0.1, 0.25, 1)` calm in/out |
| Base unit | 0.5s; count-ups 0.8–1.2s |
| Transition | Cross-dissolve between data states; never wipe a chart |
| Stagger | 80ms per series/bar |
| Intensity | Number eases to value; axes static; no overshoot on quantities |
| Hold | ≥ 0.5s on each datapoint so it can be read |

#### Brand → motion translation

Brands describe themselves in adjectives; direction converts those to motion parameters.

| Brand word | Easing | Timing | Intensity | What to avoid |
|---|---|---|---|---|
| Premium / luxury | Long, soft decel | Slow, generous holds | Minimal travel, no overshoot | Bounce, fast cuts, spins |
| Trustworthy / precise | Clean decel, symmetric | On-grid, multiples of base | Small, controlled | Wobble, irregular stagger |
| Energetic / bold | Hard-out, snappy | Fast, syncopated | Big scale, overshoot on beats | Slow fades, dead air |
| Friendly / human | Slight overshoot/spring | Loose, slightly irregular | Soft bounce, follow-through | Robotic linear, perfect symmetry |
| Innovative / techy | Decel with subtle anticipation | Tight, layered staggers | Crisp, geometric | Skeuomorphic squash, grunge |

Map only the 2–3 strongest brand words. Trying to honor every adjective produces mush.

#### Direction-notes template (per shot)

Direct *intent*, not keyframes — let the technique skill choose exact values within the spec.

```
SHOT <n>  [t = 0.0–0.0s]
PURPOSE:   <why this shot exists — what the viewer should feel/learn>
HERO:      <the one element; how it enters and lands>
SUPPORT:   <secondary elements; how they yield to the hero>
TEXTURE:   <ambient/background behaviour, if any>
TRANSITION IN/OUT: <from the locked transition family only>
BEAT:      <audio mark the key move lands on, if scored>
NOTE:      <any deliberate break from the spec + the reason>
```

##### Worked example (Calm + Sharp, premium tech)

```
SHOT 3  [t = 6.0–9.5s]
PURPOSE:   Reveal the dashboard as effortless and accurate.
HERO:      Dashboard card scales 0.96→1.0 over 0.8s on the decel ease, soft landing.
SUPPORT:   Three metric chips cascade in, 60ms stagger, 0.4s each, eased out so the
           eye finishes on the card, not the chips.
TEXTURE:   Grid lines drift 2px over 8s, 8% opacity — subliminal only.
TRANSITION IN/OUT: Match-cut from the prior logo mark / crossfade to shot 4.
BEAT:      Card lands on the downbeat at 6.4s.
NOTE:      No overshoot anywhere — this is financial data; overshoot reads as imprecise.
```

##### Worked example (Neutral data-story, count-up)

```
SHOT 5  [t = 12.0–15.0s]
PURPOSE:   Land the headline number ($1.4M) so it's read and believed.
HERO:      Number eases from 0 to 1,400,000 over 1.1s; decelerates so the final
           digits settle slowly and feel exact.
SUPPORT:   Caption fades in after the count completes (not during) — don't make
           the viewer read while a number is still moving.
TEXTURE:   None. The frame holds still for 0.7s after — stillness sells accuracy.
TRANSITION IN/OUT: Cross-dissolve from the bar chart; cross-dissolve out.
NOTE:      Hold the final value on screen ≥ 0.5s before any exit.
```

#### Easing vocabulary cheat sheet

| Curve | `cubic-bezier` | Feel | Use for |
|---|---|---|---|
| Decelerate (ease-out) | `0, 0, 0.2, 1` | Arrives, settles softly | Entrances, landings — the workhorse |
| Accelerate (ease-in) | `0.4, 0, 1, 1` | Leaves with intent | Exits, things flying off |
| Standard (in-out) | `0.4, 0, 0.2, 1` | Smooth both ends | On-screen repositioning |
| Emphasized decel | `0.22, 1, 0.36, 1` | Confident, premium landing | Hero reveals (calm-sharp) |
| Hard out | `0.16, 1, 0.3, 1` | Snappy, energetic | Kinetic pieces, hype |
| Overshoot | `0.34, 1.56, 0.64, 1` | Springy, playful, alive | Friendly/kinetic-soft only |

Rules of thumb: entrances ease *out* (decelerate in), exits ease *in* (accelerate away). Avoid `linear` except for continuous loops (rotation, marquees, ambient drift). Never ship default `ease` — it's the un-decided curve and reads as unconsidered.

#### Pacing map

Sketch energy across the timeline before timing any single move. A typical 30s arc:

```
energy
  ^            ____ peak (the one "wow")
  |          /     \
  |    build/       \ settle
  |   /              \____ end card hold
  |__/                       
  +----------------------------------> time
   open   build      peak    resolve
```

Vary deliberately: a hold after a fast sequence makes the next move hit harder. Density of cuts is a dial — turn it up for tension, down for gravity. Match key landings to audio beats where scored.

#### Pre-render direction checklist

- [ ] Brief complete; one message and exactly 3 mood adjectives written down.
- [ ] Tone placed in a single cell of the energy matrix — not straddling two.
- [ ] Motion-language spec filled, every row a single choice.
- [ ] ≤ 2 primary easing curves used across the whole piece.
- [ ] All durations are multiples of the base unit.
- [ ] Only the chosen transition family appears between shots.
- [ ] Stagger rhythm identical across all grouped reveals.
- [ ] Every frame has exactly one hero; support never competes.
- [ ] Restraint pass done — listed what stays static and why.
- [ ] Hold discipline respected; no two moves stacked without rest.
- [ ] Exactly one "wow" moment.
- [ ] Numbers/quantities ease to value, hold ≥ 0.5s, and don't overshoot.
- [ ] Pacing map drawn; key moments land on beats (if scored).
- [ ] Brand cues honored; nothing animated that the brand wouldn't.

---

## SKILL `skills/animation-principles`
Source: https://github.com/iart-ai/motion-skills/blob/master/skills/animation-principles/SKILL.md

---
name: animation-principles
description: This skill should be used when the user asks to "make this animation feel natural", "fix motion that feels stiff/floaty/cheap", "my animation looks robotic", "choose an easing curve", "how do I use the Graph Editor", "add overshoot or bounce", "Easy Ease isn't enough", "make snappy motion", "pick a duration for this transition", "stagger a list animation", "sync animation to a beat", or "review motion for good timing". It is the tech-agnostic foundation for deciding how something should move.
version: 0.1.0
---

### Motion Principles

Decide how something should move so it feels right — independent of the tool used to build it. This skill answers timing, easing, spacing, weight, and rhythm. It does not pick a tech stack; it produces concrete numbers (durations, cubic-bezier curves, stagger offsets, spring configs) ready to hand to any implementation.

#### When to use

- Motion feels stiff, floaty, mechanical, robotic, or cheap and needs diagnosis.
- Choosing a clip or transition's duration, easing curve, and stagger offset.
- Reviewing whether motion respects physics intuition (weight, follow-through, arcs).
- Synchronizing keyframes to a musical beat or edit accent.

#### Three pillars — settle these before any number

Every piece of motion should answer three questions *before* you pick a duration or curve. Skip them and you get technically-correct motion that feels like nothing. These are the shared vocabulary the rest of the collection refers back to.

| Pillar | The question | What it drives |
|---|---|---|
| **Emotional intent** | What should the viewer *feel*? (joy, calm, urgency, trust, elegance) | Easing, duration, amplitude/overshoot |
| **Visual narrative** | What's the micro-story? Setup → action → resolution | Sequencing, staging, what enters when |
| **Motion craft** | How do we make it believable? | Physics, secondary motion, arcs, follow-through |

#### Three motion layers — depth, not flatness

Flat motion = only the main thing moves. Believable motion runs three layers at once:

- **Primary** — the main action the eye follows (the hero move).
- **Secondary** — supporting richness reacting to the primary (a shadow shifting, an icon nudging, a label settling late).
- **Ambient** — background life that never demands attention (slow gradient drift, a low-contrast pulse).

> The judgment layer (`motion-art-direction`) calls these **Hero / Support / Texture** — same three layers, ranked for *what earns motion*. Primary≈Hero, Secondary≈Support, Ambient≈Texture.

#### Core principles

##### Easing is the single biggest lever

Linear motion reads as robotic. Reserve `linear` for continuous loops (spinners, marquees, infinite scroll) only. Everything an eye perceives as a discrete event needs acceleration.

Match the curve to the action:
- **Enter / appear** -> ease-out (fast start, gentle settle). Object arrives with energy and decelerates into place. `cubic-bezier(0.16, 1, 0.3, 1)`.
- **Exit / disappear** -> ease-in (gentle start, fast end). Object accelerates away. `cubic-bezier(0.7, 0, 0.84, 0)`.
- **Move / reposition (stays on screen)** -> ease-in-out (symmetric). `cubic-bezier(0.65, 0, 0.35, 1)`.
- **Playful / branded** -> slight overshoot. `cubic-bezier(0.34, 1.56, 0.64, 1)` (the `1.56` pushes past 1.0, creating an overshoot-and-settle that reads as "weight").

Rule of thumb: the eye forgives a slow start far less than a slow end. When in doubt, decelerate into rest.

**Hand-shaping easing (After Effects).** When keyframing by hand rather than supplying a curve, the same principles map to the Graph Editor: shape the Speed Graph so the ends flatten toward zero, and push deceleration influence to 80–90% for a snappy launch and smooth settle. `F9` (Easy Ease) is only a 33% symmetric starting point — make it asymmetric. See `references/easing-graph-editor.md` for Graph Editor reading, handle/influence techniques, and step-by-step overshoot, anticipation, and bounce recipes (including a decaying-bounce expression).

##### Timing communicates weight and importance

| Element | Duration |
|---|---|
| Micro-interaction (hover, toggle, tap feedback) | 100-200ms |
| UI transition (panel, modal, page region) | 200-400ms |
| Hero / large element / full-screen | 400-800ms |
| Cinematic camera move | 800-2000ms |

Distance and size scale duration. A small icon moving 20px and a full-bleed panel moving 800px should NOT share a duration — the panel needs more time or it looks weightless. A practical scaling: keep perceived velocity roughly constant by adding ~30-50% duration when distance or area roughly doubles. Heavy objects start slowly and overshoot less; light objects snap and may bounce.

##### Spacing and stagger create rhythm

Never reveal a list, grid, or group all at once — it reads as a single flat event. Stagger each child's start.

- Lists / sequential items: **40-80ms** between items.
- Dense grids: **20-40ms** (more items, less per-item delay, or the tail drags).
- Cap total reveal at roughly **600-800ms** for a group; if `count * offset` exceeds that, shrink the offset or switch to a distance-based stagger (items further from an origin point start later).
- Stagger direction should follow the eye: top-to-bottom, or radiating from a focal point.

**The 1/3 Rule (two forms, both universal):**
- *Distance* — no element travels more than ~1/3 of the screen without an intermediate keyframe or a scale/opacity change. Long unbroken slides read as "the template moved," not "something happened."
- *Simultaneity* — with 3+ elements, keep no more than ~1/3 in active motion at once. The rest hold or move as ambient. Everything moving together = noise with no focal point.

##### Anticipation and follow-through sell physical motion

- **Anticipation**: a tiny counter-move before the main action (a button dips `scale 0.95` before popping, a character crouches before jumping). 60-120ms is enough.
- **Follow-through / overlapping action**: trailing parts keep moving after the main body stops (a hero card lands, then its shadow and label settle 40-80ms later). Stagger the settle of attached elements rather than stopping everything on the same frame.
- **Arcs**: natural movement curves; pure straight-line translation of an organic object looks mechanical. Add a slight arc to x/y or animate a path.

##### Beat-sync and rhythm

When motion accompanies audio, land impact keyframes (a hit, a cut, a reveal) on the beat, not between beats. At 120 BPM a beat is 500ms; an eighth-note grid is 250ms. Quantize key moments to that grid. For edits without music, establish a visual pulse (e.g. one major event per ~500-800ms) so the piece breathes consistently.

##### Spring vs. duration-based motion

Springs (mass / stiffness / damping) self-determine duration and feel more physical for interactive, interruptible motion (drag-release, gestures). Duration+easing is better for choreographed, timeline-locked sequences (video, scroll-tied reveals) where exact sync matters. A snappy default spring: `stiffness 300, damping 30, mass 1`. See `references/easing-curves.md` for a full spring table.

#### Diagnosing common failures

- **Feels stiff/robotic** -> using `linear` or symmetric easing on an enter; switch to ease-out.
- **Feels floaty/sluggish** -> duration too long or ease-out too gentle; cut duration 30%, sharpen the curve.
- **Feels cheap/janky** -> everything appears at once (no stagger), or all elements share one duration regardless of size.
- **Feels mechanical despite easing** -> no anticipation, no follow-through, straight-line paths; add arcs and overlap.

#### Quick reference

| Need | Use |
|---|---|
| Enter | `cubic-bezier(0.16, 1, 0.3, 1)`, 300-500ms |
| Exit | `cubic-bezier(0.7, 0, 0.84, 0)`, 200-300ms |
| Move | `cubic-bezier(0.65, 0, 0.35, 1)`, 300-400ms |
| Branded pop | `cubic-bezier(0.34, 1.56, 0.64, 1)`, 400-600ms |
| List stagger | 40-80ms per item, cap ~700ms total |
| Loop only | `linear` |

#### Reference files

- `references/easing-curves.md` — named cubic-bezier library with exact values, spring configs (Framer/react-spring/iOS), and per-element-type duration guidance.
- `references/easing-graph-editor.md` — After Effects Graph Editor craft: speed graph vs value graph, easing handles and influence/velocity numbers, and step-by-step snappy, overshoot, anticipation, and bounce recipes.
- `references/twelve-principles.md` — all 12 Disney principles, each with a concrete, numeric motion-graphics example.

### reference `skills/animation-principles/references/easing-curves.md`
Source: https://github.com/iart-ai/motion-skills/blob/master/skills/animation-principles/references/easing-curves.md

### Easing curves, springs, and durations

A reference library of exact values. Copy directly.

#### Named cubic-bezier library

These are battle-tested curves. The four numbers are `(x1, y1, x2, y2)` control points.

##### Ease-out family (use for ENTER / appear / settle)

| Name | cubic-bezier | Feel |
|---|---|---|
| easeOutQuad | `0.5, 1, 0.89, 1` | gentle, subtle |
| easeOutCubic | `0.33, 1, 0.68, 1` | balanced, safe default |
| easeOutQuart | `0.25, 1, 0.5, 1` | snappy |
| easeOutQuint | `0.22, 1, 0.36, 1` | very snappy, decisive |
| easeOutExpo | `0.16, 1, 0.3, 1` | dramatic, "premium" arrival |
| easeOutCirc | `0, 0.55, 0.45, 1` | strong late deceleration |

##### Ease-in family (use for EXIT / disappear / accelerate away)

| Name | cubic-bezier | Feel |
|---|---|---|
| easeInQuad | `0.11, 0, 0.5, 0` | gentle pull-away |
| easeInCubic | `0.32, 0, 0.67, 0` | balanced exit |
| easeInQuart | `0.5, 0, 0.75, 0` | sharp exit |
| easeInExpo | `0.7, 0, 0.84, 0` | dramatic, fast vanish |

##### Ease-in-out family (use for MOVE / reposition while on screen)

| Name | cubic-bezier | Feel |
|---|---|---|
| easeInOutQuad | `0.45, 0, 0.55, 1` | smooth, neutral |
| easeInOutCubic | `0.65, 0, 0.35, 1` | balanced default |
| easeInOutQuart | `0.76, 0, 0.24, 1` | punchy in and out |
| easeInOutExpo | `0.87, 0, 0.13, 1` | very dramatic, long hold mid |

##### Overshoot / back family (use for PLAYFUL / branded / "weighty")

| Name | cubic-bezier | Notes |
|---|---|---|
| easeOutBack | `0.34, 1.56, 0.64, 1` | overshoots past target then settles |
| easeInBack | `0.36, 0, 0.66, -0.56` | dips below before launching (anticipation) |
| easeInOutBack | `0.68, -0.6, 0.32, 1.6` | anticipate + overshoot |

The `y` value above 1 (e.g. `1.56`) or below 0 (e.g. `-0.56`) is what creates overshoot/anticipation. Bigger excursion = more bounce.

#### Material Design standard curves (good for product UI)

| Token | cubic-bezier | Use |
|---|---|---|
| Standard | `0.2, 0, 0, 1` | most transitions |
| Decelerate (enter) | `0, 0, 0, 1` | elements entering screen |
| Accelerate (exit) | `0.3, 0, 1, 1` | elements leaving screen |
| Emphasized | `0.2, 0, 0, 1` (300-500ms) | hero moments |

#### iOS / Apple feel

Apple favors springs, but the closest bezier is `0.25, 0.1, 0.25, 1` (the legacy `ease`) sharpened toward `0.33, 1, 0.68, 1`. For modal presentation Apple uses a spring close to `stiffness 280, damping 28`.

#### Spring configurations

Springs are defined by stiffness (tension), damping (friction), and mass. Higher stiffness = faster; higher damping = less bounce; higher mass = more sluggish/heavy.

##### Framer Motion (`type: "spring"`)

```js
// Snappy default — interactive UI
{ type: "spring", stiffness: 300, damping: 30, mass: 1 }

// Bouncy — playful, branded
{ type: "spring", stiffness: 400, damping: 17, mass: 1 }

// Gentle — large/heavy elements, modals
{ type: "spring", stiffness: 120, damping: 20, mass: 1 }

// Stiff/no bounce — precise, critically damped
{ type: "spring", stiffness: 500, damping: 50, mass: 1 }

// Alternative API: duration-based spring (Framer Motion v10+)
{ type: "spring", duration: 0.5, bounce: 0.25 } // bounce 0 = no overshoot, 0.5 = lively
```

##### react-spring presets

```js
import { config } from '@react-spring/web'
config.default   // { tension: 170, friction: 26 }
config.gentle    // { tension: 120, friction: 14 }
config.wobbly    // { tension: 180, friction: 12 }  — visible bounce
config.stiff     // { tension: 210, friction: 20 }
config.slow      // { tension: 280, friction: 60 }  — heavy, no bounce
config.molasses  // { tension: 280, friction: 120 }
```

##### SwiftUI / iOS

```swift
.spring(response: 0.4, dampingFraction: 0.8)   // response = approx duration, dampingFraction 1.0 = no bounce
.interactiveSpring()                            // for gesture-driven
```

#### Duration guidance per element type

| Element / event | Duration | Easing |
|---|---|---|
| Hover state, tap highlight | 100-150ms | easeOutQuad |
| Toggle, checkbox, switch | 150-200ms | easeOutCubic |
| Tooltip, dropdown open | 150-250ms | easeOutCubic |
| Button press feedback | 80-120ms down / 200ms up | easeOut + back on release |
| Modal / dialog enter | 300-400ms | easeOutExpo or spring(gentle) |
| Modal / dialog exit | 200-250ms | easeInQuart |
| Page / route region transition | 300-500ms | easeInOutCubic |
| Card / list item reveal | 400-500ms each | easeOutExpo |
| Hero headline / full-screen | 500-800ms | easeOutExpo |
| Cinematic camera push/pan | 800-2000ms | easeInOutQuad |
| Loading spinner | continuous | linear |
| Number count-up | 600-1200ms | easeOutExpo |

#### Distance-to-duration scaling

To keep perceived velocity natural, scale duration with travel distance:

```
duration_ms ≈ base_ms * (distance_px / base_distance_px) ^ 0.5
```

The `^0.5` (square root) prevents long moves from feeling tediously slow while still granting them more time than short moves. Example: base 300ms at 200px -> a 800px move ≈ 300 * sqrt(4) = 600ms.

#### Stagger math

```
total = (count - 1) * offset + per_item_duration
```

Keep `total` under ~800ms for group reveals. If it exceeds that, reduce `offset` or use distance-based staggering (each item's delay proportional to its distance from a focal origin), which keeps a constant feel regardless of count.

### reference `skills/animation-principles/references/easing-graph-editor.md`
Source: https://github.com/iart-ai/motion-skills/blob/master/skills/animation-principles/references/easing-graph-editor.md

### Easing in the After Effects Graph Editor

Tool-specific craft for turning the abstract easing principles into hand-shaped After Effects keyframes. The concepts here (slow-in/slow-out, asymmetric easing, overshoot, bounce) apply everywhere; the controls are AE's Graph Editor.

#### The principle: slow-in / slow-out

Natural motion accelerates from rest and decelerates to rest — "slow-in, slow-out". Constant-speed (linear) motion reads as robotic because nothing physical starts and stops instantly. Easing means shaping how fast a property changes over time, not just its start and end values.

#### Graph Editor basics

Open with the **Graph Editor** button (the curve icon) in the Timeline (or Shift+F3). It replaces the keyframe strip with curves.

Two graph modes, switched via the **graph type menu** at the bottom of the Graph Editor:

- **Value Graph** — plots the property's value over time (e.g., X position in pixels). The line's height = the value; its slope = the speed.
- **Speed Graph** — plots the rate of change (speed) over time. The line's height = speed; a hump = fast, a valley near zero = slow/stopped.

**How to tell which is shown:** Open the graph type menu → "Edit Value Graph" / "Edit Speed Graph" shows the current choice (the active one is checked). Quick tell: for a single moving property, the **Speed Graph** reads as a hill (accelerate up, decelerate down); the **Value Graph** reads as an S-curve climbing from start value to end value. Spatial properties (Position) usually default to the Speed Graph; single-dimension properties to the Value Graph.

For shaping ease feel, the **Speed Graph** is the most intuitive: flatten the ends toward zero (slow start/stop), let the middle rise (fast).

##### Display tips
- Enable "Show Reference Graph" to see the other graph faintly behind the editable one.
- "Snap" and "Fit selection to view" make handle work easier.

#### Why Easy Ease is rarely enough

`F9` (Easy Ease) applies a symmetric ease with ~33% influence on both sides. It's a starting point, not a finished move. Two reasons it falls flat:

1. **Symmetry.** Most compelling motion is asymmetric — e.g., snappy UI eases *out* hard (fast start, long glide to stop) far more than it eases in.
2. **Low influence.** 33% is gentle. Strong, modern motion-design easing pushes influence to **80–90%** on the deceleration side, producing a sharp launch and a smooth settle.

So: start with `F9`, then open the Graph Editor and **drag the bezier handles** to make it asymmetric and increase influence.

#### Handle techniques

In the Graph Editor each keyframe has bezier handles:

- **Pull a handle horizontally (longer)** → more influence → the ease extends further in time → smoother, slower approach.
- **Pull a handle down toward zero speed** → the property comes more fully to rest at that keyframe.
- **Ease out 80–90%:** select the final keyframe, drag its incoming handle nearly flat and long so speed glides to near-zero over most of the move. This is the core "snappy" feel.
- **Overshoot:** let the value go past the target, then settle back. In the Value Graph, push the curve above the end value briefly, then return. Or add a small keyframe past the target and ease back.
- **Bounce:** repeated decaying overshoots — the value hits, overshoots less each time, settling. Build with successive keyframes of decreasing amplitude, each eased.

#### Influence and velocity numbers

Right-click a keyframe → **Keyframe Velocity** to set exact values:

- **Incoming/Outgoing Velocity** — the speed at the keyframe (units/sec). Zero = full stop.
- **Influence %** — how far the ease extends toward the neighboring keyframe. Higher = smoother, longer ease.

Targets:
- Snappy UI move: outgoing influence ~15–25% (quick launch), **incoming influence 80–90%** (long settle).
- Smooth symmetric float: both sides ~50–65%.
- Anticipation: a small reverse move before the main action (pull back, then go).

#### Recipe table

| Feel | Speed Graph shape | Outgoing inf. | Incoming inf. | Notes |
|---|---|---|---|---|
| Snappy UI | sharp rise, long tail to 0 | 10–25% | 80–90% | The default "good" motion-design ease |
| Smooth float | gentle symmetric hill | 50–65% | 50–65% | Calm, even, no snap |
| Anticipation | dip below 0 then rise | add pre-keyframe | 70–85% | Tiny reverse move first |
| Overshoot | rise, overshoot value, settle | 20–40% | 85–95% | 1 extra keyframe past target |
| Bounce | repeated decaying humps | per-bounce | per-bounce | Decreasing amplitude keyframes |

#### Quick reference

| Action | How |
|---|---|
| Open Graph Editor | Curve icon in Timeline (or Shift+F3) |
| Apply Easy Ease | `F9` (Ease In `Shift+F9`, Ease Out `Ctrl/Cmd+Shift+F9`) |
| Switch Value/Speed graph | Graph type menu (bottom of Graph Editor) |
| Set exact velocity | Right-click keyframe → Keyframe Velocity |
| Convert to bezier handles | Easy Ease, then drag handles |
| Strong settle | Incoming influence 80–90% on last keyframe |

#### Step-by-step recipes

##### Snappy UI ease (the workhorse)
1. Set two Position (or Scale) keyframes for the move.
2. Select both, press `F9` (Easy Ease).
3. Open Graph Editor → Speed Graph.
4. Select the **first** keyframe; shorten its outgoing handle (low influence, ~15–25%) so it launches fast.
5. Select the **last** keyframe; pull its incoming handle long and nearly flat to the time axis — influence **80–90%** — so it glides to a stop.
6. Result: fast start, long smooth settle. This is the standard "premium" motion-design feel.

Exact via Keyframe Velocity (right-click keyframe):
- First keyframe: Outgoing influence 18%, velocity 0.
- Last keyframe: Incoming influence 85%, velocity 0.

##### Overshoot
Goal: element flies in, slightly passes its target, settles back.
1. Animate from start to target value (2 keyframes), ease.
2. Add a **third keyframe ~6–10 frames before** the final, set its value **past** the target (e.g., target 100% → set 112%).
3. Final keyframe returns to target (100%).
4. Ease all keyframes; give the settle keyframes high incoming influence (85–95%).
5. Tune overshoot amount (how far past) and settle time for snappiness.

Value Graph view: the curve rises above the target line, then dips back down to it.

##### Anticipation
Goal: a small reverse move before the main action (wind-up).
1. Before the main motion's first keyframe, add a keyframe that moves **slightly opposite** the main direction (e.g., a jump-up preceded by a small crouch-down).
2. Ease the wind-up gently, then the main move fast (low outgoing influence).
3. Optionally combine with overshoot on the landing for a full squash-stretch feel.

##### Bounce (hand-keyed)
1. First keyframe: rest/start.
2. Impact keyframe: the object hits the floor value.
3. Bounce keyframes: each successive peak is **lower** than the last (decaying amplitude), spaced **closer** in time (decreasing period).
4. At each floor contact, set incoming/outgoing velocity sharp (near-instant direction change); at each peak, ease to near-zero speed (apex).
5. 3–4 decaying bounces usually read as natural.

Amplitude example for a drop settling to 0: 0 → -200 (rise) → 0 → -90 → 0 → -35 → 0 → -12 → 0, with shrinking time gaps.

##### Bounce (expression)
Apply to a property (e.g., Position) after a single ease-in keyframe to auto-generate decaying bounce:
```javascript
amp = 0.12;       // bounce strength
freq = 2.5;       // bounces per second
decay = 5.0;      // how fast it settles
n = 0;
if (numKeys > 0) { n = nearestKey(time).index; if (key(n).time > time) n--; }
if (n > 0) {
  t = time - key(n).time;
  v = velocityAtTime(key(n).time - thisComp.frameDuration/10);
  value + v*(amp*Math.sin(freq*t*2*Math.PI)/Math.exp(decay*t));
} else { value; }
```
- `amp` raises the overshoot height; `freq` the number of wobbles; `decay` how quickly it stops.
- Place a single eased keyframe (or two) where the motion arrives; the expression adds the bounce after.

#### Velocity / influence cheat sheet

| Feel | Out influence | In influence | Velocity at stops |
|---|---|---|---|
| Snappy UI | 15–25% | 80–90% | 0 |
| Smooth float | 50–65% | 50–65% | 0 |
| Mechanical/linear | 0% | 0% | constant |
| Overshoot settle | 20–40% | 85–95% | 0 at final |
| Bounce apex | high | high | 0 at apex |
| Bounce impact | low | low | sharp/non-zero |

#### Gotchas

- **Easy Ease ≠ finished.** It's a 33% symmetric starting point; almost always refine in the Graph Editor.
- **Know your graph.** Editing a Value Graph thinking it's a Speed Graph produces confusing results — confirm in the graph type menu.
- **Influence is per-side.** Asymmetric influence (low out, high in) is what makes UI motion feel snappy.
- **Spatial vs temporal.** Position has both a motion path (spatial bezier in the Composition viewer) and speed easing (Graph Editor). A floaty arc may be a spatial handle issue, not temporal. Right-click a Position keyframe for **Rove Across Time** and spatial interpolation (Linear/Auto/Continuous Bezier).
- **Auto-Bezier roving keyframes** can smooth speed across multiple keyframes but remove precise per-keyframe timing — use deliberately.
- **Overshoot needs room past the target** — clamp/limits or layout edges can hide it.
- **Bounce by hand is tedious;** expression-driven bounce (decaying sine) is common, but hand-keyed gives the most control.

### reference `skills/animation-principles/references/twelve-principles.md`
Source: https://github.com/iart-ai/motion-skills/blob/master/skills/animation-principles/references/twelve-principles.md

### The 12 principles of animation, applied to motion graphics

The Disney principles, translated to UI/motion-graphics with concrete numeric examples. Ordered by how often they matter in screen motion (most-used first).

#### 1. Slow in and slow out (easing)

The most important. Objects accelerate and decelerate; they don't snap to constant velocity.

Example: a card sliding in from the right travels 600px over 450ms with `cubic-bezier(0.16, 1, 0.3, 1)` (easeOutExpo) — fast at first, settling gently into place.

#### 2. Timing

Number of frames / duration defines weight and mood. Fast = light/urgent, slow = heavy/calm.

Example: a 24px notification badge pops in over 150ms; a full-screen onboarding panel slides over 500ms. Same easing, different timing communicates different mass.

#### 3. Follow-through and overlapping action

Parts don't all stop at once; trailing elements continue and settle after the lead.

Example: a hero card lands at 400ms; its drop-shadow finishes settling at 450ms, its title text at 460ms, its subtitle at 500ms — a 40-60ms cascade rather than a synchronized stop.

#### 4. Anticipation

A small opposite move telegraphs the main action.

Example: a "send" button scales to `0.95` over 80ms (the dip), then springs to `1.0` and the message launches. Or a modal dips `y: +8px` for 60ms before sliding up — the recoil makes the launch feel powered.

#### 5. Staging (focal direction)

Direct attention to one thing at a time; the motion makes the important element unambiguous.

Example: dim background to 40% opacity over 200ms while the target element scales `0.9 -> 1.0` and brightens — the eye has exactly one place to land.

#### 6. Arcs

Natural movement follows curved paths, not straight lines.

Example: a floating action button moving from bottom-right to center-screen animates along a quadratic bezier path instead of a diagonal line; the slight arc reads as organic rather than mechanical.

#### 7. Squash and stretch

Volume-preserving deformation conveys impact and elasticity.

Example: a bouncing dot stretches `scaleY 1.2 / scaleX 0.85` at the top of its arc and squashes `scaleY 0.8 / scaleX 1.15` on landing impact. Keep the product of scales ≈ 1 to preserve perceived volume. Use sparingly in product UI; common in playful loaders and mascots.

#### 8. Exaggeration

Push the key pose beyond literal realism for clarity and appeal.

Example: a success checkmark overshoots to `scale 1.15` before settling to `1.0` (using easeOutBack `0.34, 1.56, 0.64, 1`); the overshoot makes success feel emphatic.

#### 9. Secondary action

A subordinate motion supporting the primary one.

Example: while a panel slides up (primary), its icon rotates 90deg and a subtle particle shimmer fades in (secondary) — supporting, never competing for attention.

#### 10. Straight-ahead vs. pose-to-pose

Pose-to-pose (define keyframes, interpolate between) is the norm for choreographed motion graphics; straight-ahead (frame-by-frame, momentum-driven) suits chaotic/organic effects like particles, smoke, and procedural noise.

Example: a logo build is pose-to-pose (start pose, end pose, eased between); a confetti burst is straight-ahead/physics-driven.

#### 11. Solid drawing (depth and weight)

Maintain consistent perspective, volume, and lighting so motion respects 3D space.

Example: when a 2.5D card tilts on hover (`rotateY 8deg`), its shadow shifts and lengthens consistently and a subtle specular highlight sweeps — selling that it's a solid object catching light, not a flat sticker.

#### 12. Appeal

The composite charm — clean silhouettes, confident timing, no jank. Achieved by applying the other 11 with restraint: correct easing, deliberate timing, follow-through, a touch of overshoot, and removing anything that competes.

Example: a polished toggle = 180ms easeOutCubic slide, a 40ms follow-through on the label color, a hairline overshoot on the knob — small, coherent, satisfying.

#### Practical priority for screen motion

For most product/web work, nailing **slow-in/slow-out, timing, follow-through, anticipation, staging, and arcs** delivers 90% of the quality. Squash/stretch, exaggeration, and secondary action add personality where the brand calls for it.

---
Apply the twelve principles with restraint and UI motion reads as intentional.

---

## SKILL `skills/remotion-video`
Source: https://github.com/iart-ai/motion-skills/blob/master/skills/remotion-video/SKILL.md

---
name: remotion-video
description: This skill should be used when the user asks to "make a video with Remotion", "create a programmatic/data-driven video in React", "render an MP4/GIF from code", "animate with useCurrentFrame/interpolate/spring", "sync video to audio/beats", or "render a templated video per record headlessly", or asks for a motion graphics video, a showreel, or a logo or brand animation as a video file. Covers building React compositions and rendering them via CLI or @remotion/renderer.
version: 0.1.0
---

### Remotion (Programmatic Video)

Build real MP4/GIF/WebM videos in React. Every frame is a pure function of `useCurrentFrame()`, so output is deterministic, scrubbable, diffable, and renderable in CI. The code-first alternative to After Effects for templated and data-driven motion graphics.

#### When to use

- Render MP4/GIF/WebM from code (social clips, title cards, explainers).
- Templated/data-driven videos: one composition, many outputs from props (per-user, per-record, per-row of a CSV/DB).
- Motion graphics that must be versioned, code-reviewed, and rendered in CI without a GUI.
- Programmatic audio sync, charts that animate from data, or embedding shaders/Three.js into video.

#### The look (decide before you code)

Coding agents tend to make the same film: a dark navy or black ground, a blue, purple or neon accent with a glow, a small diagram in the middle of the frame, a sentence under it, and a step number in a corner. Each of those reads as "generated". Decide the look before you build:

- **Ground and colour come from the subject.** Pick light or dark for *this* subject, then one accent from the subject or its brand. Not the default dark navy/black with a blue, purple or neon accent, and no glow.
- **The subject fills the frame.** The thing the beat is about takes most of the frame; labels sit beside it, small. Size it by arithmetic, not by default sizes: give the subject a box of about 80% of the frame width (and 60–70% of its height) and scale it to that box. For code or a terminal, monospace characters are about 0.6 em wide, so `fontSize = 0.8 × frameWidth / (0.6 × longestLineChars)`, capped at about 72 px at 1080p: a 40-character line at 1920 wide is 64 px, not 28. If a still shows more empty ground than subject, scale it up or move the camera in.
- **No chrome and no placeholders.** No step numbers (`01 / 05`, `Step 2`), corner tags, chapter labels or progress bars; the player already shows progress. No `YOUR NAME` or lorem text: if the brief gives no name, end on the idea, not on a fake credit.
- **Few words.** About six words on screen per beat, set large, next to the action. No sentence captioning every beat.
- **Motion keeps going, and carries across cuts.** What has arrived keeps working while the next thing enters, and an element from one beat becomes the start of the next (it shrinks to a corner, the camera pushes into it, it turns into the next shape) instead of a fade to a new layout. A hold is not a freeze: when a logo or title has landed, light still moves across it or one part settles late; more than about a second of identical frames reads as a stuck render.

Two films made from one-line prompts, for scale:

- **"A 15-second showreel that shows what an incredible motion designer you are, go all out."** It opens on a red ground with `MOTION` typed huge, its O turning into an eye; a dot grid stagger-fills the frame; a sphere of points rotates on cream; a blue disc wipes in and becomes a 3D ribbon. Each shot hands its main shape to the next one. Three colours (red, black, cream) and one blue, used across the whole film.
- **"Kinetic type for Alan Kay's line, vertical, every word on the beat."** Cream paper, heavy condensed black type and one red word. The words arrive one per beat at full width of the frame, push the previous ones up, and the last line `INVENT IT.` lands in red. No background effects at all.

"Go all out" means more ideas and tighter craft, not particles, neon and glow. A showreel or brand film is about the work: never put the model's or tool's name on screen as the author unless the user asks.

#### Core techniques

##### Frame-driven animation

Animation is derived from the current frame, never from `setState` or `requestAnimationFrame`. `interpolate` maps an input range to an output range; `spring` produces physically natural motion.

```jsx
import {useCurrentFrame, useVideoConfig, interpolate, spring} from 'remotion';

export const Title = () => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();

  // Fade in over frames 0-30, then stay (clamp prevents over/undershoot).
  const opacity = interpolate(frame, [0, 30], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });

  // Spring entrance; divide by spring duration is unnecessary — drive transforms directly.
  const scale = spring({frame, fps, config: {damping: 200, mass: 1, stiffness: 100}});

  return <h1 style={{opacity, transform: `scale(${scale})`}}>Hello</h1>;
};
```

Always clamp `interpolate` unless an intentional overshoot is desired — by default it extrapolates linearly past the range, which produces opacity > 1 or negative values.

##### Scheduling: Sequence and Series

`<Sequence>` shifts time: children see `frame` reset to 0 at the sequence's `from`. Use it to place clips on a timeline. `<Series>` lays out back-to-back segments without manual offset math.

```jsx
import {Sequence, Series, AbsoluteFill} from 'remotion';

export const Timeline = () => (
  <AbsoluteFill style={{backgroundColor: theme.ground}}>
    <Sequence from={0} durationInFrames={60}><Intro /></Sequence>
    <Sequence from={60} durationInFrames={90}><Body /></Sequence>

    {/* Series auto-sequences; offset overlaps the previous segment for crossfades */}
    <Series>
      <Series.Sequence durationInFrames={60}><ShotA /></Series.Sequence>
      <Series.Sequence durationInFrames={60} offset={-15}><ShotB /></Series.Sequence>
    </Series>
  </AbsoluteFill>
);
```

##### Composition registration + parametric props

The `<Composition>` declares id, size, fps, duration, and `defaultProps`. A zod schema makes props type-safe and editable in the Studio sidebar.

```jsx
import {Composition} from 'remotion';
import {z} from 'zod';

export const schema = z.object({
  title: z.string(),
  accent: z.string(),
  fps: z.number().default(30),
});

export const Root = () => (
  <Composition
    id="Promo"
    component={Promo}
    durationInFrames={150}
    fps={30}
    width={1080}
    height={1920}
    schema={schema}
    defaultProps={{title: 'Launch', accent: '#e5482d', fps: 30}} // accent from the subject or brand
  />
);
```

To make duration data-dependent, use `calculateMetadata` on the Composition to compute `durationInFrames` from props (e.g. number of rows × frames per row) before render.

##### Audio and beat sync

```jsx
import {Audio, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';

const BEATS_SEC = [0.5, 1.0, 1.5, 2.0]; // detected offline
export const Music = ({children}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = frame / fps;
  const onBeat = BEATS_SEC.some((b) => Math.abs(t - b) < 1 / fps);
  return (
    <>
      <Audio src={staticFile('track.mp3')} />
      <div style={{transform: `scale(${onBeat ? 1.06 : 1})`}}>{children}</div>
    </>
  );
};
```

Detect beats offline (e.g. with `web-audio-beat-detector` or aubio) and bake the timestamps into props — never analyze audio at render time, since headless rendering has no realtime audio clock.

##### Rendering

Preview in the browser-based Studio; render headlessly via CLI or the programmatic API.

```bash
npx remotion studio                                  # interactive preview
npx remotion render Promo out/promo.mp4 \
  --props='{"title":"Launch","accent":"#f43"}'        # pass parametric props
npx remotion render Promo out.gif --codec=gif         # GIF output
```

For batch/data-driven pipelines, render in Node with `@remotion/renderer` (bundle once, render many) — see the reference file.

#### Deliver & verify (rendered stills → MP4)

**Look at the film, not only at three frames.** Render a still inside every beat (at least 8 across the film), tile them with `scripts/contact-sheet.sh`, and look at the sheet as a whole. Rebuild any beat where a frame would work as a static slide, most of the still is empty ground, the ground is navy/black with a neon accent that nothing in the subject asked for, or consecutive stills differ only in which text is shown.

> **Packaged helper** (`scripts/`): tile your stills with `scripts/contact-sheet.sh sheet.png f-hook.png f-mid.png f-end.png`, then assert the encode with `scripts/probe-mp4.sh out.mp4 [WxH] [fps]`. See `scripts/README.md`.

Remotion is frame-deterministic by construction — every frame is a pure function of `useCurrentFrame()`, so you can render any exact frame headlessly with **no seek harness** (this is the heavy-tier counterpart to a web scene's `?t=N`). Use this tier when the output must be an MP4/GIF, must carry exact numbers/text, or batches from data; for a lightweight web animation, deliver standalone HTML instead.

**Output contract:**
- A Remotion project with the composition registered (`<Composition>` + zod `schema` + `defaultProps`), all motion frame-driven (no timers / `Date.now()` / `Math.random()`).
- Deliverable = the rendered `out/*.mp4` (plus the project, so the user can re-render with new props/data).
- Duration data-dependent? compute it in `calculateMetadata`, not by hand.

**Verify loop — render stills → inspect → encode.** Render single frames first (cheap, no video encode), inspect them, and encode the full video only once the frames are right.

```bash
### 1. Frame-exact stills at start / mid / end (PNG, headless, fast)
npx remotion still Promo out/f-start.png --frame=0
npx remotion still Promo out/f-mid.png   --frame=75
npx remotion still Promo out/f-end.png   --frame=149   # last frame = durationInFrames - 1
###    render with the SAME props you'll ship, not just defaultProps:
###    npx remotion still Promo out/f-mid.png --frame=75 --props='{"title":"Launch"}'

### 2. Inspect each PNG — fidelity (matches brief; numbers/text correct) AND
###    artifacts (text overflow, off-canvas, clipped safe-area, missing font, wrong data binding).

### 3. Only after the stills check out, encode the video:
npx remotion render Promo out/promo.mp4 --props='{"title":"Launch"}'
```

- Use `npx remotion compositions` to read each composition's `durationInFrames`/`fps` and pick the end frame.
- **Data-driven / batch**: verify ONE representative props set via stills *before* batch-rendering all rows — catch a layout bug once instead of N times.
- **README demo GIF for free**: `npx remotion render Promo out/demo.gif --codec=gif` produces the first-screen proof clip (Direction D).

**Before you finish:**
1. `npx remotion still` renders cleanly at frame 0, mid, and last — no errors, no missing assets/fonts.
2. Numbers/text are exact and inside safe areas at every checked frame.
3. Frame-driven only — no `Date.now()` / `Math.random()` / timers (determinism holds in CI).
4. Props are zod-typed; the **shipped** props render correctly (not just `defaultProps`).
5. Full MP4 encoded and plays; (optional) GIF rendered for the README.

#### Quick reference

| Need | Use |
|---|---|
| Map time → value | `interpolate(frame, [a,b], [x,y], {extrapolateRight:'clamp'})` |
| Natural easing | `spring({frame, fps, config})` |
| Place a clip at t | `<Sequence from durationInFrames>` |
| Back-to-back shots | `<Series>` |
| Audio | `<Audio src={staticFile(...)} />` |
| Frame ↔ seconds | `frame / fps` |
| Loop a value | `frame % period` then interpolate |
| Editable props | zod `schema` on `<Composition>` |
| CI render | `npx remotion render` or `@remotion/renderer` |

#### Gotchas

- Never use `Math.random()`, `Date.now()`, or animation timers — they break determinism. Use `random(seed)` from Remotion for stable per-frame randomness.
- Load fonts and assets via `staticFile()` and wait with `delayRender`/`continueRender`, or fonts pop in mid-render.
- Default `interpolate` extrapolates — clamp it.
- `useCurrentFrame` inside a `<Sequence>` is local (starts at 0); use `useVideoConfig().durationInFrames` for absolute timing.

#### Reference files

- `references/api-and-patterns.md` — `interpolate` options and `Easing`, spring config recipes, Sequence/Series scheduling, `<Audio>` + beat-sync, parametric `defaultProps` with zod + `calculateMetadata`, CLI flags, programmatic `@remotion/renderer` batch rendering, and embedding GLSL shaders / Three.js (`@remotion/three`).

### reference `skills/remotion-video/references/api-and-patterns.md`
Source: https://github.com/iart-ai/motion-skills/blob/master/skills/remotion-video/references/api-and-patterns.md

### Remotion API & Patterns

Detailed cookbook for building and rendering Remotion compositions.

#### interpolate: full options

```jsx
import {interpolate, Easing} from 'remotion';

interpolate(frame, [0, 30, 60], [0, 100, 0], {
  easing: Easing.bezier(0.25, 0.1, 0.25, 1), // CSS ease equivalent
  extrapolateLeft: 'clamp',   // 'extend' (default) | 'clamp' | 'identity' | 'wrap'
  extrapolateRight: 'clamp',
});
```

- Input ranges must be strictly monotonically increasing.
- Multi-stop ranges (`[0,30,60]`) create keyframe chains.
- `extrapolate: 'extend'` (default) continues the linear slope past the range — almost always clamp instead.
- `extrapolate: 'wrap'` repeats the range — handy for loops.

Common easings: `Easing.linear`, `Easing.ease`, `Easing.in(Easing.quad)`, `Easing.out(Easing.cubic)`, `Easing.inOut(Easing.ease)`, `Easing.elastic(1)`, `Easing.bezier(x1,y1,x2,y2)`.

#### spring: config recipes

```jsx
spring({frame, fps, config, durationInFrames, delay, from, to});
```

| Feel | config |
|---|---|
| Smooth, no overshoot | `{damping: 200}` |
| Gentle bounce | `{damping: 12, stiffness: 100, mass: 1}` |
| Snappy UI pop | `{damping: 20, stiffness: 200, mass: 0.6}` |
| Heavy / slow | `{mass: 3, damping: 40, stiffness: 80}` |

- `from`/`to` remap the 0→1 output to any range without an extra `interpolate`.
- `durationInFrames` time-stretches the spring to fit a fixed window.
- `delay` postpones the start (in frames).
- `measureSpring({fps, config})` returns how many frames the spring needs to settle — use it to size sequences.

```jsx
// Spring from 100px down to 0, settling in 40 frames, starting at frame 10
const y = spring({frame, fps, from: 100, to: 0, durationInFrames: 40, delay: 10});
```

#### Sequence & Series scheduling

```jsx
<Sequence from={30} durationInFrames={60} name="Caption" layout="none">
  <Caption />
</Sequence>
```

- `from` offsets local time; inside, `useCurrentFrame()` returns `globalFrame - from`.
- `durationInFrames` clips visibility; omit for infinite.
- `layout="none"` removes the default absolute-fill wrapper (use when the child manages its own layout, e.g. inline text).
- `name` labels the sequence in the Studio timeline.

Crossfade between two Series segments by overlapping with negative `offset` and fading:

```jsx
<Series>
  <Series.Sequence durationInFrames={90}><Slide src="a.jpg" /></Series.Sequence>
  <Series.Sequence durationInFrames={90} offset={-20}>
    <Slide src="b.jpg" fadeInFrames={20} />
  </Series.Sequence>
</Series>
```

#### Audio + beat sync

```jsx
import {Audio, staticFile} from 'remotion';

<Audio
  src={staticFile('music.mp3')}
  startFrom={30}      // trim: start 30 frames into the file
  endAt={300}
  volume={(f) => interpolate(f, [0, 30], [0, 1], {extrapolateRight: 'clamp'})} // fade-in
/>
```

Detect beats offline and store them as props:

```js
// build step (Node) — produce beats.json
import {guess} from 'web-audio-beat-detector';
// ...decode audio buffer, then:
const {bpm, offset} = await guess(audioBuffer);
const period = 60 / bpm;
const beats = Array.from({length: 64}, (_, i) => offset + i * period);
```

Then in the component, snap motion to the nearest beat using `frame / fps`.

#### Parametric defaultProps + zod + calculateMetadata

```jsx
import {Composition} from 'remotion';
import {z} from 'zod';
import {zColor} from '@remotion/zod-types';

export const promoSchema = z.object({
  title: z.string(),
  rows: z.array(z.object({label: z.string(), value: z.number()})),
  accent: zColor(), // gives a color picker in the Studio
});

export const Root = () => (
  <Composition
    id="DataPromo"
    component={DataPromo}
    fps={30}
    width={1080}
    height={1080}
    schema={promoSchema}
    defaultProps={{title: 'Q3', rows: [], accent: '#e5482d'}}
    // Compute duration from data BEFORE rendering:
    calculateMetadata={({props}) => ({
      durationInFrames: 30 + props.rows.length * 20,
    })}
  />
);
```

`zColor()` from `@remotion/zod-types` renders a color picker; plain `z.string()` renders a text field.

#### CLI rendering

```bash
### Render with inline props
npx remotion render DataPromo out.mp4 --props='{"title":"Q3"}'

### Render from a props file (per-record batch)
npx remotion render DataPromo out/$ID.mp4 --props=./data/$ID.json

### Quality / format flags
npx remotion render Promo out.mp4 --codec=h264 --crf=18 --jpeg-quality=90
npx remotion render Promo out.webm --codec=vp8
npx remotion render Promo still.png --frame=45         # single still
npx remotion render Promo out.gif --codec=gif --every-nth-frame=2

### Concurrency / scale
npx remotion render Promo out.mp4 --concurrency=4 --scale=2
```

#### Programmatic render with @remotion/renderer

Bundle once, then render many outputs — the right pattern for data-driven pipelines.

```js
import {bundle} from '@remotion/bundler';
import {renderMedia, selectComposition} from '@remotion/renderer';
import path from 'path';

const serveUrl = await bundle({entryPoint: path.resolve('src/index.ts')});

for (const record of records) {
  const composition = await selectComposition({
    serveUrl,
    id: 'DataPromo',
    inputProps: record, // drives calculateMetadata too
  });

  await renderMedia({
    composition,
    serveUrl,
    codec: 'h264',
    outputLocation: `out/${record.id}.mp4`,
    inputProps: record,
    crf: 18,
    concurrency: 4,
  });
}
```

`selectComposition` resolves `calculateMetadata`, so per-record duration works automatically. Reusing one `serveUrl` across renders avoids re-bundling.

For stills, use `renderStill({composition, serveUrl, output, frame})`.

#### Embedding shaders / Three.js

Use `@remotion/three` to drive a Three.js scene by frame:

```jsx
import {ThreeCanvas, useVideoTexture} from '@remotion/three';
import {useCurrentFrame, useVideoConfig} from 'remotion';

const Scene = () => {
  const frame = useCurrentFrame();
  return (
    <mesh rotation={[0, frame * 0.02, 0]}>
      <boxGeometry args={[2, 2, 2]} />
      <meshStandardMaterial color="#5b8cff" />
    </mesh>
  );
};

export const ThreeComp = () => {
  const {width, height} = useVideoConfig();
  return (
    <ThreeCanvas width={width} height={height}>
      <ambientLight intensity={0.6} />
      <pointLight position={[10, 10, 10]} />
      <Scene />
    </ThreeCanvas>
  );
};
```

For a raw GLSL shader background, render a full-screen quad with a `shaderMaterial` whose `uTime` uniform is set to `frame / fps` each render (driven by `useFrame` in react-three-fiber). Because the canvas re-renders per Remotion frame, the shader is deterministic.

Heavy WebGL benefits from `--gl=angle` (or `swangle` for headless servers without a GPU) on the render command.

#### Determinism checklist

- Replace `Math.random()` with `random('seed' + frame)` from `remotion`.
- Wrap async asset loads with `delayRender()` / `continueRender(handle)`.
- Preload fonts with `@remotion/google-fonts` or `delayRender` around `document.fonts.load`.
- Avoid `Date.now()`, `performance.now()`, and real timers entirely.

---
Drive every frame from props and Remotion renders video as code.

---

## SKILL `skills/chart-animation`
Source: https://github.com/iart-ai/motion-skills/blob/master/skills/chart-animation/SKILL.md

---
name: chart-animation
description: This skill should be used when the user asks to "make a bar chart race", "turn a CSV into a video", "make a motion graphic from these numbers/percentages/statistics" (any short video whose subject is a set of figures), "build an animated data visualization", "create an animated statistics video", "animate a chart/graph", "make a number counter/ticker", "animate a ranking over time", or "batch-render one chart template across many datasets". Covers data-driven keyframing, value interpolation, rank transitions, counters, pacing, annotation, and template×data batch output.
version: 0.1.0
---

### Data Video

Turn a dataset into a chart that moves with intent: a bar chart race, a growing line, a count-up stat. The craft is mapping numbers to pixels every frame, easing the *value* (not just the opacity), and pacing the data so a viewer can actually read it.

#### When to use

- Bar chart race / ranking-over-time (the headline use case).
- Animated line/area reveal, animated counters and number tickers.
- One chart design rendered across many datasets (template × CSV → N videos).

#### The look: the chart is the film

Coding agents tend to make the same film: a dark navy or black ground, a blue, purple or neon accent with a glow, a small diagram in the middle of the frame, a sentence under it, and a step number in a corner. Each of those reads as "generated". Decide the look before you build:

- **Ground and colour come from the subject.** Pick light or dark for *this* subject, then one accent from the subject or its brand. Not the default dark navy/black with a blue, purple or neon accent, and no glow.
- **The subject fills the frame.** The thing the beat is about takes most of the frame; labels sit beside it, small. Size it by arithmetic, not by default sizes: give the subject a box of about 80% of the frame width (and 60–70% of its height) and scale it to that box. For code or a terminal, monospace characters are about 0.6 em wide, so `fontSize = 0.8 × frameWidth / (0.6 × longestLineChars)`, capped at about 72 px at 1080p: a 40-character line at 1920 wide is 64 px, not 28. If a still shows more empty ground than subject, scale it up or move the camera in.
- **No chrome.** No step numbers (`01 / 05`, `Step 2`), corner tags, chapter labels or progress bars; the player already shows progress.
- **Few words.** About six words on screen per beat, set large, next to the action. No sentence captioning every beat.
- **Motion keeps going, and carries across cuts.** What has arrived keeps working while the next thing enters, and an element from one beat becomes the start of the next (it shrinks to a corner, the camera pushes into it, it turns into the next shape) instead of a fade to a new layout.

For data, the usual generated result is a dashboard: a big glowing number at the top, a column of small identical bars under it, half the frame empty, and nothing changes shape after the bars fill. Instead:

- **"World population hit 1, 2 … 8 billion"**: warm paper ground, black type, one red. The chart is a staircase that fills the frame: each step is one more billion, its width the years it took (123, 33, 14, 13, 12, 12, 11). The line climbs step by step, the big year and `8 BILLION` count with it at the top, and the steps visibly get narrower, which *is* the speed-up. Slow down on the first long step, speed up as they shorten.
- **A ranking over time**: the bars are the whole frame; the camera stays on the leader's edge; when the lead changes, slow down and name it as it happens ("2009: Samsung passes Nokia"), then let it go.
- **One headline number**: the number is the hero type, and the thing it counts is drawn next to it (people, cars, dollars stacking), not a ring gauge.

The shape of the data decides the chart: a speed-up is a staircase or a curve bending up, a share is a whole being split, a race is bars changing places. Pick the one that makes the point visible without reading a label.

#### The one rule that prevents 90% of bugs

**Drive every value from the current frame — never from wall-clock time or a library's internal animation loop.** A video frame is rendered deterministically; if a bar's height comes from a CSS transition or a D3/GSAP/Chart.js animation, it flickers or desyncs because the renderer and the animation clock disagree. Compute the displayed value as a pure function of frame.

```js
import { useCurrentFrame, interpolate } from "remotion";
const frame = useCurrentFrame();
const value = interpolate(frame, [0, 60], [0, 1287], { extrapolateRight: "clamp" });
```

In Remotion, disable all third-party chart animations (`animation: false` in Chart.js, no D3 `.transition()`) and let `useCurrentFrame()` be the only clock. D3 is still great for *scales and shapes* (`scaleLinear`, `scaleBand`, `line()`) — just not its timers.

#### Map data → pixels

A chart is two functions: a value scale and a frame interpolator. Keep them separate.

| Layer | Tool | Job |
|---|---|---|
| Value scale | `scaleLinear` / `scaleBand` | data units → px (height, x-position) |
| Frame interpolation | `interpolate` / `spring` | frame → eased progress 0→1 |
| Display value | `round` + `Intl.NumberFormat` | progress → the number a human reads |

```js
import { scaleLinear } from "d3-scale";
const yScale = scaleLinear().domain([0, maxValue]).range([0, chartHeight]);
const barHeight = yScale(interpolate(frame, [0, 45], [0, datum.value], { extrapolateRight: "clamp" }));
```

#### Easing value changes

Ease the value the same way you'd ease motion. For a count-up or a bar growing in, `easeOutCubic` reads as "settling on a number." For rank changes, prefer `spring` so a bar that overtakes another has a little weight.

```js
const easeOutCubic = (t) => 1 - Math.pow(1 - t, 3);
const t = easeOutCubic(interpolate(frame, [start, end], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }));
const shown = from + (to - from) * t;
```

Never linearly interpolate a value the viewer is reading unless it's a steady time axis (a clock, a year counter) — linear motion on a headline number feels robotic.

#### Counters / number tickers

Interpolate the underlying number, then format on render. Two musts: **round before formatting** (no `1287.4013`), and **fix the digit box** so the layout doesn't jump as digits change.

```js
const n = Math.round(interpolate(frame, [0, 50], [0, 1287], { extrapolateRight: "clamp" }));
const label = new Intl.NumberFormat("en-US").format(n); // "1,287"
// CSS: font-variant-numeric: tabular-nums; line-height: 1;  → no width jitter, no clipping
```

For currency/percent use `Intl.NumberFormat("en-US", { style: "currency", currency: "USD" })`. Tabular figures keep each digit the same width so the number doesn't wiggle.

#### Bar chart race — rank transitions

The signature move. Real datasets are sparse (yearly/monthly rows); a smooth race needs **interpolated keyframes between data rows** plus bars that slide to new ranks. The y-position comes from a rank that is itself interpolated, so an overtake animates as a glide, not a jump.

```js
// frame → continuous time between sparse rows, then rank each item by its interpolated value
const t = frame / fps;                  // seconds
const i = Math.min(Math.floor(t), rows.length - 2);
const f = easeInOut(t - i);             // 0→1 within the current row pair
const vals = items.map((it) => ({
  it,
  v: rows[i][it] + (rows[i + 1][it] - rows[i][it]) * f, // interpolated value
}));
vals.sort((a, b) => b.v - a.v);         // rank this frame
vals.forEach((d, rank) => { d.y = rank * (barH + gap); }); // y from interpolated rank
```

Render with stable keys per item (so React tracks each bar across reorders), animate `y` and `width` off the per-frame value, and show a moving year/date label. See `references/bar-chart-race.md` for a complete, runnable Remotion component.

#### Pacing data over time

Animation that's too fast is unreadable. Budget time per data event, not per second of polish.

| Beat | Budget | Why |
|---|---|---|
| Intro / first frame | hold 1–1.5s | let the viewer read axes + units before motion |
| Per data row (race) | 0.3–0.6s | fast enough to feel alive, slow enough to track the leader |
| A highlighted moment | +0.5–1s slow-down | dwell on the crossover / record / inflection |
| Final state | hold 2–3s | the takeaway needs to land and be screenshot-able |

Reveal progressively — one series, then the next — instead of all data at once; viewers can only track one moving thing at a time.

#### Labeling & annotation

Numbers without context are noise. Always render: an always-visible **value label** on each bar/point (it animates with the value), a **time indicator** (year/date), and **axis units once**. Add a callout only at the moment it matters (a crossover, a peak) — annotate the inflection, then let it fade.

#### Template × data — batch output

The payoff of code-driven charts: one design, many datasets. Make the dataset an input prop, never a hardcoded constant, then render once per file.

```jsx
// Remotion: data is a prop; same composition, different CSV → different video
export const Race = ({ data }) => { /* …reads `data`, hardcodes nothing… */ };
```
```bash
### render the same template for every dataset in /data
for f in data/*.json; do
  name=$(basename "$f" .json)
  npx remotion render Race "out/$name.mp4" --props="$f"
done
```

Keep colors/fonts/layout in a single theme object so 50 videos stay brand-consistent and only the numbers change. See `references/data-pipeline.md` for CSV→props parsing, validation, and the full batch script.

#### Output checklist

- Every animated value is a pure function of `useCurrentFrame()`; no library timers.
- Numbers are rounded and formatted (`Intl.NumberFormat`), digits use `tabular-nums`.
- Race bars carry stable keys; rank changes glide via interpolated rank.
- Axes/units labeled once; value labels animate with their value.
- Intro hold, readable per-row pace, final hold ≥2s.
- Dataset is an input prop — one template renders every CSV in the folder.

#### Deliver & verify (rendered stills → MP4)

**Look at the film, not only at three frames.** Render a still inside every beat (at least 8 across the film), tile them with `scripts/contact-sheet.sh`, and look at the sheet as a whole. Rebuild any beat where a frame would work as a static slide, most of the still is empty ground, the ground is navy/black with a neon accent that nothing in the subject asked for, or consecutive stills differ only in which text is shown.

> **Packaged helper** (`scripts/`): tile your stills with `scripts/contact-sheet.sh sheet.png f-hook.png f-mid.png f-end.png`, then assert the encode with `scripts/probe-mp4.sh out.mp4 [WxH] [fps]`. See `scripts/README.md`.

Remotion is frame-deterministic — every bar height, counter value, and rank is a pure function of `useCurrentFrame()`, so you can render any exact frame headlessly with no seek harness. The deliverable is an MP4 carrying **exact numbers**, so still-inspection is non-negotiable here: a one-pixel layout bug is forgivable, a wrong digit is not.

**Output contract:**
- A Remotion project with the chart registered (`<Composition>` + zod `schema` + `defaultProps`), all motion frame-driven (no timers / `Date.now()` / `Math.random()`, no Chart.js/D3 `.transition()` clocks).
- Deliverable = the rendered `out/*.mp4` (plus the project, so the user can re-render with new datasets).
- Data-dependent duration (N rows × frames/row)? compute it in `calculateMetadata`, not by hand.

**Verify loop — render stills → inspect → encode.** Render single frames first (cheap, no video encode), then encode only once the numbers and layout are right.

```bash
### 1. Frame-exact stills at start / mid / end (PNG, headless, fast) — with the SHIPPED props
npx remotion still Race out/f-start.png --frame=0   --props='{"data":[...]}'
npx remotion still Race out/f-mid.png   --frame=90  --props='{"data":[...]}'
npx remotion still Race out/f-end.png   --frame=149 --props='{"data":[...]}'  # last = durationInFrames - 1

### 2. Inspect each PNG — FIDELITY (axis labels, value labels, year/date, ranks, units all EXACT —
###    round + tabular-nums working, no 1287.4013) AND artifacts (bar overflow, off-canvas label,
###    clipped safe-area, missing font, wrong data binding / wrong column mapped).

### 3. Only after the stills check out, encode:
npx remotion render Race out/race.mp4 --props='{"data":[...]}'
```

- Use `npx remotion compositions` to read each chart's `durationInFrames`/`fps` and pick the end frame.
- **Data-driven / batch (the headline case)**: verify ONE representative dataset via stills *before* batch-rendering all N files — a height-scale or column-mapping bug caught once beats finding it in 50 MP4s.
- **README demo GIF for free**: `npx remotion render Race out/demo.gif --codec=gif`.

**Before you finish:**
1. `npx remotion still` renders cleanly at frame 0, mid, and last — no errors, no missing fonts/assets.
2. Every number is **exact** (rounded, `Intl.NumberFormat`, `tabular-nums`) and inside the safe area at each frame.
3. Frame-driven only — no `Date.now()` / `Math.random()` / library timers (determinism holds in CI).
4. The **shipped** dataset props render correctly (not just `defaultProps`) — right column mapped, right scale.
5. Full MP4 encoded and plays; (optional) GIF rendered for the README.

#### Reference files

- `references/bar-chart-race.md` — a complete runnable Remotion bar-chart-race component: sparse-row keyframe interpolation, per-frame ranking, gliding y-positions, animated value labels, and a D3-scale axis. Plus a vanilla canvas variant.
- `references/data-pipeline.md` — CSV/JSON → typed props parsing and validation, the theme object pattern, animated counters/line-reveal recipes, and the template×data batch render script for N videos.

### reference `skills/chart-animation/references/bar-chart-race.md`
Source: https://github.com/iart-ai/motion-skills/blob/master/skills/chart-animation/references/bar-chart-race.md

### Bar Chart Race — complete implementations

A bar chart race ranks a set of items over time and animates both their values and
their positions. The two hard parts:

1. **Sparse data.** Real datasets have one row per year/month. Playing one row per second
   looks like a slideshow. The fix is to interpolate continuously *between* rows.
2. **Reordering.** When item B overtakes item A, the bars must glide past each other,
   not teleport. The trick: derive each bar's y-position from an **interpolated rank**,
   so position is just another value you tween.

#### Data shape

Assume time-series keyed by item, one object per timestamp:

```js
// rows[i] = the state at keyframe i; keys are item names, values are numbers
const rows = [
  { date: "2019", Apple: 961, Samsung: 805, Xiaomi: 122, Oppo: 116 },
  { date: "2020", Apple: 1043, Samsung: 933, Xiaomi: 146, Oppo: 144 },
  { date: "2021", Apple: 1188, Samsung: 901, Xiaomi: 191, Oppo: 143 },
  { date: "2022", Apple: 1287, Samsung: 870, Xiaomi: 188, Oppo: 130 },
];
const items = ["Apple", "Samsung", "Xiaomi", "Oppo"];
```

#### Remotion component (the recommended path)

Deterministic, server-rendered, exports clean MP4. Every value derives from
`useCurrentFrame()` — there are zero library timers, so it never flickers.

```jsx
import { useCurrentFrame, useVideoConfig, interpolate } from "remotion";
import { scaleLinear } from "d3-scale";

// Colours from the subject: brand colours when the items are brands, else one accent and neutrals.
const theme = { bg: "#f1ede4", ink: "#1c1b19" };
const COLORS = { Apple: "#1c1b19", Samsung: "#1428a0", Xiaomi: "#ff6900", Oppo: "#1d6f42" };
const easeInOut = (t) => (t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2);
const fmt = new Intl.NumberFormat("en-US");

// Seconds spent per keyframe pair. 1.5s reads as a brisk-but-trackable race.
const SECONDS_PER_ROW = 1.5;

export const BarChartRace = ({ rows, items }) => {
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();

  const barH = 56;
  const gap = 18;
  const chartW = width - 360; // leave room for labels left + values right
  const left = 220;

  // 1. frame → continuous position across the sparse rows
  const tRow = frame / (fps * SECONDS_PER_ROW);
  const i = Math.min(Math.floor(tRow), rows.length - 2);
  const f = easeInOut(Math.min(Math.max(tRow - i, 0), 1));

  // 2. interpolate every item's value at this exact moment
  const data = items.map((name) => ({
    name,
    value: rows[i][name] + (rows[i + 1][name] - rows[i][name]) * f,
  }));

  // 3. rank by interpolated value, then derive y from rank (so overtakes glide)
  data.sort((a, b) => b.value - a.value);
  data.forEach((d, rank) => { d.y = rank * (barH + gap); });

  // 4. x-scale relative to the current leader, so the longest bar fills the frame
  const maxValue = Math.max(...data.map((d) => d.value));
  const x = scaleLinear().domain([0, maxValue]).range([0, chartW]);

  // interpolated date label ("2021" → "2022" as f crosses)
  const dateLabel = f < 0.5 ? rows[i].date : rows[i + 1].date;

  return (
    <div style={{ width, height, background: theme.bg, fontFamily: "Inter, sans-serif", position: "relative" }}>
      {data.map((d) => (
        // STABLE KEY per item is essential — it lets React keep each bar's DOM node
        // across reorders so the browser/renderer doesn't recycle nodes mid-glide.
        <div
          key={d.name}
          style={{
            position: "absolute",
            top: 120 + d.y,
            left,
            height: barH,
            width: x(d.value),
            background: COLORS[d.name],
            borderRadius: 8,
            display: "flex",
            alignItems: "center",
            justifyContent: "flex-end",
            color: "#fff",
            fontWeight: 700,
            fontVariantNumeric: "tabular-nums", // digits don't wiggle
            paddingRight: 16,
          }}
        >
          <span style={{ position: "absolute", right: "calc(100% + 16px)", whiteSpace: "nowrap" }}>
            {d.name}
          </span>
          {fmt.format(Math.round(d.value))}
        </div>
      ))}
      <div style={{ position: "absolute", bottom: 60, right: 80, fontSize: 96, fontWeight: 800, color: theme.ink, opacity: 0.15, fontVariantNumeric: "tabular-nums" }}>
        {dateLabel}
      </div>
    </div>
  );
};
```

Compose it with an intro hold and a final hold so the data lands:

```jsx
import { Composition } from "remotion";
import { BarChartRace } from "./BarChartRace";
import data from "./data/phones.json"; // { rows, items }

const SECONDS_PER_ROW = 1.5, fps = 30, hold = 2; // seconds of final hold
const durationInFrames = Math.round((data.rows.length - 1) * SECONDS_PER_ROW * fps + hold * fps);

export const Root = () => (
  <Composition
    id="Race" component={BarChartRace}
    durationInFrames={durationInFrames} fps={fps} width={1920} height={1080}
    defaultProps={{ rows: data.rows, items: data.items }}
  />
);
```

##### Why each choice matters

- **Rank-derived y, not data-index y.** If y came from the original array order, bars would
  jump when the sort changed. Deriving y from the freshly-sorted rank each frame makes
  position a continuous, tween-able quantity.
- **`easeInOut` on the inter-row progress** gives each transition a gentle start/stop, so
  the race breathes between years instead of moving at constant speed.
- **`extrapolateRight: "clamp"`** (used elsewhere) and clamping `f` prevent values shooting
  past the final row on the last frame.
- **Leader-relative x-scale** keeps the frame full: the top bar always spans the chart,
  and others scale against it, which exaggerates the gaps that make a race exciting.

#### Vanilla canvas variant (no React)

When embedding in a plain page or rendering frames with `node-canvas`, the same math applies —
just draw instead of returning JSX. Drive it from an explicit frame counter, not `Date.now()`,
so it stays reproducible.

```js
function drawFrame(ctx, frame, { rows, items, fps = 30, secondsPerRow = 1.5, W, H }) {
  const easeInOut = (t) => (t < 0.5 ? 2*t*t : 1 - Math.pow(-2*t+2, 2)/2);
  const tRow = frame / (fps * secondsPerRow);
  const i = Math.min(Math.floor(tRow), rows.length - 2);
  const f = easeInOut(Math.min(Math.max(tRow - i, 0), 1));

  const data = items
    .map((name) => ({ name, value: rows[i][name] + (rows[i+1][name] - rows[i][name]) * f }))
    .sort((a, b) => b.value - a.value);

  const max = Math.max(...data.map((d) => d.value));
  const barH = 48, gap = 16, left = 220, chartW = W - 360;
  ctx.clearRect(0, 0, W, H);
  ctx.fillStyle = theme.bg; ctx.fillRect(0, 0, W, H); // theme as in the component above

  data.forEach((d, rank) => {
    const y = 120 + rank * (barH + gap);
    const w = (d.value / max) * chartW;
    ctx.fillStyle = COLORS[d.name]; ctx.fillRect(left, y, w, barH);
    ctx.fillStyle = "#fff"; ctx.font = "700 24px Inter"; ctx.textBaseline = "middle";
    ctx.textAlign = "right"; ctx.fillText(d.name, left - 16, y + barH/2);
    ctx.textAlign = "left";
    ctx.fillText(Math.round(d.value).toLocaleString(), left + w + 12, y + barH/2);
  });
}
// browser: requestAnimationFrame loop incrementing `frame`
// offline render: loop frame=0..N, drawFrame, then pipe canvas.toBuffer() to ffmpeg
```

#### Common pitfalls

| Symptom | Cause | Fix |
|---|---|---|
| Bars flicker / teleport | Position from array index, or a CSS/D3 transition fighting the frame | Derive y from interpolated rank; remove all library timers |
| Numbers jitter in width | Proportional figures | `font-variant-numeric: tabular-nums` |
| Race feels like a slideshow | Playing one raw row per second | Interpolate continuously between rows (`f`) |
| Last frame overshoots | No clamp on the final segment | Clamp `f` to `[0,1]` and `i` to `rows.length-2` |
| Can't track the leader | Too fast | Raise `SECONDS_PER_ROW`; add a slow-down on key crossovers |

### reference `skills/chart-animation/references/data-pipeline.md`
Source: https://github.com/iart-ai/motion-skills/blob/master/skills/chart-animation/references/data-pipeline.md

### Data Pipeline — CSV → props, counters, line reveal, batch render

This file covers everything around the chart itself: getting messy data into clean typed
props, the recipes for counters and line/area reveals, the theme pattern that keeps a batch
on-brand, and the script that renders one template across many datasets.

#### CSV → typed props

Treat the dataset as the single input. Parse, validate, and *fail loud* before rendering —
a silent `NaN` becomes a bar of height 0 in the final MP4, which you only notice after a
3-minute render.

```js
import { parse } from "csv-parse/sync";
import fs from "node:fs";

// Wide format: first column = date, remaining columns = items.
// date,Apple,Samsung,Xiaomi,Oppo
// 2019,961,805,122,116
export function loadRaceData(csvPath) {
  const text = fs.readFileSync(csvPath, "utf8");
  const records = parse(text, { columns: true, skip_empty_lines: true, trim: true });
  if (records.length < 2) throw new Error(`${csvPath}: need ≥2 rows for a race`);

  const items = Object.keys(records[0]).filter((k) => k !== "date");
  const rows = records.map((r, idx) => {
    const row = { date: String(r.date) };
    for (const item of items) {
      const v = Number(r[item]);
      if (!Number.isFinite(v)) throw new Error(`${csvPath} row ${idx} (${r.date}): "${item}" is not a number ("${r[item]}")`);
      row[item] = v;
    }
    return row;
  });
  return { rows, items };
}
```

Write the validated props to JSON so Remotion can consume them via `--props`:

```js
fs.writeFileSync("props/phones.json", JSON.stringify(loadRaceData("data/phones.csv")));
```

##### Cleaning rules worth enforcing

- **Coerce and check every numeric cell** — strip `$`, `,`, `%` before `Number()`.
- **Fill gaps explicitly.** A missing year breaks interpolation. Either forward-fill the
  last value or linearly interpolate the gap; never leave `undefined`.
- **Sort rows by time ascending.** Out-of-order rows make the race run backwards.
- **Cap item count.** Beyond ~12 bars a race is unreadable; keep top-N per frame and drop
  the rest, or pre-aggregate the long tail into "Other".

#### Theme object — one design, many videos

Hardcoding colors in the component means editing code to rebrand. Put all visual decisions
in one object and pass it as a prop, so 50 renders stay identical except for the numbers.

```js
export const theme = {
  bg: "#f1ede4",          // from the subject: paper for a history chart, the brand's ground for a brand
  ink: "#1c1b19",
  font: "Inter, sans-serif",
  bar: { height: 56, gap: 18, radius: 8 },
  // deterministic color per item: stable across datasets that share names
  palette: ["#d9452b", "#1c1b19", "#8a8478", "#c9a227", "#3d6b5c", "#b8b2a6"], // one accent first, then neutrals
  colorFor: (name, i) => theme.palette[i % theme.palette.length],
};
```

#### Animated counter / number ticker

Interpolate the number, ease it, round it, then format. The `tabular-nums` + `lineHeight: 1`
pair is what keeps the digits from wiggling or clipping.

```jsx
import { useCurrentFrame, interpolate } from "remotion";

const easeOutCubic = (t) => 1 - Math.pow(1 - t, 3);

export const Counter = ({ to, from = 0, startFrame = 0, durationFrames = 50, format = "number" }) => {
  const frame = useCurrentFrame();
  const t = easeOutCubic(
    interpolate(frame, [startFrame, startFrame + durationFrames], [0, 1], {
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
    })
  );
  const value = from + (to - from) * t;

  const fmt = {
    number: new Intl.NumberFormat("en-US"),
    currency: new Intl.NumberFormat("en-US", { style: "currency", currency: "USD", maximumFractionDigits: 0 }),
    percent: new Intl.NumberFormat("en-US", { style: "percent", maximumFractionDigits: 1 }),
  }[format];

  // percent expects a fraction; round number/currency to whole units
  const display = format === "percent" ? fmt.format(value / 100) : fmt.format(Math.round(value));

  return (
    <span style={{ fontVariantNumeric: "tabular-nums", lineHeight: 1, fontWeight: 800 }}>
      {display}
    </span>
  );
};
```

#### Animated line / area reveal

Draw the full path, then reveal it left-to-right with `stroke-dasharray`. The reveal length
is the only animated quantity — again a pure function of frame.

```jsx
import { useCurrentFrame, useVideoConfig, interpolate } from "remotion";
import { scaleLinear, line } from "d3-shape"; // line from d3-shape; scaleLinear from d3-scale

export const LineReveal = ({ series }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const W = 1600, H = 700, pad = 60;

  const x = scaleLinear().domain([0, series.length - 1]).range([pad, W - pad]);
  const y = scaleLinear().domain([0, Math.max(...series)]).range([H - pad, pad]);
  const path = line()((series.map ? series : []).map((v, i) => [x(i), y(v)]));

  // reveal over 2 seconds; pathLength=1 normalizes regardless of real length
  const reveal = interpolate(frame, [0, fps * 2], [0, 1], { extrapolateRight: "clamp" });

  return (
    <svg width={W} height={H}>
      <path
        d={path} fill="none" stroke="#8a5cf6" strokeWidth={4}
        pathLength={1} strokeDasharray={1} strokeDashoffset={1 - reveal}
      />
    </svg>
  );
};
```

For an **area** fill, draw a second `<path>` using d3's `area()`, and fade its opacity in
behind the stroke as `reveal` approaches 1 so the fill arrives after the line is drawn.

#### Annotate the moment that matters

Don't label everything. Compute when a key event happens (a crossover, a record) and only
show the callout in a window around it, fading in and out:

```js
const eventFrame = fps * 6.2; // when the crossover happens
const calloutOpacity = interpolate(
  frame,
  [eventFrame - 10, eventFrame, eventFrame + fps * 1.5, eventFrame + fps * 1.5 + 10],
  [0, 1, 1, 0],
  { extrapolateLeft: "clamp", extrapolateRight: "clamp" }
);
```

#### Batch render — template × data → N videos

The whole reason to do charts in code. One composition, every dataset, one command.

```bash
#!/usr/bin/env bash
set -euo pipefail
mkdir -p props out

### 1. validate + convert every CSV to typed props JSON (fails loud on bad data)
for csv in data/*.csv; do
  name="$(basename "$csv" .csv)"
  node scripts/build-props.mjs "$csv" "props/$name.json"
done

### 2. render the SAME composition once per dataset
for p in props/*.json; do
  name="$(basename "$p" .json)"
  npx remotion render Race "out/$name.mp4" --props="$p" --concurrency=4
done

echo "Rendered $(ls out/*.mp4 | wc -l) videos from one template."
```

Where `scripts/build-props.mjs` calls `loadRaceData` from above and writes the JSON.
Because the component reads everything from props (data + theme) and hardcodes nothing,
swapping the CSV is the entire edit — the design, pacing, and brand stay locked across all N.

##### Keeping a batch consistent

- Pin `fps`, resolution, and the theme object in code, not per-dataset.
- Derive `durationInFrames` from the data length so each video is exactly as long as its data.
- Use deterministic `colorFor(name, i)` so an item that appears in several datasets keeps its color.

---

## SKILL `skills/animated-infographic`
Source: https://github.com/iart-ai/motion-skills/blob/master/skills/animated-infographic/SKILL.md

---
name: animated-infographic
description: This skill should be used when the user asks to "make an animated infographic", "create an infographic video", "build an infographic animation", "animate an explainer infographic", "do a sequenced reveal of icons and stats", "animate icons with key numbers and connectors", or "lay out a designed infographic that animates in sequence". Covers infographic layout & visual hierarchy, staggered element reveals, animating icons/pictograms, key-number counters, connectors/flow, and section pacing. For heavy charting (bar chart race, charts from a CSV) use the chart-animation skill instead.
version: 0.1.0
---

### Animated Infographic

Build a *designed* infographic — icons, a few key numbers, short text, and simple shapes arranged with real visual hierarchy — then animate it in sequence so each element earns its moment. The craft is composition first, choreography second: a static layout that reads on its own, revealed in a staggered cascade that guides the eye exactly where you want it.

#### When to use

- Mixed-layout explainers: "X in 3 steps", "how it works", "by the numbers", a stat-card grid.
- Sequenced reveal of icon + stat + label + connector as a single designed scene.
- Pictogram/icon animation, count-up key numbers, flow connectors between steps.

This skill owns the **composed infographic**. For a chart that *is* the content (bar chart race, animated line/area, a graph driven by a CSV), use **chart-animation** — and compose its chart as one block inside an infographic here rather than rebuilding it.

#### The one rule: design the static frame first

A great animated infographic is a great *static* infographic that happens to move. Lay out and balance the full composition — every icon, number, and label in its final position — before adding a single keyframe. Animation then only controls *when* each already-placed element appears; it never decides layout. This prevents the most common failure: elements that fly to positions that were never designed, so the final held frame looks accidental.

Scope tightly: one central insight, **3–5 supporting data points**, in 30–90s. More than five competing elements and the cascade reads as chaos.

#### Visual hierarchy → reveal order

Reveal order *is* the hierarchy. The eye follows appearance, so animate elements in importance order, not layout order. Map each element to a tier, then reveal tier by tier.

| Tier | Element | Reveal | Motion |
|---|---|---|---|
| 1 | Section title / central insight | first, alone | fade + slight rise |
| 2 | Icon (anchors each item) | per item, leads its group | pop / scale-overshoot |
| 3 | Key number (counter) | right after its icon | count-up, ease-out |
| 4 | Label / caption | settles under the number | fade, no motion drama |
| 5 | Connector / flow line | links items as they complete | draw-on (path length) |

Use size, weight, and color for static hierarchy; use **timing and motion** for the animated layer. One loud thing at a time — never count two numbers at once.

#### Stagger: the cascade

Reveal sibling items with a fixed delay between them (a *stagger*) so the group reads as a sequence, not a flash. Drive every element from the current frame as a pure function — never wall-clock time or a library's animation loop — so renders are deterministic.

```jsx
import { useCurrentFrame, spring, useVideoConfig } from "remotion";

const STAGGER = 8; // frames between siblings (~0.27s @30fps)

function Item({ index, children }) {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const local = frame - index * STAGGER;            // this item's own clock
  const enter = spring({ frame: local, fps, config: { damping: 14, mass: 0.6 } });
  return (
    <div style={{ opacity: enter, transform: `translateY(${(1 - enter) * 24}px)` }}>
      {children}
    </div>
  );
}
```

A stagger of 6–10 frames feels crisp; above ~15 it drags. Keep one enter curve across all siblings so the cascade reads as confidence, not noise.

#### Animating icons: the pop

Icons anchor each item, so give them the strongest entrance — a scale-overshoot ("pop") that settles. Use a spring with low damping for the bounce; never linear scale (reads mechanical).

```jsx
const pop = spring({ frame: local, fps, config: { damping: 10, stiffness: 180, mass: 0.5 } });
// pop overshoots past 1 then settles → lively
<g transform={`scale(${pop})`} style={{ transformOrigin: "center" }}>{icon}</g>
```

For pictogram fills (e.g. "7 of 10 people"), reveal units on the same stagger and clip the partial unit with a mask rather than scaling it.

#### Key numbers: counters that settle

Interpolate the underlying number, ease it, then format on render. Two musts: **round before formatting**, and use `tabular-nums` so the layout doesn't jitter as digits change. (Shared craft with chart-animation — see its counter section for currency/percent variants.)

```jsx
import { interpolate, Easing } from "remotion";

const raw = interpolate(frame - delay, [0, 30], [0, 1287], {
  extrapolateLeft: "clamp", extrapolateRight: "clamp",
  easing: Easing.out(Easing.cubic),   // "settling on a number"
});
const label = new Intl.NumberFormat("en-US").format(Math.round(raw)); // "1,287"
// CSS: font-variant-numeric: tabular-nums; line-height: 1;
```

Ease-out on a headline number reads as arriving; linear reads as a robotic odometer. Hold each number ~0.5s before the next item begins.

#### Connectors & flow

Connectors turn a grid of cards into a *process*. Animate a line/arrow by drawing its path on, synced to land just as the item it points to finishes — motion that says "now look here next."

```jsx
const pathRef = useRef();
const len = pathRef.current?.getTotalLength?.() ?? 0;
const draw = interpolate(frame - delay, [0, 18], [0, 1], { extrapolateRight: "clamp" });
<path ref={pathRef} d="M40,0 C40,30 40,30 40,60" fill="none" stroke="#444" strokeWidth={3}
  strokeDasharray={len} strokeDashoffset={len * (1 - draw)} />
```

Draw the connector *between* the two items it joins, in the gap after the source appears and before the target — the line leads the eye into the next reveal.

#### Section pacing

Budget time per element, not per second of polish. A viewer can only track one moving thing at a time.

| Beat | Budget |
|---|---|
| Title hold (let it land) | 0.8–1.2s |
| Per item (icon pop → counter → label) | 1.2–2.0s |
| Connector draw | 0.4–0.6s, overlaps into next item |
| Final composed hold (screenshot-able) | 2–3s |

End on the **complete static infographic held still** for 2–3s — the takeaway is the assembled frame, so let it settle with no motion competing.

#### Output checklist

- Static layout designed and balanced *before* any keyframes; held final frame looks intentional.
- One central insight, 3–5 data points, 30–90s.
- Reveal order follows hierarchy (title → icon → number → label → connector), not layout order.
- Siblings cascade on a consistent 6–10 frame stagger with one enter curve.
- Icons pop with a spring overshoot; numbers count up eased + `tabular-nums`; only one number animates at a time.
- Connectors draw on to lead the eye into the next reveal.
- Every value is a pure function of `useCurrentFrame()`; no library timers.
- Final composed frame holds ≥2s.

#### Deliver & verify (rendered stills → MP4)

> **Packaged helper** (`scripts/`): tile your stills with `scripts/contact-sheet.sh sheet.png f-hook.png f-mid.png f-end.png`, then assert the encode with `scripts/probe-mp4.sh out.mp4 [WxH] [fps]`. See `scripts/README.md`.

Remotion is frame-deterministic — every icon pop, counter value, and connector draw is a pure function of `useCurrentFrame()`, so you can render any exact frame headlessly with no seek harness. The infographic carries **key numbers**, so still-inspection catches a wrong stat or a stagger that lands off-canvas before you waste an encode.

**Output contract:**
- A Remotion project with the scene registered (`<Composition>` + zod `schema` + `defaultProps`), all motion frame-driven (no timers / `Date.now()` / `Math.random()`).
- Deliverable = the rendered `out/*.mp4` (plus the project, so the user can re-render with new stats/icons).
- Duration data-dependent (N items × per-item budget)? compute it in `calculateMetadata`, not by hand.

**Verify loop — render stills → inspect → encode.** Render single frames first (cheap, no video encode), then encode only once the layout and numbers are right.

```bash
### 1. Frame-exact stills — with the SHIPPED props. Pick frames that catch each tier:
npx remotion still Infographic out/f-title.png --frame=20  --props='{"items":[...]}'  # title + first pop
npx remotion still Infographic out/f-mid.png   --frame=90  --props='{"items":[...]}'  # mid cascade
npx remotion still Infographic out/f-end.png   --frame=149 --props='{"items":[...]}'  # final composed hold (= durationInFrames - 1)

### 2. Inspect each PNG — FIDELITY (every key number exact, labels/captions correct, icons the right glyph)
###    AND artifacts (text overflow, icon off-canvas, clipped safe-area, missing font, connector pointing
###    at the wrong item, half-revealed element where a tier should be settled).

### 3. Only after the stills check out, encode:
npx remotion render Infographic out/infographic.mp4 --props='{"items":[...]}'
```

- Use `npx remotion compositions` to read `durationInFrames`/`fps`; the **final composed hold** is the money frame — verify it looks intentional, not mid-cascade.
- **Data-driven / batch**: verify ONE representative props set (stats + labels) via stills *before* batch-rendering all variants — catch a counter or layout bug once, not N times.
- **README demo GIF for free**: `npx remotion render Infographic out/demo.gif --codec=gif`.

**Before you finish:**
1. `npx remotion still` renders cleanly at title, mid-cascade, and final hold — no errors, no missing fonts/icons.
2. Every key number is **exact** (rounded, `tabular-nums`) and every element is inside the safe area at each frame.
3. Frame-driven only — no `Date.now()` / `Math.random()` / library timers (determinism holds in CI).
4. The **shipped** props render correctly (not just `defaultProps`) — right stats, right icons, right labels.
5. Full MP4 encoded and plays; (optional) GIF rendered for the README.

#### Reference files

- `references/sequenced-infographic.md` — a complete runnable Remotion scene: a 3-step "how it works" infographic with staggered icon pops, eased count-up stats, draw-on connectors, a master timing map, and the make-it-data-driven (template × data) prop pattern. Includes a dependency-free inline-SVG variant for non-Remotion use.

### reference `skills/animated-infographic/references/sequenced-infographic.md`
Source: https://github.com/iart-ai/motion-skills/blob/master/skills/animated-infographic/references/sequenced-infographic.md

### Sequenced Infographic — runnable reference

A complete, runnable Remotion scene: a 3-step "How it works" infographic where each step reveals as an **icon pop → eased count-up stat → label**, joined by **draw-on connectors**, ending on a held static frame. Below the Remotion version is a master timing map, a template×data pattern, and a dependency-free inline-SVG variant.

#### Mental model

Three clocks, one source:

1. **Frame** — `useCurrentFrame()` is the only clock. Every value is a pure function of it.
2. **Item-local frame** — `frame - itemStartFrame` gives each item its own 0-based timeline, so the same `Step` component animates correctly wherever it sits in the sequence.
3. **Element offset** — within an item, the icon leads (offset 0), the counter follows (offset ~6f), the label trails (offset ~12f). Hierarchy becomes timing.

Design the static layout first (positions below are final), then these clocks only decide *when* each placed element fades in.

#### Remotion: `SequencedInfographic.tsx`

```tsx
import {
  AbsoluteFill, useCurrentFrame, useVideoConfig, spring, interpolate, Easing, Sequence,
} from "remotion";
import { useRef } from "react";

// ---- Data is a PROP, never hardcoded (enables template × data, see below) ----
export type Step = { icon: "search" | "wrench" | "rocket"; value: number; suffix?: string; label: string };
export type Props = { title: string; steps: Step[]; theme?: Partial<Theme> };

type Theme = { bg: string; ink: string; sub: string; accent: string; line: string; font: string };
const DEFAULT_THEME: Theme = {
  bg: "#0E1116", ink: "#F5F7FA", sub: "#9AA4B2", accent: "#5B8DEF", line: "#3A4250",
  font: "Inter, system-ui, sans-serif",
};

// Timing constants (frames @ 30fps) — the choreography lives here
const TITLE_HOLD = 30;     // 1.0s before steps begin
const STEP_STRIDE = 48;    // 1.6s per step (pop → count → label, then connector overlaps)
const ICON_OFFSET = 0;
const COUNT_OFFSET = 6;
const LABEL_OFFSET = 14;
const CONNECTOR_OFFSET = 30; // draws after the source step, leading into the next

// ---------- Count-up number that settles (ease-out cubic) ----------
function Counter({ from = 0, to, suffix = "", startFrame }: { from?: number; to: number; suffix?: string; startFrame: number }) {
  const frame = useCurrentFrame();
  const raw = interpolate(frame - startFrame, [0, 30], [from, to], {
    extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: Easing.out(Easing.cubic),
  });
  const n = Math.round(raw);
  const text = `${new Intl.NumberFormat("en-US").format(n)}${suffix}`;
  return <span style={{ fontVariantNumeric: "tabular-nums", lineHeight: 1 }}>{text}</span>;
}

// ---------- Minimal inline icon set (replace with your own SVG paths) ----------
function Icon({ name, color }: { name: Step["icon"]; color: string }) {
  const paths: Record<Step["icon"], string> = {
    search: "M11 19a8 8 0 1 1 5.3-2L21 21",
    wrench: "M14 7a4 4 0 0 1-5 5L4 17l3 3 5-5a4 4 0 0 1 5-5l-3-3z",
    rocket: "M5 15l4 4M9 11a8 8 0 0 1 9-6 8 8 0 0 1-6 9l-3 3-3-3 3-3z",
  };
  return (
    <svg width={56} height={56} viewBox="0 0 24 24" fill="none"
      stroke={color} strokeWidth={2} strokeLinecap="round" strokeLinejoin="round">
      <path d={paths[name]} />
    </svg>
  );
}

// ---------- One step: icon pops, number counts, label fades — all on item-local frame ----------
function StepCard({ step, startFrame, theme }: { step: Step; startFrame: number; theme: Theme }) {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const local = frame - startFrame;

  // Icon: spring with overshoot ("pop")
  const pop = spring({ frame: local - ICON_OFFSET, fps, config: { damping: 10, stiffness: 180, mass: 0.5 } });

  // Label: plain fade + rise (no drama — it's tier 4)
  const labelIn = spring({ frame: local - LABEL_OFFSET, fps, config: { damping: 16, mass: 0.6 } });

  return (
    <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 12, width: 240 }}>
      <div style={{
        width: 96, height: 96, borderRadius: 24, display: "grid", placeItems: "center",
        background: "rgba(91,141,239,0.12)", transform: `scale(${pop})`, transformOrigin: "center",
      }}>
        <Icon name={step.icon} color={theme.accent} />
      </div>
      <div style={{ color: theme.ink, fontSize: 52, fontWeight: 800 }}>
        <Counter to={step.value} suffix={step.suffix} startFrame={startFrame + COUNT_OFFSET} />
      </div>
      <div style={{
        color: theme.sub, fontSize: 20, textAlign: "center",
        opacity: labelIn, transform: `translateY(${(1 - labelIn) * 12}px)`,
      }}>
        {step.label}
      </div>
    </div>
  );
}

// ---------- Connector: a horizontal line that draws on between two steps ----------
function Connector({ startFrame }: { startFrame: number }) {
  const frame = useCurrentFrame();
  const ref = useRef<SVGPathElement>(null);
  const len = ref.current?.getTotalLength?.() ?? 120;
  const draw = interpolate(frame - startFrame, [0, 18], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <svg width={120} height={48} viewBox="0 0 120 48" style={{ overflow: "visible" }}>
      <path ref={ref} d="M8 24 H112" fill="none" stroke="#3A4250" strokeWidth={3} strokeLinecap="round"
        strokeDasharray={len} strokeDashoffset={len * (1 - draw)} />
      <path d="M104 18 L114 24 L104 30" fill="none" stroke="#3A4250" strokeWidth={3}
        strokeLinecap="round" strokeLinejoin="round"
        style={{ opacity: interpolate(frame - startFrame, [14, 18], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }) }} />
    </svg>
  );
}

export const SequencedInfographic: React.FC<Props> = ({ title, steps, theme: t }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const theme = { ...DEFAULT_THEME, ...t };

  const titleIn = spring({ frame, fps, config: { damping: 18, mass: 0.7 } });

  return (
    <AbsoluteFill style={{ background: theme.bg, fontFamily: theme.font, padding: 80,
      display: "flex", flexDirection: "column", justifyContent: "center", alignItems: "center", gap: 64 }}>
      <h1 style={{ color: theme.ink, fontSize: 56, fontWeight: 800, margin: 0, textAlign: "center",
        opacity: titleIn, transform: `translateY(${(1 - titleIn) * 20}px)` }}>
        {title}
      </h1>

      <div style={{ display: "flex", alignItems: "flex-start", gap: 8 }}>
        {steps.map((step, i) => {
          const start = TITLE_HOLD + i * STEP_STRIDE;
          return (
            <div key={`${step.label}-${i}`} style={{ display: "flex", alignItems: "center", gap: 8 }}>
              <StepCard step={step} startFrame={start} theme={theme} />
              {i < steps.length - 1 && (
                // connector draws ~1s after this step starts, leading into the next
                <div style={{ marginTop: 36 }}>
                  <Connector startFrame={start + CONNECTOR_OFFSET} />
                </div>
              )}
            </div>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};
```

##### Register it (`Root.tsx`)

```tsx
import { Composition } from "remotion";
import { SequencedInfographic } from "./SequencedInfographic";

const DEMO = {
  title: "How it works",
  steps: [
    { icon: "search", value: 3,    suffix: "k+", label: "Sources scanned" },
    { icon: "wrench", value: 92,   suffix: "%",  label: "Auto-matched" },
    { icon: "rocket", value: 1287, suffix: "",   label: "Reports shipped" },
  ],
} as const;

export const Root = () => (
  <Composition
    id="SequencedInfographic"
    component={SequencedInfographic}
    durationInFrames={TITLE_HOLD_PLUS_STEPS()} // e.g. 30 + 3*48 + 90 hold ≈ 264
    fps={30}
    width={1920}
    height={1080}
    defaultProps={DEMO}
  />
);
function TITLE_HOLD_PLUS_STEPS() { return 30 + 3 * 48 + 90; }
```

```bash
npm i remotion @remotion/cli react react-dom
npx remotion studio        # preview, scrub the timeline
npx remotion render SequencedInfographic out/infographic.mp4
```

#### Master timing map (3 steps, 30fps)

| Frame | s | Event |
|---|---|---|
| 0–30 | 0.0–1.0 | Title springs in, holds |
| 30 | 1.0 | Step 1 icon pops |
| 36 | 1.2 | Step 1 counter starts (settles by ~66 / 2.2s) |
| 44 | 1.5 | Step 1 label fades up |
| 60 | 2.0 | Connector 1 draws → arrow into step 2 |
| 78 | 2.6 | Step 2 icon pops (stride 48f) |
| 126 | 4.2 | Step 3 icon pops |
| ~174 | 5.8 | All elements settled |
| 174–264 | 5.8–8.8 | **Held static infographic** (screenshot-able) |

Only one counter runs at a time (steps are 1.6s apart, a counter settles in ~1s) — the eye is never asked to read two moving numbers.

#### Template × data — one design, many infographics

`steps` is already a prop, so the same composition renders any dataset. Keep theme/layout fixed; change only the data.

```bash
### render the same infographic template for every dataset in /data
for f in data/*.json; do
  name=$(basename "$f" .json)
  npx remotion render SequencedInfographic "out/$name.mp4" --props="$f"
done
```

```json
// data/q2-results.json — shape matches Props
{
  "title": "Q2 by the numbers",
  "steps": [
    { "icon": "search", "value": 48,   "suffix": "k",  "label": "New signups" },
    { "icon": "wrench", "value": 99,    "suffix": "%",  "label": "Uptime" },
    { "icon": "rocket", "value": 2400000,"suffix": "",  "label": "API calls/day" }
  ]
}
```

Validate before rendering: confirm `steps.length` is 3–5, every `value` is a finite number, and `icon` is one of the known keys — bad data should fail loudly, not render a broken frame.

#### Dependency-free variant (inline SVG + Web Animations API)

For a landing page or a quick capture without Remotion. The same choreography — staggered icon pop, counter, connector draw — driven by `requestAnimationFrame` (fine for live playback; for frame-exact MP4 export prefer the Remotion version above).

```html
<div id="infographic" style="display:flex;gap:8px;font-family:Inter,sans-serif;background:#0E1116;padding:60px">
  <template id="step">
    <div class="card" style="opacity:0;width:220px;text-align:center">
      <div class="icon" style="display:inline-grid;place-items:center;width:96px;height:96px;border-radius:24px;
        background:rgba(91,141,239,.12);transform:scale(0)"></div>
      <div class="num" style="color:#F5F7FA;font-size:52px;font-weight:800;font-variant-numeric:tabular-nums">0</div>
      <div class="lbl" style="color:#9AA4B2;font-size:20px"></div>
    </div>
  </template>
</div>
<script>
const STEPS = [
  { icon:"🔍", value:3,    suffix:"k+", label:"Sources scanned" },
  { icon:"🔧", value:92,   suffix:"%",  label:"Auto-matched" },
  { icon:"🚀", value:1287, suffix:"",   label:"Reports shipped" },
];
const root = document.getElementById("infographic");
const tpl  = document.getElementById("step");
const easeOutCubic = t => 1 - Math.pow(1 - t, 3);

STEPS.forEach((s, i) => {
  const node = tpl.content.cloneNode(true);
  const card = node.querySelector(".card");
  card.querySelector(".icon").textContent = s.icon;
  card.querySelector(".lbl").textContent  = s.label;
  const numEl = card.querySelector(".num");
  root.appendChild(node);

  const delay = i * 480;                         // 480ms stagger between steps
  card.animate([{opacity:0},{opacity:1}], {duration:300, delay, fill:"forwards"});
  // icon pop with overshoot
  card.querySelector(".icon").animate(
    [{transform:"scale(0)"},{transform:"scale(1.15)"},{transform:"scale(1)"}],
    {duration:500, delay:delay+60, fill:"forwards", easing:"cubic-bezier(.34,1.56,.64,1)"});
  // counter (ease-out), starts after the icon
  const t0 = delay + 200, dur = 900;
  const tick = now => {
    const p = Math.min(1, (now - start - t0) / dur);
    if (p >= 0) numEl.textContent = Math.round(easeOutCubic(p) * s.value).toLocaleString() + s.suffix;
    if (p < 1) requestAnimationFrame(tick);
  };
  let start; requestAnimationFrame(n => { start = n; requestAnimationFrame(tick); });
});
</script>
```

Swap the emoji for inline `<svg>` icons in production, and add SVG `<path>` connectors with an animated `stroke-dashoffset` (same draw-on technique as the Remotion `Connector`) to join the cards.

---

## SKILL `skills/explainer-video`
Source: https://github.com/iart-ai/motion-skills/blob/master/skills/explainer-video/SKILL.md

---
name: explainer-video
description: This skill should be used when the user asks to "make an explainer video", "a 30-second explainer" (any request for an N-second explainer is a video, even without the word), "turn this into a short explainer", "write a script and storyboard for a product video", "produce a how-it-works/onboarding video", "sync narration and captions", or "build a 30–90s animated explainer". Covers script→storyboard→scene build→narration/caption sync→edit→polish.
version: 0.1.0
---

### Explainer Video

Turn one message into a paced, narrated 30–90s short. Run the full pipeline: script → storyboard → scene build → narration/caption sync → edit → polish, with a consistent style system throughout.

#### When to use

- Produce a 30–90s product, how-it-works, onboarding, or concept video.
- Go from a raw idea or feature to a script, storyboard, and assembled piece.
- Sync narration to visuals and add captions for muted playback.

#### Story structure (decide this first)

An explainer is an argument, not a feature tour. Before any pipeline step, lock the narrative so every later choice serves it.

- **One core idea.** A single sentence the viewer should be able to repeat afterward. If you can't state it in one line, the video has no spine — cut scope until you can. Everything that doesn't serve that idea gets dropped, not shrunk.
- **Script-first.** The VO is the spine; visuals illustrate the line being spoken, never lead it. Write and time the words before you storyboard or animate — it is far cheaper to cut a sentence than a built scene.
- **Earn the "how" with stakes.** Don't jump from problem to mechanism. Make the viewer *feel* the cost of the problem first; that tension is what makes them watch the solution.

The explainer story arc — a beat per stage, in order:

| Stage | Narrative job | What the viewer should think |
|---|---|---|
| Problem | Name the pain in their words | "That's me." |
| Stakes | Show what the pain costs (time, money, risk) | "I need this fixed." |
| Solution | Introduce the product/idea as the fix, in one line | "Oh — that solves it." |
| How it works | The mechanism in 1–3 concrete steps | "I get how it does that." |
| Payoff / CTA | The after-state + one next action | "I want that. I'll do X." |

(The `Script formula` table below maps these stages to runtime shares and word budgets — this section is the *why* and order; that one is the *how long*.)

##### Pick one analogy and ride it

Abstract mechanisms land when mapped to something the viewer already knows. Choose a single metaphor and keep it consistent across scenes — switching analogies mid-video resets comprehension.

- Pick a metaphor from the viewer's world (a queue, a thermostat, an assembly line), not the engineering domain.
- One metaphor per video; reuse it for both the visual grammar and the VO wording.
- Test it: if the analogy needs its own explanation, it's the wrong one.

##### Pacing per beat

Pace tracks tension. Move quickly through Problem/Stakes to reach the value; slow down on the "how" so each step lands; let the payoff breathe.

| Beat | Feel | Cut rhythm |
|---|---|---|
| Problem / Stakes | Brisk, a little tense | Faster cuts, short holds |
| Solution | A beat of relief | One clear hold |
| How it works | Deliberate, one step at a time | Slowest — hold each step to read |
| Payoff / CTA | Confident, open | Hold the end card; one CTA |

#### The look: a film, not slides

Coding agents tend to make the same film: a dark navy or black ground, a blue, purple or neon accent with a glow, a small diagram in the middle of the frame, a sentence under it, and a step number in a corner. Each of those reads as "generated". Decide the look before you build:

- **Ground and colour come from the subject.** Pick light or dark for *this* subject, then one accent from the subject or its brand. Not the default dark navy/black with a blue, purple or neon accent, and no glow.
- **The subject fills the frame.** The thing the beat is about takes most of the frame; labels sit beside it, small. Size it by arithmetic, not by default sizes: give the subject a box of about 80% of the frame width (and 60–70% of its height) and scale it to that box. For code or a terminal, monospace characters are about 0.6 em wide, so `fontSize = 0.8 × frameWidth / (0.6 × longestLineChars)`, capped at about 72 px at 1080p: a 40-character line at 1920 wide is 64 px, not 28. If a still shows more empty ground than subject, scale it up or move the camera in.
- **No chrome.** No step numbers (`01 / 05`, `Step 2`), corner tags, chapter labels or progress bars; the player already shows progress.
- **Few words.** About six words on screen per beat, set large, next to the action. No sentence captioning every beat.
- **One stage for the whole film.** Pick the object the mechanism happens in (the browser, the card, the engine) and keep it on screen from first frame to last; the inner parts open up inside it or the camera moves into it. A new layout per step (the object, then a separate diagram, then the object again) reads as slides.
- **Motion keeps going, and carries across cuts.** What has arrived keeps working while the next thing enters, and an element from one beat becomes the start of the next (it shrinks to a corner, the camera pushes into it, it turns into the next shape) instead of a fade to a new layout.

How good explainers show a mechanism (each is a real film made from a one-line prompt):

- **"What happens in the half second after you press Enter?"** One browser window stays on stage the whole film and fills most of the frame; the DNS server and the web server are small marks at its edge, and the camera pulls out only for the round trip. The address types into it; a small packet leaves it for the DNS server and comes back with an IP; the line to the server draws for the handshake and a lock closes on it; the HTML streams back and the page paints *inside that same window*. A running clock in the corner counts to about 500 ms. Not five boxes `DNS → TCP → TLS → HTTP → Render` lighting up in turn under step numbers.
- **"The 2 seconds after you tap your card."** Warm off-white ground, one red. The card slides onto the terminal and fills the frame; the chip signs; then the camera pulls back to the terminal, the card network and the bank as one line the request travels along, with a timer that stops at 1.90 s. One payment, followed, not a diagram of payments.
- **"Why is the sky blue?"** asked for a 1950s textbook: the whole film is one illustrated textbook page; sunlight enters as a striped beam, the short blue waves scatter off the molecules and arrive at the boy's eye from every direction. The style is the subject's, not a tech template.

If you cannot generate narration, the picture carries the explanation: show the mechanism and put only the key term or number on screen. Do not write the script on screen as captions.

#### The pipeline

1. **Script** — one core message. Structure: problem → solution → how → payoff. Write tight voiceover (VO); time it at ~2.3 words/second (≈140 wpm). A 60s video is ~138 words.
2. **Storyboard** — one idea per scene. Sketch each frame plus its transition; map each VO line to a visual.
3. **Build scenes** — animate diagrams/data, kinetic text/keywords, and backgrounds (techniques inlined below).
4. **Narration & captions** — record/generate VO, align scene cuts to VO beats, burn in captions (most plays are muted).
5. **Edit** — cut to the narration, hold each idea long enough to land, remove any scene that doesn't advance the message.
6. **Polish** — color pass, consistent easing, audio mix, end card.

#### Script formula

| Beat | Job | Share of runtime |
|---|---|---|
| Problem | Name the pain the viewer feels | ~20% |
| Solution | Introduce the product/idea as the fix | ~15% |
| How | Show the mechanism, 1–3 concrete steps | ~45% |
| Payoff | The outcome + a clear next step (CTA) | ~20% |

Write VO first, in spoken language (contractions, short sentences). Read it aloud and time it before building anything.

#### VO timing math

- Pace: ~2.3 words/sec (140 wpm) for clear, friendly narration; slow technical lines to ~2.0.
- Estimate scene length from its VO line: `seconds = words / 2.3`, then add ~0.4s breathing room.
- A scene with no VO (pure visual beat) still needs ≥1.0s to register.

#### Scene-build techniques (inlined)

Everything is a function of the frame (Remotion `useCurrentFrame()`), never CSS transitions, timers or `requestAnimationFrame`. A packet travelling along a path, for example:

```jsx
const frame = useCurrentFrame();
const t = interpolate(frame, [EVENTS.dnsOut, EVENTS.dnsBack], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
const p = path.getPointAtLength(Easing.inOut(Easing.cubic)(t) * path.getTotalLength()); // precompute points for the path
```

Name the key moments once (`const EVENTS = { type: 0, enter: 45, dnsOut: 60, ... }` in frames) and drive every move, clock and sound cue from them, so retiming the film is one edit.

#### Caption sync

When there is narration, add captions for muted autoplay; without narration there are no captions, only the key words in the picture. Use a `.srt`/`.vtt` cue list keyed to the VO. Keep ≤2 lines, ≤42 chars/line, on-screen ≥1.0s, gone before the next line starts.

```
1
00:00:00,300 --> 00:00:02,600
Managing releases by hand is slow.

2
00:00:02,800 --> 00:00:05,400
Shipfast automates the whole pipeline.
```

In Remotion, drive captions from the same timing array used for scene cuts so they never drift.

#### Style-system consistency

Lock one type scale, one colour grammar taken from the subject (colour = meaning, never reassigned), and one easing curve before building scene 2. Reuse the same enter/exit transitions across scenes so the piece feels like one object, not a montage of experiments. Visuals must illustrate the VO line currently spoken — show, don't decorate.

#### Output checklist

- Single clear message; every scene advances it.
- VO timed (~2.3 w/s); scene lengths derived from VO.
- Storyboard maps each VO line to a visual.
- With narration: captions ≤2 lines, readable. Without: no caption bar, key words only.
- Consistent type/color/motion system across all scenes.
- End card with one clear CTA.

#### Deliver & verify (rendered stills → MP4)

**Look at the film, not only at three frames.** Render a still inside every beat (at least 8 across the film), tile them with `scripts/contact-sheet.sh`, and look at the sheet as a whole. Rebuild any beat where a frame would work as a static slide, most of the still is empty ground, the ground is navy/black with a neon accent that nothing in the subject asked for, consecutive stills differ only in which text is shown, the main object disappears between beats, or a sentence sits under the picture in a film without narration.

> **Packaged helper** (`scripts/`): tile your stills with `scripts/contact-sheet.sh sheet.png f-hook.png f-mid.png f-end.png`, then assert the encode with `scripts/probe-mp4.sh out.mp4 [WxH] [fps]`. See `scripts/README.md`.

The assembled explainer is a Remotion composition — frame-deterministic, so any exact frame renders headlessly with no seek harness. Use this tier when the deliverable is an MP4/GIF that carries baked narration and burned captions; for a single web scene, deliver standalone HTML instead.

**Output contract:**
- A Remotion project with the composition registered (`<Composition>` + zod `schema` + `defaultProps`), all motion frame-driven (no timers / `Date.now()` / `Math.random()`).
- Deliverable = the rendered `out/*.mp4` (plus the project, so VO/script/data can be re-rendered).
- Narration via `<Audio src={staticFile()}>`; VO/scene timing baked into props (no realtime audio at render). Captions driven from that same timing array so they never drift.
- Duration data-dependent? compute it in `calculateMetadata`, not by hand.

**Verify loop — render stills → inspect → encode.** Render single frames first (cheap, no encode), inspect them, encode only once the frames are right.

```bash
### Frame-exact stills at start / mid / end — render with the SHIPPED props, not just defaults
npx remotion still Explainer out/f-start.png --frame=0   --props='{...}'
npx remotion still Explainer out/f-mid.png   --frame=N   --props='{...}'
npx remotion still Explainer out/f-end.png   --frame=L   --props='{...}'   # L = durationInFrames - 1

### Inspect: script→storyboard→scene maps onto frames — sample a frame inside EACH scene's hold,
### confirm narration line and caption are synced to the visual at that frame, no text overflow / off-canvas.

### Only after the stills check out, encode:
npx remotion render Explainer out/explainer.mp4 --props='{...}'
```

- `npx remotion compositions` reads `durationInFrames`/`fps` to pick the end frame and per-scene hold frames.
- **README demo GIF for free**: `npx remotion render Explainer out/demo.gif --codec=gif`.

**Before you finish:**
1. `npx remotion still` renders cleanly at frame 0, a frame inside each scene's hold, and last — no errors, no missing assets/fonts.
2. At every sampled scene frame, the caption and the spoken VO line match the visual on screen (no drift).
3. Captions are inside safe areas, ≤2 lines, readable; text is exact and not clipped.
4. Frame-driven only — no `Date.now()` / `Math.random()` / timers; the **shipped** props render correctly (not just `defaultProps`).
5. Full MP4 encoded and plays with narration; (optional) GIF rendered for the README.

#### Reference files

- `references/script-to-screen-workflow.md` — full pipeline detail: the problem→solution→how→payoff script formula with a worked example and word budget, VO timing tables, a fill-in storyboard template with timecodes, a per-scene build checklist, caption authoring guidance (VTT/SRT), and a style-system spec sheet for cross-scene consistency.

### reference `skills/explainer-video/references/script-to-screen-workflow.md`
Source: https://github.com/iart-ai/motion-skills/blob/master/skills/explainer-video/references/script-to-screen-workflow.md

### Script-to-Screen Workflow — Cookbook

The full explainer pipeline with templates, timing math, and a worked example.

#### 1. Script formula: problem → solution → how → payoff

| Beat | Goal | Runtime share | Notes |
|---|---|---|---|
| Hook/Problem | Make the viewer feel the pain in one line | ~20% | Open mid-tension; no logo-first intros |
| Solution | Name the product/idea as the fix | ~15% | One sentence, plain language |
| How | Show the mechanism in 1–3 concrete steps | ~45% | This is the meat; each step = one scene |
| Payoff + CTA | The outcome and the single next action | ~20% | One CTA, not three |

Write VO first, in spoken language: contractions, short sentences, one idea per line. Read aloud and time with a stopwatch before touching any animation.

##### Worked example (60s, ~138-word budget)

```
[PROBLEM ~12s, ~28w]
Shipping software still means a dozen manual steps.
Someone forgets one, and the release breaks at 2am.

[SOLUTION ~9s, ~21w]
Shipfast turns that whole checklist into one button.
Push your code, and it takes over from there.

[HOW ~27s, ~62w]
First, it runs your tests in parallel — green in seconds, not minutes.
Then it builds, signs, and stages the release automatically.
You get a preview link to click through before anything goes live.
One approval, and Shipfast rolls it out region by region, watching for errors.

[PAYOFF + CTA ~12s, ~27w]
No more 2am pages. No more forgotten steps.
Just ship — and let Shipfast handle the rest.
Start free at shipfast.dev.
```

#### 2. VO timing math

- Baseline pace: **2.3 words/sec** (≈140 wpm) for friendly narration.
- Technical/number-heavy lines: slow to **~2.0 w/s**.
- `scene_seconds = line_words / pace + 0.4` (breathing room).
- Visual-only beats: minimum **1.0s** to register, longer if there's reading.
- 30s ≈ 69 words · 60s ≈ 138 words · 90s ≈ 207 words (at 2.3 w/s).

Always cut the script to fit the target runtime before building — it is far cheaper to cut words than scenes.

#### 3. Storyboard template (fill in per scene)

```
SCENE 01  | t=00:00–00:12 (12.0s)
VO        : "Shipping software still means a dozen manual steps..."
VISUAL    : Cluttered checklist UI, items stacking up, one turns red
KEY MOTION: items fall in (stagger 0.1s), red item shakes
TRANSITION: hard cut on the word "breaks"
CAPTION   : "Shipping software still means a dozen manual steps."
ASSET     : checklist.svg, error-state.png
NOTES     : keep palette muted here — pain feels gray
---
SCENE 02  | t=00:12–00:21 (9.0s)
VO        : "Shipfast turns that whole checklist into one button."
VISUAL    : Clutter collapses into a single glowing button
KEY MOTION: scale-collapse to center, button pulse
TRANSITION: match-cut button -> next scene
...
```

Rules for the board:

- One idea per scene. If a scene has two ideas, split it.
- Every VO line maps to exactly one visual intent.
- Note the transition (cut / match-cut / wipe) and the exact word it lands on.
- Track assets per scene so the build phase has a shopping list.

#### 4. Per-scene build checklist

- [ ] Visual illustrates the spoken line (show, don't decorate).
- [ ] Enter timing matches when the VO introduces the idea.
- [ ] Uses the locked type scale, color grammar, and easing curve.
- [ ] Holds long enough to read (derive from VO + reading time).
- [ ] Exit/transition lands on the planned word.
- [ ] Reduced-motion: scene still reads as a static frame.
- [ ] Caption cue authored with matching in/out times.

##### Inlined scene techniques

Progressive diagram reveal (nodes → edges → labels):

```js
import gsap from "gsap";
gsap.set(".edge", { strokeDasharray: 1, strokeDashoffset: 1 });
gsap.timeline({ defaults: { ease: "power2.out" } })
  .from(".node",  { opacity: 0, scale: .85, transformOrigin: "center",
                    duration: .45, stagger: .3, ease: "back.out(1.5)" })
  .to(".edge",   { strokeDashoffset: 0, duration: .5, stagger: .3 }, "-=0.6")
  .from(".label", { opacity: 0, y: 6, duration: .3, stagger: .12 }, "-=0.4");
```

Kinetic keyword stagger:

```js
gsap.from(".headline .word", { yPercent: 120, opacity: 0,
  duration: .4, stagger: .05, ease: "power3.out" });
```

Bar grow + count-up stat:

```css
.bar{ transform:scaleY(0); transform-origin:bottom;
      transition:transform .6s cubic-bezier(.22,1,.36,1); }
.bar.in{ transform:scaleY(1); }
```

```js
function countUp(el,to,dur=1200){const t0=performance.now();(function f(n){
  const k=Math.min(1,(n-t0)/dur),e=1-Math.pow(1-k,3);
  el.textContent=Math.round(to*e).toLocaleString();if(k<1)requestAnimationFrame(f);})(t0);}
```

Remotion caption-from-timing (single source of truth):

```jsx
import { useCurrentFrame, useVideoConfig } from "remotion";
const cues = [
  { from: 0.3, to: 2.6, text: "Managing releases by hand is slow." },
  { from: 2.8, to: 5.4, text: "Shipfast automates the whole pipeline." },
];
export const Captions = () => {
  const frame = useCurrentFrame(); const { fps } = useVideoConfig();
  const t = frame / fps;
  const cue = cues.find(c => t >= c.from && t <= c.to);
  return cue ? <div className="cap">{cue.text}</div> : null;
};
```

#### 5. Caption authoring guidance

- Assume muted autoplay — captions are not optional.
- ≤2 lines, ≤42 characters/line.
- On-screen ≥1.0s; clear before the next cue appears.
- Break lines at clauses, not mid-phrase.
- Match cue timing to the VO array used for cuts so captions never drift.

Minimal VTT:

```
WEBVTT

00:00.300 --> 00:02.600
Managing releases by hand is slow.

00:02.800 --> 00:05.400
Shipfast automates the whole pipeline.
```

#### 6. Style-system spec sheet (lock before scene 2)

```
TYPE     : Display = Inter 700 / 56px ; Body caption = Inter 500 / 28px
COLOR    : from the subject, e.g. a fintech explainer: paper #F1EDE4 · ink #1C1B19 · card red #E5482D
           (light or dark is a choice per subject; color = meaning; never reassign mid-video)
EASING   : enter cubic-bezier(.22,1,.36,1) · exit cubic-bezier(.4,0,1,1)
TIMING    : standard enter 0.4s · scene hold ≥1.0s · transition 0.25–0.4s
TRANSITION: default = hard cut on stressed word; match-cut for related scenes
MOTION    : consistent enter/exit across scenes; one idea per beat
SAFE      : keep text inside 90% center safe area for multi-platform crops
```

Consistency is what makes a string of scenes feel like a single film. Reuse the same enter/exit transitions and the same curve everywhere; vary content, not grammar.

---
Lock the script and the VO timing first, and the scenes assemble cleanly.

---

## SKILL `skills/javascript-animation`
Source: https://github.com/iart-ai/motion-skills/blob/master/skills/javascript-animation/SKILL.md

---
name: javascript-animation
description: This skill should be used when the user asks to "draw every frame in JavaScript", "make an animation with no image assets", "animate this in code / on a canvas", "make a hand-drawn style animated video", "turn this into a short animated film", "make an animated explainer drawn in code", "make an animated story / picture book of my photos", or "make a zero-asset animation like the Opus 5.5 ones". Produces a single self-contained HTML file whose frames are computed on an HTML canvas (seekable, deterministic), renders it to MP4, and self-checks the result. Pairs with the soundtrack skill for code-synthesized music. NOT for charts from data (use chart-animation) or 3D/WebGL (use threejs-animation / shader-glsl from webgl-animation-skills); pure text motion and depth drawn by projection on the 2D canvas are in scope.
version: 0.4.1
---

### JavaScript Animation (every frame drawn in code)

Make short animated films where every pixel is computed: no images, no fonts to load, no libraries. One HTML file holds the whole piece; a headless browser seeks it frame by frame into an MP4.

#### Model

Built and tested with Claude Opus 5.5; drawing quality depends heavily on the model. The self-check below needs image input: if the current model can't see images, say so to the user and treat visual verification as not done. Other models are untested; if the result looks crude, say that a stronger model is likely to help rather than claim it's the best possible.

#### Default flow: don't stop to ask

Run straight through. Pick sensible defaults and mention alternatives at delivery. Ask *before* starting only if there is no subject at all (e.g. "make an animation", nothing else).

1. **Read the brief.** Infer the form (story, explainer, poem, loop, interactive page), length (default 15-20 s; longer only when the subject cannot be told in that time) and aspect (default 1920x1080) from what the user said. On-screen text is in the language the user wrote the brief in; make it bilingual only if they ask or the audience clearly is. `references/forms.md` has a short structure for each form.
2. **Plan the look and sound from the subject and the audience,** in your own words: what the film is, how it looks and sounds, and why that fits this subject and this audience. There is no list to fill in; `references/techniques.md` has ingredients, and the starter's values are placeholders, not a house style. Never reuse the look or sound of a previous piece by default: two different subjects should not come out looking or sounding alike. If the user points at someone else's piece ("like that viral one"), borrow its techniques, never its characters, story or compositions.
3. **Beat grid, storyboard and blocking, as data** (`references/storyboard.md`). Tempo and sections first; then a shot list with a pace that fits the form (pace table in `references/storyboard.md`; each shot with framing, camera move, action, the beat it lands on, its sound, its transition); then the blocking (for a story or an explainer, the tracks of one continuous world). These go into the page as `BPM`, `SECTIONS`, `SHOTS`, `EVENTS`: the scenes, camera and soundtrack all read them, so picture and sound line up by construction. For a story or an explainer, check the logic: every beat caused by the one before, the metaphor visible in the picture.
4. **Build from `templates/starter.html`.** It is already storyboard-driven: one world drawn in world coordinates, `withCamera` per shot, `claim()` for every piece of text and every key object. Replace the placeholder palette and the demo world. Keep the contract: `draw(frame)` is a pure function of the frame number. Use `rng(seed)` / `hash2()`, never `Math.random` or `Date`.
5. **Self-check, then render** (next section). Fix and re-check until clean.
6. **Deliver:** the MP4 and the HTML (it plays live in a browser; clicking starts the sound). Then, in one or two lines, offer what can change: another look, AI music instead of synthesized, different length.

For music, use the `soundtrack` skill (default: synthesized in the page with Web Audio, no key needed).

#### The look: what reads as "generated"

Coding agents tend to make the same film: a black or dark navy ground, a small word or shape in the middle with a glow halo, drifting particles, a step number or timecode in a corner. Avoid each of those unless the subject asks for it:

- **Ground and colour come from the subject.** A coffee roaster is kraft paper, roast brown and one ember red; a children's lullaby is soft night blue. Black with a neon or orange glow is a choice only when the subject is literally at night or on a screen.
- **The subject fills the frame.** Size it by arithmetic: a wordmark spans about 60–70% of the frame width (letters are about 0.55 em wide, so `fontSize ≈ 0.65 × width / (0.55 × letters)`: "Ember" at 1920 wide is about 450 px); a character or object fills about two thirds of the frame height in its key shot. A small word in a sea of ground reads as unfinished.
- **No chrome and no placeholders.** No `01 / 05`, timecodes, section labels or progress bars; no `YOUR NAME` or lorem text. If the brief gives no name, end on the idea, not on a fake credit.
- **Glow and particles are not motion.** Something has to happen to the subject itself: it is built, lit, folded, poured, typed. A halo that fades in is not an event.

What that means for two common briefs:

- **"A 10-second logo reveal for Ember, a small-batch coffee roaster."** Kraft ground. One spark lands on the E; the letters catch one by one and roast from pale green-bean to deep brown, at full width of the frame; the last letter flares once in red and the word settles, with a slow heat shimmer over it during the hold. Not a small serif "Ember" fading up inside an orange glow on black.
- **"A 15-second showreel that shows what a great motion designer you are, go all out."** Three colours used across the whole film (for example red, black, cream, plus one blue). `MOTION` typed huge on red; its O becomes an eye; a dot grid fills the frame; a sphere of points turns on cream; a blue disc wipes in and becomes a ribbon. Each shot hands its main shape to the next. "Go all out" means more ideas and tighter craft, not more particles; never put the model's or tool's name on screen as the author.

#### Self-check (the agent does this; the user never sees it)

```bash
node scripts/render.mjs piece.html sheet.jpg --sheet 1        # one frame per second, stepping off cuts
node scripts/render.mjs piece.html shot --stills 90,300,610   # specific moments
node scripts/render.mjs piece.html piece.mp4                  # full render (+ soundtrack if the page has one)
node scripts/asset-audit.mjs piece.html                       # proves zero-asset: exit 1 if anything is loaded or embedded
node scripts/layout-check.mjs piece.html                      # text colliding with text, or straddling a claimed object
node ../soundtrack/scripts/sync-check.mjs piece.mp4 --cues-file piece.cues.json   # cuts on the beat, no startle
```

Then two passes by eye, both in `references/qc.md`:
1. **Storyboard conformance**: a still at the action beat of every shot, read against its row (is the actor where the blocking says, doing what the row says?).
2. **Director pass**: the contact sheet at 2 frames per second (`--sheet .5`), scored for pace against the form, framing variety, dead frames, whether every action has its sound, and whether the look fits the audience. Do at least two rounds.
Render stills of the frames you change instead of re-rendering the whole film each time.

#### Only if triggered

| When | Do |
|---|---|
| A character appears in more than one scene | Before the scenes, render the character alone (expressions + poses) and check it yourself against `references/character.md`. Characters expose anchor points (mouth, hands) so props attach to them. |
| The user supplied photos of real people, pets or places | Build the character from the photos with the extraction method in `references/character.md`. Photos stay local: never upload them or put them in anything published. |
| It's a real-person piece and the user is present | At delivery (not before), offer to use photos of key props or people to make it more theirs. |
| Text or a speech bubble follows a moving character | Place it with `placeFree(w, h, [above, right, left, below])` so it steps aside from anything already claimed. |
| On-screen text is not Latin (Chinese, Japanese...) | Use a CJK font stack; check every glyph renders (monospace fonts silently swap missing glyphs, e.g. `≈` became `=`). |
| The page will be published as a web page | Deliver the HTML; keep the live preview loop and the click-to-play audio. |

#### Rules that prevent the common failures

- **Pure function of time.** No `requestAnimationFrame` state, no CSS animations, no accumulated physics: compute each frame from `t` alone, or the render and the preview disagree.
- **A hand-drawn line boils, it doesn't jitter.** When a film sets `LOOK.wobble`, change the wobble seed every 4 frames (`LOOK.boil: 4`), not every frame. Every frame reads as noise; ~7.5 changes a second reads as hand-drawn.
- **Rounded forms for bodies.** Build figures from ellipses and rounded rectangles. Raw polygons with few points read as signs (a pentagon hand, a box torso).
- **Pick the angle that makes the pose read.** A long body with stubby limbs from the side reads as a caterpillar; the same pose from the front (foreshortened) reads as a baby on its tummy.
- **Draw back to front, explicitly.** Back hair, then body, then neck, then face, then front hair. Most "something covers the face" bugs are draw order.
- **Hit points on cuts and actions.** Every cut and every visible action is in `EVENTS`/`CUES`; the soundtrack lands on them (see `soundtrack`).
- **Text never collides.** Claim every text box and key object; `layout-check` must print CLEAN. A caption overlapping a monitor edge or a face looks careless, and eyes on a contact sheet miss it.

#### Files

- `templates/starter.html`: drawing library (ink, illustration, flat/blueprint primitives, labels, paper, filtered layers), `withCamera`, `claim`/`placeFree`, and a storyboard-driven two-shot skeleton.
- `scripts/render.mjs`: MP4 / stills / contact sheet. `window.CUES` and `window.SCORE` are optional: on a full render it writes `<out>.cues.json` and muxes the SCORE soundtrack (no SCORE = silent MP4). Needs an even canvas size.
- `scripts/asset-audit.mjs`: static scan + live network check for anything loaded or embedded.
- `scripts/layout-check.mjs`: reads `window.LAYOUT` over the whole film and lists text collisions with their times.
- `references/storyboard.md`: beat grid, shot list, blocking, continuity and story logic.
- `references/techniques.md`: tested drawing techniques (ink, spot-color print, single-line engraving, words as shapes, marker fills, illustration shapes).
- `references/forms.md`: structure notes per form.
- `references/character.md`: only when there's a character.
- `references/qc.md`: the self-check list.

Requirements: Node 18+, ffmpeg, Chrome (or `npx playwright install chromium`), and `npm i playwright-core` in the folder you run the scripts from (your project, not the skill folder).

### reference `skills/javascript-animation/references/character.md`
Source: https://github.com/iart-ai/motion-skills/blob/master/skills/javascript-animation/references/character.md

### Characters (only when one appears in more than one scene)

#### Design it once, alone, before the scenes

Render the character by itself in every expression and pose the storyboard needs (e.g. eyes open / asleep / smiling / crying; mouths; the 2-3 poses). Look at that one sheet and fix it there. A character problem found inside the full film costs a whole re-render per attempt; found on the sheet it costs one still.

To render it alone, add a temporary first shot that draws only the character in a grid of expressions and poses, and take a still of it (`--stills 0`); remove the shot afterwards. This is a self-check. Don't stop to ask the user to approve it.

Write the character as one function with options, e.g. `hero(cx, cy, r, { eyes, mouth, lookX, lookY, rot, sway })`, so every scene draws the same person.

#### Anchor points

Expose the places props attach to (mouth, hands, feet) as functions of the character's position, size and rotation, e.g. `mouthOf(cx, cy, r, rot)`. Place bottles, cards and toys from those anchors. Hard-coded coordinates drift the moment the character moves, and the bottle ends up nowhere near the mouth.

#### From photos to a character (only if the user gave photos)

1. List the 3-5 features that make this person *them*: for a baby it might be hair that sticks straight up, very full cheeks, a particular printed onesie, a tiny fist. Ignore everything else.
2. Exaggerate those features and simplify the rest. A likeness comes from the signature features, not from accuracy.
3. For babies and cute characters: big head, features set low on the face, small widely spaced eyes with a highlight, soft blush. Features high on the face read as older.
4. Pull real colors and objects from the photos: the actual stroller, bathtub, blanket print, room colors. These make the piece feel like *theirs* more than facial accuracy does.
5. Stay clearly stylized. A near-realistic drawing of someone the viewer knows well reads as uncanny; a cartoon doesn't.
6. Photos are for looking at locally. Never upload them, embed them, or put them in anything published.

Grown-ups next to a baby (a family portrait): tell them apart by hair (long, tied, bob, short, buzz), glasses, clothes color and what they hold, rather than facial detail.

#### Poses that read

- Pick the camera angle that makes the pose unmistakable. Tummy time from the side is a long blob with stubby arms (it reads as a caterpillar); from the front it's a head, shoulders, two forearms on the mat and feet peeking up behind.
- Every head sits on a neck or shoulders. A gap between head and body reads as a floating head.
- Hands: rounded mitt + thumb, never a polygon.
- Draw back to front: back hair, body, neck, face, front hair, then anything held in front.
- Hair: a few curved, tapering strands of different lengths leaning together read as hair; evenly spaced identical spikes read as a crown or a sea urchin.

### reference `skills/javascript-animation/references/forms.md`
Source: https://github.com/iart-ai/motion-skills/blob/master/skills/javascript-animation/references/forms.md

### Forms

Infer the form from the brief; don't ask unless nothing points anywhere. These are structure notes, not templates: adapt them to the subject.

#### Story (a character, something happens)

- 2-5 s per shot, grouped into a few scenes. One beat per shot.
- A title beat (2-4 s), a middle that changes something, an ending that lands and **holds** (let motion stop before the last line appears).
- Wordless works (Kevin Ngo's watermelon piece has no text). If there are captions, keep them short and bilingual only if the audience is.
- A recurring character carries the film: see `character.md`.
- One specific, human detail beats general adjectives (the name on a mug, the one sock that never matches).

#### Explainer (make a mechanism clear)

- Open on the question (or a cloud of questions), not the answer.
- One mechanism step per scene, numbered if the audience needs a map.
- Show causality, not labels: things fall, fill, count up, fade away, because of the previous thing. (In the newborn-vision example, photons land on cones and a counter shows how much light each eye catches.)
- An on-screen gauge or counter that persists across scenes turns a sequence into a chain.
- End with a one-line recap of the chain.
- Every fact on screen needs a source you can name. Put the sources next to the piece (e.g. a README).

#### Poem / ambient

- No plot; a mood and 2-3 images that transform into each other.
- Slower: 6-10 s per image, long crossfades, very little text.

#### Loop

- The last frame must equal the first. Build every motion from `Math.sin(2πt / DUR)` (or anything periodic in DUR) so the seam is invisible.
- Check the seam: render stills of frame 0 and frame FRAMES-1 side by side.

#### Interactive page (not a video)

- Same drawing code, but deliver the HTML: keep the preview loop, add hover/click where it helps.
- Still keep `draw(frame)` pure so a preview video can be rendered for sharing.

### reference `skills/javascript-animation/references/qc.md`
Source: https://github.com/iart-ai/motion-skills/blob/master/skills/javascript-animation/references/qc.md

### Self-check before delivering

Scripts first: `asset-audit` CLEAN, `layout-check` CLEAN, `sync-check` passing (a remaining STARTLE is acceptable only on a deliberate stinger you can name). Then the two passes by eye below.

The agent runs this; the user never sees it. Open the contact sheet (`render.mjs page.html sheet.jpg --sheet 1`; it steps off scene cuts so dip frames don't look like blank ones) and go down the list. Fix, render stills of the changed frames, and check again.

#### Frames

- [ ] No blank or near-blank frames except the intended dips at cuts.
- [ ] Every scene reads in one second: can you say what's happening from the thumbnail alone?
- [ ] `layout-check.mjs` prints CLEAN (every text box and key object claimed). Eyes miss these: a "sent" label sitting on a monitor's edge passed two human looks.
- [ ] Text fits its box, doesn't overlap a face or a key object, and every glyph renders (monospace fonts swap missing glyphs silently: `≈` showed up as `=`). Non-Latin text uses a CJK font stack.
- [ ] Labels that type on: the box grows with the text (a full-width box with two letters in it looks broken).

#### Shapes and figures

- [ ] Each shape reads as the thing it is. Few-point polygons read as signs (a pentagon hand, a box torso); rebuild them from rounded forms.
- [ ] Silhouettes read: a pose that looks like something else (a baby on its tummy that reads as a caterpillar) needs a different angle, not more detail.
- [ ] Nothing floats: heads sit on necks/shoulders, props touch the hand or mouth that holds them (place props from anchor points).
- [ ] Draw order is right: nothing covers a face; back hair is behind the body.
- [ ] A recurring character looks the same in every scene.

#### Storyboard conformance

- [ ] A still at the action beat of every shot matches its storyboard row: actor where the blocking says, doing what the row says, and the cause of the action visible.
- [ ] The gag/metaphor reads without explanation (someone seeing the frame cold understands it). A deliberate misspelling read as our own typo means the picture didn't carry it.

#### Staging

- [ ] Objects rest on something (a monitor on a desk with a stand), people have feet on a floor, nothing hovers unless that's the point.
- [ ] Figures are distinct from the background they stand on (legs the same value as the floor disappear).

#### Director pass (contact sheet at 2 fps)

- [ ] Pace fits the form (pace table in `storyboard.md`): quick for comedy, slow and held for ambient or lullaby. The failure is a hold with nothing happening, not a long shot.
- [ ] Framing varies (wide / medium / close / extreme close); at least one push-in or pull-out.
- [ ] No dead frames: every shot has something alive (a camera drift, a breathing motion, light changing), even when it's slow.
- [ ] Every visible action has its sound in `EVENTS`.
- [ ] The look fits the audience and matches the look brief (style, palette, line, ground, type). For an adult audience, no accidental defaults: everything rounded, outlines on every shape, many equal saturated colours, flat front-on staging, always-centred subjects.
- [ ] It doesn't look or sound like your previous piece.
- [ ] Not the generated default: no black/navy ground with a glow nothing asked for, no small subject in a mostly empty frame (the subject takes most of the still), no step numbers, timecodes or placeholder names.

#### Motion

- [ ] A hand-drawn line boils at ~7.5 changes/s (every 4 frames), not every frame.
- [ ] Endings hold: the last line appears after motion has settled.
- [ ] Loops: frame 0 and the last frame match.

#### Facts and assets

- [ ] Every fact on screen has a source you can name.
- [ ] `node scripts/asset-audit.mjs page.html` prints CLEAN.
- [ ] If there's a soundtrack: `node ../soundtrack/scripts/sync-check.mjs out.mp4` passes (on the beat, no startle).
- [ ] Private material (family photos, names) stays local and out of anything published.

### reference `skills/javascript-animation/references/storyboard.md`
Source: https://github.com/iart-ai/motion-skills/blob/master/skills/javascript-animation/references/storyboard.md

### Storyboard, blocking and the beat grid

Write these before any drawing code. They are data in the page (`BPM`, `SECTIONS`, `SHOTS`, `EVENTS`, blocking constants), not notes: the scenes, the camera and the soundtrack all read them, so picture and sound land together by construction.

The starter already has the skeleton. This is a self-check step: don't stop to ask the user to approve the storyboard. Deliver it with the film (e.g. as `storyboard.md`) so they can point at a shot to change.

#### 1. Beat grid

- Pick a tempo from the mood of this film. `b(n)` is the n-th beat in seconds.
- Pick a shape for the sections that fits the piece, for example:
  - **escalation**: intro, build, peak, break, payoff (comedy, reveals)
  - **steady**: one texture that breathes and evolves, no drop (ambient, lullaby, poem)
  - **steps**: a short motif per step, a pause between steps, a resolve at the end (explainers)
  - **verse/return**: a theme, a contrast, the theme again (stories)
  A short silence before a payoff is a strong beat when the piece has one; a lullaby may never need it.
- Every cut and every visible action sits on a beat or a half beat.

#### 2. Shot list

One row per shot. Pick the pace from the form:

| Form | Typical shot length |
|---|---|
| Comedy, hype | 1-3 s |
| Story | 2-5 s |
| Explainer | 3-6 s (one idea per shot) |
| Lullaby, ambient, poem | 5-10 s, long dissolves |

A long shot is fine; a long shot where nothing is alive is not.

| # | from–to (beats) | framing | camera move | what happens (the action) | blocking | action lands on | sound | transition |
|---|---|---|---|---|---|---|---|---|
| 4 | 12–16 | close-up | slow push | the kettle starts to whistle and the lid rattles | kettle centre-left; steam rises out of frame top right | beats 13, 14 (rattles), 15 (whistle) | tick, tick, whistle | match cut on the steam |

- **Vary framing**: wide, medium, close, extreme close. Scale changes are what makes a short feel cinematic.
- **Keep every shot alive**: a slow push or drift on the camera, or at least one secondary motion (smoke, breathing, light changing), at whatever pace the form wants.
- **Vary transitions**: hard cut, match cut, push into / pull out of an object (a screen, a window, an eye). Save the dip-to-paper for chapter breaks.

#### 3. Blocking: one world, many cameras

This is how a story or an explainer holds together. A film that is neither (a title sequence, a film of type, a showreel) holds together by rhythm and one visual idea, and may cut between worlds; its blocking is per world.

- Put every character and prop in **one continuous world** with a track over global time (where it is, its pose, its expression). Shots are only cameras looking at that world (`withCamera`). A cut then can't break continuity: the end of one shot is literally the start of the next.
- Continuity rules the world model doesn't give you for free:
  - **Carry something over every cut**: the same object crosses the cut, or the camera pushes into a detail that becomes the next scene.
  - **Screen direction**: something moving right keeps moving right across a cut.
  - **Props, light and time of day persist**: what's in a hand stays in the hand; night doesn't become day without a transition. Share the sky between a window in the room and the world outside.
- **Staging that reads as real**: things rest on surfaces (a monitor on a desk, with a stand), people have feet on the floor, objects don't hover unless that's the joke. Someone at a computer reads best over the shoulder, with the screen facing the camera.

#### 4. Story logic

- **Every beat is caused by the previous one.** "Does A, then notices B" is flat; "doing A causes B" is a chain the audience feels. Escalation should be causal.
- **Show the metaphor in the picture.** If an object stands for an idea, draw the idea onto it, visibly. A label next to an unexplained picture doesn't land.
- **Punchlines get their own shot**: a reveal (what happened), then a reverse shot of the reaction (the face). Cut between them on a beat.

#### 5. Events

`EVENTS` lists every visible action with a sound: `[[seconds, 'soundName', arg], ...]`. The scenes trigger the action at the same time; the score (soundtrack skill) plays its sound. One list, two readers.

#### 6. Check the picture against the storyboard

After the first render, take a still at the action beat of every shot (`render.mjs page.html shot --stills ...`) and read it against its row: is the actor where the blocking says, doing what the row says, and can you tell what just happened? Most "the video doesn't match the script" problems are blocking that was never written into the tracks.

### reference `skills/javascript-animation/references/techniques.md`
Source: https://github.com/iart-ai/motion-skills/blob/master/skills/javascript-animation/references/techniques.md

### Drawing techniques

Techniques, not presets. Each one is a way of making marks; the palette, scale and combination come from the subject (see "Derive the look" below). All snippets assume the helpers in `templates/starter.html` (`ctx`, `W`, `H`, `rng`, `hash2`, `clamp`, `lerp`, `ink`, `fill`, `tracePath`, `J`, `circle`, `rect`, `arc`, `resample`).

**How tested each one is** (be honest with the user about this):

| Technique | Status |
|---|---|
| 1. Ink line (hand-drawn) | Used across two full films |
| 2. Illustration shapes (picture-book) | Used across a full film |
| 3. Spot-color print (riso) | Renders correctly as a still; not yet used in a full film |
| 4. Single-line engraving | Renders correctly as a still; not yet used in a full film |
| 5. Words as the shape | Renders correctly as a still; not yet used in a full film |
| 6. Marker / gouache fill | Renders correctly as a still; not yet used in a full film |
| 7. Cinematic flat + blueprint | Used across a full film (the "fix one line" example) |


#### Derive the look

Before drawing, write down what the subject is made of and let that pick the marks:
- a newborn's-vision explainer: black-and-white cards, so ink on paper, one warm accent;
- a baby's day for the family: soft, picture-book shapes, the actual colors of the nursery;
- a typhoon explainer: wind and water, so words-as-shape spirals, blues;
- a print-shop or zine topic: spot-color layers.

Two different subjects should not come out looking alike. Don't carry a palette over from the example or an earlier piece.

#### 1. Ink line (in the starter)

`ink(pts, { w, col, seed, amp, passes })` strokes a path through two-frequency noise; with `LOOK.wobble` set, edges wobble like a pen and the path is stroked twice (a full line and a thinner, fainter second pass). With `wobble: 0` it is one steady line. `fill`, `hatch` (parallel strokes clipped to a shape), `withShadow` (the same shape offset a few px in a translucent ink) and the paper texture complete the look. Set `LOOK.boil: 4` so the wobble changes ~7.5x per second.

Tuning: `amp` 1-2.5 px (higher is sketchier); two passes for pen, one for marker; hatch `gap` 6-12 px, alpha 0.2-0.4.

#### 2. Illustration shapes (in the starter)

`shape(pts, col, { shadow, shade, tex, lw, line })`: base fill, a darker rim toward the bottom-right (fill dark, then the shape again nudged up-left), a few translucent lighter brush strokes, and an outline in a darker tint of the fill (`tint(col, .6)`), never flat black. Add `blush(x, y, rx, ry)` for soft radial cheeks or glows. Keep the ink wobble low (`amp` ~1) so it reads as illustration, not sketch.

#### 3. Spot-color print (risograph)

Draw each ink color on its own layer, knock it slightly out of register, grain it, then multiply. Overlaps produce new colors for free.

```js
function spotLayers(layers, { offset = 4, grain = .18, seed = 1 } = {}) {
  // layers: [{ color, draw: () => { /* fill shapes with any color; only the alpha is used */ } }, ...]
  const r = rng(seed);
  for (const L of layers) {
    const c = document.createElement('canvas'); c.width = W; c.height = H;
    const main = ctx; ctx = c.getContext('2d'); L.draw(); ctx = main;          // shape mask
    const x = c.getContext('2d');
    x.globalCompositeOperation = 'source-in'; x.fillStyle = L.color; x.fillRect(0, 0, W, H); // tint
    x.globalCompositeOperation = 'destination-out';                               // ink grain
    for (let i = 0; i < W * H / 60; i++) { x.globalAlpha = r() * grain; x.fillRect(r() * W, r() * H, 2, 2); }
    ctx.save(); ctx.globalCompositeOperation = 'multiply';
    ctx.drawImage(c, (r() - .5) * offset * 2, (r() - .5) * offset * 2);           // misregistration
    ctx.restore();
  }
}
```

Usage: `spotLayers([{ color: '#ff4f8b', draw: () => fill(circle(200, 230, 140), '#000') }, { color: '#1f9e9a', draw: () => ... }], { seed: 4 })`. Two or three inks; any fill color inside `draw` works (only its alpha is used). It allocates a full-size canvas per layer per frame: fine for rendering, heavy for live preview at 60 fps.

#### 4. Single-line engraving

One continuous spiral whose thickness follows a brightness field you write in code (0 = dark, 1 = light). The line width is capped by the gap between turns, or everything fills in solid.

```js
function spiralShade(cx, cy, R, brightness, { turns = 40, col = INK } = {}) {
  const maxW = R / turns * .95; // never thicker than the gap between turns, or it all fills in
  ctx.save(); ctx.strokeStyle = col; ctx.lineCap = 'round';
  let prev = null;
  for (let a = 0; a < turns * Math.PI * 2; a += .04) {
    const r = R * a / (turns * Math.PI * 2), x = cx + Math.cos(a) * r, y = cy + Math.sin(a) * r;
    if (prev) { ctx.lineWidth = .3 + maxW * (1 - clamp(brightness(x, y))); ctx.beginPath(); ctx.moveTo(...prev); ctx.lineTo(x, y); ctx.stroke(); }
    prev = [x, y];
  }
  ctx.restore();
}
```

Example field, a sphere lit from the upper left:
`(x, y) => { const dx = (x - cx) / R, dy = (y - cy) / R, r2 = dx * dx + dy * dy; if (r2 > 1) return .96; return clamp(.1 + .9 * Math.max(0, -.45 * dx - .55 * dy + .7 * Math.sqrt(1 - r2))); }`

#### 5. Words as the shape

Fill a region with a repeated phrase so the words are the picture, or set a phrase along a path.

```js
function textFill(pts, phrase, { size = 18, col = INK, lead = 1.25, drift = 0 } = {}) {
  const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]);
  ctx.save(); tracePath(pts, true); ctx.clip();
  ctx.font = `700 ${size}px ui-monospace, monospace`; ctx.fillStyle = col; ctx.textBaseline = 'top';
  const unit = phrase + '  ', uw = ctx.measureText(unit).width;
  for (let y = Math.min(...ys), row = 0; y < Math.max(...ys); y += size * lead, row++) {
    const x0 = Math.min(...xs) - uw + ((row * uw * .37 + drift * (row % 2 ? 1 : -1)) % uw + uw) % uw;
    for (let x = x0; x < Math.max(...xs); x += uw) ctx.fillText(unit, x, y);
  }
  ctx.restore();
}
// Or set a phrase along any path (a spiral, a wave, an orbit).
function textOnPath(pts, text, { size = 22, col = INK, start = 0 } = {}) {
  ctx.save(); ctx.font = `700 ${size}px ui-monospace, monospace`; ctx.fillStyle = col; ctx.textBaseline = 'middle';
  let d = start, i = 0, acc = 0;
  for (const ch of text) {
    const w = ctx.measureText(ch).width;
    while (i < pts.length - 1 && acc + Math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]) < d) { acc += Math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]); i++; }
    if (i >= pts.length - 1) break;
    const [x0, y0] = pts[i], [x1, y1] = pts[i + 1], seg = Math.hypot(x1 - x0, y1 - y0), k = (d - acc) / seg;
    ctx.save(); ctx.translate(lerp(x0, x1, k), lerp(y0, y1, k)); ctx.rotate(Math.atan2(y1 - y0, x1 - x0)); ctx.fillText(ch, 0, 0); ctx.restore();
    d += w;
  }
  ctx.restore();
}
```

Good for explainers: the label and the thing become one ("warm water" rows make the sea; "air spins inward" makes the spiral).

#### 6. Marker / gouache fill

Overlapping broad strokes in one direction, each a slightly different tint, semi-opaque, rounded ends.

```js
function markerFill(pts, color, { angle = -.5, width = 26, seed = 3, alpha = .82, vary = 14 } = {}) {
  const r = rng(seed), xs = pts.map(p => p[0]), ys = pts.map(p => p[1]);
  const cx = (Math.min(...xs) + Math.max(...xs)) / 2, cy = (Math.min(...ys) + Math.max(...ys)) / 2;
  const R = Math.hypot(Math.max(...xs) - Math.min(...xs), Math.max(...ys) - Math.min(...ys)) / 2;
  const base = [1, 3, 5].map(i => parseInt(color.substr(i, 2), 16));
  ctx.save(); tracePath(J(pts, seed, 2), true); ctx.clip();
  ctx.translate(cx, cy); ctx.rotate(angle); ctx.lineCap = 'round';
  for (let y = -R; y < R; y += width * .62) {
    const v = (r() - .5) * vary;
    ctx.strokeStyle = `rgb(${base.map(c => clamp(c + v, 0, 255) | 0).join(',')})`;
    ctx.globalAlpha = alpha; ctx.lineWidth = width * (.85 + r() * .3);
    ctx.beginPath(); ctx.moveTo(-R - 10, y + (r() - .5) * 6); ctx.lineTo(R + 10, y + (r() - .5) * 6); ctx.stroke();
  }
  ctx.restore();
}
```

#### No house style

Pick the look from the subject and the audience; the techniques below are ingredients, not presets.

#### 7. Cinematic flat + blueprint (in the starter)

`flatMass(pts, col)` fills a shape with a shadow side and no outline. `guide(pts, t0, t)` draws a dashed construction outline that fades as the real thing appears at `t0` (show structures being "drawn up" before they fill in). `glow(x, y, r, [r,g,b], a)` is a soft radial light. Keep line widths constant on screen under zoom by multiplying by `PX`. Grain comes from the paper texture multiplied over the frame.

#### Depth without 3D (a road, a river, a corridor)

Put a horizon at `HZ` and a vanishing x. Give each moving thing a depth `d` in 0..1 that loops with time (`d = (k / N + t * speed) % 1`); its screen row is `y = HZ + (H - HZ) * d * d` and its scale `lerp(.08, 1.6, d * d)`. Stripes across the path at those rows rush toward the viewer; objects placed at the path edge (± half-width at that row) grow as they pass. The squared depth is what makes it read as perspective. Used for a stroller-eye view down a park path.

#### Canvas gotchas

- **Build gradients after the transform they live in.** `createRadialGradient(x, y, …)` then `translate(x, y)` moves the gradient off by (x, y) again, and the fill silently shows nothing. Translate/scale first, then create the gradient at (0, 0).
- **`ctx.filter` blur and saturate** work in headless Chrome and in the render; they are the cheapest way to show "how someone else sees it" (see `drawLayer`).
- **Monospace fonts lack many glyphs** (`≈`, arrows, CJK) and swap them silently. Check the stills; use a font stack that has the characters.
- **`-x ** y` is a syntax error** in JS; write `-(x ** y)`.

#### Motion building blocks (in the starter)

- `drawOn(pts, p)`: reveal a stroke from 0 to 1 (a line being drawn).
- `label(text, x, y, { p })`: a paper-tape tag that types on; its box grows with the typed text.
- `drawLayer(fn, filter, clip)`: draw into an offscreen layer and composite with a CSS filter (`blur()`, `saturate()`, `contrast()`) and optional clip, e.g. a before/after slider.
- Easing: `ease`, `easeOut`, `back` (overshoot pop), `prog(t, a, b)` for a 0-1 ramp between two times.

---

## SKILL `skills/lower-thirds`
Source: https://github.com/iart-ai/motion-skills/blob/master/skills/lower-thirds/SKILL.md

---
name: lower-thirds
description: Make animated lower thirds and other broadcast overlays (name straps, corner bugs, subscribe reminders, scripture or song titles) as transparent video files, drawn frame by frame in JavaScript on a canvas and rendered to WebM with alpha for OBS and browsers, or ProRes 4444 for Premiere Pro, DaVinci Resolve and Final Cut. Use when someone wants a lower third, a name title, a chyron, a stream overlay, a corner bug, or any graphic with a transparent background to lay over their own footage or livestream.
---

### Lower thirds

A lower third is the name-and-role graphic in the bottom part of the frame that says who is speaking, laid over footage the graphic never sees. The deliverable is a file with an alpha channel: everything you do not draw stays see-through.

You copy `templates/lower-third.html` into the working folder, write the design into it, check it with `scripts/render.mjs`, and render the files. Run the script from the working folder (`node <this skill>/scripts/render.mjs …`); outputs land there. Make it in one go: don't ask questions the brief already answers or a sensible default covers, and list the defaults you chose when you deliver.

#### 1. Read the brief

- **The words, exactly as they should read**: names, roles, show name, handle, scripture reference, song title. Keep the user's spelling and punctuation (setting a line in capitals is styling; the words stay theirs); never invent a title or a surname. If they give no second line, use their own words for one (what the stream is about) or leave it out.
- **How many cards**: each person or item is one entry in `CARDS`, rendered to its own file with the same design. Add fields when a card needs more than `title` and `sub`.
- **Where it goes**: OBS or a stream → WebM only; a web page → WebM plus the Safari HEVC copy (`references/delivery.md`); Premiere Pro, DaVinci Resolve, Final Cut → ProRes 4444 `.mov`; both named → both; a phone editor or tool without alpha → an MP4 on a green ground for chroma key. Not said: WebM and `.mov`.
- **The look**: the show, the brand colours, the mood (news, podcast, gaming, documentary, church, corporate). The design comes from this, not from the template.
- **Defaults when not given**: 1920×1080 at 30 fps; about 8 seconds (under a second in, a still hold of 5–6 seconds, half a second out); lower left; silent.

#### 2. Design it for this show

The template's `drawGraphic` is a working example of the structure, not the look: rewrite it for the brief. What holds for every design:

- **Legible over any footage.** The graphic cannot know what is behind it, so text sits on its own backing (a panel, a bar, a band, a heavy shadow). Thin light text straight on the picture disappears on a bright shot.
- **Inside title-safe.** Keep every pixel at least 5% in from each edge (`SAFE` in the template is 6%). The lower third lives in the bottom third; a corner bug in a corner; the middle of the frame stays empty for the speaker.
- **Small.** A name strap covers a few percent of the frame; the name is roughly 50–80 px tall at 1080p, the role about half that.
- **Still while it's being read.** The motion is in the build-in and build-out; the hold does not move, or moves so little it doesn't pull the eye (one slow sheen at most).
- **Starts and ends empty.** The first and last frames have nothing in them, so the clip never pops on or cuts off in the edit. Keep `LEAD` and `TAIL`.
- **The words are never cut.** Use `fit()` so a long name shrinks to its box instead of overflowing it, and size every wipe or clip to the widest thing it reveals. Check the longest entry in `CARDS`.
- **Fonts**: one Google Fonts `<link>` per family with the weights and italics you use, and every face you draw with listed in `FONTS` (`'700 Inter'`, `'italic 400 Libre Baskerville'`), so nothing renders in a fallback font. Many serifs (Cormorant, EB Garamond, Playfair Display) draw old-style numerals that drop below the line, and canvas can't switch them to lining ones: if the card has digits ("Psalm 1:3", "Episode 12"), pick a face with lining numerals (Lora, for one) and check the stills.

Several things on screen (a host strap, a guest strap, a corner bug for the whole segment) can be one page with their own timings, or one page per graphic when the editor needs to place them separately; say which you did.

#### 3. Check it

```bash
node render.mjs page.html --check                                    # fonts, transparency, empty first/last frame, title-safe, timing
node render.mjs page.html shot --stills 3s                           # the hold, full frame, over a checkerboard, dark and light footage
node render.mjs page.html in.jpg --sheet 0.1 --in                    # the build-in, frame by frame, cropped to the graphic
node render.mjs page.html out.jpg --sheet 0.1 --out                  # the build-out (both read window.PHASES)
```

`--check` must pass, but it can't see text cut off by a wipe or text that's hard to read: your eyes do that. In the stills, every word reads over both the dark and the light ground and the spacing is even. In the sheets, nothing jumps, no text shows before or outside the part of its panel that is revealed, none gets cut mid-hold, and the build-out is as clean as the build-in. Check every entry in `CARDS` (`--card N` counts from 0: `--card 1` is the second). Fix and look again until it holds up.

#### 4. Render and deliver

```bash
node render.mjs page.html maya-chen.webm                    # VP9 with alpha
node render.mjs page.html maya-chen.mov                     # ProRes 4444 with alpha (large)
node render.mjs page.html daniel-ortiz.webm --card 1        # the next card
node render.mjs page.html maya-chen-4k.webm --scale 2       # 3840x2160
node render.mjs page.html maya-chen-green.mp4 --ground '#00ff00'
```

The script refuses an MP4 without `--ground` (H.264 has no alpha) and confirms that WebM and `.mov` files really carry an alpha channel, by decoding a frame from the hold. Hand over the files, the page (they can change a name and re-render), and how to use them in their tool from `references/delivery.md`, in two or three lines (a web page also needs the Safari file described there). Say what you chose that they didn't ask for.

Needs: Node 18+, `npm i playwright-core` in the working folder or any folder above it, ffmpeg, and Chrome (or `npx playwright install chromium`).

### reference `skills/lower-thirds/references/delivery.md`
Source: https://github.com/iart-ai/motion-skills/blob/master/skills/lower-thirds/references/delivery.md

### Using the files

| Tool | File | Notes |
|---|---|---|
| OBS Studio | `.webm` | Media Source (below) |
| OBS Studio, live text | the page | Browser Source with `?obs` (below) |
| Premiere Pro | `.mov` (ProRes 4444) | Premiere does not read WebM alpha: the see-through areas would come in black |
| DaVinci Resolve | `.mov` | If edges look dark or haloed, set Clip Attributes → Alpha Mode to Straight |
| Final Cut Pro | `.mov` | Drop it on a connected clip above the footage |
| Web page | `.webm` (+ HEVC `.mov` for Safari) | See [On a web page](#on-a-web-page) |
| An editor without alpha | `.mp4 --ground '#00ff00'` | Remove the green with its chroma key; thin text may fringe |

#### OBS: Media Source

1. In the scene, **+ → Media Source**, pick the `.webm`.
2. Untick **Loop**; tick **Restart playback when source becomes active**.
3. Place it above the camera source. The file is full-frame 1920×1080 with the graphic already in position, so leave it unscaled at 0,0.
4. To fire it on cue, give the source a **Show/Hide** hotkey in Settings → Hotkeys: showing it plays it once.

One file per card: add a source per guest and show the one who is speaking.

#### OBS: Browser Source (change the name without re-rendering)

The page itself is transparent and plays in OBS.

1. **+ → Browser Source**, untick **Local file**, and set the URL to `file:///full/path/to/page.html?obs&card=0` (`card` picks the entry of `CARDS`, counting from 0).
2. Width 1920, height 1080.
3. Tick **Refresh browser when scene becomes active** so it plays from the start each time.

With `?obs` the page plays once and stays empty; add `&loop` to repeat. Edit `CARDS` in the page and refresh the source to change a name.

#### On a web page

Chrome and Edge play the WebM with its alpha. Safari does not play VP9 alpha; it plays HEVC with alpha, which ffmpeg can only encode on macOS (`hevc_videotoolbox`):

```bash
ffmpeg -c:v libvpx-vp9 -i lower-third.webm -c:v hevc_videotoolbox -alpha_quality 0.75 -tag:v hvc1 -b:v 2M lower-third-safari.mov
```

List the HEVC source first; browsers that can't play it fall through to the WebM:

```html
<video autoplay muted playsinline>
  <source src="lower-third-safari.mov" type='video/mp4; codecs="hvc1"'>
  <source src="lower-third.webm" type="video/webm">
</video>
```

#### ProRes from an existing WebM

`render.mjs` writes ProRes 4444 straight from the frames, which is best. To convert a WebM you already have, decode it with libvpx so the alpha survives:

```bash
ffmpeg -c:v libvpx-vp9 -i lower-third.webm -c:v prores_ks -profile:v 4444 -pix_fmt yuva444p10le lower-third.mov
```

---

## SKILL `skills/talking-head-b-roll`
Source: https://github.com/iart-ai/motion-skills/blob/master/skills/talking-head-b-roll/SKILL.md

---
name: talking-head-b-roll
description: Add b-roll motion graphics to a talking-head video. Transcribes the recording with word timings, decides line by line when the speaker is shown, when a graphic is laid over them and when a full-frame graphic covers them, draws each graphic from what is actually said (numbers, comparisons, steps, key words) in JavaScript on a canvas, and renders the finished MP4 with the original sound, plus the b-roll alone with alpha for an editor. Use when someone has a recording of a person talking to camera (a talking head, a spoken explainer, a course lesson, an ad read, a podcast clip) and wants it more engaging to watch, wants b-roll, or wants motion graphics added to it.
---

### Talking-head b-roll

The user's recording is already good: the words and delivery are final. A talking head alone is dull to watch, so the film's job is to decide, for each stretch of speech, what the picture shows. The voice never stops; only the picture changes.

The recording is never cut, moved, cropped or scaled. Everything you make is a layer drawn above it: transparent where the speaker should show, opaque where a graphic covers them. `scripts/render.mjs` lays that layer over the recording and keeps its sound.

Make it in one go: don't ask questions the recording or a sensible default answers, and list what you chose when you deliver. Work in a folder that holds the recording and run the scripts from there; outputs land there. Below, `<skill>` is this skill's folder (the one holding this file).

#### 1. Transcribe

```bash
node <skill>/scripts/transcribe.mjs talk.mp4            # → transcript.json, and prints every line with its start and end
```

It prints the video's size, frame rate and length (they go into the page) and the transcript split at sentence ends, with every word timed in `transcript.json`. Read the whole transcript before deciding anything. It uses local whisper.cpp when installed, otherwise `ELEVENLABS_API_KEY`; with neither, it prints how to set one up. Pauses come from the audio itself, so the gaps between sentences are where the speaker actually stops; times inside a sentence are within a few tenths of a second. A transcript can mishear a figure: if one doesn't add up with the rest of what is said, keep it off screen and say so when you deliver.

#### 2. Plan: three treatments

**A. Speaker.** The video alone, nothing over it. Use where the person is the point: the opening line, a personal opinion or story, an emotional beat, the call to action, the closing line.

**B. Overlay.** The video stays visible; a transparent motion layer sits on top: a keyword or short phrase, a number counting up, an icon, an arrow, a logo, a short list building item by item. Use when a line has one concrete thing worth seeing while the speaker is still worth watching. Keep overlays toward the edges and the top or bottom third, where they will not sit on the speaker's face. One idea on screen at a time; it leaves when the line moves on.

**C. Cover.** An opaque full-frame motion scene hides the speaker while their voice carries on. Use when the line is better shown than said by a face: numbers and comparisons, a process or sequence of steps, how something works, a product or interface, anything with three or more parts. The motion should explain the line, not decorate it.

Split the transcript into lines at sentence or clause ends. Give each line A, B or C with a one-sentence reason, and say what B or C shows. Then check the rhythm:

- Open on A, so the viewer meets the person; close on A.
- No stretch of A longer than about 8 seconds; break it with B or C.
- A C stretch runs about 3–8 seconds; return to the speaker between C stretches so the film does not become a slideshow with a voice-over.
- Plan treatment changes at line boundaries and overlay reveals at the words they illustrate; choose which elements lead or synchronize using the timing rules below.
- Prefer fewer, clearer treatments over a change every line.

##### Visual timing: decide per beat

Choose timing for each meaningful element, not once for the entire B-roll layer. Record its spoken word/phrase, timestamp, timing choice and a short reason in the plan:

| Timing | Use for | Clock |
| --- | --- | --- |
| Lead by about six frames | Context the eye can prepare: axes, cards, objects, process structure | `s.now` |
| Sync to the relevant word | New key facts: amounts, percentages, prices, ranks, final chart values | `s.audioNow` |
| Wait for the reveal | Punchlines, negations, withheld answers and conclusions | `s.audioNow`, gated at the revealing word or phrase |

For “revenue grew 30%,” bring in the chart structure early, then make 30% readable and land the final bar value together on “30%.” Synchronization means the information is readable or settled, not merely that a long fade/count-up has started. Preparatory motion can start earlier, but must not reveal the answer early. Previously stated values can remain visible as context.

Keep `SCENES.from/to` and word anchors in original transcript seconds. The template advances the structure clock by `VISUAL_LEAD_FRAMES / FPS` (default six frames: 240 ms at 25 fps, 200 ms at 30 fps). `s.now`, `t`, `s.in` and `s.out` follow that clock; `s.audioNow` remains actual playback time. Gate each synchronized fact with `s.audioNow >= wordStart`. Do not shift anchors as well, or retime the completed layer in the editor. Use `VISUAL_LEAD_FRAMES = 0` for exact-sync requests; within a mixed scene keep factual and withheld content on the audio clock.

Keep the recording, audio, captions and film length unchanged. Check that a shifted scene exit does not hide a synchronized reveal or cut its readable hold short; extend/replan that scene and its neighbor when needed. Preserve a speaker-only opening and closing. Listen around the anchors: estimated word times are not guaranteed frame-accurate. This is an editorial default informed by our sample review, not a universal perceptual rule.

For comparison, keep the visuals fixed and review with sound. `scripts/compare-timing.py` is only the older whole-layer shift experiment: feed it a zero-lead baseline alpha layer, never a selectively timed or already advanced layer. It cannot validate these per-element choices.

Full burned-in captions are not part of this: add them only when the user asks. A B overlay's text is a few key words, not the sentence being spoken.

Text on screen uses words the speaker actually says, or numbers and names from the transcript or the user's materials. Do not invent figures, claims or quotes.

#### 3. Build the page

Copy `<skill>/templates/b-roll.html` next to the recording as `page.html` and set:

- `VIDEO`, `W` × `H` (the video's shape: 1920 × 1080, or 1080 × 1920 for vertical; a 4K file can keep a 1920 × 1080 page), `FPS`, `DURATION`, from what `transcribe.mjs` printed.
- `FACE`: where the speaker's head is (with hair, and a little room around it), as fractions of the frame. `node <skill>/scripts/render.mjs page.html face --stills 2s,20s --face` shows the recording with the box; adjust until it holds the head in every still.
- `SCENES`: one entry per B or C stretch, `{ from, to, kind: 'overlay' | 'cover', draw }`, times taken from the word timings in `transcript.json`. Everything not in a scene is A. Two scenes can meet (one's `to` is the next one's `from`); a sliver of the speaker between them reads as a flicker.
- One `draw(t, s)` per scene, written for what that line says. The template's two (a keyword card and a synchronized number) show the structure, not the look. `s.in` and `s.out` give the entrance and exit; `s.now` is the advanced structure clock; use `s.audioNow` and the original word anchor for synchronized facts and withheld reveals.

Surfaces default to LIGHT. Go dark only when (a) the user or brand explicitly asks for it, or (b) the subject inherently lives on a dark surface (terminal/code, night sky, cinema). Neon-on-black is the cliché default of every AI video; picking it unprompted is a design failure.

Fonts: one Google Fonts `<link>` per family with the weights you use, and every face you draw with listed in `FONTS`, so nothing renders in a fallback font (rendering needs network access to load them).

#### 4. Check it

```bash
node <skill>/scripts/render.mjs page.html --check                 # the plan against the transcript and the pixels
node <skill>/scripts/render.mjs page.html film.jpg --sheet 1      # the whole film, one frame a second, over the recording
node <skill>/scripts/render.mjs page.html shot --stills 12s,20s   # full frames, to read text and spacing
```

`--check` must pass: every cover hides the speaker completely once it is in, no overlay reaches into `FACE`, every original speech anchor falls between words (the displayed graphic may lead it), nothing is drawn outside a scene, no text runs off the frame or onto other text. It warns when text sits within 3% of the frame's edge, where some players crop. It also prints the timeline with what is said in each stretch and warns about rhythm (a long stretch of only the speaker, a cover shorter than 3 s or longer than 8 s, covers back to back, not opening or closing on the speaker); a warning can stand when you have a reason, so say it.

It can't tell whether a graphic says what its line says, whether text is legible, or whether it runs off its card or across a line of a chart: look at the sheet for the flow and at stills of every scene for the text. Fix and look again until it holds up.

#### 5. Render and deliver

```bash
node <skill>/scripts/render.mjs page.html film.mp4        # the finished film: the recording, the b-roll over it, the original sound
node <skill>/scripts/render.mjs page.html b-roll.mov      # the b-roll alone with alpha: ProRes 4444 for Premiere Pro, Resolve, Final Cut
node <skill>/scripts/render.mjs page.html b-roll.webm     # the same as VP9 with alpha: small, for browsers and OBS
```

Hand over `film.mp4`, the page (open it in a browser to play the film with sound and scrub through the scenes), and the plan as a short table: time, what is said, treatment, what is on screen. Give the alpha layer too when the user edits in Premiere Pro, DaVinci Resolve or Final Cut (the `.mov`; ProRes is large, about 5 MB a second at 1080p): it goes on the track above the recording, starting at 0. Say what you chose that they didn't ask for.

Needs: Node 18+, `npm i playwright-core` in the working folder or any folder above it (or in the skill's own folder or above), ffmpeg, Chrome (or `npx playwright install chromium`), and whisper.cpp or an ElevenLabs key for the transcript.
