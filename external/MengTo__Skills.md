# External skill bundle · MengTo/Skills

| | |
|---|---|
| Source | https://github.com/MengTo/Skills (branch `main`) |
| Licence | MIT |
| Copyright | Copyright (c) 2026 Meng To |
| Fetched | 2026-12-26 (shallow clone) |
| Pipeline step | Audio (ElevenLabs TTS) + video QA + shot-transition motion |
| Mode | vendored text, unmodified, under the licence above |

> **Precedence:** `STYLE_MONO_V2.md`, `TASTE.md`, `CHANNEL.md` and Hossein's rules always override anything below. Use this for technique, process, QA and code — never to change the look (strictly 2D paper/ink, ONE accent, no 3D/shaders/glow, Persian RTL, voice-first audio, real licensed music only, thumbnail §0.6).

## Contents

- `agent-skills/codex/elevenlabs-tts` — https://github.com/MengTo/Skills/tree/main/agent-skills/codex/elevenlabs-tts
- `agent-skills/video-editing/review-video-scenes` — https://github.com/MengTo/Skills/tree/main/agent-skills/video-editing/review-video-scenes
- `agent-skills/procedural-film/design-motion-for-shot-transitions` — https://github.com/MengTo/Skills/tree/main/agent-skills/procedural-film/design-motion-for-shot-transitions
- `agent-skills/video-editing/plan-youtube-tutorial` — https://github.com/MengTo/Skills/tree/main/agent-skills/video-editing/plan-youtube-tutorial


---

## SKILL `agent-skills/codex/elevenlabs-tts`
Source: https://github.com/MengTo/Skills/blob/main/agent-skills/codex/elevenlabs-tts/SKILL.md

---
name: elevenlabs-tts
description: Generate ElevenLabs text-to-speech audio from scripts or inline text using local voice profiles. Use when the user asks for ElevenLabs, text-to-speech, TTS, narration, voiceover, speech audio, or voice generation; load voice names, voice ids, emails, owners, and account-specific defaults only from local config outside the skill.
---

### ElevenLabs TTS

Use this skill for ElevenLabs text-to-speech generation. Keep the skill reusable and non-personal:

- Do not store API keys, voice names, voice ids, emails, account names, customer names, or personal defaults in the skill.
- Read `ELEVENLABS_API_KEY` from the process environment or the nearest `.env`.
- Read account-specific voice profiles from local JSON config outside this skill.
- Generate audio with request-level settings. Do not mutate saved ElevenLabs account or voice settings unless the user explicitly asks.

#### Local Profiles

Prefer one of these config sources, in order:

1. `--config /path/to/profiles.json`
2. `ELEVENLABS_TTS_CONFIG=/path/to/profiles.json`
3. `local/elevenlabs/profiles.json`

Project-local profile files are also fine when they are gitignored, for example `config/local/elevenlabs-tts.json`.

The helper script expects this shape:

```json
{
  "default_profile": "default",
  "profiles": {
    "default": {
      "voice_name": "Voice name from the local account",
      "voice_id": "optional-direct-voice-id",
      "voice_id_env": "OPTIONAL_ENV_VAR_WITH_VOICE_ID",
      "model_id": "eleven_multilingual_v2",
      "output_format": "mp3_44100_128",
      "voice_settings": {
        "stability": 0.5,
        "similarity_boost": 1.0,
        "style": 0.0,
        "speed": 1.0,
        "use_speaker_boost": true
      },
      "output_dir": "outputs/voiceovers",
      "emails": []
    }
  }
}
```

Fields like `emails`, owners, aliases, and notes are for local routing/context only. The script ignores unknown metadata fields.

#### Workflow

1. Choose the profile from `--profile`, `ELEVENLABS_TTS_PROFILE`, or `default_profile`.
2. Prefer the helper script:
   `python3 <skill-root>/scripts/generate_voice.py --text-file script.txt --profile default --output output.mp3`
   Generating spends the account's characters: run it with `--dry-run` first (free), tell the user how many characters
   it will use, and generate only on their typed yes.
3. If the profile has `voice_id`, use it. If it has `voice_id_env`, read that env var. Otherwise search ElevenLabs by `voice_name`.
4. Use profile `model_id`, `output_format`, and `voice_settings` unless the user overrides them for this generation.
5. Put generated audio in the requested destination. If no destination is given, use the profile `output_dir`, then `outputs/voiceovers/`.
6. Report the output path and any important warnings. Do not print secrets.

#### Helper Script

The bundled script supports:

