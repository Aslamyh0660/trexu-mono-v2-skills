# External skill bundle · skillandhq/creative-skills

| | |
|---|---|
| Source | https://github.com/skillandhq/creative-skills (branch `main`) |
| Licence | Apache-2.0 |
| Copyright | Copyright skillandhq contributors (Apache License 2.0; see repo LICENSE) |
| Fetched | 2026-12-26 (shallow clone) |
| Pipeline step | Motion + thumbnail layout (kinetic type, marker emphasis, editorial/Swiss/data posters) |
| Mode | vendored text, unmodified, under the licence above |

> **Precedence:** `STYLE_MONO_V2.md`, `TASTE.md`, `CHANNEL.md` and Hossein's rules always override anything below. Use this for technique, process, QA and code — never to change the look (strictly 2D paper/ink, ONE accent, no 3D/shaders/glow, Persian RTL, voice-first audio, real licensed music only, thumbnail §0.6).

## Contents

- `skills/short-video-motion-marker-emphasis-pack` — https://github.com/skillandhq/creative-skills/tree/main/skills/short-video-motion-marker-emphasis-pack
- `skills/short-video-motion-kinetic-type-carousel-video` — https://github.com/skillandhq/creative-skills/tree/main/skills/short-video-motion-kinetic-type-carousel-video
- `skills/short-video-motion-kinetic-type-event-teaser` — https://github.com/skillandhq/creative-skills/tree/main/skills/short-video-motion-kinetic-type-event-teaser
- `skills/commercial-imagery-editorial-magazine-event-poster` — https://github.com/skillandhq/creative-skills/tree/main/skills/commercial-imagery-editorial-magazine-event-poster
- `skills/presentation-reporting-swiss-grid-talk-deck` — https://github.com/skillandhq/creative-skills/tree/main/skills/presentation-reporting-swiss-grid-talk-deck
- `skills/commercial-imagery-year-in-data-poster` — https://github.com/skillandhq/creative-skills/tree/main/skills/commercial-imagery-year-in-data-poster
- `skills/short-video-motion-show-intro-outro-kit` — https://github.com/skillandhq/creative-skills/tree/main/skills/short-video-motion-show-intro-outro-kit
- `skills/social-content-chalkboard-mechanism-cards` — https://github.com/skillandhq/creative-skills/tree/main/skills/social-content-chalkboard-mechanism-cards
- `skills/social-content-marker-sketch-ig-carousel` — https://github.com/skillandhq/creative-skills/tree/main/skills/social-content-marker-sketch-ig-carousel


---

## SKILL `skills/short-video-motion-marker-emphasis-pack`
Source: https://github.com/skillandhq/creative-skills/blob/main/skills/short-video-motion-marker-emphasis-pack/SKILL.md

---
name: short-video-motion-marker-emphasis-pack
description: "给口播视频和逐字稿加马克笔手绘风格 6 种强调动效，出 9:16 和 16:9 成片、透明叠加片段、ASS 字幕与四语断行核对报告。Marker sketch emphasis pack: 6 hand-drawn effects, 9:16/16:9 MP4, alpha clips, ASS."
license: Apache-2.0
compatibility: "Python 3.9+ with Pillow 9.1+. Headless Chrome or Edge. FFmpeg with libx264, prores_ks (optional libvpx-vp9), chromakey and despill (optional with --plan-only / --no-video). Free OFL fonts listed in assets/fonts.json. Tested on Windows across en, zh, ja, ko."
metadata:
  pack: short-video-motion
  version: "0.9.0"
  author: Skilland
---

### Marker Sketch Emphasis Motion Pack

Turns the user's own talking-head video and timestamped transcript (SRT, VTT, word-timestamp JSON, or brief JSON) into **six handcrafted Marker Sketch emphasis motion effects** featuring warm tactile paper, thick charcoal marker outlines, mint or butter highlighter swipes, masking tape, sticky notes, and original hand-drawn SVG doodles:

1. **Full-Paper Marker Takeover (`marker-sheet`)** — foreground taped paper hook expanding into a full-frame warm dot-grid notebook takeover with corner tape, mint highlighter underline, an original marker stick-figure doodle, and a framed subline note.
2. **Marker Circle & Highlight Pop (`marker-circle`)** — beat-synced paper word ribbon where an animated hand-drawn oval marker loop draws dynamically around the marked keyword over a bright highlighter swatch.
3. **Sticky-Note Step Checklist (`sticky-checklist`)** — tilted taped sticky note where up to four spoken points appear in sequence, each stamped with a live hand-drawn marker checkmark on its spoken beat.
4. **Hand-Circled Metric Sketch (`number-callout`)** — ruled notebook index card with an original corner star doodle; counts progressively to the user's exact figure (verified verbatim via numeric provenance ledger; zero invented digits) and sweeps a hand-drawn marker oval around the final number.
5. **Cross-Out & Sticky Reversal (`paper-compare`)** — two-card comparison where a vigorous coral-red marker cross-out slashes the old point before the mint-highlighted sticky reversal pops in with a hand-drawn connector arrow.
6. **Behind-Subject Marker Banner (`behind-subject`)** — oversized marker-brush headline on a wide mint band placed behind the speaker via FFmpeg `chromakey` + `despill` over a warm studio paper plate when a green screen is confirmed; without a green screen, clearly explains why and automatically falls back to a taped foreground safe-zone paper banner.

One run delivers `9:16` (1080×1920) and `16:9` (1920×1080) H.264 BT.709 MP4s (original audio preserved, zero background music added), standalone transparent overlay clips per effect (ProRes 4444 `.mov` with alpha and/or VP9 `.webm` with alpha) plus `overlays/overlays.csv`, `captions_9x16.ass` / `captions_16x9.ass`, a four-language (`en`, `zh`, `ja`, `ko`) line-break and timeline audit report (`timeline-report.md`), a beat-by-beat `storyboard.md`, and peak check stills. Without FFmpeg, `--plan-only` / `--no-video` gracefully outputs ASS captions, `storyboard.md`, `timeline-report.md`, static `plan-previews/*.png`, and an offline `plan-preview.html`.

#### When to use

- Use: "Add hand-drawn marker sketch emphasis and sticky notes to my talking-head video", "Circle key words and check off my 3 takeaways on a sticky note in both 9:16 and 16:9 plus ProRes alpha clips", "Place a giant marker headline behind me on my green-screen clip", "Audit my Chinese/Japanese/Korean transcript line breaks and preview a marker storyboard in --plan-only mode".
- Not for: transcribing audio (the user supplies the SRT, VTT, or word JSON), translating transcripts, cutting or colour-grading footage, adding background music, poster-slab emphasis (`short-video-motion-talking-head-emphasis`), or dark kinetic-type emphasis (`short-video-motion-kinetic-emphasis-pack`).

#### Check the tools first

Needs Python 3.9+ with Pillow 9.1+, Google Chrome or Microsoft Edge (used headless, offline, to render marker typography, paper textures, original SVG doodles, and lossless dual-matte alpha layers), FFmpeg with `libx264`, `prores_ks`, `chromakey`, and `despill` (plus `libvpx-vp9` for `--clip-format webm|both`; optional in `--plan-only` / `--no-video` mode), and the free SIL OFL 1.1 fonts listed in `assets/fonts.json` (`references/fonts-and-delivery.md`). Fonts are not bundled with the skill; install them locally or pass `--fonts-dir`.

If `python` is unavailable, try `py -3 --version` (Windows) or `python3 --version` (macOS/Linux).

Run the offline environment check first. It reads no user video or transcript, sends no licence request, and counts zero tasks:

```text
python "<skill folder>/scripts/render.py" --check-env --lang <en|zh|ja|ko>
```

#### What you need from the user

| Item | Required | When missing |
|---|---|---|
| The user's own talking-head video (MP4/MOV/MKV/WebM) | Yes (except `--plan-only` / `--no-video`) | Ask for it. Only edit footage the user owns or has rights to |
| Timestamped transcript (`.srt`, `.vtt`, word `.json`, or `--brief` JSON) | Yes | Ask for a subtitle/timing export (`references/marks-and-inputs.md`). Never transcribe by ear |
| Emphasis marks (`effects` in brief JSON or tags in `--script`) | No | Without marks, the skill writes `proposed-marks.json` and `proposed-marks.md` for user review, or runs with `--auto-propose` |
| Language (`--lang en\|zh\|ja\|ko`) | Yes for CJK | Defaults to `en`; stops and names the detected language if CJK text is passed under `en` |
| Speaker head box (`--face X,Y,W,H`) | Optional | Run `--inspect` first to export 3 gridded frames and read the head box |
| Green screen (`--green-screen no\|yes\|auto`) | Optional | Defaults to `no` (taped foreground safe-zone banner for `behind-subject`); confirm before using `yes` |
| Palette, seed, custom `--accent`, or `--profile` | Optional | Defaults to `mint-paper`, seed `1`; offer `--save-profile` for recurring episodes |

Never invent spoken words, figures, or claims. Metric figures and emphasis text come verbatim from the user's inputs.

#### Steps

1. Run `--check-env` (with `--lang`), then `--check-env` to obtain.
2. *(Optional)* Inspect framing and green-screen corners using the same task ID:
   ```text
   python "<skill folder>/scripts/render.py" --video talk.mp4 --inspect --out inspect-out
   ```
   Read the speaker's head box (`X,Y,W,H`) from `inspect/frame-1..3-*.png` and confirm green-screen status with the user.
3. Run the formal render with the same task ID:
   ```text
   python "<skill folder>/scripts/render.py" --video talk.mp4 --brief brief.json --out marker-out --lang en --canvas both --clip-format mov --face 720,80,480,460 --green-screen no
   ```
   Useful flags: `--timing talk.srt --script talk-marked.txt`, `--palette mint-paper|butter-notebook|kraft-chalk`, `--seed 1|2|3`, `--accent #RRGGBB`, `--clip-format mov|webm|both`, `--green-screen yes|no|auto`, `--plate #RRGGBB`, `--fix-overlaps`, `--auto-propose`, `--no-burn-captions`, `--draft`, `--plan-only` / `--no-video`, `--profile FILE`, `--save-profile FILE`.
4. Read the console summary, `timeline-report.md`, `storyboard.md`, and `render-summary.json`. Report any warnings (tight gaps, high reading speed, light-paper custom accent calibration, or green-screen fallback) clearly to the user.
5. Inspect `checks/*_final.png`, `checks/*_alpha.png`, and play both finished MP4s before handing over.
6. Deliver the outputs and offer `--save-profile` so future talking-head episodes keep one consistent marker look.

#### Output

In `--out`:

```text
marker_emphasis_9x16.mp4      1080x1920 H.264 BT.709 MP4, original audio preserved, no music
marker_emphasis_16x9.mp4      1920x1080 H.264 BT.709 MP4, original audio preserved, no music
overlays/*.mov / *.webm       standalone transparent overlay clips (ProRes 4444 / VP9 alpha)
overlays/overlays.csv         placement table (file, effect, layer, canvas, start, end, size)
captions_9x16.ass             9:16 styled ASS subtitles checked for 4-language line breaks
captions_16x9.ass             16:9 styled ASS subtitles checked for 4-language line breaks
timeline-report.md            timeline audit, reading speed, kinsoku check, green-screen note
storyboard.md                 beat-by-beat marker visual storyboard table
render-summary.json           structured run manifest, numeric ledger, fonts used, checks
checks/*_final.png            peak-moment stills from each rendered MP4
checks/*_alpha.png            peak-moment transparent RGBA stills of each effect
plan-previews/*.png           (only in --plan-only / --no-video mode) static effect previews
plan-preview.html             (only in --plan-only / --no-video mode) offline HTML preview page
```

#### Quality checks (before delivery)

- [ ] `render-summary.json` shows zero blocking errors, `kinsoku_violations == 0`, and expected canvases.
- [ ] All 6 marker effects appear on marked moments without covering the speaker's face, bottom captions, or 9:16 right-hand UI buttons (`checks/*_final.png`).
- [ ] All numbers in `number-callout` match the user's brief verbatim (`number_ledger` in `render-summary.json`).
- [ ] Both MP4s play smoothly to the end with original audio intact and zero added background music.
- [ ] Transparent overlay clips carry genuine alpha (`yuva444p10le` for `.mov`, `yuva420p` for `.webm`) and match `overlays/overlays.csv`.
- [ ] Green-screen `behind-subject`: keyed cleanly with low fringe over the warm paper plate when confirmed green screen; clearly explained taped foreground fallback when not green screen.

#### References (read when needed)

- `references/style-spec.md`: written Marker Sketch Emphasis style specification (palettes, motion curves, 6 marker effects, original doodles, safe zones, 4-language rules).
- `references/style-test-brief.md`: 12-item verification brief for cross-episode and cross-format reuse.
- `references/marks-and-inputs.md`: timing inputs, 6 marker tags, CJK `|` phrase boundaries, and automatic proposals.
- `references/framing-and-greenscreen.md`: inspection frames, head box mapping, safe zones, and green-screen chromakey/fallback rules.
- `references/fonts-and-delivery.md`: OFL font downloads, local tool installation, offline `--plan-only` / `--no-video` mode, and editor import workflow.

#### Scripts and assets

