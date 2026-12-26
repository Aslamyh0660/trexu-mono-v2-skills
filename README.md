# TREXU MONO v2 · 2D Editorial Print-Motion · Channel Skills

> **Strictly 2D. Paper, ink, halftone and one accent — printed, never extruded.**

![preview](docs/preview.jpg)

**TREXU MONO v2** is the upgraded 2D editorial print-motion edition of the Hossein Trexu channel skill set, built on top of [one-take-motion-mono-skills](https://github.com/Aslamyh0660/one-take-motion-mono-skills). The channel workflow, narration, audio, music/SFX, publishing and review skills are the same; **only the look of the motion graphics and thumbnails changes** — into a pure 2D Swiss/editorial print language: tactile paper + dot grid, real halftone silhouettes, hard offset shadows, marker strokes, rubber stamps, rolling odometers, terminals, gauges, charts and attention arcs, tactile print transitions (press roller, torn paper, ink bleed, giant type mask, halftone dive, shredder, invert slice, misregistration) and the `Premium / Calm-Sharp` motion language.

> **ACCENT is a per-film variable — never hardcoded.** At the start of every project, **ask Hossein which single accent colour the film should have — or derive it from the video's thumbnail** with `python tools/accent_from_thumb.py thumbnail.jpg`. The video and its thumbnail always share the exact same hex. `#E11D48` (Signal Crimson) is only the accent of the example film in `examples/trexu-mono-v2/` (the Japan AI film) — never assume it for a new film. Read [`STYLE_MONO_V2.md`](STYLE_MONO_V2.md).

**نسخه‌ی فارسی (خلاصه):**
**TREXU MONO v2** نسخه‌ی ارتقایافته‌ی سبک موشن‌گرافی کانال است: کاملاً **دوبعدی** و چاپی/ادیتوریال — کاغذ مات `#F4F2EE` با دانه و شبکه‌ی نقطه‌ای، جوهر `#0E0E0E`، هالفتون واقعی (دروازه‌ی توری، بازوی ربات، چیپ، نمودار)، سایه‌ی سخت و بدون محو، خط‌های ماژیک، مهر لاستیکی، اودومتر غلتان، ترمینال، گیج و نمودار؛ ترنزیشن‌های چاپی (غلتک چاپ، کاغذ پاره، خون‌ریزی جوهر، ماسک تایپ غول‌پیکر، شیرجه در هالفتون، کاغذخردکن، برش اینورت، خطای ثبت) و زبان حرکت `Premium / Calm-Sharp`. **هیچ 3D، هیچ لوگوی T، هیچ نشانه‌ی برش/کادر و هیچ رنگ تأکید دوم.**

> **رنگ تأکید متغیرِ هر فیلم است و هیچ‌وقت هاردکد نمی‌شود:** در شروع هر پروژه از حسین بپرس رنگ تأکید این فیلم چه باشد — یا آن را از روی تامبنیل با `python tools/accent_from_thumb.py thumbnail.jpg` استخراج کن. رنگ ویدیو و تامبنیل همیشه یکی است. `#E11D48` فقط رنگِ فیلم نمونه در `examples/trexu-mono-v2/` (فیلم ژاپن) است و پیش‌فرض هیچ فیلم جدیدی نیست. سند مرجع: [`STYLE_MONO_V2.md`](STYLE_MONO_V2.md).

A complete, agent-readable production kit for a Persian-language tech/AI explainer YouTube channel: one bold 2D editorial motion system plus every step from topic to analytics. Give this repo to any AI agent and it can direct and build the whole video.

---

## What's inside

| Path | What it does |
|---|---|
| [`STYLE_MONO_V2.md`](STYLE_MONO_V2.md) | **The visual style (binding):** locked palette, **ACCENT as a Step 0 variable (ask or derive from the thumbnail)**, 2D editorial print grammar, 8 print transitions, `Premium / Calm-Sharp` motion language, audio & mastering spec, never-list, self-test |
| [`SKILL.md`](SKILL.md) | **TREXU MONO v2 Editorial Motion** — the core style DNA and full agent workflow: transcript → beat sheet → 2D halftone & vector art → print transitions → SFX sync → beat-by-beat visual QA → encode & loudness check |
| [`skills/thumbnail/SKILL.md`](skills/thumbnail/SKILL.md) | TREXU MONO v2 thumbnails (16:9 `1920×1080` + 9:16 `1080×1920`): paper + halftone hero + accent disc, tilted accent block, stamp/underline, real logos, anti-duplication rule |
| [`CREDITS.md`](CREDITS.md) | **Every skill and repo this system was built from — with exact links** (Directly Used vs Studied / Optional Reference) |
| [`examples/trexu-mono-v2/`](examples/trexu-mono-v2/README.md) | The approved 120 s Japan AI film as reference: 16:9 thumbnail, 4×4 contact sheet, full beat table, clean Python reference engine (`engine/*.py`), fonts |
| [`docs/preview.jpg`](docs/preview.jpg) | Preview: the 120 s example's contact sheet |
| [`FROM_HARK.md`](FROM_HARK.md) | **Read first.** A letter from Hark, the agent that made the approved films: how it works with Hossein, ideas, SFX, music, delivery |
| [`TASTE.md`](TASTE.md) | **Read second.** How the owner judges a film: what he loved, what he rejected, the self-test |
| [`BEHIND_THE_SCENES.md`](BEHIND_THE_SCENES.md) | The technical side: tools, audio pipeline, code structure, transitions, render and checks (+ v2 engine pointers) |
| [`CHANNEL.md`](CHANNEL.md) | Channel profile: audience, tone, visual identity, fixed rules |
| [`template/`](template/) | Inherited Remotion project kit (`kit.tsx`, `mono.tsx`, `trans3.tsx`, fonts, `style.ts` with the `ACCENT` variable) — optional TSX route for the same style |
| [`assets/sfx/`](assets/sfx/) | The soft SFX pack used in the approved films (MIT, from reelcn) |
| [`tools/`](tools/) | `accent_from_thumb.py` (derive the accent from a thumbnail), `transcribe.py` (Persian word timestamps), `tighten_silences.py`, `mix_music.py`, `stills.sh`, `contact_sheet.py`, **v2.1:** `check_transitions.py` (mandatory transition QA), `vox_photo.py` (real photos → Vox-style print cut-outs) |
| [`CHANGELOG.md`](CHANGELOG.md) | **v2.1** fixes from Hossein's review of the 16:9 Japan film |
| [`skills/topic-ideas`](skills/topic-ideas/SKILL.md) | Find and score video topics |
| [`skills/narration-script`](skills/narration-script/SKILL.md) | Write the Persian narration (with visual beats) |
| [`skills/voice-audio-prep`](skills/voice-audio-prep/SKILL.md) | Clean the voice, get word timestamps |
| [`skills/music-sfx`](skills/music-sfx/SKILL.md) | Music bed and SFX palette |
| [`skills/title-description`](skills/title-description/SKILL.md) | Titles, descriptions, tags |
| [`skills/upload-publishing`](skills/upload-publishing/SKILL.md) | Private upload → approval → publish |
| [`skills/analytics-review`](skills/analytics-review/SKILL.md) | Weekly CTR / retention review |

> **Not bundled (kept out to stay lean and to avoid the old look):** the base repo's old example films (`examples/llm-film/`, `examples/mono-short/`, `examples/thumbnails/`, `examples/OneTake.tsx`) and the six `references/*.mp4` mood clips. Documents kept verbatim from the base repo (`FROM_HARK.md`, `TASTE.md`, `CHANNEL.md`, `BEHIND_THE_SCENES.md`) still mention those paths; where they say `examples/`, read the v2 reference in [`examples/trexu-mono-v2/`](examples/trexu-mono-v2/README.md). The old examples remain in [one-take-motion-mono-skills](https://github.com/Aslamyh0660/one-take-motion-mono-skills).

## Pipeline

```
topic-ideas → narration-script → voice-audio-prep → SKILL.md (TREXU MONO v2 motion) → music-sfx
           → thumbnail → title-description → upload-publishing → analytics-review
```

**Step 0 of the motion and thumbnail steps (never skip):** ask Hossein for the film's single accent colour **or** derive it from the thumbnail with `python tools/accent_from_thumb.py thumbnail.jpg` — then write that one hex in the single config value and at the top of the beat sheet.

## Run the example (Python reference engine)

The exact engine that built `examples/trexu-mono-v2/` (PIL + OpenCV + NumPy + ffmpeg):

```bash
pip install pillow opencv-python numpy arabic-reshaper python-bidi
cd examples/trexu-mono-v2                                  # paths inside the engine are build-time paths: edit them first
# edit the paths at the top of engine/v2lib.py (sys.path, font dir) and engine/audio_mix.py (voice, sfx, out)
python engine/scenes.py preview 1.5 14.0 44.8 102.0     # stills → preview/p_XX.XX.png
NPROC=4 python engine/scenes.py frames 0 3600            # 120 s × 30 fps
python engine/audio_mix.py                               # voice + bed + SFX → final_master.wav (−14.0 LUFS)
ffmpeg -y -framerate 30 -i frames/f_%04d.png -i audio/final_master.wav \
  -c:v libx264 -profile:v high -pix_fmt yuv420p -crf 22 -maxrate 4500k -bufsize 9000k \
  -c:a aac -ar 48000 -ac 2 -b:a 192k -movflags +faststart -shortest out/trexu-mono-v2-9x16.mp4
python engine/thumbs.py                                  # 1920×1080 thumbnail + 4×4 contact sheet
```

The inherited Remotion kit (`template/`) is the alternative: `npm i remotion @remotion/cli react react-dom`, set `ACCENT` in `template/src/style.ts`, and use `kit.tsx`, `mono.tsx`, `trans3.tsx`.

## Fixed channel rules (short)

- Strictly **2D**: halftone silhouettes, vector shapes, paper, ink — no fake 3D, no cubes, no extrusion.
- Shapes and objects carry the story; on-screen text is only short labels (≤ 6 words).
- Persian text: Vazirmatn. Latin names and numbers: Inter / JetBrains Mono, Latin digits.
- **One accent colour per film** — asked from Hossein at the start or derived from the thumbnail; never assumed, never hardcoded.
- No channel logo (no T) in videos or thumbnails, no letterbox bars, no registration/crop marks, no frame lines, no colour swatch strips.
- Music: real licensed tracks only (never a synthesized bed), calm, ~20–22 dB under the voice; SFX paper/stamp/typewriter soft and sparse; master −14.0 LUFS, True Peak ≤ −1.0 dBTP.
- Every upload is private first; publishing only after Hossein's explicit OK.

---

## Credits & skills used (links)

Full details, what was taken from each, and the "studied / optional" list: [`CREDITS.md`](CREDITS.md).

| Used for | Repo / source |
|---|---|
| Base repo & assets (structure, channel pipeline, fonts, `assets/sfx/`, `tools/`) | [`Aslamyh0660/one-take-motion-mono-skills`](https://github.com/Aslamyh0660/one-take-motion-mono-skills) |
| Parent repo | [`Aslamyh0660/one-take-motion-skills`](https://github.com/Aslamyh0660/one-take-motion-skills) |
| Motion direction & easing (`motion-art-direction`, `animation-principles`) — **directly applied** | [`iart-ai/motion-skills`](https://github.com/iart-ai/motion-skills) |
| RTL Persian typography & QA loop (`motion-design`) — **directly applied** | [`aminghaseminia/blender-animation-skill`](https://github.com/aminghaseminia/blender-animation-skill) |
| Educational framing ("explains itself on mute") — **directly applied** | [`zeative/motion-educator`](https://github.com/zeative/motion-educator) |
| Visual craft & beat-by-beat QA (`3d-designer`, `ai-video-prompts`) — **directly applied** | [`aicodedecode/awesome-muse-skills`](https://github.com/aicodedecode/awesome-muse-skills) |
| Studied / optional ecosystem references | [`Swarzox/explainer-3d`](https://github.com/Swarzox/explainer-3d) · [`@MatinSenPai` thread](https://x.com/MatinSenPai/status/2127343462731116701) · [`CloudAI-X/threejs-skills`](https://github.com/CloudAI-X/threejs-skills) · [`m-bain/whisperX`](https://github.com/m-bain/whisperX) · [`snakers4/silero-vad`](https://github.com/snakers4/silero-vad) · [`AgriciDaniel/claude-shorts`](https://github.com/AgriciDaniel/claude-shorts) · [`kajisho5/ffmpeg-skill`](https://github.com/kajisho5/ffmpeg-skill) |
