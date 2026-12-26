---
name: music-sfx
description: Choose and mix the music score and sound effects for a Hossein Trexu video: a calm, licensed, multi-track score and soft iPhone-like SFX synced to One-Take Portal Motion events. Use when scoring, cueing SFX for, or mixing a video.
---

# Music & SFX Skill

Read `../../CHANNEL.md` (Audio) and `/SKILL.md` (One-Take Portal Motion: section 5 Narration sync rules, section 7 Sound design). The narration is always the clearest thing in the mix.

## External skills to read for this step

> **Precedence:** `../../STYLE_MONO_V2.md`, `../../TASTE.md`, `../../CHANNEL.md` and Hossein's rules always win; external skills give technique, process and QA only — never the look, never the channel's rules. Bundles live in `../../external/` (index: `../../external/README.md`); read the named `## SKILL …` section.

- Music bed = real licensed human-made tracks ONLY (§1). AI-music skills below are API/process references, never the bed
- `Mort1d__motion-graphics-skills.md` → `motion-graphics` ref `sound-design.md` (SFX layering, sync, ducking)
- `alirezarezvani__claude-skills.md` → `video-conform` (voice + music mix, loudness normalisation, export gate)
- `Darkshanu__motion-graphics-skills.md` → `broadcast-export-qa` (deterministic ffmpeg export commands)
- `NoizAI__skills.md` (link-only) → `sound-fx` (only as a fallback for a missing paper/print SFX)
- `eachlabs__skills.md` → `eachlabs-music`; `michaelboeding__skills.md` → `music-generation`, `audio-producer-agent` (reference only — see first line)

## 1 · Music

> **[v2.1] Never synthesize the music.** A generated pad + brush tick + sub-pulse bed (built in code) was used on the 16:9 Japan film and Hossein called it awful. Music is always a real, human-made, licensed track (or several). If you cannot get a licensed track, ship the voice + SFX with no music and say so — never a code-generated bed.
- **Where to get it:** YouTube Audio Library (no attribution or as listed), Kevin MacLeod / incompetech (CC BY 4.0, exact credit), Pixabay Music (Pixabay licence), or a paid library Hossein owns. Download the file itself, keep it in `music/`, log it in `used-tracks.md`.
- **Pick by ear-proxy:** choose tracks whose own page describes the mood (calm, ambient, piano, koto…), check the BPM is ≤ ~100 and that it has no drums in the section you use; prefer the section with the least melody under dense narration.
- **Short films (≤ 2 min):** 1–2 tracks, one change at the main pivot. Long films: the multi-track plan below.
- Mood: **calm, distinctive, cinematic**: ambient, soft piano, pads, light texture. **No driving or pounding beats, no epic hits.**
- **Several tracks per video**, changing at section boundaries with 2–4 s crossfades; never one track for the whole video.
- **Fresh tracks every video**: never reuse a track from an earlier video. Keep `used-tracks.md` (title, source, licence, video).
- Energy and polish **rise toward the climax**, then settle for the ending.
- Level: about **−22 dB under the narration**. Duck under speech; let it come up a little in pauses and on title/portal moments.
- Licensing: only music with a clear **commercial / YouTube-monetization** licence (e.g. Kevin MacLeod CC BY with the exact credit, YouTube Audio Library, paid libraries). Write the required credit into the description.
- Match the video's mood and accent (e.g. Japanese-tinged instruments for the Japan video).

### Score plan template
| Section (from `sync_notes.md`) | Time | Track | Mood | Energy 1–5 |
|---|---|---|---|---|
| Hook + promise | 00:00–01:10 | A | sparse pad, curious | 2 |
| Body 1–2 | 01:10–06:30 | B | soft piano | 2–3 |
| Body 3–4 | 06:30–11:00 | C | warmer, light pulse (no drums) | 3 |
| To be fair | 11:00–13:00 | B' or D | reflective | 2 |
| Climax | 13:00–16:00 | E | fullest, still calm | 4–5 |
| Ending + end screen | 16:00–end | A' | settle, resolve | 2 |