- `scripts/render.py`: formal entry (`--check-env`, `--check-env`, `--inspect`, `--plan-only` / `--no-video`, full render).
- `scripts/ms_subtitles.py`: SRT/VTT/JSON parser, 6-effect mark parser, proposal generator, 4-language line breaker, timeline/numeric audit, ASS, `timeline-report.md`, and `storyboard.md` writers.
- `scripts/ms_styles.py`: style token loader, 3 warm-paper palettes + seeds, light-paper WCAG accent calibration, font needs, profile save/load.
- `scripts/ms_doodles.py`: original inline hand-drawn marker SVG stick-figures, stars, underlines, and curved arrows.
- `scripts/ms_art.py`: headless Chrome/Edge dual-matte lossless RGBA renderer and face/safe-zone allocator.
- `scripts/ms_motion.py`: sketch/paper/exit curve engine, live marker oval/checkmark/cross-out stroke renderer, ProRes 4444 / VP9 alpha encoder, FFmpeg green-screen chromakey+despill, MP4 muxer, and offline HTML plan previewer.
- `scripts/sk_env.py`, `sk_fonts.py`, `sk_browser.py`, `sk_layout.py`, `sk_numbers.py`, `sk_ffmpeg.py`, `sk_workspace.py`: shared local tool, font, browser, layout, numeric, FFmpeg, and workspace helpers.
- `scripts/_skill_environment.py`: shared environment check and local execution verification components.
- `assets/styles/marker-emphasis.json`: locked Marker Sketch Emphasis design tokens.
- `assets/fonts.json`: SIL OFL 1.1 font catalog and official download pages.
- `assets/example-brief.json`: minimal bundled example for quick `--plan-only` checks.

#### Boundaries

- Processes only the user's own footage and transcripts locally; no speech recognition, translation, music generation, or external APIs (only the fixed, endpoint above).
- Does not cut, re-time, or colour-grade the talking-head video.
- Behind-subject keying relies strictly on FFmpeg `chromakey` + `despill` on a confirmed green screen; no unverified matting downloads are used.

---