- `--text "..."` for inline text
- `--text-file path.txt` for script files
- stdin when neither `--text` nor `--text-file` is provided
- `--profile name` to select a local profile
- `--config path.json` to select a local profile file
- `--voice-id`, `--voice-name`, `--model-id`, `--output-format`, and `--settings-json` for one-off overrides
- `--output path.mp3` to choose the output file
- `--dry-run` to print the resolved request payload without calling the text-to-speech endpoint
- `--list-voices` to list matching ElevenLabs voices without generating audio

#### API Notes

Use the current ElevenLabs endpoints:

- Voice search: `GET https://api.elevenlabs.io/v2/voices`
- Speech generation: `POST https://api.elevenlabs.io/v1/text-to-speech/:voice_id?output_format=...`

Send the API key as `xi-api-key`.

---

## SKILL `agent-skills/video-editing/review-video-scenes`
Source: https://github.com/MengTo/Skills/blob/main/agent-skills/video-editing/review-video-scenes/SKILL.md

---
name: review-video-scenes
description: Use for video editing QA, rough cuts, tutorials and shot reviews. Find filler, AI slop, invented claims, accent drift, low-res footage, excess zoom, visual overlap, poor 3D work and misleading demos. List timecoded fixes for approval before changing existing scenes. Check and correct new scenes as you build them.
---

### Review video scenes

Start with a moment the viewer can check. If the narration says “right there” while the glasses are still in the air, find the frame where the rims actually touch the cloth. Put both times in the review.

#### Establish what can change

Record the starting cut, script, frame rate, approved voice and look, protected ranges and best approved passage. When Meng approves the opening three minutes, protect them and use them as the reference. Carry that standard through the credits. Apply the latest brief to the part it covers.

| At the start of the request | Action |
| --- | --- |
| A scene, draft, take or edit already exists | Inspect it. Send the issues and specific proposed fixes together for approval **before changing it**. Apply only the fixes the user approves. An explicit request for a specific fix counts for that fix. |
| The scene is missing and creation is in scope | Build, check and correct it without asking for scene approval. Keep its changes isolated. A review-only request stays a review. |
| A replacement, insert or shared asset affects existing work | List each affected shot for approval. A new filename, branch or export does not change the status of the source. |
| The user locked a passage, layout, timing or performance | Preserve it. If a requested change conflicts, flag that conflict separately. |
| Status is unclear | Check the timeline, project and previous exports. Keep uncertain material intact while continuing independent work. |

Budget approval covers spending only. Keep the source, current master and rollback copy safe. Separate review materials from the actual edit.

#### Protect the performance

Preserve Meng’s recorded face, mouth and lip timing or the exact service render and look he chose. Never use a local or open-source mouth fix. Flag a wrong avatar look and keep it out of delivery. Listen against the approved take for unintended British or Australian accent drift. Report the words and both timestamps. Keep pronunciation differences separate.

#### Run the pass

1. Map **every scene** to its actual in and out, original line or intentional silence, action and source. Keep overlapping speech intact. Mark missing evidence. If you have only screenshots, say which frames they show and leave motion and sound unverified.
2. Watch at normal speed with sound. Compare each scene with the approved passage for usefulness, pacing, composition, materials and voice. Read [what to flag](references/what-to-flag.md) to check words, prompts, demonstrations, performance, 3D work and delivery. For Meng’s scripts apply `write-like-meng-on-x-and-youtube` to every scene. If unavailable, name that gap and continue the other checks.
3. Listen without picture for missing lines, unexpected accents, timing and repeated sound. Watch without sound for whether the action reads. Step through entrances, contact, release, the largest crop, overlays, cuts and exits at delivery resolution. Compare with the actual source and neighboring shots.
4. Separate **confirmed** defects from **taste** and **needs evidence**. Quote the exact line or point to a visible change. Show the consequence for the viewer. Check for invented facts and prompts, repeated narration or shots, filler, low-resolution sources, distracting zooms, low-effort props and environments, collisions and overlays hiding the action. A score alone cannot clear a scene.
5. For long cuts, the optional [review helper](references/review-helper.md) finds timing and resolution risks and makes a Markdown queue from captions or an edit list. With on-screen prompts, compare the complete wording with its source and time the readable hold. Protect the only demonstration of a requested step. With measured presenter intervals, check width and runtime separately. Include transitions and every affected scene when routing a fix. It never edits media or grants approval.

Before proposing cuts, check speech at both boundaries and identify chapters, exercises and guide links that land inside them. Give the [review helper](references/review-helper.md) the picture cuts, any separate dialogue omissions, presenter ranges and lesson links. A dialogue preview can skip words from the next on-camera take. For a combined proposal, use the Together row. A component never authorizes an edit. Include shifted voiceovers and locked lines that start before their picture. Preserve the recorded performance.