## 2 · SFX character

> **[v2.4] Follower feedback (guidance, not law):** one viewer found SFX loud and repetitive. Check the SFX bus against the voice on phone speakers and lower it if it competes (try ~−6 dB); vary samples; keep shake/glitch hits for narrated emphasis. Judge per film — see STYLE_MONO_V2 §11.

- iPhone-like: soft taps, glassy ticks, muted plucks, gentle airy swells. Original or licensed (CC0 packs are fine); **never ripped from iOS**.
- **Sparse and consistent**: roughly one sound every 2–4 s; group staggered lists into one sound. Dense SFX (one per tiny motion, hundreds per video) sounds cluttered and unprofessional.
- Small drawn elements (an X, a check) get their own quiet sound.
- Whooshes **only at important moments**; no repetitive zoom whooshes.
- Level: clearly audible but soft, ≈ −18 to −24 dB under the voice; short soft attacks, gentle low-pass on highs.

## 3 · SFX palette for One-Take Portal Motion
The portal camera dives into a detail every ~4–10 s. `/SKILL.md` section 7 puts a whoosh on every dive; on a 15–20 min voice-over that becomes a repetitive whoosh every few seconds, which the owner dislikes. For full-length channel videos, use **two tiers** instead (the owner's rule wins over the generic table):

| Event | Sound | Notes |
|---|---|---|
| Ordinary world-to-world dive | very soft airy swell or low "breath" (≈ −26 dB) | vary 3–4 samples; skip it when the dive is under a dense sentence |
| **Section dive** (new chapter) or the big climax dive | one real whoosh / riser into a soft landing | the only true whooshes in the video |
| Object pop / pill appears | soft tap or pop | one per group, not per item |
| Check / X drawn | quiet tick / muted pluck | always its own sound |
| Counter | quiet ticks that slow down + soft final ding | ding on the word's end time |
| Chart bars / cube rise | rising plucks | one phrase per chart |
| Money / physics throw | soft coin | on landing |
| Prompt typing (UI theatre) | light key taps, low level | |
| Big reveal / surprise | gentle impact or sparkle | ≤ 1 per section |

Keep the palette identical across the video so it feels designed. Per video you may re-tune its colour (e.g. wooden/bell textures for Japan, glassy for AI).

## 4 · Cueing
- Generate the SFX cue list **from the same event times that drive the visuals** (`words.jsonl` + the motion code's absolute seconds), so sound never drifts.
- Cue sheet format: `time_s, event, sample, gain_dB` (e.g. `193.10, section_dive, whoosh_soft_02, -20`).
- After building the list, thin it: if two cues are < 1.5 s apart, keep the more important one.
- Check every SFX file exists before rendering (a missing file stops a Remotion render).

## 5 · Final mix
- Narration always clearest; check on phone speakers **and** headphones.
- Master to about **−14 to −16 LUFS integrated**, true peak ≤ −1 dBTP.
- Listen to the hook, one mid-video section, the climax and the end screen in full.

## Quality gate
- [ ] ≥ 3 tracks, none used before, all with monetization-safe licences and credits written down.
- [ ] Music ≈ −22 dB under the voice; no beat, no epic hit.
- [ ] Energy curve rises to the climax, then settles.
- [ ] Average ≥ 2 s between SFX; whooshes only on section/climax dives.
- [ ] Every X/check has its sound; counters end on a ding.
- [ ] Loudness −14 to −16 LUFS, TP ≤ −1 dBTP.

## Common mistakes
- One track looping for 18 minutes.
- Music creeping up during speech (it was too loud once; the rule now is −22 dB).
- A whoosh on every portal dive.
- Sounds placed by ear after the fact, drifting from the motion.
- Forgetting the licence credit until upload day.

## Hand-off
- → `title-description`: exact music credits.
- → `upload-publishing`: final mix inside the render; confirm no copyright claim after processing.
