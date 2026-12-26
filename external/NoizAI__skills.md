# External skill bundle · NoizAI/skills

| | |
|---|---|
| Source | https://github.com/NoizAI/skills (branch `main`) |
| Licence | None found (no LICENSE file, no licence statement) |
| Copyright | — |
| Fetched | 2026-12-26 (shallow clone) |
| Pipeline step | Audio (TTS, sound FX, speech-to-text, characteristic voice) |
| Mode | link-only (summary in our own words) |

> **Precedence:** `STYLE_MONO_V2.md`, `TASTE.md`, `CHANNEL.md` and Hossein's rules always override anything below. Use this for technique, process, QA and code — never to change the look (strictly 2D paper/ink, ONE accent, no 3D/shaders/glow, Persian RTL, voice-first audio, real licensed music only, thumbnail §0.6).

**Link-only — no licence, so no text is copied.** Summary in our own words:

NoizAI's repo is a set of voice skills installed with `npx skills add NoizAI/skills`. The relevant ones for this channel:

- [`skills/tts`](https://github.com/NoizAI/skills/tree/main/skills/tts) — text-to-speech with two back ends (Kokoro running locally, or the Noiz cloud API with `NOIZ_API_KEY`). It has a simple mode and a *timeline* mode that renders speech from an SRT so each line lands at a fixed time and length, per-segment voice maps, emotion tags, and voice cloning from the user's own reference audio. Useful idea for us: SRT-timed rendering and duration control when a scratch/temp VO must match an existing beat sheet.
- [`skills/sound-fx`](https://github.com/NoizAI/skills/tree/main/skills/sound-fx) — generates 1–30 s sound effects from a text prompt (WAV/MP3/FLAC) through the Noiz API. For us: only a fallback for a missing paper/print SFX; the bundled `assets/sfx/` pack and real recorded SFX come first.
- [`skills/speech-to-text`](https://github.com/NoizAI/skills/tree/main/skills/speech-to-text) — transcription to text/timestamps; our `tools/transcribe.py` (faster-whisper) remains the default for Persian word timestamps.
- [`skills/characteristic-voice`](https://github.com/NoizAI/skills/tree/main/skills/characteristic-voice) — adds fillers, emotion and speaking presets to make TTS sound human. Not for Hossein's own narration (his real voice is the film).
- Also present but off-pipeline: `chat-with-anyone`, `daily-news-caster`, `video-translation`, `music-video`, `text-to-music` (AI music — banned for our beds).

Read the originals locally after `tools/fetch_external_skills.sh` at `external/_cache/NoizAI__skills/`.