#### Hand back decisions

Put the most consequential issues first. One decision can cover a repeated problem. List every affected range. Make each existing-scene proposal independently answerable. Include verified strengths worth protecting, new work handled separately and checks still blocked. Link to the exact frame or a short passage when available. Keep a coverage list with a verdict for every scene, including passes and unverified moments.

##### Sample decision for a fictional edit

| ID · time | Evidence and effect | Proposed fix · protect | Decision |
| --- | --- | --- | --- |
| S1.1 · 00:01.300 | The presenter covers the shadow switch while the instructor clicks it. | Move the presenter to the left margin. Keep the browser framing, performance and timing. | Awaiting approval |

Use stable IDs so the user can say “Apply S1.1, keep S2.1, discuss S4.2.” Tie approval to the exact change and its affected range. If either changes, keep the earlier note and reopen only that decision. A picture fix does not authorize a new voice or performance. Leave declined and pending changes out of the edit. Continue independent new work while decisions are pending.

#### Verify the result

Compare the authorized changes with the same original moments at the same scale. Check the lead-in, exit, all reused assets, caption timing and the actual exported audio. Recheck the protected passage against its source. Report what changed, what stayed untouched, what was sampled and what still needs review. A polished test clip alone cannot clear a finished cut.

---

## SKILL `agent-skills/procedural-film/design-motion-for-shot-transitions`
Source: https://github.com/MengTo/Skills/blob/main/agent-skills/procedural-film/design-motion-for-shot-transitions/SKILL.md

---
name: design-motion-for-shot-transitions
description: Design motion graphics and shot transitions driven by a prop, reflection, silhouette or gesture. Use for match cuts, directional blur and chromatic aberration in an edited film.
---

### Design motion for shot transitions

Find a visible reason for the scene to change. Write a pair of cues, one per shot. A piano lid can reflect the carriage lights that fill the next frame. A quick push toward a meter can land on the contact point of a probe. Stage a different cue when the following shot changes in another cut.

#### Shape the handoff

1. Mark the last clear outgoing pose, the moment of maximum speed or coverage, and the first clear incoming pose. Work in frames. At 24 fps, try a 6–12-frame handoff for a snap. Give a reflection or picture within a picture enough earlier screen time to register before the snap.
2. Track the visible surface. For a framed print, register four corners inside the bevel. For piano lacquer, mask the lid, project the incoming image into its plane, soften its contrast, and keep the rim and foreground hand in front. Let the reflected lights move in the same screen direction as the incoming carriage.
3. Expose the move over a short shutter interval. Sample several subframe camera transforms around the output frame and average in linear light. Keep samples inside the active shot unless the edit explicitly blends the two. For a faster 2D pass, accumulate radially warped samples around the registered target and give the edges enough overscan.
4. Drive color separation from zoom speed and distance from the optical axis. Keep the axis on the subject, taper the separation to zero as the camera settles, and inspect a high-contrast rim at export size. Color edges lingering on a stationary face usually mean the effect follows zoom amount instead of its rate.

#### Inspect the seam

Make a short loop starting before the cue and ending after the landing. Step through the seam for flipped screen direction, duplicated frames, a ghost hand, exposed black edges or a one-frame jump in target scale. Watch the same loop with the effect disabled. If the unblurred geometry jumps, correct the registration or the move before tuning the shutter.

---

## SKILL `agent-skills/video-editing/plan-youtube-tutorial`
Source: https://github.com/MengTo/Skills/blob/main/agent-skills/video-editing/plan-youtube-tutorial/SKILL.md

---
name: plan-youtube-tutorial
description: Plan or update a hands-on YouTube tutorial in Tutorial.MD from the real project, its first prompts, audience questions and analytics. Use for a roughly 30-minute build breakdown with five chapters, Codex demos, source-backed skills, three-screen collages, presenter layouts and recordable dialogue.
---

### Plan a YouTube tutorial

Deliver the lesson in the project’s existing `Tutorial.MD`. For a new project, put it in the project root. Plan from what the creator built, the decisions they made and what a viewer can repeat in the browser. A planning request covers writing, sourcing, screen selection and previews. Keep publishing, paid generations, voice production and editing an existing master separate.

If a project has a local `HISTORY.md`, use it to find the first request, tools and asset records. Verify the original evidence before quoting. For an incomplete history, use [Create Project History](../../workflow/create-project-history/SKILL.md) when available or trace the same records directly. Keep the project history private.

#### Recover the build