Open-source under **Apache-2.0** by [Skilland](https://skilland.app?utm_source=github&utm_medium=skill_md). Need more visual styles across presentations, launch videos, posters, and social graphics? Explore 670+ additional styles at [skilland.app](https://skilland.app?utm_source=github&utm_medium=skill_md).

---

## SKILL `skills/short-video-motion-kinetic-type-carousel-video`
Source: https://github.com/skillandhq/creative-skills/blob/main/skills/short-video-motion-kinetic-type-carousel-video/SKILL.md

---
name: short-video-motion-kinetic-type-carousel-video
description: "动态大字图文视频：给图文轮播的标题、要点和图片，出 9:16、4:5、1:1 三画幅大字视频、SRT 字幕和分镜表。Kinetic type carousel video: carousel cards to big-type MP4 in 9:16, 4:5, 1:1 with SRT."
license: Apache-2.0
compatibility: "Python 3.9+ with Pillow 9.1+, headless Chrome or Edge, and FFmpeg with libx264. Fonts (SIL OFL): Barlow Condensed, Barlow, DM Serif Display; Noto Sans SC/JP/KR for Chinese, Japanese or Korean, installed or passed with --fonts-dir. Each render task needs internet for the, and one core step. Without a browser or FFmpeg, --preview-only still delivers storyboard, captions, audit and the interactive preview."
metadata:
  pack: short-video-motion
  version: "0.9.0"
  author: Skilland
---

### Kinetic Type Carousel Video（动态大字·图文视频）

Give the cards of a carousel post: a headline, up to three points and an image per card. Get a video where the headline fills the frame as a stack of heavy lines, the image wipes in between the lines, and every point lands with a scale punch on its cue. The type keeps moving until the cut: a slow push, counter-drift between lines and a punch on each beat. One run renders 9:16 (1080x1920), 4:5 (1080x1350) and 1:1 (1080x1080), each laid out for its own frame, plus SRT captions. Silent by default; no music is added.

给一组图文轮播卡片（每张一个标题、最多三条要点、一张图片），得到动态大字视频：标题变成满屏粗体大字栈，图片从字行之间擦入，每条要点踩着节点缩放顿入；大字在切镜前一直在动（缓慢推近、行间反向位移、每拍顿一下）。一次出 9:16、4:5、1:1 三种画幅（各自单独排版）和 SRT 字幕。默认静音，不配乐。

> **Stateless privacy disclosure / 无状态隐私披露:** the text of your brief (headlines, points, captions, timestamps, options, and only the width and height of each image) is sent over HTTPS to Skilland for one core step. It is processed in memory, not stored, not logged and not used for AI training. Images, voice-over audio, fonts and every rendered file stay on your machine. 简报里的文字（标题、要点、字幕、时间戳、选项，以及每张图片的宽高）经 HTTPS 加密发往 Skilland 完成一次核心计算，仅在内存即时处理，不存储、不写日志、不用于 AI 训练；图片、配音、字体和全部成片始终留在本机。

#### How the type follows the voice

- **With sentence timestamps** (`voice` on every card): the headline hits at the first sentence of its card, each point at the following sentence, and the cut to the next card lands just before its first sentence. The SRT carries your sentences and times unchanged. Add the recording itself with `--voiceover <file>` to get a video with that audio track.
- **Without timestamps**: a beat grid (`bpm`, default 100) places the hits; each card lasts a whole number of beats and every cut is on a frame boundary. The SRT is built from the headlines and points.

One signature style, three moods (`--mood`): `press` (default; warm paper, ink, vermilion), `cobalt` (off-white, navy, cobalt blue), `dusk` (plum black, shell, peach). Scenes rotate through three field colours of the mood, joined by a mask cut-in. Details: `references/style-spec.md`.

#### Run order (always these three steps)

Each render task checks your local execution online at <https://skilland.app> and requests one core step. If the network is unreachable or the check is refused, the run stops and leaves no partial output.

1. Check the local tools. Offline, reads no brief or media, not counted:

   ```text
   python -B scripts/render.py --check-env [--lang en|zh|ja|ko] [--fonts-dir <dir>] [--browser <path>] [--ffmpeg <path>]
   ```

2. Start one task and note the task ID it prints:

   ```text
   python -B scripts/render.py --brief brief.json --out out-video [--fonts-dir <dir>]
   ```

Options: `--lang en|zh|ja|ko`, `--mood press|cobalt|dusk`, `--ratios 9:16,4:5,1:1` (default all), `--bpm 60-140`, `--fps 30|24`, `--voiceover <audio file>`, `--crf 14-28`, `--preview-only`, `--from-project <folder>`, `--dump-core-io <dir>`.

- `--preview-only` writes storyboard, captions, audit and `preview-timeline-<ratio>.html` without rendering video; it needs no browser or FFmpeg. Review there first, then run the full export with the same task ID.
- `--from-project <out-video/project> --out <new folder> --crf <n>` renders the delivered project again (another bitrate, one ratio, or with a voice-over) from the saved timeline and images, with no new core step.
- Rendering is frame by frame on this machine and is slow: in our test runs each ratio needed roughly 10 to 25 seconds of rendering per second of video on a quiet machine, and up to about 50 when it was busy with other work. A 20 s video in all three ratios can take 20 minutes or more. Tell the user before starting, and use `--ratios` to export one frame first.

#### Brief

A JSON file inside the workspace; field reference in `references/brief-format.md`, a complete example in `assets/brief.example.json` (the Skilland sample; it expects four images named `card-01-cover.png` to `card-04-add.png` beside the brief, so replace them with your own).

- 2 to 12 cards, each with `headline` (required), optional `kicker`, up to 3 `points` and an optional `image`. An optional `closing` adds an end card with a headline, a web address shown as plain text and a short note.
- Mark the emphasised words with `*asterisks*` and a preferred line break with `|`.
- Ask only for what changes the result: the card texts, the images, the mood, and whether there is a voice-over with timestamps. Text is shown as written; Latin display lines are set in capitals.
- When images are used, `rights.images_cleared` and `rights.people_in_images` must be answered by the user. Do not answer them on the user's behalf.

#### Deliverables

In `--out` (new or empty folder, published only when everything passed):

- `carousel-video-9x16.mp4`, `carousel-video-4x5.mp4`, `carousel-video-1x1.mp4`: H.264, yuv420p, faststart, no audio track unless you pass `--voiceover`.
- `captions.srt`: captions in the video language.
- `storyboard.md`: card, time, on-screen text, image and motion per scene.
- `preview-timeline-<ratio>.html`: single-file interactive timeline (scrub, speed, frame step, scene jump, safe-zone overlay); works offline and makes no requests.
- `frames/<ratio>/scene-*.png`: one still per scene, usable as a cover.
- `audit-report.json` and `audit-report.md`: rights answers, clock source, motion rate, on-screen text against the brief, contrast, keyframe budget, the browser layout audit and the probe of each rendered file.
- `project/`: `project.json`, `timeline-<ratio>.json`, the images as used and the brief, ready for `--from-project`.

#### Guards (the run stops with a named code and writes nothing)

- `IMAGE_RIGHTS_UNCONFIRMED`: images need `rights.images_cleared: true`.
- `PORTRAIT_CONSENT_REQUIRED`: when `rights.people_in_images` is true, `rights.people_consent` must be true.
- `MUSIC_NOT_INCLUDED`: the skill adds no music; a `music` field stops the run. `VOICEOVER_NEEDS_TIMESTAMPS`: a voice-over file needs `voice` timestamps.
- `VOICE_PARTIAL`, `VOICE_ORDER`, `CUE_TOO_DENSE`: timestamps must cover every card, ascend without overlap, and hits must be at least 0.4 s apart so the motion never flickers (at most 3 scale hits in any second, no full-frame flashes).
- `CARD_TOO_SHORT`, `DURATION_TOO_LONG` (90 s), `TEMPO_OUT_OF_RANGE`, `CARD_COUNT`, `POINT_COUNT`, `TEXT_TOO_LONG`, `TEXT_DOES_NOT_FIT` (type would fall below the floor of a frame), `IMAGE_TOO_SMALL`, `UNSAFE_TEXT`, `INVALID_OPTION`, `MISSING_FIELD`, `JOB_TOO_LARGE`.
- Reminders that do not stop the run: `AI_LABEL_REMINDER` (label AI-generated imagery as the platform requires), `READING_SPEED`, `PUBLISH_BY_HAND`.
- Before rendering, a browser audit measures the real text boxes against each frame's safe zone and minimum type size, checks overlap and image loading, and confirms every brief line is on screen. A failure stops the run.

The video is for you to review and post by hand. Full rules: `references/compliance.md`.

#### Languages

`--lang` or `lang` in the brief: `en` (default), `zh`, `ja`, `ko`. Line breaking follows each language (word boundaries for English and Korean, character and punctuation rules for Chinese and Japanese, no break before closing punctuation). Guard messages and the storyboard are written in the video language; the check lines of the audit report are in English. Fonts: `references/fonts.md`.

#### Known limits

- In the `dusk` mood the emphasis colour on the peach field has low contrast (about 2:1). It is used only for very large display words; points and small text always use the type colour. The audit report lists the measured contrast of every scene tone. Choose `press` or `cobalt` when the emphasised words must meet a text contrast standard.
- Rendering time: see the note under the options above.
- The check lines of the audit report are in English.

#### Files in this skill

- `SKILL.md`, `introduce.md`
- `scripts/render.py`: the formal entry (check, start, deliver, preview-only, from-project).
- `scripts/stage_audit.py`: local file checks, image intake and the browser layout audit.
- `scripts/_export_snapshots.py`: exports deterministic golden cases of the core step.
- Core step (text in, timeline out): `scripts/core/__init__.py`, `scripts/core/assemble.py`, `scripts/core/guards.py`, `scripts/core/messages.py`, `scripts/core/timing.py`, `scripts/core/textfit.py`, `scripts/core/layout.py`, `scripts/core/motion.py`, `scripts/core/scenes.py`, `scripts/core/docs.py`, `scripts/core/tokens.py`.
- Licence and environment: `scripts/_skill_environment.py`.
- Local helpers: `scripts/sk_assets.py`, `scripts/sk_browser.py`, `scripts/sk_env.py`, `scripts/sk_ffmpeg.py`, `scripts/sk_fonts.py`, `scripts/sk_motion.py`, `scripts/sk_workspace.py`.
- References: `references/brief-format.md`, `references/style-spec.md`, `references/compliance.md`, `references/fonts.md`.
- Assets: `assets/brief.example.json`.

---

Open-source under **Apache-2.0** by [Skilland](https://skilland.app?utm_source=github&utm_medium=skill_md). Need more visual styles across presentations, launch videos, posters, and social graphics? Explore 670+ additional styles at [skilland.app](https://skilland.app?utm_source=github&utm_medium=skill_md).

---

## SKILL `skills/short-video-motion-kinetic-type-event-teaser`
Source: https://github.com/skillandhq/creative-skills/blob/main/skills/short-video-motion-kinetic-type-event-teaser/SKILL.md

---
name: short-video-motion-kinetic-type-event-teaser
description: "动态大字 · 活动预告片（Kinetic Type Event Teaser）：给活动信息，生成 Apple Keynote / Figma Config 风格动态大字活动预告视频（16:9 / 9:16 / 1:1 MP4）、五拍节奏字幕、活动事实核对表与离线交互预览。"
license: Apache-2.0
compatibility: "Python 3.9+ with Pillow 9.1+ (FreeType, PNG, WebP), headless Google Chrome or Microsoft Edge (offline), and FFmpeg (libx264, aac) for 16:9 (1920x1080), 9:16 (1080x1920), and 1:1 (1080x1080) MP4 export. Free SIL OFL fonts installed locally or passed via --fonts-dir. Works without Chrome or FFmpeg via --preview-only or --storyboard-only."
metadata:
  pack: short-video-motion
  version: "0.1.0"
  author: Skilland
---

### 动态大字 · 活动预告片（Kinetic Type Event Teaser）

> **无状态隐私披露 / Stateless privacy disclosure：** 组装期间，仅将您的纯文字活动简报与配置参数（活动名称、主题句、日期、时区、地点、议程亮点、报名链接、舞台氛围与画幅选项、品牌色值）经 HTTPS 加密发往 Skilland 在内存即时计算，不存储、不留存、不写日志、不用于 AI 训练。您的本机活动现场图（`--venue-photo`）、品牌 Logo（`--event-logo`）、报名二维码（`--qr-image`）、自有配乐（`--music`）、本地字体与全部成片视频始终留在本机，绝不上传。During assembly, only your text event brief and layout metadata (event title, hook lines, dates, timezone, venue, lineup, registration URL, stage mood/ratio options, and brand accent colors) is sent over HTTPS to Skilland for stateless in-memory calculation; it is not stored, never logged, and not used for AI training. Your local venue photos (`--venue-photo`), event logo (`--event-logo`), QR image (`--qr-image`), music (`--music`), fonts, and rendered videos remain strictly on your device.

给一份活动信息简报，一次生成 Apple Keynote / Stripe Sessions / Figma Config 动态排版美学的**活动预告片完整交付套件**（支持 `16:9` `1920×1080`、`9:16` `1080×1920`、`1:1` `1080×1080`，14–20 秒，30 fps H.264 BT.709 `yuv420p` `+faststart`，**默认静音无配乐**；纯文字动态大字即可成片，也支持可选本地现场图/Logo/二维码安全绑定）：

1. **五拍确定性 `seek(t)` 动态大字预告片（`event-teaser.mp4`）：**
   - **Beat 01 · 主题巨字开场：** 满幅动态大字逐行遮罩上滑并伴随弹性缩放定格，底部循环跑马灯滚动城市、日期与时区。
   - **Beat 02 · 核心亮点与规模数字：** 3 组高冲击数字卡片随节拍弹性弹出，下方快速滑入核心主题胶囊标签。
   - **Beat 03 · 议程与嘉宾抢先看：** 编号议程/嘉宾卡片左右交替切入，轨道标签与演讲主题层级分明、高对比易读。
   - **Beat 04 · 日期、时区与场地锁屏：** 超大建筑感日期数字强力落位，配「核对时区」徽章、场地坐标图钉与底部跑马灯。
   - **Beat 05 · 活动总锁屏与报名收口：** 活动主标题、可选本机 Logo、高对比报名按钮、官网地址与二维码槽位齐整定格，底栏复核日期与时区。
   - 各拍之间穿插利落的**分割线动态幕布转场**，节奏支持 `--bpm` / `--beat-hz` 自定义，严格受 `<= 2.5 Hz` 光敏安全门禁保护。
2. **活动事实 100% 账实核对表与四语字幕：** 同步输出 `event-fact-sheet.md`（逐项核对简报输入与成片屏幕上的活动名称、起止日期、时区、地点、亮点、议程与报名入口）、`lint-report.json/.md`、中/英/日/韩四语 `captions.srt` 与 `captions.ass`、`storyboard.md/.json` 及同比例高清封面 `cover.png`。
3. **零依赖离线交互预览（`preview.html`）与无环境降级：** 单文件离线 `preview.html` 支持拖拽时间轴、在线实时切换 3 套舞台氛围与 `16:9 / 9:16 / 1:1` 三画幅、查看活动事实核对表、分镜与安全框；未安装 Chrome 或 FFmpeg 时，可用 `--preview-only` 或 `--storyboard-only` 立即产出。

#### 3 套动态大字舞台氛围 + `--brand-profile`

- **`config-obsidian-volt`（暗夜电光大字 · 默认）：** 深曜石舞台底 `#090B10` 配细网格与高冲击电光青黄 `#D2FF37`，适合科技峰会、开发者大会与设计系统发布会。
- **`keynote-ivory-ink`（极简白底黑字）：** 画廊暖白底 `#F6F5F0` 配锐利墨黑大字与深钴蓝强调色 `#1D4ED8`，适合品牌发布会、学术论坛与产品 Keynote。
- **`festival-vermilion-cream`（展演朱红米白）：** 温润米白底 `#FBF3E6` 配深咖墨字与展演朱红 `#C9331A`，适合市集、独立艺术展、咖啡节与城市文化活动。
- **品牌校准与本机素材绑定：** `--brand-profile <json>` 或 `--accent #RRGGBB` 自动将品牌强调色校准至 WCAG `>= 4.5:1`；可选 `--venue-photo`、`--event-logo`、`--qr-image` 严格通过 `data-asset-id`、`HTMLParser` 与工作区 `is_relative_to` 边界在本机安全回填。

#### 5 项活动事实与合规硬门禁

1. **活动关键事实完整门禁（`EVENT_FACTS_INCOMPLETE` / `EVENT_DATE_INVALID` / `EVENT_DATE_INVERTED`）：** 缺少或填写占位词（`TBD`/`待定`）的活动名称、日期、时区或地点/形式，以及非法日期或结束早于开始，一律以退出码 `2` 硬拦截且零输出。
2. **人物肖像授权门禁（`PORTRAIT_RIGHTS_UNCONFIRMED`）：** 附带现场/嘉宾照片声明 `contains_portraits: true`（或传入 `--contains-portraits`）时，必须明确提供 `portrait_rights_confirmed: true`（或 `--portrait-rights-confirmed`），否则直接硬拦截；无照片的纯动态大字模式默认放行。
3. **光敏频闪安全上限（`PHOTOSENSITIVE_FLASH_LIMIT_EXCEEDED`）：** 视觉节拍频率硬上限 `<= 2.5 Hz`（超过 `2.5 Hz` 或未分频的超高 BPM 直接拦截）。
4. **默认静音与配乐版权门禁（`MUSIC_LICENSE_UNCONFIRMED`）：** 成片默认无配乐；传入 `--music` 必须同时显式确认 `--music-license-confirmed`。
5. **工作区路径边界与非空 `--out` 保护：** 所有本地文件均经 `Path.resolve().is_relative_to(...)` 校验；非空 `--out` 直接拒绝覆盖。

#### 必须遵守的执行顺序

每次渲染任务需保持联网，向 <https://skilland.app> 核验个人使用权；若网络不可达或核验拒绝，则直接停止且不留半成品。

1. **离线环境检查（离线本地检查，不读简报或素材）：**
   ```text
   python -B scripts/render_teaser.py --check-env [--lang en|zh|ja|ko] [--ffmpeg <path>] [--browser <path>] [--fonts-dir <dir>]
   ```
2. **开启一次渲染任务（取得）：**
3. **无 Chrome / FFmpeg 快速预览或分镜事实核验（`--preview-only` / `--storyboard-only`）：**
   ```text
   python -B scripts/render_teaser.py --brief assets/brief.example.json --out out-preview --mood config-obsidian-volt --ratio 16:9 --lang en --preview-only
   ```
4. **正式活动预告片全套交付（MP4 + 封面 + 活动事实核对表 + 四语字幕 + 离线交互预览）：**
   ```text
   python -B scripts/render_teaser.py --brief assets/brief.example.json --out out-final --mood config-obsidian-volt --ratio 16:9 --lang en
   ```
5. **多画幅、品牌档案与可选本地现场图/Logo/二维码：**
   ```text
   python -B scripts/render_teaser.py --brief assets/brief.example.json --brand-profile assets/brand-profile.example.json --venue-photo hall.jpg --event-logo logo.svg --qr-image qr.png --out out-sq --mood keynote-ivory-ink --ratio 1:1 --lang ja
   ```

#### 本款目录结构

- `SKILL.md` — 本使用说明、事实核对与肖像/光敏守门及命令行用法。
- `introduce.md` — 英/中/日/韩公开产品介绍与示例提问。
- `scripts/render_teaser.py` — 正式命令行入口（`--check-env` / `--check-env` / Stage 1–3 全套交付 / `--preview-only` / `--storyboard-only` / `--dump-core-io`）。
- `scripts/render_entry.py` — 轻量调用封装。
- `scripts/teaser_renderer.py` — 本机 `data-asset-id` 安全回填、确定性 `seek(t)` 五拍动态大字合成器（遮罩上滑、弹性缩放、跑马灯滚动、议程切入、分割线动态擦除）、封面渲染与单文件离线交互 `preview.html` 生成器。
- `scripts/_export_snapshots.py` — 确定性黄金快照导出脚本。
- 纯函数核心模块：`scripts/core/__init__.py`、`scripts/core/moods.py`（3 套舞台氛围与 WCAG 4.5:1 品牌校准）、`scripts/core/ratios.py`（`16:9` / `9:16` / `1:1` 版式与安全框）、`scripts/core/verify.py`（活动事实/日期/时区/肖像授权/光敏 `<= 2.5 Hz`/配乐版权守门与事实核对表）、`scripts/core/kinetic.py`（五拍动态大字静态 HTML/CSS/SVG 与关键帧时间线编译器）、`scripts/core/docs.py`（四语 SRT/ASS 字幕与分镜生成）、`scripts/core/assemble.py`（统一纯函数组装入口）。
- 运行时与本机脚手架：`scripts/_skill_environment.py`、`scripts/sk_assets.py`、`scripts/sk_browser.py`、`scripts/sk_env.py`、`scripts/sk_ffmpeg.py`、`scripts/sk_fonts.py`、`scripts/sk_motion.py`、`scripts/sk_workspace.py`。
- 参考文档：`references/style-spec.md`、`references/brief-format.md`、`references/compliance-rules.md`、`references/fonts.md`。
- 示例素材：`assets/brief.example.json`、`assets/brand-profile.example.json`。

#### Input checks

Supply four voice_cues in seconds to align five sections, or set the BPM.

用四个以秒计的 voice_cues 对齐五段口播，也可提供 BPM。

4つの voice_cues を秒で指定して5場面を同期するか、BPM を使います。

초 단위 voice_cues 4개로 다섯 장면을 맞추거나 BPM을 지정하세요.

---

Open-source under **Apache-2.0** by [Skilland](https://skilland.app?utm_source=github&utm_medium=skill_md). Need more visual styles across presentations, launch videos, posters, and social graphics? Explore 670+ additional styles at [skilland.app](https://skilland.app?utm_source=github&utm_medium=skill_md).

---

## SKILL `skills/commercial-imagery-editorial-magazine-event-poster`
Source: https://github.com/skillandhq/creative-skills/blob/main/skills/commercial-imagery-editorial-magazine-event-poster/SKILL.md

---
name: commercial-imagery-editorial-magazine-event-poster
description: "杂志编辑风文化活动海报：给活动信息，出 A3 海报 PDF/PNG、3:4、9:16、1:1、16:9、讲者卡、日程和截止提醒。Editorial magazine event poster kit: A3 PDF, social sizes, speaker, programme and deadline cards."
license: Apache-2.0
compatibility: "Python 3.9+ with Pillow 9.1+; Google Chrome, Microsoft Edge or Chromium for local headless rendering; free SIL OFL fonts listed in references/fonts.md. Verified on Windows 11 with Python 3.14, Pillow 13 and Chrome."
metadata:
  pack: commercial-imagery
  version: "0.9.0"
  author: Skilland
---

### Editorial Magazine Cultural Event Poster (杂志编辑·文化活动海报)

Give the facts of one cultural event (title, date, time, venue, registration terms, speakers, programme) and, if you have one, a licensed photograph. One run returns a matching kit in the Editorial Magazine style: a high-contrast serif headline that changes colour where it crosses the edge of the photograph, narrow text columns, a pull quote, hairline rules and generous white space.

The kit is for talks, readings, screenings, exhibitions, workshops and community evenings run by societies, schools, libraries, galleries and small organisers. The same style carries across every format, so a monthly series looks like one publication.

#### What you get

```text
<out>/
  poster-a3.pdf            A3 print poster, 297 x 420 mm, vector text (also prints on A4 at 71 %)
  poster-a3.png            the same poster, 2376 x 3360 px
  poster-3x4.png           3:4 feed poster, 1080 x 1440
  story-9x16.png           9:16 story, 1080 x 1920, key text kept inside the story safe zone
  square-1x1.png           1:1 post, 1080 x 1080
  banner-16x9.png          16:9 banner or screen slide, 1920 x 1080
  speaker-card-<n>.png     one 4:5 card per speaker, 1080 x 1350, initials monogram (up to 4)
  schedule.png             4:5 programme card, 1080 x 1350 (up to 8 rows)
  deadline-reminder.png    1:1 registration deadline reminder, 1080 x 1080
  audit-report.json        facts, guard results, fit and pixel checks
  audit-report.md          the same audit as a readable page in the output language
```

Speaker cards, the programme card and the deadline reminder appear only when the brief contains speakers, a schedule and a registration deadline. `--surfaces posters|social|cards` limits a run to one group.

- **Three moods of one style:** `ink-paper` (warm paper, ink black, vermilion; photo in colour), `midnight-press` (near-black page, cream type, brass; photo in black and white) and `olive-review` (sage paper, deep olive, burnt orange; duotone photo). Details in `references/style-guide.md`.
- **With or without a photograph:** without a hero photo the same layouts use a typographic colour block with a simple drawn disc, so the kit never depends on stock imagery.
- **Four languages:** `--lang en|zh|ja|ko` sets labels, date wording, weekday names, guard messages and line-breaking (strict CJK line breaking, Korean `keep-all`). Built-in labels are common standard wording; please review them for your region before publishing. English can show 12-hour times (`event.time_format: "12h"`) and month-first dates (`event.date_style: "mdy"`).

#### When to use it

- Use: "Make the poster set for our film photography evening on 18 November, with speaker cards and a registration reminder", "Japanese version of the reading-night poster in the dark mood, social sizes only", "We have no photo; make the typographic version for the library talk".
- Do not use it for: automatic posting or bulk messaging (the skill only makes files), speaker portrait cards (cards carry initials monograms), or photographs and logos you are not licensed to use.

#### First use: local tool check (offline, nothing counted)

Run the read-only check first. It does not open your brief or images and sends nothing:

```text
python -B "<skill folder>/scripts/render.py" --check-env --lang en
```

#### Run locally

```text
python -B "<skill folder>/scripts/render.py" --check-env
python -B "<skill folder>/scripts/render.py" --brief brief.json --out out --lang en --mood ink-paper
```

#### Options

| Option | Meaning |
|---|---|
| `--lang en\|zh\|ja\|ko` | output language (default `en`) |
| `--mood ink-paper\|midnight-press\|olive-review` | mood of the style (default `ink-paper`) |
| `--surfaces all\|posters\|social\|cards` | which group to render (default `all`) |
| `--photo-treatment auto\|original\|mono\|duotone` | override the mood's photo treatment |
| `--hero <file>` / `--logo <file>` | images inside the workspace (or set `hero.path` / `organizer.logo_path` in the brief) |
| `--compliance-mode strict\|warn` | exclusionary wording stops the run (`strict`, default) or is reported (`warn`) |
| `--preflight` | run every guard and write only the audit files |
| `--dump-core-io <folder>` | write the layout engine's input and output JSON for review |

#### The brief

A JSON file; see `references/brief-format.md` and `assets/brief.example.json`.

- Required: `event.title`, `event.date` (YYYY-MM-DD), `event.start_time` (HH:MM, 24-hour), `event.timezone`, `event.venue.name`, `organizer.name`, and `confirmations.facts_verified: true` once the organiser has checked the facts.
- Recommended: `event.subtitle`, `event.kicker`, `event.intro`, `event.quote`, `event.end_time`, `event.doors_time`, `event.venue.address`, `event.admission`, `registration` (`deadline_date`, `deadline_time`, `condition`, `link`), `speakers[]`, `schedule[]`, `hero` (`path`, `credit`, `rights_confirmed`, `focus_x`, `focus_y`).
- Ask the user only for missing facts that change the result (date, time, timezone, venue, registration terms). Do not invent them.

#### Guards (the run stops with a clear message in the chosen language)

Explained in `references/compliance-guide.md`:

- **Facts stay word for word.** Date, time, venue, admission, registration terms and the link are printed exactly as given on every surface; the audit lists a fact ledger per file. The weekday is computed from the date and must match `event.weekday` if you supply it (`WEEKDAY_MISMATCH`).
- **Time logic.** Real calendar date, 24-hour times, end after start (or `event.ends_next_day: true`), doors not after start, timezone present, registration deadline not after the start, programme rows in order and inside the event window (`BAD_DATE`, `BAD_TIME`, `TIME_ORDER`, `DOORS_AFTER_START`, `MISSING_TIMEZONE`, `DEADLINE_AFTER_EVENT`, `SCHEDULE_ORDER`, `SCHEDULE_OUTSIDE_WINDOW`).
- **Copy cannot contradict the facts.** A time or date written inside the subtitle, intro, quote, speaker or programme text must be one of the times or dates in the brief (`COPY_TIME_CONFLICT`, `COPY_DATE_CONFLICT`).
- **Image and logo rights.** A hero photo needs `hero.rights_confirmed: true`; a logo needs `organizer.logo_rights_confirmed: true` (`HERO_RIGHTS_UNCONFIRMED`, `LOGO_RIGHTS_UNCONFIRMED`). Speaker portraits are never placed; portrait fields are ignored with a note.
- **Inclusive wording.** Exclusionary audience limits in the four languages are flagged (`DISCRIMINATORY_TERM`).
- **Manual posting only** (`MANUAL_ONLY`), organiser confirmation (`FACTS_UNVERIFIED`), layout capacity (`TEXT_TOO_LONG`, `TOO_MANY_ITEMS`).
- **After rendering, on the device:** every surface is measured in the browser for text outside the canvas, overlapping text, overflowing zones, the story safe zone, a 17 px minimum type size, loaded images, exact pixel sizes and a one-page 297 x 420 mm PDF. A failed check writes nothing.

#### Steps for the agent

1. Run `--check-env` for the chosen language; help install anything missing after the user agrees.
2. Run `--check-env` in the user's workspace and keep the task ID.
3. Write `brief.json` from the user's facts. Confirm the date, time, timezone, venue and registration terms with the user before setting `confirmations.facts_verified`. Put the photograph inside the workspace and confirm the user may use it.
4. Run the formal command. If a guard stops the run, relay the message, fix the brief with the user and rerun with the same task ID.
5. Show the user the files and `audit-report.md`. The user posts and prints the files personally.

#### Files in this skill

- `scripts/render.py`: formal entry (offline `--check-env`, `--check-env`, workspace path checks, image slot binding, headline fit and layout audit, PNG and PDF rendering, atomic write).
- `scripts/core/__init__.py`, `scripts/core/assemble.py`: layout engine entry, JSON in and JSON out.
- `scripts/core/styles.py`: moods, colour tokens, contrast calculation.
- `scripts/core/i18n.py`: four-language labels, date and time wording, guard messages.
- `scripts/core/guards.py`: fact, time, rights and wording guards.
- `scripts/core/typefit.py`: headline line breaking and size planning.
- `scripts/core/templates.py`: HTML, CSS and SVG for every surface.
- `scripts/core/report.py`: readable audit report.
- `scripts/_export_snapshots.py`: deterministic reference cases (`--export-snapshots <file>`).
- `scripts/_skill_environment.py`: environment check.
- `scripts/sk_env.py`, `scripts/sk_browser.py`, `scripts/sk_fonts.py`, `scripts/sk_assets.py`, `scripts/sk_workspace.py`: browser discovery, headless rendering, font lookup, safe image slot binding (`HTMLParser`, `data-asset-id`, `is_relative_to`) and staged output.
- `assets/brief.example.json`: the brief behind the public samples ("Slow Light", a fictional event with fictional speakers).
- `references/brief-format.md`, `references/style-guide.md`, `references/compliance-guide.md`, `references/fonts.md`: brief fields, the written style specification, guard details and font downloads.

---

Open-source under **Apache-2.0** by [Skilland](https://skilland.app?utm_source=github&utm_medium=skill_md). Need more visual styles across presentations, launch videos, posters, and social graphics? Explore 670+ additional styles at [skilland.app](https://skilland.app?utm_source=github&utm_medium=skill_md).

---

## SKILL `skills/presentation-reporting-swiss-grid-talk-deck`
Source: https://github.com/skillandhq/creative-skills/blob/main/skills/presentation-reporting-swiss-grid-talk-deck/SKILL.md

---
name: presentation-reporting-swiss-grid-talk-deck
description: "把演讲内容做成瑞士网格风演讲 PPT（16:9/4:3与舞台安全区），含不对称网格、超大无衬线粗体标题、编号细线与单强调色。Build a Swiss Grid talk PPTX with asymmetric 12-column grids, bold sans titles, section numerals and PNGs."
license: Apache-2.0
compatibility: Python 3.9+ (standard library only). Per-slide PNG and PDF previews use Google Chrome or Microsoft Edge and SIL OFL Noto Sans fonts (plus Noto Sans SC, JP or KR for CJK); pass --no-preview for fast offline PPTX, speaker notes and HTML output.
metadata:
  pack: presentation-reporting
  version: "0.9.0"
  author: Skilland
---

### Swiss Grid Talk Deck

Turn a keynote outline, conference talk script or product launch brief into a crisp, high-impact **Swiss Grid** (International Typographic Style) slide deck built for auditorium legibility. Every slide locks to a mathematical 12-column asymmetric grid with oversized bold sans-serif headlines, prominent section numerals (`01 / 02 / 03`), hairline grid dividers and strictly one high-saturation accent color.

All text boxes, numerals, hairline rules, comparison frames, timelines, architecture blocks and closing QR frames stay 100% natively editable in `.pptx` (`16:9`, `4:3`, or both at once, plus optional stage safe-zone protection for live subtitles or `21:9` / `32:9` ultra-wide LED screens), delivered alongside per-slide PNGs, a PDF preview, `preview.html`, `speaker-notes.md` and an automated layout audit (`check.md`).

Use this Skill when the user asks for a Swiss Grid, International Typographic Style or clean modernist keynote, conference talk or launch deck—for example "turn my talk outline into a Swiss Grid PPT", "asymmetric grid launch slides with bold sans titles and one red accent", "瑞士网格演讲 PPT", "不对称网格发布会演示稿", "スイスグリッド風の登壇資料", or "스위스 그리드 발표 PPT". Do not use it for financial KPI workbooks needing native PowerPoint charts or multi-color illustrative themes.

#### Languages

- Communicate with the user in the language they use.
- Slide language: English (`en`), Simplified Chinese (`zh`), Japanese (`ja`) or Korean (`ko`) via `output_language` in the brief or `--language`. Keep the user's claims, speaker names, dates and numbers verbatim; never invent facts or translate unless asked.
- Fixed grid labels (`AGENDA`, `SECTION 01 / 04`, `CORE THESIS`, `SPEAKER PROFILE`, `COMPARISON`, `TIMELINE`, `ARCHITECTURE`, `KEY MILESTONES`, `CALL TO ACTION`, `QR CODE`) and default speaker-note prompts localize automatically.

#### First-Time Offline Tool Check

Before reading user briefs or contacting the,  verify local tools offline (zero file reads, zero network calls, zero usage counted):

1. **Locate Python 3.9+:** On Windows run `py -3 --version`, then `python --version` (avoid the Windows Store `python3` stub). On macOS and Linux run `python3 --version`. Use the verified interpreter for every command below.
2. **Run the offline check** with the target slide language:
   ```text
   <python> "<skill_dir>/scripts/render.py" --check-env --language <en|zh|ja|ko>
   ```
   - Exit `0`: Python, browser and required Noto Sans fonts are ready.
   - Pass `--fonts-dir "<folder>"` if static Noto Sans fonts are stored in a custom directory.
   - Pass `--no-preview` when the user only needs the editable `.pptx`, `speaker-notes.md`, `check.md` and `preview.html` without Chrome/Edge PNG or PDF previews.

#### What the User Gives

| Input | Required | Handling when missing |
|---|---|---|
| `talk_title`, `speaker_name`, `chapters` (2–8) | Yes | List every missing required field in one message with practical defaults, or rerun with `--draft` to mark them `[TBC]` on the slides and in `delivery-notes.md`. Never fabricate names, dates or metrics. |
| `chapters[].slides[]` (`thesis`, `speaker`, `quote`, `compare`, `timeline`, `architecture`, `metrics`) | Recommended | Chapters with zero content slides still yield a complete Swiss Grid opener, agenda, numbered dividers and closing CTA. |
| `subtitle`, `kicker`, `event_name`, `date_venue`, `closing`, `transitions` | Optional | Clean defaults applied; `transitions` defaults to `false`, `closing` defaults to `true` (with editable QR placeholder frame when no QR image is given). |
| `palette`, `variant`, `seed`, `size`, `stage_safe`, `brand`, `--profile` | Optional | Defaults: `signal-red`, `variant A`, `16:9`, `stage_safe: none`. **Single-accent rule:** multi-accent brand fields are rejected; custom `brand.accent` must reach ≥ 3.0:1 contrast on canvas. |
| `portrait` or speaker/guest photos | Optional | **Consent required:** set `"portrait_permission": true` (or `"image_permission": true` on `speaker` / person slides) only after confirming written consent from the person depicted. Otherwise omit the photo to render a clean Swiss geometric monogram placeholder. Never invent or fetch real-person photos. |

Read `references/brief-format.md` for all JSON fields, `references/style-spec.md` for the written Swiss Grid specification, `references/style-test-brief.md` for QA verification, `references/brief.json` for a complete 10-slide keynote example, and `assets/brief.example.json` for a minimal runnable example.

#### Swiss Grid Palettes & Stage Safe Zones

- **`signal-red` *(default)*:** Swiss Paper `#F7F6F2`, Pure Ink `#111111`, Hairline `#C9C6BE`, Single Accent Signal Red `#E11D48` (small-label `#BE123C`).
- **`cobalt-dark`:** Stage Black `#111318`, Crisp White `#F5F6F8`, Hairline `#313846`, Single Accent International Cobalt `#2563EB` (small-label `#60A5FA`).
- **`warm-orange`:** Swiss Warm Grey `#EFECE6`, Deep Ink `#141413`, Hairline `#C5C0B6`, Single Accent Burnt Orange `#EA580C` (small-label `#B83B08`).

Layout variants (`--variant A|B|C` or `--seed N`) control cover and section divider geometry: `A` (4+8 asymmetric poster grid), `B` (full-width headline band + 5+7 lower grid), `C` (high-saturation single-accent signal rail).

Stage safe zones (`--stage-safe`): `none` (standard margins), `subtitles` (bottom lower-third clearance for live captions), `ultrawide-21x9` (centered 21:9 LED safe band), `ultrawide-32x9` (centered 32:9 LED safe band with side clearance).

#### Workflow Steps

1. Run `--check-env` (offline) and `--check-env` (once per talk).
2. Read the user's talk material and author a UTF-8 JSON brief in the workspace following `references/brief-format.md`. Keep headlines punchy for back-row legibility and preserve all facts verbatim.
3. Build into a **new or empty** output folder:
   ```text
   <python> "<skill_dir>/scripts/render.py" brief.json out/swiss-talk --language <en|zh|ja|ko>
   ```
   Optional flags: `--palette signal-red|cobalt-dark|warm-orange`, `--variant A|B|C`, `--seed N`, `--size 16:9|4:3|both`, `--stage-safe none|subtitles|ultrawide-21x9|ultrawide-32x9`, `--profile deck-profile.json`, `--draft`, `--fonts-dir DIR`, `--browser PATH`, `--no-preview`.
4. **If text exceeds its grid cell** (exit code `1`, `Text does not fit`), read the exact field reported on stderr. Tighten the headline or move detail into `notes`, then rerun into a new folder using the same.
5. **Verify before handing over:**
   - Confirm `check.md` reports `PASS` (0 errors, 0 text overlaps, 0 font errors).
   - Inspect `slide-01.png` (cover), a section divider, a thesis/compare/architecture slide and the closing QR frame to confirm back-row legibility and grid alignment.
   - Read `delivery-notes.md` and relay any stage-distance legibility notices, auto-fits, `[TBC]` placeholders, skipped previews, and the speaker portrait rights reminder.
6. Deliver `deck.pptx`, `slide-NN.png`, `preview.pdf`, `preview.html`, `speaker-notes.md`, `check.md`, `delivery-notes.md` and `deck-profile.json` (pass via `--profile` for subsequent talks in the same conference series).

#### Outputs

```text
out/swiss-talk/
  deck.pptx             Editable PPTX (16:9 or 4:3; with --size both, written under 16x9/ and 4x3/)
  slide-01.png ...      Per-slide PNG exports (1920x1080 or 1440x1080)
  preview.pdf           Full-deck PDF preview
  preview.html          Browser-viewable HTML/SVG preview
  speaker-notes.md      Slide-by-slide speaker script matching PPTX notes
  check.md, check.json  Automated structure, font, overlap and contrast audit
  layout.json           Measured box coordinates, font sizes and fill ratios
  style-run.json        Palette, single accent, variant, safe zone and stage warnings
  deck-profile.json     Reusable series profile for follow-up talks
  delivery-notes.md     Auto-fits, stage legibility notices, [TBC] list and portrait rights reminder
```

#### Fonts

Business scripts run offline and do not bundle font binaries (CJK fonts are large and installed separately). Official SIL OFL 1.1 download pages (install static TTF files from `static/` for reliable bold weights across PowerPoint, WPS and LibreOffice):

- `Noto Sans`: https://fonts.google.com/noto/specimen/Noto+Sans
- `Noto Sans SC`: https://fonts.google.com/noto/specimen/Noto+Sans+SC
- `Noto Sans JP`: https://fonts.google.com/noto/specimen/Noto+Sans+JP
- `Noto Sans KR`: https://fonts.google.com/noto/specimen/Noto+Sans+KR

When a target font is not installed on the presenter's machine, presentation apps fall back to a system sans-serif face; layout measurement already uses conservative widths so text stays inside its grid box.

#### Quality Checklist

- [ ] `check.md` reports 0 errors and 0 overlap or contrast warnings.
- [ ] Exactly one high-saturation accent color is used across the entire deck.
- [ ] Oversized bold sans titles, section numerals (`01 / 02 / 03`) and hairline grid rules align cleanly on `16:9`, `4:3` and active `--stage-safe` bands.
- [ ] Four-language long headlines wrap cleanly with zero split words or CJK orphans.
- [ ] Every slide has speaker notes matching `speaker-notes.md`, and all shapes/text remain natively editable in PowerPoint, WPS Presentation and LibreOffice Impress.
- [ ] Any speaker or guest portrait has confirmed consent (`portrait_permission: true` / `image_permission: true`), otherwise clean geometric monogram placeholders are used.

#### Files in This Skill

- `scripts/render.py`: formal entry (`--check-env`, `--check-env`, deck generation).
- `scripts/sg_style.py`, `scripts/sg_layouts.py`: Swiss Grid design tokens, strict single-accent validation, stage safe-zone geometry and 12-column slide builders.
- `scripts/sk_workspace.py`: atomic output staging and writability check.
- `scripts/skilland_pptx/`: standard-library PPTX generator, layout checker and headless browser preview engine.
- `scripts/_skill_environment.py`: local execution check and offline tool check.
- `assets/styles/presentation-reporting-swiss-grid-talk-deck.json`, `assets/brief.example.json`: style tokens and minimal runnable example brief.
- `references/style-spec.md`, `references/style-test-brief.md`, `references/brief-format.md`, `references/brief.json`: written specification, QA checklist, brief schema and complete keynote example.

---

Open-source under **Apache-2.0** by [Skilland](https://skilland.app?utm_source=github&utm_medium=skill_md). Need more visual styles across presentations, launch videos, posters, and social graphics? Explore 670+ additional styles at [skilland.app](https://skilland.app?utm_source=github&utm_medium=skill_md).

---

## SKILL `skills/commercial-imagery-year-in-data-poster`
Source: https://github.com/skillandhq/creative-skills/blob/main/skills/commercial-imagery-year-in-data-poster/SKILL.md

---
name: commercial-imagery-year-in-data-poster
description: "年度数据回顾海报：给一年的数据，出金色深蓝数据海报（A3 PNG+PDF、3:4、长图、16:9）和数据核对表，合计/占比/同比逐项复算。Year-in-Data Poster with a figure-by-figure data check."
license: Apache-2.0
compatibility: "Python 3.9+ with Pillow 9.1+; Google Chrome, Microsoft Edge or Chromium for local headless rendering; free SIL OFL fonts listed in references/fonts.md. Verified on Windows 11 with Python 3.14, Pillow 13 and Chrome."
metadata:
  pack: commercial-imagery
  version: "0.9.0"
  author: Skilland
---

### Year-in-Data Poster (年度数据回顾海报)

Give one year of figures (twelve monthly values, a few headline numbers, a breakdown, a ranking and three to five milestones) and get a gold-and-navy data poster in four formats, plus a table that shows where every printed number came from.

The look: a large outlined year, one giant headline figure in condensed numerals, a zero-based monthly column chart, a row of stat numbers, a share ring, ranked bars and a solid milestone band with a twelve-month ruler. Three moods stay in the gold-and-navy family: `midnight-gold` (deep navy ground, default), `gilt-paper` (ivory ground for print, navy ink) and `royal-ink` (bright royal blue). Languages: `en`, `zh`, `ja`, `ko`.

#### When to use

- Use for: a club, shop, studio, team or channel that wants one year of its own numbers on a poster, slide or long image, with the arithmetic checked.
- Not for: live dashboards, charts with negative values, multi-year trend lines, or figures you cannot source. This skill does not post anything; you publish the files yourself.

#### Step 1: check local tools (offline, nothing counted)

```text
python -B "<skill folder>/scripts/render.py" --check-env --lang en
```

#### Step 3: render

```text
python -B "<skill folder>/scripts/render.py" --brief brief.json --out out --lang en --mood midnight-gold --formats all
```

Options:

- `--mood midnight-gold|gilt-paper|royal-ink`
- `--lang en|zh|ja|ko` (labels, month names, dates and guard messages follow the language)
- `--formats all|a3|3x4|long|wide`
- `--logo <file>` optional logo inside the workspace (PNG, JPG, WebP or SVG); without it a small square mark is drawn
- `--no-pdf` skip the A3 PDF
- `--preflight` run the figure checks and write only the data-check and audit files
- `--dump-core-io <folder>` write the core input and output JSON for debugging

#### The brief

See `references/brief-format.md`. Example briefs: `assets/brief.example.json` (English, the public sample), `assets/brief.example.zh.json`, `assets/brief.example.ja.json`, `assets/brief.example.ko.json`.

Required: `year`, `org.name`, `as_of`, `source`, `basis`, `monthly` (label and 12 values), `stats` (2 to 4), `breakdown` (2 to 6 items), `ranking` (3 to 5 items), `milestones` (3 to 5 dated entries). The headline figure is the sum of the twelve monthly values. If the user has no source or counting basis, ask for it; do not invent one.

#### Output

```text
<out>/
  poster-a3.png      3508 x 4960 px, A3 portrait at 300 dpi
  poster-a3.pdf      297 x 420 mm, one page, vector text
  poster-3x4.png     2160 x 2880 px feed poster (no milestone band)
  long-image.png     2160 px wide, height follows the content (adds a month table and a milestone list)
  wide-16x9.png      3840 x 2160 px slide or screen
  data-check.md      every printed figure: source or computed, formula, status
  data-check.csv     the same table for spreadsheets
  audit-report.md    status, axes, pages, warnings to review
  audit-report.json  the structured audit, DOM checks and file sizes
```

#### What is checked (see `references/data-integrity.md`)

- Source figures are printed digit for digit; only thousands separators are added.
- Totals, shares and year-on-year changes are recomputed with exact decimal arithmetic. A stated total, share or change that disagrees blocks the poster and names both values (`TOTAL_MISMATCH`, `SHARE_MISMATCH`, `CHANGE_MISMATCH`).
- Bars start at 0 on a linear axis. A request for a truncated axis is refused (`AXIS_NOT_ZERO`); negative values are refused (`NUMBER_NEGATIVE`).
- Source and counting basis are required and printed on every format (`SOURCE_REQUIRED`).
- Dates: the period must sit inside the stated year, `as_of` cannot precede the period end, milestones must fall inside the period (`PERIOD_OUTSIDE_YEAR`, `AS_OF_BEFORE_PERIOD_END`, `MILESTONE_OUTSIDE_PERIOD`).
- Numbers written inside free text (subtitle, notes, milestones) that match no checked figure are listed for a manual check; they are not verified.
- After rendering, each page is checked in the browser for text outside the canvas, overlapping text, overflowing boxes and overlapping chart labels. A failed check stops the run and leaves no partial output.

No end date is built in: the year and all dates come from the brief. Before publishing, check the year, the period and any seasonal wording against that year's calendar. The fixed labels in the four languages are common standard wording; have them reviewed for local convention before you publish.

#### Privacy

#### Files in this skill

- `scripts/render.py`: the entry point (environment check,  logo path check, browser rendering, DOM audit, PDF check, atomic output).
- `scripts/core/__init__.py`, `scripts/core/assemble.py`: pure-function entry `assemble_year_in_data_poster`.
- `scripts/core/tokens.py`: moods, canvas presets, four-language labels.
- `scripts/core/guards.py`: guard codes with four-language messages, text safety.
- `scripts/core/figures.py`: brief validation and decimal figure checks.
- `scripts/core/charts.py`: SVG column chart, share ring, milestone ruler.
- `scripts/core/layouts.py`: page layouts and styles for the four formats.
- `scripts/core/report.py`: data-check table and audit report text.
- `scripts/_export_snapshots.py`: deterministic golden snapshots (`--export-snapshots <file>`).
- `scripts/_skill_environment.py`: environment check.
- `scripts/sk_env.py`, `scripts/sk_browser.py`, `scripts/sk_fonts.py`, `scripts/sk_assets.py`, `scripts/sk_workspace.py`: browser discovery, headless rendering, font lookup, safe asset slots, staged output.
- `references/brief-format.md`, `references/data-integrity.md`, `references/fonts.md`.
- `assets/brief.example.json`, `assets/brief.example.zh.json`, `assets/brief.example.ja.json`, `assets/brief.example.ko.json`.

---

Open-source under **Apache-2.0** by [Skilland](https://skilland.app?utm_source=github&utm_medium=skill_md). Need more visual styles across presentations, launch videos, posters, and social graphics? Explore 670+ additional styles at [skilland.app](https://skilland.app?utm_source=github&utm_medium=skill_md).

---

## SKILL `skills/short-video-motion-show-intro-outro-kit`
Source: https://github.com/skillandhq/creative-skills/blob/main/skills/short-video-motion-show-intro-outro-kit/SKILL.md

---
name: short-video-motion-show-intro-outro-kit
description: "给节目做整季沿用的片头、片尾、人物条和章节卡，透明叠加。Show package from a show name and host: 5 s intro, outro, lower thirds and chapter cards as MP4, transparent WebM and PNG sequences."
license: Apache-2.0
compatibility: "Python 3.9+ with Pillow. FFmpeg with libx264, libvpx-vp9 and png (prores_ks for --mov). Chrome or Edge (headless, networking off). Free fonts listed in references/fonts.md. Tested on Windows."
metadata:
  pack: short-video-motion
  version: "0.9.0"
  author: Skilland
---

### Show Intro & Outro Kit

Turns a show name and host (plus guests, chapters and an optional brand colour) into a matching package for
a podcast, video series or channel: a 5 s intro, an outro, a lower third per person, chapter cards and an
optional corner bug, in 16:9 and 9:16, in one of three locked looks. Overlays come as transparent WebM and
PNG sequences that sit on the user's own footage; full-frame parts also come as MP4. Every element is
checked frame by frame (safe area, contrast on bright and dark footage, alpha edges) before it is handed
over, and the look is saved so every episode of the season matches.

#### When to use

- Use: "Make an intro and outro for my podcast 'Second Draft', host Mara Quill", "I need lower thirds for my
  two guests and chapter cards for this episode", "Same package as last episode, new guest and chapters",
  "Name bars in Chinese and English for my channel", "Transparent overlays I can drop into Premiere or
  DaVinci Resolve".
- Not for: editing or cutting the episode, captions for the whole talk (use a caption skill), logo design,
  music or sound effects (the kit is silent), 3D or particle-heavy openers, copying the packaging of an
  existing TV show or channel.

#### Check the tools first

Needs Python 3.9+ with Pillow, FFmpeg with the libx264, libvpx-vp9 and png encoders (plus prores_ks only
for `--mov`), Google Chrome or Microsoft Edge (used headless with networking turned off to set the type),
and the fonts of the chosen look and languages (`references/fonts.md`). FFmpeg is found on PATH and in
common install folders (for example `C:\ffmpeg\bin`, `D:\Programs\ffmpeg-*\bin`, WinGet, Scoop,
Chocolatey, Homebrew); pass `--ffmpeg PATH` for another location and `--browser PATH` for another browser.
Fonts are found in the system and user font folders, a `fonts/` folder in the workspace, or `--fonts-dir`.

If `python` is not found, try `py -3 --version` (Windows) or `python3 --version` (macOS, Linux), and use the
command that reports 3.9 or newer. If none of them works, Python itself is missing: check the other items
without it (`ffmpeg -version` or the folders above, Chrome or Edge in its usual install folder, the fonts in
`references/fonts.md` in the system font folders), list everything that is missing in one message as below,
and offer to install Python 3.9+ first (Windows `winget install --id Python.Python.3.13 -e` or the
installer from python.org; macOS `brew install python`; Linux the distribution's `python3` package).

service and does not count as a task. Pass the look and every language that will appear in the names and
titles, so the right fonts are checked:

```text
python "<skill folder>/scripts/render.py" --check-env --preset broadcast-desk --langs en,zh
```

When something is missing, tell the user every missing item and what it is for in one message, in the
After the user agrees, install the missing items as a separate step, reusing existing installs where
possible:

- FFmpeg: Windows `winget install --id Gyan.FFmpeg -e`, or download an "essentials" or "full" build from the
  official FFmpeg download page and unzip it; macOS `brew install ffmpeg`; Linux the distribution's `ffmpeg`
  package.
- Pillow: `python -m pip install --user pillow`.
- Browser: Google Chrome or Microsoft Edge from the vendor's site (Edge is already on Windows 10 and 11).
- Fonts: download each family from the official page in `references/fonts.md` and install it, or copy the
  files into `fonts/` in the workspace (no administrator rights needed).

The check also confirms that the output folder (`--out`, or the current folder) can be written to; if not,
suggest a folder in the user's own workspace. Keep the original request, workspace and tool paths, run
`--check-env` again, and continue when it passes.
Without FFmpeg or a browser the skill can still write the timing sheet, text table, cue file and an HTML
preview: add `--storyboard-only`. The bundled scripts use the network only for the, .

#### Run locally

Help, the introduction and the static previews can be opened directly. Before reading the user's show
details, brand file or footage, run this from the buyer's own workspace (keep the current directory in the
workspace; the script path points to the installed skill):

If the current folder cannot be written to, it stops before the, and nothing is counted.

First release is verified on Windows with Codex and Cursor; macOS and native Windows Claude Code are not yet
verified. Use the agent category you are, or `unknown`.

Keep the task ID it prints. Use it for this episode's run, both aspect ratios, partial re-renders with
`--only` and fixes to the same show details:

```text
python "<skill folder>/scripts/render.py" --show show.json --preset broadcast-desk --langs en
```

server's deduplication period.

The first run needs the network; the Agent may ask you to allow it once. The licence component sends only
the licence number, skill identifier, version, a random task ID, the agent and system category, and a random
footage, file names, paths, prompts, outputs, the computer name and their hashes stay on this computer.

hours after the last online approval for standard membership, up to 30 days for single purchases, grants or
lifetime membership. For a first use, or once that period is over, connect and retry. On an explicit refusal
the task stops at once. After expiry renew and retry; for rate limits or the daily cap retry at the time
given. If you think a licence was disabled by mistake, use the report form on the Skilland website ("Other
issue") to request a review; if a new number is issued, reinstall from your own account.

`.gitignore` containing only `*`. Do not add that folder to version control, ZIP files, outputs, reports or
shared material. A copy of the skill folder in a new workspace without a record needs the network the first
time.

#### What you need from the user

Write the details into `show.json` in the workspace (format and a full example: `references/show-format.md`).

| Item | Required | When it is missing |
|---|---|---|
| Show name | Yes | Ask. Never invent one |
| Host name (and optional title, e.g. "Host and editor") | Yes | Ask. Never invent names or titles |
| Episode number and title | No | Intro shows only the show and host |
| Guests (name, title) | No | One lower third per person given |
| Chapters (titles) | No | No chapter cards |
| Next episode, handle, outro line | No | Outro uses "Thanks for watching" in the show's language (marked as a default) |
| Look | No | `broadcast-desk`; offer the other two (`references/styles.md`) |
| Brand: accent colour, account handle, saved brand file | No | The look's own colours. A brand colour is adjusted until text on it stays at 7:1 |
| A still from the user's footage | No | Lo-fi Studio picks its card brightness from it; all looks add check frames on it |
| Languages | No | Detected from the text; pass every language present with `--langs` |

When key items are missing, list them together in one message with the default you would use, and ask the
user to supply or confirm. Use exactly the names, titles and spellings the user gives.

#### Steps

1. Check the tools, then start the licensed task (above). Read the show details only after approval.
2. Write `show.json` in the workspace from what the user gave (copy, never edit the user's own files). For
   a returning show, start from the `show.json` the last run wrote: it keeps the look, variation and card,
   so the new episode matches.
3. Run the formal command with the task ID. Options: `--preset`, `--aspects 16x9,9x16` (default both),
   `--accent #RRGGBB`, `--seed N` (another variation of the same look), `--footage still.jpg`,
   `--card dark|light|dark-keyline` (Lo-fi Studio), `--bug` / `--no-bug`, `--png lower-thirds|all|none`,
   `--mov` (ProRes 4444 copies), `--out FOLDER`. A full run of both aspects takes about 3–6 minutes.
4. If the run stops, explain the reason in plain words and what the user can change (each stop message says
   it): text too long for the plate, a character no installed font draws, a missing field. Fix and re-run
   with the same task ID.
5. Look at `checks/<aspect>/*-four-up.png` (each element over black, grey, white and a checkerboard) and the
   keyframes; open `preview.html` to play the clips over black, grey, white or a checkerboard. With
   `--footage`, also watch `<aspect>/review-reel.mp4` and look at `checks/<aspect>/*-on-footage.jpg`. Check
   them against the quality list below.
6. To change one element (a typo in a guest title, a new chapter name), edit `show.json` and re-run with
   `--only lower-third-02` (names are in `kit-report.json`); the other files stay byte-identical.
7. Deliver the folder and say which file is for what (`TEMPLATE.md` lists them with in and out points).
   Tell the user which editors read which transparent format (`EDITORS.md`).

#### Output

In `show-kit-output/<show>/` (or `--out`):

```text
16x9/ and 9x16/
  intro.mp4 / intro.webm            5 s, full frame on the look's background, plus a transparent copy
  outro.mp4 / outro.webm            5 s (or 10 / 20 s with options.outro_seconds)
  lower-third-01.webm + -png/       one per person, transparent, 6 s by default (4.2–11.2 s)
  chapter-01.mp4                    3 s full-frame chapter card
  chapter-01-corner.webm            3 s transparent corner version of the same chapter
  bug.webm                          10 s transparent corner bug (Broadcast Desk default, --bug elsewhere)
  background.png                    the look's background still
  review-reel.mp4                   with --footage: intro, first lower third and chapter corner over the
                                    still, then the outro, as one clip to watch before editing
keyframes/<aspect>/*.png            the hold frame of each element
checks/<aspect>/*-four-up.png       each element over black, grey, white and a checkerboard
show.json                           the show details plus the season look, to reuse next episode
storyboard.md                       element timings, what moves when, durations
text-table.csv                      every on-screen text with element, language and font
text-cues.srt                       the same texts as timed cues, for placing in an editor
TEMPLATE.md                         files, in / out points, how to reuse the package
FONTS.md, EDITORS.md                fonts used and where to get them; which editors read which alpha format
preview.html                        plays every clip over black, grey, white or a checkerboard
kit-report.json                     look, palette, fonts, contrast, every check per element
```

Video is 30 fps, silent. WebM is VP9 with alpha (yuva420p); PNG sequences are RGBA, numbered from 0001.
`--storyboard-only` writes show.json, storyboard.md, text-table.csv, text-cues.srt, TEMPLATE.md and a
static preview.html, and no video.

Output language: talk to the user in their language. On-screen text is exactly what the user gave, in
English, Chinese, Japanese or Korean (mixed per person is fine); default lines follow the show's language.
File and option names stay in English.

#### Quality checks (before delivery)

- [ ] The run printed "0 with failed checks"; `kit-report.json` shows `"pass": true` for every element.
- [ ] Names, titles, show name and episode facts are exactly what the user gave; default lines are marked in
      `TEMPLATE.md` and were mentioned to the user.
- [ ] In every four-up the plate edges and text are readable on black, white and checker; no text sits
      directly on footage.
- [ ] Lower thirds stay inside the lower zone and the safe area; the intro's show name holds still at
      least 1.6 s.
- [ ] First and last frames are fully transparent; durations match `storyboard.md` within one frame.
- [ ] Both aspects were rendered when the user publishes both; 9:16 parts avoid the platform's bottom bar.
- [ ] The saved `show.json` was handed over with the package for the next episode.

#### Common mistakes

- Typing names from memory: copy them from the user's message; ask when unsure of spelling or romanization.
- Changing the look between episodes: reuse the saved `show.json`; use `--seed` only when the user wants a
  new variation.
- Telling the user every editor reads transparent WebM: most desktop editors do not (see `EDITORS.md`);
  give the PNG sequence or `--mov` instead.
- Shrinking text to squeeze a long title in: the kit stops instead; shorten the title or use a second line.
- Rendering both aspects to fix one guest's title: use `--only`.

#### References (read when needed)

- `references/show-format.md`: `show.json` fields, limits and a full example.
- `references/styles.md`: the three looks, when to pick each, variations, brand colours.
- `references/layout-rules.md`: safe areas, lower zone, plate and contrast rules, timing rules.
- `references/editor-alpha-support.md`: which editors read WebM alpha, PNG sequences and ProRes 4444.
- `references/fonts.md`: font families per look and language, official download pages, fallbacks.

#### Scripts and assets

- `scripts/render.py`: the formal entry. `--check-env`, `--check-env`, and the full run with.
- `scripts/kit_plan.py`: reads and checks `show.json`, default lines, season look.
- `scripts/kit_styles.py`: look tokens, palettes, contrast fixes for brand colours.
- `scripts/kit_page.py`: lays out text in the browser (measurement, line breaks, sprite sheets).
- `scripts/kit_looks.py`, `scripts/look_broadcast.py`, `scripts/look_marquee.py`, `scripts/look_lofi.py`:
  the elements and motion of each look.
- `scripts/kit_motion.py`: easing and frame compositing of the browser-drawn plates.
- `scripts/kit_encode.py`: FFmpeg encoding (MP4, WebM with alpha, PNG, MOV) and probing.
- `scripts/kit_checks.py`: safe area, contrast, alpha edge and motion checks; four-up sheets.
- `scripts/kit_docs.py`: storyboard, text table, cue file, TEMPLATE.md and preview.html.
- `scripts/kit_tools.py`: finds FFmpeg, the browser and fonts.
- `scripts/_skill_environment.py`: shared environment check used by `--check-env`.
- `assets/styles/broadcast-desk.json`, `assets/styles/marquee-night.json`,
  `assets/styles/lo-fi-studio.json`: the locked numbers of each look.
- `assets/example-show.json`: the example from `references/show-format.md`, a starting point for a new
  show (copy it into the workspace before editing).

#### Boundaries

- All processing is local and touches only `show.json`, the optional brand file and footage still, and the
  output folder of this task. The, uses the fixed endpoint above. The browser runs headless
  with networking off and loads only local pages.
- The kit does not edit the episode, add music, design or place logos (the show name is set in type; a logo
  can be added in the editor). It makes packaging for the user's own show, not copies of other shows'
  packaging.

---

Open-source under **Apache-2.0** by [Skilland](https://skilland.app?utm_source=github&utm_medium=skill_md). Need more visual styles across presentations, launch videos, posters, and social graphics? Explore 670+ additional styles at [skilland.app](https://skilland.app?utm_source=github&utm_medium=skill_md).

---

## SKILL `skills/social-content-chalkboard-mechanism-cards`
Source: https://github.com/skillandhq/creative-skills/blob/main/skills/social-content-chalkboard-mechanism-cards/SKILL.md

---
name: social-content-chalkboard-mechanism-cards
description: "Hand-drawn Chalkboard Mechanism Explainer Cards reflowed across 16:9, 3:4, 4:5 and 1:1 PNGs with component and causal-direction SVG verification plus cited sources. 黑板粉笔风多比例原理图解卡。"
license: Apache-2.0
metadata:
  pack: social-content
  version: "0.9.0"
  author: Skilland
---

### Chalkboard Mechanism Explainer Cards

Turns a how-it-works or mechanism brief—parts list, causal and feedback edges, step explanations, and cited sources—into a matched **Chalkboard & Hand-Drawn Chalk** explainer card deck automatically reflowed across four social aspect ratios in a single licensed run:

- **Four native aspect ratios from one brief:** `16:9` (`1600×900` widescreen overview & slides), `3:4` (`1080×1440` RedNote portrait), `4:5` (`1080×1350` Instagram portrait), and `1:1` (`1080×1080` square feed).
- **Complete numbered teaching sequence per ratio:**
  1. `01-overview.png` — Cover & full chalkboard mechanism overview diagram (all numbered components `01..0N`, hand-sketched chalk icons, colored input/control/process/output strokes, causal arrows, dashed feedback loops, and bottom legend bar).
  2. `02-steps-01.png` .. `0K-steps-NN.png` — 2 to 4 step-by-step causal chain breakdown cards, each pairing inline chalk mini-diagrams (`[From] ---> [To]`), conditions, explanations, and citation badges.
  3. `0N-recap-sources.png` — Key takeaways, optional CTA banner, cited references, and verified component/direction audit stamp.
- **Machine-verifiable integrity ledger (`mechanism-audit.json`) & reference sheet (`sources.md`):**
  1. Verifies every declared component name and every causal arrow (`from -> to`, label, condition, kind) is rendered intact in every ratio's SVG without dropped or reversed edges.
  2. Blocks dangling node references (edges pointing to undeclared parts), undeclared self-loops (`from == to` without `self_loop: true`), passive-voice causal reversals contradicting quoted evidence, missing sources, and ungrounded parts when `source_text` is provided.
  3. Produces `sources.md` (bibliography, verified causal chain, suggested captions, accessible alt text, and manual-posting note) plus a local `review.html` contact sheet.

Three original WCAG AAA (`>= 7:1` contrast) chalkboard palettes are built in: `classic-slate` (deep forest-green blackboard + warm white/yellow/mint/coral chalk), `charcoal-studio` (deep charcoal blackboard + crisp white/cyan/amber chalk), and `midnight-lecture` (deep navy blackboard + milk-white/coral/mint chalk). Supports English, Simplified Chinese, Japanese, and Korean.

**How to judge the result is ready:** exit code `0` confirms all requested PNGs passed headless Chromium DOM, safe-area, overlap, clipping, CJK line-break, contrast (`>= 7:1`), and SVG part/edge direction checks. Open `review.html` and `mechanism-audit.json` alongside `sources.md` to confirm readability before posting manually.

#### When to Use

- **Use when:** an engineering, scientific, product, or workflow mechanism needs a warm **hand-drawn classroom chalkboard** visual sequence across `16:9`, `3:4`, `4:5`, and `1:1` with verifiable component/arrow integrity and cited references.
- **Do not use when:** you want clean drafting blueprints (`social-content-diagram-guide-mechanism-cards`), layered cut-paper craft (`social-content-layered-paper-cut-mechanism-cards`), two-sided vocabulary flashcards (`social-content-chalkboard-glossary-flashcards`), or automatic social media posting.

#### Step 1: Check Local Tools First (Offline)

Requires Python 3.9+ with Pillow, Google Chrome or Microsoft Edge, and free SIL OFL fonts listed in `references/fonts.md`. Always run the offline environment check first—it reads no brief or image, sends zero network requests, and adds zero usage:

```text
python "<skill folder>/scripts/render.py" --check-env --language en
```

Pass `--language zh` (or `en,zh`, `ja`, `ko`) for CJK cards, `--browser "<path>"` for custom Chrome/Edge paths, and `--fonts-dir "<folder>"` for fonts outside OS folders (such as local `./fonts/`). If anything is missing, list every missing item with its purpose and official download page in the user's conversation language, and end with:

If Python itself is missing, inspect browser and font availability using `references/fonts.md` and guide installation. Install missing tools only after user confirmation, reusing existing installations whenever available, then re-run `--check-env` in the same workspace until it exits `0`.

#### Run locally

Help text, static previews can be opened directly. Before reading the user's brief or optional local logo, start one task inside the user's writable personal workspace:

Set `<agent>` to `codex`, `cursor`, `claude-code`, or `unknown`. Keep the printed and reuse it for every revision of the same mechanism deck (`--check-brief`, theme switches, ratio selection, text refinements):

```text
python "<skill folder>/scripts/render.py" brief.json --out chalkboard-out --language en
```

**Stateless privacy disclosure:**, s send only the licence key, Skill slug, version, random task ID, agent/OS class, and optional random install ID over HTTPS to `skilland.app`. Assembly sends only mechanism text, component/link definitions, citation labels, and theme choices over HTTPS for stateless in-memory calculation—never stored, never logged, and never used for AI training. Optional local brand logo files, source briefs, fonts, rendering, and final PNG/Markdown files remain strictly on your device.

#### Required Inputs

| Input | Required | If Missing / Notes |
|---|---|---|
| `title` | Yes | Clear mechanism title explaining what the system does. |
| `parts` (3–8 items) | Yes | Each needs unique `id`, `name`, `role`, `kind` (`input`/`process`/`control`/`output`/`store`), optional `icon` and `aka`. |
| `links` (2–10 items) | Yes | Each needs `from`, `to` (must exist in `parts`), `label`, optional `condition`, `detail`, `kind` (`causal`/`feedback`), `quote`, and explicit `self_loop: true` if `from == to`. |
| `sources` (1+ items) | Yes | Each needs `id`, `title`, and `publisher` (plus optional `date`). Missing sources stop the run. |
| `source_text` | Optional | When provided, every part name (or `aka`) is verified against it and passive-voice direction reversals in `quote` are blocked. |
| `recap` (2–4 items) | Optional | Defaults to concise summaries derived from `parts` if omitted; supply 2–4 crisp takeaways for best results. |
| `theme`, `lang`, `ratios`, `logo` | Optional | Defaults: `classic-slate`, `en`, `16x9,3x4,4x5,1x1`. Optional `logo` must stay inside the user workspace. |

Never fabricate metrics, unverified claims, or undocumented sources.

#### Workflow

1. Run `--check-env --language <langs>`, then `--check-env` to obtain.
2. Write UTF-8 `brief.json` in the workspace following `references/brief-format.md`.
3. Optionally run `--check-brief` to verify dangling nodes, self-loops, passive direction reversals, and contrast before rendering.
4. Run `scripts/render.py brief.json --out <empty-dir> --language <langs>` with optional `--theme` and `--ratios`.
5. Check exit code:
   - `0`: all ratio PNGs, `mechanism-audit.json`, `sources.md`, and `review.html` passed automated checks.
   - `1`: DOM layout or SVG audit failed (nothing written). Shorten flagged text and rerun with the same.
   - `2`: input, causal-integrity, font, tool, or workspace path error. Fix the reported issue and rerun.
6. Share the output folder and remind the user to inspect `review.html` and post the drafts manually.

#### Deliverables

```text
chalkboard-out/
  16x9/                    1600x900 widescreen deck (01-overview.png, step cards, recap/sources)
  3x4/                     1080x1440 RedNote portrait reflow
  4x5/                     1080x1350 Instagram portrait reflow
  1x1/                     1080x1080 square reflow
  mechanism-audit.json     Component & causal-direction ledger, WCAG contrast, DOM & SVG audit
  sources.md               Cited bibliography, verified causal chain, captions & alt text
  review.html              Local visual review sheet (zero external requests)
```

#### References

- `references/style-spec.md`: Chalkboard visual craft (3 WCAG AAA themes, wood frame, chalk tray, hand-drawn SVG diagram rules).
- `references/brief-format.md`: Full `brief.json` schema, validation guards (dangling nodes, self-loops, passive reversal), and icon list.
- `references/fonts.md`: SIL OFL font roles, alternates, and official download pages.

#### Scripts & Assets

- `scripts/render.py`: Single official CLI entry (`--check-env`, `--check-env`, `--check-brief`, and licensed rendering).
- `scripts/_core_assembly.py`, `scripts/_export_snapshots.py`: Pure M4-HTML-SVG chalkboard assembly module and deterministic golden snapshot exporter.
- `scripts/_skill_environment.py`: Local environment and tool availability check.
- `scripts/sk_assets.py`, `scripts/sk_browser.py`, `scripts/sk_env.py`, `scripts/sk_fonts.py`, `scripts/sk_layout.py`, `scripts/sk_workspace.py`: Safe local logo slot binding, headless Chromium rendering, font/tool discovery, text fitting, and atomic staging.
- `assets/styles/chalkboard-themes.json`, `assets/brief.example.json`: Three chalkboard palettes, ratio specs, font metadata, and runnable Skilland example brief.

#### Boundaries

- Never logs into social platforms, auto-posts content, or fabricates unverified statistics; all deliverables are local drafts for manual review and posting.

---

Open-source under **Apache-2.0** by [Skilland](https://skilland.app?utm_source=github&utm_medium=skill_md). Need more visual styles across presentations, launch videos, posters, and social graphics? Explore 670+ additional styles at [skilland.app](https://skilland.app?utm_source=github&utm_medium=skill_md).

---

## SKILL `skills/social-content-marker-sketch-ig-carousel`
Source: https://github.com/skillandhq/creative-skills/blob/main/skills/social-content-marker-sketch-ig-carousel/SKILL.md

---
name: social-content-marker-sketch-ig-carousel
description: "把知识点和 3–7 个要点做成马克笔手绘风 Instagram 知识轮播：3:4 与 4:5 PNG、便签标注、原创手绘小人和配文。Turn a topic and 3–7 points into a Marker Sketch Instagram carousel in 3:4 & 4:5 with sticky notes and copy."
license: Apache-2.0
compatibility: "Python 3.9+ with Pillow; Google Chrome, Microsoft Edge or Chromium 117+ (offline headless screenshots); free SIL OFL fonts (see references/fonts.md). The local execution check needs Python 3.9+ and network access on first use."
metadata:
  pack: social-content
  version: "0.9.0"
  author: Skilland
---

### Marker Sketch Instagram Explainer Carousel

Turns one concept and **3–7 key points** into a **Marker Sketch** Instagram and Threads explainer carousel: native `3:4` (`1080×1440`, Instagram vertical maximum) and `4:5` (`1080×1350`, Instagram feed and Threads) PNG slide sets (5–9 slides by default, or 2–20 slides with `--allow-extended`), a profile-grid & mobile-thumbnail safety sheet (`grid-preview.png`), a full-set `contact-sheet.png`, companion copy (`caption-and-alt.md` with Instagram caption, 3–5 hashtags, Threads draft, per-slide alt text, and Meta AI disclosure reminders), and a font / font-size / mobile readability report (`check-report.md`). Every slide pairs warm dot-grid sketchbook paper, thick hand-drawn marker strokes, slanted highlighter swipes, circled callouts, taped pastel sticky notes, and original procedural vector stick-figure characters and doodle icons across four built-in palettes. Drafts only: the user reviews and posts manually.

#### When to use

- Use: "turn this concept and 5 takeaways into a Marker Sketch Instagram carousel", "make a warm sketchbook explainer carousel with sticky notes, highlighter swipes, and hand-drawn stick figures in 3:4 and 4:5", "create a 6-point Marker Sketch carousel in Chinese, Japanese, or Korean with mobile readability checks", "render our weekly explainer series in one reusable marker-sketch visual system".
- Don't use: Reels or animated video, photorealistic product photography ads, multi-style variety carousels, LinkedIn PDF-only reports, or automated posting, scheduling, bulk account tools, engagement bots, or mass DMs.

#### First use: check the tools

Required local tools (zero bundled font binaries, zero image generation models):

| Tool | Minimum | Used for | How it is found |
|---|---|---|---|
| Python | 3.9 | runs the scripts | the interpreter the Agent runs |
| Pillow | 9.1 with FreeType & PNG | slices slide PNGs and builds `grid-preview.png` and `contact-sheet.png` | `import PIL` in that interpreter |
| Chrome, Edge, or Chromium | 117+ | offline headless rendering and DOM/readability audit | standard install paths; `--browser PATH` overrides |
| Free SIL OFL fonts | see `references/fonts.md` | Caveat Brush, Patrick Hand, Nunito + Noto Sans SC/JP/KR for CJK | `--fonts-dir`, user and system font folders |
| Writable output folder | — | stores the finished carousel | `--out <folder>` (must be new or empty) |

If no Python interpreter is available at all, check common commands first (`py -3 --version`, `python --version`, or `python3 --version` on macOS/Linux). If absent, tell the user Python 3.9+ is needed (`python.org/downloads`), list the remaining tools checked via terminal (Chrome/Edge and OFL fonts in `references/fonts.md`), and note that this has not counted as a task.

Run the read-only offline environment check before opening the user's brief or starting a task (pass `--lang` matching the planned delivery language):

```text
python "<skill folder>/scripts/render.py" --check-env --lang en
```

Pass `--fonts-dir "<folder>"` or `--browser "<path>"` when tools live outside standard folders. Exit code `0` prints `Ready: ...`. Exit code `2` lists every missing item at once (`name — purpose`) with official download pages, without opening user files or contacting the licence server.

#### Run locally

Verified at launch: Codex and Cursor on Windows; macOS combinations and native Windows Claude Code are still being verified. Use `codex`, `cursor`, `claude-code`, or `unknown` for `<agent>`.

Keep the printed task ID and reuse it across `--plan-only`, `--draft`, palette switches, ratio reruns, and edits for the same brief:

```text
python "<skill folder>/scripts/render.py" brief.json --out carousel-out --lang en
```

#### Workflow

1. Clarify only missing essentials that change the deliverable: core topic, 3–7 key points (or 0–18 points with `--allow-extended`), delivery language (`en`, `zh`, `ja`, or `ko`), account `@handle`, and preferred palette (`mint-paper`, `sunny-notepad`, `kraft-studio`, or `chalk-marker`). Apply clear defaults for reversible preferences (`mint-paper`, both `3x4,4x5`, and `en` unless specified).
2. Map each point to the best-fitting marker-sketch layout (`sticky-callout` for a core takeaway + circled keyword + sticky note, `compare-notes` for skip-vs-do contrasts, `sketch-steps` for a 2–3 step mini sequence, or `annotated-card` for labeled breakdowns). Pick a matching stick-figure pose and doodle icon from `references/brief-format.md`.
3. Write `brief.json` following `references/brief-format.md` and `assets/brief.example.json`: wrap emphasized words in `*stars*` for slanted highlighter swipes, cite explicit `sources` or `allowed_numbers` for any quantified statistic, draft a hook-first Instagram caption (`<= 125` chars on line 1), 3–5 hashtags, a Threads draft (`<= 500` chars), and one descriptive alt-text entry per slide.
4. Optional quick check: run `--plan-only` to validate the brief and generate `page-plan.md`, `caption-and-alt.md`, and `check-report.md`, or `--draft` to render Slide 1 + `grid-preview.png` fast using the same.
5. Run the full render into a new empty folder:
   `python "<skill folder>/scripts/render.py" brief.json --out carousel-out --lang <lang> --palette <palette> --ratios 3x4,4x5`.
   If validation, WCAG contrast, keepout, overlap, or mobile font-size checks fail (exit code `1`), zero partial files are written; adjust the brief and rerun with the same.
6. Inspect `grid-preview.png`, `contact-sheet.png`, `3x4/01.png`, the densest point slide, the closing summary slide, `caption-and-alt.md`, and `check-report.md` against the checklist below.
7. Deliver the output folder with a concise summary of slide count, ratios, palette contrast, mobile font floors, any font fallbacks, and manual posting reminders. For `ja` and `ko`, remind the user to have a native speaker review copy before posting.

#### Output

```text
carousel-out/
  3x4/01.png ... NN.png     1080x1440 Instagram tall portrait & profile-grid slides
  4x5/01.png ... NN.png     1080x1350 Instagram feed & Threads slides (same content reflowed)
  grid-preview.png          Native 3:4 cover, 4:5 crop guides & simulated 3-col mobile profile grid
  contact-sheet.png         All rendered slides in the primary ratio on one review sheet
  caption-and-alt.md        Instagram caption, 3-5 hashtags, Threads draft, per-slide alt text, Meta AI notes
  page-plan.md              Slide-by-slide outline of layouts, stick figures, and doodle icons
  check-report.md           WCAG contrast, OFL font audit, mobile font-size floors & 3:4 crop report
  run.json                  Machine-readable metadata for every rendered slide
```

#### Quality checklist

- [ ] Both `3x4/` (`1080×1440`) and `4x5/` (`1080×1350`) carry the exact same slide count and copy, reflowed natively without stretching or letterboxing.
- [ ] Every point slide delivers one clear takeaway with thick marker frames, highlighter swipes, sticky notes or structured doodles, and original procedural stick-figure artwork.
- [ ] Selected palette (`mint-paper`, `sunny-notepad`, `kraft-studio`, `chalk-marker`, or custom `--accent`) passes WCAG AA contrast across ink, muted text, accent, badges, sticky notes, and highlights (`check-report.md`).
- [ ] `grid-preview.png` and `check-report.md` confirm Slide 1 fits inside Instagram's 3:4 profile crop safe band (`x in [54, 1026]` on `4:5`), top-right `160×100` and bottom-left `120×120` keepout zones stay clear, and all text meets mobile readability floors (headline `>= 50 px`, body `>= 30 px`, sticky `>= 28 px`, labels `>= 24 px`).
- [ ] Closing slide summarizes all points in order and ends with one calm, concrete action with zero engagement bait.
- [ ] `caption-and-alt.md` includes a hook-first Instagram caption, 3–5 hashtags, Threads post (`<= 500` chars), per-slide alt text, and Meta AI disclosure / manual posting reminders.

#### References & Assets

- `references/style-spec.md`: written Marker Sketch visual system (4 palettes, stroke geometry, stick-figure poses, sticky notes, and cross-format reuse notes).
- `references/brief-format.md`: complete JSON schema, 4 point layouts, 8 stick-figure poses, 24 doodle icons, 4-language copy budgets, and validation rules.
- `references/platform-notes.md`: Instagram 3:4 & 4:5 specs, profile-grid crop geometry, Threads 2–20 slide / 500-char limits, and Meta AI disclosure & manual posting rules.
- `references/fonts.md`: allowed SIL OFL fonts, fallback rules, and official Google Fonts download pages.
- `references/style-test-brief.md`: verification checklist for testing new topics, palettes, and languages.
- `assets/styles/marker-sketch.json`, `assets/marker-sketch.css`, `assets/wordlists.json`, `assets/brief.example.json`.

#### Scripts

- `scripts/render.py`: formal CLI entry (`--check-env`, `--check-env`, `--draft`, `--plan-only`). Exit codes: `0` ok, `1` brief or visual QA error, `2` missing tools/fonts or CLI error.
- `scripts/ms_brief.py`: brief schema, 4-language budgets, WCAG contrast, figure provenance, and compliance validator.
- `scripts/ms_doodles.py`: seeded SVG hand-drawn frames, marker circles, highlighter underlines, curved arrows, 8 original stick-figure poses, and 24 doodle icons.
- `scripts/ms_html.py`: native 3:4 and 4:5 HTML/CSS/SVG batch builder with CJK line breaking, auto-fit, and DOM/font-size/keepout auditor.
- `scripts/ms_render.py`: headless batch renderer, PNG slicer, `grid-preview.png` & `contact-sheet.png` compositors, and report writers.
- `scripts/sk_env.py`, `scripts/sk_fonts.py`, `scripts/sk_browser.py`, `scripts/sk_layout.py`, `scripts/sk_workspace.py`, `_skill_environment.py`, local runtime.

#### Boundaries

- Local offline rendering only (aside from the fixed local execution endpoint in local runtime); headless browser blocks all network requests.
- Drafts only: never signs in, posts, schedules, automates engagement, manages bulk accounts, or sends mass DMs.
- Never fabricates statistics, counts, quotes, or handles; every quantified statistic requires an explicit source.

---

Open-source under **Apache-2.0** by [Skilland](https://skilland.app?utm_source=github&utm_medium=skill_md). Need more visual styles across presentations, launch videos, posters, and social graphics? Explore 670+ additional styles at [skilland.app](https://skilland.app?utm_source=github&utm_medium=skill_md).

---

## Not vendored (size cap / reference docs) — read via links or `external/_cache/`
- `skills/short-video-motion-marker-emphasis-pack/references/fonts-and-delivery.md` — https://github.com/skillandhq/creative-skills/blob/main/skills/short-video-motion-marker-emphasis-pack/references/fonts-and-delivery.md- `skills/short-video-motion-marker-emphasis-pack/references/framing-and-greenscreen.md` — https://github.com/skillandhq/creative-skills/blob/main/skills/short-video-motion-marker-emphasis-pack/references/framing-and-greenscreen.md- `skills/short-video-motion-marker-emphasis-pack/references/marks-and-inputs.md` — https://github.com/skillandhq/creative-skills/blob/main/skills/short-video-motion-marker-emphasis-pack/references/marks-and-inputs.md- `skills/short-video-motion-marker-emphasis-pack/references/style-spec.md` — https://github.com/skillandhq/creative-skills/blob/main/skills/short-video-motion-marker-emphasis-pack/references/style-spec.md- `skills/short-video-motion-marker-emphasis-pack/references/style-test-brief.md` — https://github.com/skillandhq/creative-skills/blob/main/skills/short-video-motion-marker-emphasis-pack/references/style-test-brief.md- `skills/short-video-motion-kinetic-type-carousel-video/references/brief-format.md` — https://github.com/skillandhq/creative-skills/blob/main/skills/short-video-motion-kinetic-type-carousel-video/references/brief-format.md- `skills/short-video-motion-kinetic-type-carousel-video/references/compliance.md` — https://github.com/skillandhq/creative-skills/blob/main/skills/short-video-motion-kinetic-type-carousel-video/references/compliance.md- `skills/short-video-motion-kinetic-type-carousel-video/references/fonts.md` — https://github.com/skillandhq/creative-skills/blob/main/skills/short-video-motion-kinetic-type-carousel-video/references/fonts.md- `skills/short-video-motion-kinetic-type-carousel-video/references/style-spec.md` — https://github.com/skillandhq/creative-skills/blob/main/skills/short-video-motion-kinetic-type-carousel-video/references/style-spec.md- `skills/short-video-motion-kinetic-type-event-teaser/references/brief-format.md` — https://github.com/skillandhq/creative-skills/blob/main/skills/short-video-motion-kinetic-type-event-teaser/references/brief-format.md- `skills/short-video-motion-kinetic-type-event-teaser/references/compliance-rules.md` — https://github.com/skillandhq/creative-skills/blob/main/skills/short-video-motion-kinetic-type-event-teaser/references/compliance-rules.md- `skills/short-video-motion-kinetic-type-event-teaser/references/fonts.md` — https://github.com/skillandhq/creative-skills/blob/main/skills/short-video-motion-kinetic-type-event-teaser/references/fonts.md- `skills/short-video-motion-kinetic-type-event-teaser/references/style-spec.md` — https://github.com/skillandhq/creative-skills/blob/main/skills/short-video-motion-kinetic-type-event-teaser/references/style-spec.md- `skills/commercial-imagery-editorial-magazine-event-poster/references/brief-format.md` — https://github.com/skillandhq/creative-skills/blob/main/skills/commercial-imagery-editorial-magazine-event-poster/references/brief-format.md- `skills/commercial-imagery-editorial-magazine-event-poster/references/compliance-guide.md` — https://github.com/skillandhq/creative-skills/blob/main/skills/commercial-imagery-editorial-magazine-event-poster/references/compliance-guide.md- `skills/commercial-imagery-editorial-magazine-event-poster/references/fonts.md` — https://github.com/skillandhq/creative-skills/blob/main/skills/commercial-imagery-editorial-magazine-event-poster/references/fonts.md- `skills/commercial-imagery-editorial-magazine-event-poster/references/style-guide.md` — https://github.com/skillandhq/creative-skills/blob/main/skills/commercial-imagery-editorial-magazine-event-poster/references/style-guide.md- `skills/presentation-reporting-swiss-grid-talk-deck/references/brief-format.md` — https://github.com/skillandhq/creative-skills/blob/main/skills/presentation-reporting-swiss-grid-talk-deck/references/brief-format.md- `skills/presentation-reporting-swiss-grid-talk-deck/references/style-spec.md` — https://github.com/skillandhq/creative-skills/blob/main/skills/presentation-reporting-swiss-grid-talk-deck/references/style-spec.md- `skills/presentation-reporting-swiss-grid-talk-deck/references/style-test-brief.md` — https://github.com/skillandhq/creative-skills/blob/main/skills/presentation-reporting-swiss-grid-talk-deck/references/style-test-brief.md- `skills/commercial-imagery-year-in-data-poster/references/brief-format.md` — https://github.com/skillandhq/creative-skills/blob/main/skills/commercial-imagery-year-in-data-poster/references/brief-format.md- `skills/commercial-imagery-year-in-data-poster/references/data-integrity.md` — https://github.com/skillandhq/creative-skills/blob/main/skills/commercial-imagery-year-in-data-poster/references/data-integrity.md- `skills/commercial-imagery-year-in-data-poster/references/fonts.md` — https://github.com/skillandhq/creative-skills/blob/main/skills/commercial-imagery-year-in-data-poster/references/fonts.md- `skills/short-video-motion-show-intro-outro-kit/references/editor-alpha-support.md` — https://github.com/skillandhq/creative-skills/blob/main/skills/short-video-motion-show-intro-outro-kit/references/editor-alpha-support.md- `skills/short-video-motion-show-intro-outro-kit/references/fonts.md` — https://github.com/skillandhq/creative-skills/blob/main/skills/short-video-motion-show-intro-outro-kit/references/fonts.md- `skills/short-video-motion-show-intro-outro-kit/references/layout-rules.md` — https://github.com/skillandhq/creative-skills/blob/main/skills/short-video-motion-show-intro-outro-kit/references/layout-rules.md- `skills/short-video-motion-show-intro-outro-kit/references/show-format.md` — https://github.com/skillandhq/creative-skills/blob/main/skills/short-video-motion-show-intro-outro-kit/references/show-format.md- `skills/short-video-motion-show-intro-outro-kit/references/styles.md` — https://github.com/skillandhq/creative-skills/blob/main/skills/short-video-motion-show-intro-outro-kit/references/styles.md- `skills/social-content-chalkboard-mechanism-cards/references/brief-format.md` — https://github.com/skillandhq/creative-skills/blob/main/skills/social-content-chalkboard-mechanism-cards/references/brief-format.md- `skills/social-content-chalkboard-mechanism-cards/references/fonts.md` — https://github.com/skillandhq/creative-skills/blob/main/skills/social-content-chalkboard-mechanism-cards/references/fonts.md- `skills/social-content-chalkboard-mechanism-cards/references/style-spec.md` — https://github.com/skillandhq/creative-skills/blob/main/skills/social-content-chalkboard-mechanism-cards/references/style-spec.md- `skills/social-content-marker-sketch-ig-carousel/references/brief-format.md` — https://github.com/skillandhq/creative-skills/blob/main/skills/social-content-marker-sketch-ig-carousel/references/brief-format.md- `skills/social-content-marker-sketch-ig-carousel/references/fonts.md` — https://github.com/skillandhq/creative-skills/blob/main/skills/social-content-marker-sketch-ig-carousel/references/fonts.md- `skills/social-content-marker-sketch-ig-carousel/references/platform-notes.md` — https://github.com/skillandhq/creative-skills/blob/main/skills/social-content-marker-sketch-ig-carousel/references/platform-notes.md- `skills/social-content-marker-sketch-ig-carousel/references/style-spec.md` — https://github.com/skillandhq/creative-skills/blob/main/skills/social-content-marker-sketch-ig-carousel/references/style-spec.md- `skills/social-content-marker-sketch-ig-carousel/references/style-test-brief.md` — https://github.com/skillandhq/creative-skills/blob/main/skills/social-content-marker-sketch-ig-carousel/references/style-test-brief.md