1. Read the current brief, corrections, existing script and project instructions. Preserve approved dialogue, timing, performance and shots outside the requested edits. Keep a private baseline. Use [Review Video Scenes](../review-video-scenes/SKILL.md) if available. Check whether new material still teaches what the opening promises.
2. Trace the first user message in the project thread. Recover its actual attachment or URL, named skill, follow-up correction, early output and first working result. Check the project’s earliest files as well as Git. Distinguish a prototype from a later sprint. If the first commit already contains a game, say so in the source notes. Never substitute a tidy teaching prompt for a historical one.
3. Use the [research guide](references/research.md) to check the creator’s X post, replies and saved references, the top comparable YouTube uploads from the preceding two months, Studio retention, local cuts and the actual tools. Associate each reference with the specific choice it changes. Keep audience records, analytics and private media out of public resources.
4. Map the complete set of supported skill names. Distinguish skills used to build the project, guides checked, tools or MCP connections used, skills the creator published later, and film production. Installation by itself proves no use. Include current install links and a first action for the most useful guides. Put the full list in one compact linked index if it would crowd the dialogue.

#### First three minutes

Keep these exact boundaries for a roughly 30-minute tutorial. Use the original post to open. Keep the first-person introduction at 01:30.

| Time | Segment | What to show and say |
|---|---|---|
| 00:00–01:00 | Hook, demo and workflow | Lead with the result from the post. Show the project running within the first few seconds. Demonstrate one interaction, then trace its input, tool and result. Give viewers enough time to recognize what changed. |
| 01:00–01:30 | What I’ll teach | Name all five chapters in order. Say “By the end of this video” and promise a concrete result the viewer can make or test. |
| 01:30–02:00 | Who I am | Introduce yourself, your work and the relevant experience behind this lesson. Use verified engagement on the specific post, such as bookmarks, with the source and observation date in the notes. Show the post and the dated count as you say it. Use original X captures for the post, the question and the reply. Keep any earlier count outside the capture and date it. |
| 02:00–03:00 | Sponsorship | Once confirmed, disclose the relationship, explain what the tool does, demonstrate it on a real project input and show the result. Give only an approved discount, code, link and terms. When there is no confirmed sponsor, reserve the same removable minute for a practical demonstration. Keep all ad copy out of the read until confirmed. |
| 03:00 | Chapter 1 | Start the 1–2 second animated title exactly at 03:00. Say the chapter phrase over the entrance and get straight into the first task. Follow with chapters 2–5 in order, each with its own voiced title. |

Choose one or two relevant, verified credentials. Only include income with an explicit decision to share it and an accurate source, amount, period, currency and distinction between revenue, profit and personal earnings. Omit it if declined or unsupported. Never infer it from sales, subscribers or engagement. Recheck time and camera coverage when replacing the sponsor minute. Do not move Chapter 1 earlier just because the sponsor is open.

#### Shape the lesson

- Show where to start on an empty machine. Open the relevant project folder in Codex. Show where Plugins lives, what to connect and how to install and invoke a skill. Verify a working connection without spending credits. Give viewers a route using existing files when a service is optional. Use prompts, references, real tools and browser interaction throughout. Omit code and terminal instructions when the user asks for a prompting tutorial.
- Carry something the viewer recognizes into the next chapter. Work from an initial input through one prompt, a visible problem, the creator’s correction and the browser result. A viewer who could follow every step with only the finished game would be learning to play. Include what to build and why. For an ARPG, see the [worked chapter guide](references/build-lessons.md).
- Work from the creator’s own published writing and spoken tutorials. Use their preferred writing skill and draft checks when available. [My writing guide](../../codex/write-like-meng-on-x/SKILL.md) illustrates how to study a speaker’s pacing and choices. Preserve the actual creator’s language and expertise. Keep an honest mistake when it explains a correction. Exclude filler, staged questions, count-based slogans, imaginary live reactions, claims unsupported by the recording and production instructions on the mic. Preserve a genuine viewer’s question with attribution.
- Read each talking point **by itself**. A builder should understand what to try, which input or tool matters and how to judge the result. Then read each adjacent pair of paragraphs aloud. If they both introduce the same idea, keep the one that explains a decision. Leave quiet time for typing, reading results, playback, comparisons and listening.

#### Plan the screen time

For a Codex tutorial, show **the Codex UI for 50% of runtime (15:00)**. Give viewers time to read the prompt, follow the pointer from Plugins through installation, and work with the result in the browser inside Codex. Keep the Mac window in dark mode at **95% of frame width and height** with narrow margins on all four sides and rounded corners. Match the real version and visible controls. Label reconstructions clearly until replaced by live captures. An external browser, narration mentioning Codex or a copy of a prompt on a slide earns zero Codex time.

Let the current task determine the composition. When the camera disappears, expand the work or comparison to reclaim the space. Show the original UI, the prompt that changed it and the working result. For video-based effects, show the starting frame, prompt, measured action, build instructions and a new live test. Give each source its own label.

A hands-on demo shows someone working in a real tool. Name the tool, the action and the change a viewer can reproduce. Reading a prompt on a slide, watching a trailer, talking about a plugin or simply showing gameplay earns no demo time. Split the shot when the action stops or the camera enters or leaves. A corner inset counts for its entire visible duration regardless of its size. Keep the other 75% free of the presenter. Use voiceover across both. Protect the working area, vary the compositions and avoid consecutive framed presentations.

#### Assemble Tutorial.MD

1. Use one project-specific `#` title and a short contents line. Keep `## Breakdown` to the runtime, key resources and a linked index. A time in the index jumps to the section and its thumbnails. The title next to it jumps to the first spoken line.
2. Under `## Video script`, give each opening segment, numbered chapter and close **one** timed `###` heading. Keep the plan and the script together under that heading. Start with **Resources**, **Talking points**, **Skills** and **Layout** bullets. Link to the exact examples. Put a single `---` between complete sections, after the last line of dialogue.
3. Under **Layout**, show one compact horizontal collage of three different full-color screens from the lesson. Use real captures and link the row to a larger view for small screens. Skip drawings and all standalone full-width images in Tutorial.MD. Keep each 1–2 second animated chapter title over the incoming action with its spoken phrase. See the [visual guide](references/picture.md).
4. Put the **timed script directly below the three thumbnails**. Use a distinct `####` time and title for each scene, followed by its spoken paragraphs. Keep transitions, prompts and pauses in sequence. Use a text link for a silent clip. Preserve the original wording and timing during a layout change. Put individual frame links, camera directions and production notes in a separate recording plan. Link it at the top.
5. **Measure runtime in seconds.** Put the totals at the top of Tutorial.MD. For a 30-minute cut use **50% hands-on tool demos (15:00)**, **50% full view (15:00)**, **25% visible camera (7:30) including every overlay**, and **10–20% framed presentations (3:00–6:00)**. Aim for 15% framed (4:30). Report the separate 50% Codex UI target for Codex tutorials. The rest of the time should vary with the subject. Count a screen-filling tool demo with a camera inset once toward each applicable target. Count music and silent shots toward the running time. Include each title in its incoming shot.
6. Verify local links, chapter math, text fit, camera placement, sources, all three screens in each strip, image dimensions and the final rendered Markdown at desktop and narrow widths. Confirm that every strip leads into its own script, every scene appears once and the only embedded images are the thumbnail rows. Use [the timing checker](references/picture.md#check-the-clock) or verify each applicable total from the edit list. Use the checker’s --codex option for a Codex tutorial. Check the frames against the counts. Report uncertainties and pending production work accurately. Hand back the document and direct links to the most useful frames.

#### When production is requested

Confirm the presenter and voice once. Honor a previous choice. If the creator uses an avatar, ask which look to use before planning a new render. Use only authorized voices and likenesses. Check the first sentence, a technical line and the closing against the approved sample for cadence, accent and pronunciation. Preserve facial performance and lip timing as delivered. Never repair a mouth locally. Reserve at least **one hour of active polishing per scene**, record the work actually done and verify every scene in motion. A storyboard or plan does not fulfill production hours. Respect permissions, approved spending limits and the applicable image-model and render instructions.

---

## Not vendored (size cap / reference docs) — read via links or `external/_cache/`
- `agent-skills/video-editing/review-video-scenes/references/review-helper.md` — https://github.com/MengTo/Skills/blob/main/agent-skills/video-editing/review-video-scenes/references/review-helper.md- `agent-skills/video-editing/review-video-scenes/references/what-to-flag.md` — https://github.com/MengTo/Skills/blob/main/agent-skills/video-editing/review-video-scenes/references/what-to-flag.md- `agent-skills/video-editing/plan-youtube-tutorial/references/build-lessons.md` — https://github.com/MengTo/Skills/blob/main/agent-skills/video-editing/plan-youtube-tutorial/references/build-lessons.md- `agent-skills/video-editing/plan-youtube-tutorial/references/picture.md` — https://github.com/MengTo/Skills/blob/main/agent-skills/video-editing/plan-youtube-tutorial/references/picture.md- `agent-skills/video-editing/plan-youtube-tutorial/references/research.md` — https://github.com/MengTo/Skills/blob/main/agent-skills/video-editing/plan-youtube-tutorial/references/research.md