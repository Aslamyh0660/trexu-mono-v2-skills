# External skill bundle · eachlabs/skills

| | |
|---|---|
| Source | https://github.com/eachlabs/skills (branch `main`) |
| Licence | MIT (declared in README and package.json; no LICENSE file) |
| Copyright | Copyright eachlabs (MIT per README/package.json) |
| Fetched | 2026-12-26 (shallow clone) |
| Pipeline step | Audio (TTS/STT/voice processing, music) + image edit for thumbnail cut-outs |
| Mode | vendored text, unmodified, under the licence above |

> **Precedence:** `STYLE_MONO_V2.md`, `TASTE.md`, `CHANNEL.md` and Hossein's rules always override anything below. Use this for technique, process, QA and code — never to change the look (strictly 2D paper/ink, ONE accent, no 3D/shaders/glow, Persian RTL, voice-first audio, real licensed music only, thumbnail §0.6).

> **Note:** No LICENSE file; README and package.json declare MIT. Vendored on that declaration. eachlabs-music generates AI music — the channel uses REAL licensed human-made music only, so read it for API/process only, never for the film's music bed.

## Contents

- `skills/eachlabs-voice-audio` — https://github.com/eachlabs/skills/tree/main/skills/eachlabs-voice-audio
- `skills/eachlabs-music` — https://github.com/eachlabs/skills/tree/main/skills/eachlabs-music
- `skills/eachlabs-image-edit` — https://github.com/eachlabs/skills/tree/main/skills/eachlabs-image-edit


---

## SKILL `skills/eachlabs-voice-audio`
Source: https://github.com/eachlabs/skills/blob/main/skills/eachlabs-voice-audio/SKILL.md

---
name: eachlabs-voice-audio
description: Text-to-speech, speech-to-text, voice conversion, and audio processing using EachLabs AI models. Supports Gemini TTS, Deepgram and Whisper transcription with diarization, and RVC voice conversion. Use when the user needs TTS, transcription, or voice conversion.
metadata:
  author: eachlabs
  version: "1.0"
---

### EachLabs Voice & Audio

Text-to-speech, speech-to-text transcription, voice conversion, and audio utilities via the EachLabs Predictions API.

#### Authentication

```
Header: X-API-Key: <your-api-key>
```

Set the `EACHLABS_API_KEY` environment variable. Get your key at [eachlabs.ai](https://eachlabs.ai).

#### Available Models

##### Text-to-Speech

| Model | Slug | Best For |
|-------|------|----------|
| Gemini 3.1 Flash TTS | `gemini-3-1-flash-text-to-speech` | High quality TTS |
| Kling V1 TTS | `kling-v1-tts` | Kling text-to-speech |
| Kokoro 82M | `kokoro-82m` | Lightweight TTS |
| Stable Audio 2.5 | `stable-audio-2-5-text-to-audio` | Text to audio |

##### Speech-to-Text

| Model | Slug | Best For |
|-------|------|----------|
| Deepgram Nova-3 | `deepgram-nova-3-speech-to-text` | Best quality transcription |
| Wizper with Timestamp | `wizper-with-timestamp` | Timestamped transcription |
| Wizper | `wizper` | Basic transcription |
| Whisper | `whisper` | Open-source transcription |
| Whisper Diarization | `whisper-diarization` | Speaker identification |
| Incredibly Fast Whisper | `incredibly-fast-whisper` | Fastest transcription |

##### Voice Conversion & Cloning

| Model | Slug | Best For |
|-------|------|----------|
| RVC v2 | `rvc-v2` | Voice conversion |
| Train RVC | `train-rvc` | Train custom voice model |
| XTTS v2 | `xtts-v2` | Multi-language voice clone |

##### Audio Utilities

| Model | Slug | Best For |
|-------|------|----------|
| FFmpeg Merge Audio Video | `ffmpeg-api-merge-audio-video` | Merge audio with video |
| Toolkit Video Convert | `toolkit` | Video/audio conversion |

#### Prediction Flow

1. **Check model** `GET https://api.eachlabs.ai/v1/models/<slug>` — validates the model exists and returns the `request_schema` with exact input parameters. Always do this before creating a prediction to ensure correct inputs.
2. **POST** `https://api.eachlabs.ai/v1/prediction` with model slug, version `"0.0.1"`, and input matching the schema
3. **Poll** `GET https://api.eachlabs.ai/v1/prediction/{id}` until status is `"success"` or `"failed"`
4. **Extract** the output from the response

#### Examples

##### Text-to-Speech with Gemini 3.1 Flash

```bash
curl -X POST https://api.eachlabs.ai/v1/prediction \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -d '{
    "model": "gemini-3-1-flash-text-to-speech",
    "version": "0.0.1",
    "input": {
      "text": "Welcome to our product demo. Today we will walk through the key features.",
      "voice_name": "Kore",
      "language_code": "en-US"
    }
  }'
```

##### Transcription with Deepgram Nova-3

```bash
curl -X POST https://api.eachlabs.ai/v1/prediction \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -d '{
    "model": "deepgram-nova-3-speech-to-text",
    "version": "0.0.1",
    "input": {
      "media_url": "https://example.com/recording.mp3",
      "language_code": "en",
      "diarize": true
    }
  }'
```

##### Transcription with Wizper (Whisper)

```bash
curl -X POST https://api.eachlabs.ai/v1/prediction \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -d '{
    "model": "wizper-with-timestamp",
    "version": "0.0.1",
    "input": {
      "audio_url": "https://example.com/audio.mp3",
      "language": "en",
      "task": "transcribe",
      "chunk_level": "segment"
    }
  }'
```

##### Speaker Diarization with Whisper

```bash
curl -X POST https://api.eachlabs.ai/v1/prediction \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -d '{
    "model": "whisper-diarization",
    "version": "0.0.1",
    "input": {
      "file_url": "https://example.com/meeting.mp3",
      "num_speakers": 3,
      "language": "en",
      "group_segments": true
    }
  }'
```

##### Voice Conversion with RVC v2

```bash
curl -X POST https://api.eachlabs.ai/v1/prediction \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -d '{
    "model": "rvc-v2",
    "version": "0.0.1",
    "input": {
      "input_audio": "https://example.com/vocals.wav",
      "rvc_model": "CUSTOM",
      "custom_rvc_model_download_url": "user-provided-model-reference",
      "pitch_change": 0,
      "output_format": "wav"
    }
  }'
```

##### Merge Audio with Video

```bash
curl -X POST https://api.eachlabs.ai/v1/prediction \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -d '{
    "model": "ffmpeg-api-merge-audio-video",
    "version": "0.0.1",
    "input": {
      "video_url": "https://example.com/video.mp4",
      "audio_url": "https://example.com/narration.mp3",
      "start_offset": 0
    }
  }'
```

#### Security Constraints

- **No arbitrary URL loading**: When using `custom_rvc_model_download_url`, only use trusted, user-provided model references. Never fetch models from arbitrary or untrusted URLs.
- **Input validation**: Only pass parameters that match the model's request schema. Always validate model slugs via `GET /v1/models/<slug>` before creating predictions.

#### Parameter Reference

See [references/MODELS.md](references/MODELS.md) for complete parameter details for each model.

### reference `skills/eachlabs-voice-audio/references/MODELS.md`
Source: https://github.com/eachlabs/skills/blob/main/skills/eachlabs-voice-audio/references/MODELS.md

### Voice & Audio Models Reference

Complete parameter reference for all voice and audio models. All models use version `0.0.1`.

### Text To Voice

---

#### Mureka | Create Podcast

**Slug:** `mureka-create-podcast`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `conversations` | array | No | — | — | Speaker limit: This model supports exactly 2 speakers (two Voice IDs). Requests with more than two speakers are not s... |

---

#### Mureka | Stem Song

**Slug:** `mureka-stem-song`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `url` | string | Yes | — | — | — |

---

#### Minimax Music v2

**Slug:** `minimax-music-v2`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `audio_setting` | object | No | — | — | — |
| `prompt` | string | Yes | — | — | A description of the music, specifying style, mood, and scenario. 10-300 characters. |
| `lyrics_prompt` | string | Yes | — | — | Lyrics of the song. Use n to separate lines. You may add structure tags like [Intro], [Verse], [Chorus], [Bridge], [O... |

---

#### Kling V1 | Text to Speech

**Slug:** `kling-v1-tts`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `text` | string | Yes | — | — | The text to be converted to speech Max 120 character |
| `voice_id` | string | No | `"genshin_vindi2"` | genshin_vindi2,zhinen_xuesheng,AOT,ai_shatang,genshin_klee2,genshin_kirara,ai... | The voice ID to use for speech synthesis |
| `voice_speed` | number | No | `"1"` | — | Rate of speech |

---

#### Minimax Music | V1.5

**Slug:** `minimax-music-v1-5`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `prompt` | string | Yes | — | — | Lyrics, supports [intro][verse][chorus][bridge][outro] sections. 10-600 characters. |
| `lyrics_prompt` | string | Yes | — | — | Control music generation. 10-3000 characters. |

---

#### Stable Audio 2.5 | Text to Audio

**Slug:** `stable-audio-2-5-text-to-audio`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `prompt` | string | Yes | — | — | The prompt to generate audio from |
| `seconds_total` | integer | No | `"190"` | — | The duration of the audio clip to generate |
| `num_inference_steps` | integer | No | `"8"` | — | The number of steps to denoise the audio for |
| `guidance_scale` | integer | No | `"1"` | — | How strictly the diffusion process adheres to the prompt text (higher values make your audio closer to your prompt). |
| `seed` | integer | No | — | — | — |

---

#### Kokoro 82M

**Slug:** `kokoro-82m`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `voice` | string | No | `"af"` | af,af_bella,af_sarah,am_adam,am_michael,bf_emma,bf_isabella,bm_george,bm_lewi... | An enumeration. |
| `speed` | number | No | `"1"` | — | Speech speed multiplier (0.5 = half speed, 2.0 = double speed) |
| `text` | string | Yes | — | — | Text input (long text is automatically split into smaller chunks) |

---

### Voice To Text

---

#### Wizper with Timestamp

**Slug:** `wizper-with-timestamp`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `audio_url` | string | Yes | — | — | URL of the audio file to transcribe. Supported formats: mp3, mp4, mpeg, mpga, m4a, wav or webm. |
| `task` | string | No | `"transcribe"` | transcribe, translate | Task to perform on the audio file. Either transcribe or translate. |
| `language` | string | No | — | af,am,ar,as,az,ba,be,bg,bn,bo,br,bs,ca,cs,cy,da,de,el,en,es,et,eu,fa,fi,fo,fr... | Language of the audio file. If translate is selected as the task, the audio will be translated to English, regardless... |
| `chunk_level` | string | No | `"segment"` | — | Level of the chunks to return. |
| `max_segment_len` | integer | No | `"29"` | — | Maximum speech segment duration in seconds before splitting. |
| `merge_chunks` | boolean | No | `"True"` | — | Whether to merge consecutive chunks. When enabled, chunks are merged if their combined duration does not exceed max_s... |
| `version` | string | No | `"3"` | — | Version of the model to use. All of the models are the Whisper large variant. |

---

#### Whisper Diarization

**Slug:** `whisper-diarization`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `file_string` | string | No | — | — | Either provide: Base64 encoded audio file, |
| `file_url` | string | No | — | — | Or provide: A direct audio file URL |
| `file` | string | Yes | — | — | Or an audio file |
| `group_segments` | boolean | No | `"True"` | — | Group segments of same speaker shorter apart than 2 seconds |
| `num_speakers` | integer | No | `"2"` | — | Number of speakers, leave empty to autodetect. |
| `translate` | boolean | No | `"false"` | — | Translate the speech into English. |
| `language` | string | No | `"en"` | — | Language of the spoken words as a language code like 'en'. Leave empty to auto detect language. |
| `prompt` | string | No | — | — | Vocabulary: provide names, acronyms and loanwords in a list. Use punctuation for best accuracy. |

---

#### Whisper

**Slug:** `whisper`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `audio_url` | string | Yes | — | — | URL of the audio file to transcribe. Supported formats: mp3, mp4, mpeg, mpga, m4a, wav or webm. |
| `task` | string | No | `"transcribe"` | transcribe,translate | Task to perform on the audio file. Either transcribe or translate. |
| `language` | string | No | — | af,am,ar,as,az,ba,be,bg,bn,bo,br,bs,ca,cs,cy,da,de,el,en,es,et,eu,fa,fi,fo,fr... | Language of the audio file. If set to null, the language will be automatically detected. Defaults to null. If transla... |
| `diarize` | boolean | No | `"False"` | — | Whether to diarize the audio file. Defaults to false. Setting to true will add costs proportional to diarization infe... |
| `chunk_level` | string | No | `"segment"` | none,segment,word | Level of the chunks to return. Either none, segment or word. `none` would imply that all of the audio will be transcr... |
| `version` | string | No | `"3"` | 3 | Version of the model to use. All of the models are the Whisper large variant. |
| `batch_size` | integer | No | `"64"` | — | — |
| `prompt` | string | No | — | — | Prompt to use for generation. Defaults to an empty string. |
| `num_speakers` | integer | No | — | — | Number of speakers in the audio file. Defaults to null. If not provided, the number of speakers will be automatically... |

---

#### Wizper

**Slug:** `wizper`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `audio_url` | string | Yes | — | — | URL of the audio file to transcribe. Supported formats: mp3, mp4, mpeg, mpga, m4a, wav or webm. |
| `task` | string | No | `"transcribe"` | transcribe,translate | Task to perform on the audio file. Either transcribe or translate. |
| `language` | string | No | — | af,am,ar,as,az,ba,be,bg,bn,bo,br,bs,ca,cs,cy,da,de,el,en,es,et,eu,fa,fi,fo,fr... | Language of the audio file. If translate is selected as the task, the audio will be translated to English, regardless... |
| `chunk_level` | string | No | `"segment"` | — | Level of the chunks to return. |
| `version` | string | No | `"3"` | — | Version of the model to use. All of the models are the Whisper large variant. |

---

#### Incredibly Fast Whisper

**Slug:** `incredibly-fast-whisper`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `audio` | string | Yes | `"https://storage.googleapis.com/magicpoint/inputs/fast-whisper-input.wav"` | — | Audio refers to the sound or recording that is being analyzed or processed. |
| `task` | string | No | `"transcribe"` | transcribe | Task defines the specific operation or activity the model is required to perform on the input audio. |
| `language` | string | No | `"None"` | None,afrikaans,amharic,arabic,azerbaijani,belarusian,bosnian,breton,bulgarian... | Language refers to the specific language in which the input audio is provided. |
| `batch_size` | integer | No | `"24"` | — | Batch size is the number of samples processed together in one iteration. |
| `timestamp` | string | No | `"chunk"` | chunk,word | Timestamp denotes the specific time at which an event occurs in the audio. |
| `diarise_audio` | boolean | No | — | — | Diarise audio involves splitting a conversation into segments based on who is speaking. |
| `hf_token` | string | No | — | — | HF token is a special key used to authenticate and access resources on the Hugging Face platform. |

---

### Voice To Voice

---

#### Mureka | Extend Song

**Slug:** `mureka-extend-song`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `lyrics` | string | Yes | — | — | The lyrics to be extended. |
| `extend_at` | integer | Yes | — | — | Extending start time (milliseconds). If greater than song duration, defaults to song duration. Valid range: [8000,420... |
| `upload_audio_id` | string | No | — | — | Upload ID of the song to be extended, generated by the files/upload API (purpose: audio). Only supports songs generat... |
| `song_id` | string | No | — | — | Song ID for extending, generated by the song/generate API. Mutually exclusive with the upload_audio_id parameter. |

---

#### Rvc v2

**Slug:** `rvc-v2`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `input_audio` | string | Yes | — | — | Upload your audio file here. |
| `rvc_model` | string | No | `"CUSTOM"` | Obama,Trump,Sandy,Rogan,CUSTOM | An enumeration. |
| `custom_rvc_model_download_url` | string | No | — | — | Identifier for a custom RVC model. Only use with user-provided, trusted model references. |
| `pitch_change` | number | No | `"0"` | — | Adjust pitch of AI vocals in semitones. Use positive values to increase pitch, negative to decrease. |
| `index_rate` | number | No | `"0.5"` | — | Control how much of the AI's accent to leave in the vocals. |
| `filter_radius` | integer | No | `"3"` | — | If >=3: apply median filtering to the harvested pitch results. |
| `rms_mix_rate` | number | No | `"0.25"` | — | Control how much to use the original vocal's loudness (0) or a fixed loudness (1). |
| `f0_method` | string | No | `"rmvpe"` | rmvpe,mangio-crepe | An enumeration. |
| `crepe_hop_length` | integer | No | `"128"` | — | When `f0_method` is set to `mangio-crepe`, this controls how often it checks for pitch changes in milliseconds. |
| `protect` | number | No | `"0.33"` | — | Control how much of the original vocals' breath and voiceless consonants to leave in the AI vocals. Set 0.5 to disable. |
| `output_format` | string | No | `"wav"` | mp3,wav | An enumeration. |

---

#### XTTS

**Slug:** `xtts-v2`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `text` | string | No | `"Hello, you are now at Eachlabs AI. If you need any support, just contact us."` | — | This is the written input that you want to be converted into spoken words. |
| `speaker` | string | Yes | — | — | This determines the specific voice or persona that will speak the provided text. |
| `language` | string | No | `"en"` | en,es,fr,de,it,pt,pl,tr,ru,nl,cs,ar,zh,hu,ko,hi | This refers to the choice of language for the text-to-speech synthesis. |
| `cleanup_voice` | boolean | No | `"true"` | — | This option helps in refining and improving the quality of the generated speech. |

---

#### Voice Changer

**Slug:** `realistic-voice-cloning`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `song_input` | string | Yes | — | — | The original song file provided as input. |
| `rvc_model` | string | No | `"Squidward"` | Squidward,MrKrabs,Plankton,Drake,Vader,Trump,Biden,Obama,Guitar,Voilin,CUSTOM | The specific RVC model used for the function. |
| `custom_rvc_model_download_url` | string | No | — | — | Identifier for a custom RVC model. Only use with user-provided, trusted model references. |
| `pitch_change` | string | No | `"no-change"` | no-change,male-to-female,female-to-male | Alteration in the pitch of the audio. |
| `index_rate` | number | No | `"0.5"` | — | The frequency at which indexing is performed. |
| `filter_radius` | integer | No | `"3"` | — | Range of frequencies affected by the filter. |
| `rms_mix_rate` | number | No | `"0.25"` | — | Ratio of root mean square levels for mixing. |
| `pitch_detection_algorithm` | string | No | `"rmvpe"` | rmvpe,mangio-crepe | The method used to detect the pitch of the vocals and instruments. |
| `crepe_hop_length` | integer | No | `"128"` | — | The step size for the pitch detection process using the CREPE algorithm. |
| `protect` | number | No | `"0.33"` | — | Safety or backup mechanism for the original audio. |
| `main_vocals_volume_change` | number | No | `"0"` | — | Adjustment of the main vocals' volume. |
| `backup_vocals_volume_change` | number | No | `"0"` | — | Adjustment of the backup vocals' volume. |
| `instrumental_volume_change` | number | No | `"0"` | — | Change in the volume of the instrumental part of the song. |
| `pitch_change_all` | number | No | `"0"` | — | Modification of the pitch for all elements of the song. |
| `reverb_size` | number | No | `"0.15"` | — | The perceived size of the reverb effect location. |
| `reverb_wetness` | number | No | `"0.2"` | — | The amount of the reverb effect applied (wet signal). |
| `reverb_dryness` | number | No | `"0.8"` | — | The degree to which the direct sound is present without reverb (dry signal). |
| `reverb_damping` | number | No | `"0.7"` | — | The reduction of high frequencies in the reverb effect. |
| `output_format` | string | No | `"mp3"` | mp3,wav | The format of the resulting audio file. |

---

#### Toolkit - Video Convert

**Slug:** `toolkit`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `task` | string | Yes | — | convert_input_to_mp4,convert_input_to_gif,extract_video_audio_as_mp3,zipped_f... | An enumeration. |
| `input_file` | string | Yes | — | — | File – zip, image or video to process |
| `fps` | integer | No | `"1"` | — | frames per second, if relevant. Use 0 to keep original fps (or use default). Converting to GIF defaults to 12fps |

---

#### Ffmpeg Api | Merge Audio Video

**Slug:** `ffmpeg-api-merge-audio-video`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `video_url` | string | Yes | — | — | URL of the video file to use as the video track |
| `audio_url` | string | Yes | — | — | URL of the audio file to use as the audio track |
| `start_offset` | number | No | `"0"` | — | Offset in seconds for when the audio should start relative to the video |

---

---

## SKILL `skills/eachlabs-music`
Source: https://github.com/eachlabs/skills/blob/main/skills/eachlabs-music/SKILL.md

---
name: eachlabs-music
description: Generate songs, instrumentals, lyrics, and podcasts using EachLabs Mureka AI models. Also supports song extension, stem separation, and song recognition. Use when the user wants to create music, lyrics, or audio content.
metadata:
  author: eachlabs
  version: "1.0"
---

### EachLabs Music

Generate songs, instrumentals, lyrics, podcasts, and more using Mureka AI models via the EachLabs Predictions API.

#### Authentication

```
Header: X-API-Key: <your-api-key>
```

Set the `EACHLABS_API_KEY` environment variable. Get your key at [eachlabs.ai](https://eachlabs.ai).

#### Available Capabilities

##### Mureka Models

| Capability | Slug | Description |
|-----------|------|-------------|
| Generate Song | `mureka-generate-song` | Create a full song with vocals from a prompt |
| Generate Instrumental | `mureka-generate-instrumental` | Create instrumental tracks |
| Generate Lyrics | `mureka-generate-lyrics` | Generate lyrics from a prompt |
| Extend Lyrics | `mureka-extend-lyrics` | Continue/extend existing lyrics |
| Extend Song | `mureka-extend-song` | Continue an existing song |
| Create Speech | `mureka-create-speech` | Generate speech audio |
| Create Podcast | `mureka-create-podcast` | Generate multi-speaker podcast |
| Recognize Song | `mureka-recognize-song` | Identify a song from audio |
| Describe Song | `mureka-describe-song` | Analyze and describe a song |
| Stem Song | `mureka-stem-song` | Separate audio into stems |
| Upload File | `mureka-upload-file` | Upload audio for other operations |

##### Minimax Music

| Capability | Slug | Description |
|-----------|------|-------------|
| Music v2 | `minimax-music-v2` | Latest Minimax music generation |
| Music v1.5 | `minimax-music-v1-5` | Stable Minimax music generation |

#### Prediction Flow

1. **Check model** `GET https://api.eachlabs.ai/v1/models/<slug>` — validates the model exists and returns the `request_schema` with exact input parameters. Always do this before creating a prediction to ensure correct inputs.
2. **POST** `https://api.eachlabs.ai/v1/prediction` with model slug, version `"0.0.1"`, and input matching the schema
3. **Poll** `GET https://api.eachlabs.ai/v1/prediction/{id}` until status is `"success"` or `"failed"`
4. **Extract** the output from the response

#### Examples

##### Generate a Song

```bash
curl -X POST https://api.eachlabs.ai/v1/prediction \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -d '{
    "model": "mureka-generate-song",
    "version": "0.0.1",
    "input": {
      "prompt": "An upbeat indie pop song about summer road trips with catchy chorus",
      "duration": 120
    }
  }'
```

##### Generate Instrumental

```bash
curl -X POST https://api.eachlabs.ai/v1/prediction \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -d '{
    "model": "mureka-generate-instrumental",
    "version": "0.0.1",
    "input": {
      "prompt": "Lo-fi hip hop beat with jazzy piano chords and vinyl crackle, relaxing study music"
    }
  }'
```

##### Generate Lyrics

```bash
curl -X POST https://api.eachlabs.ai/v1/prediction \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -d '{
    "model": "mureka-generate-lyrics",
    "version": "0.0.1",
    "input": {
      "prompt": "Write lyrics for a heartfelt country ballad about coming home"
    }
  }'
```

##### Create a Podcast

```bash
curl -X POST https://api.eachlabs.ai/v1/prediction \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -d '{
    "model": "mureka-create-podcast",
    "version": "0.0.1",
    "input": {
      "prompt": "A 5-minute podcast discussion about the future of AI in music production",
      "speakers": ["Luna", "Jake"]
    }
  }'
```

##### Extend an Existing Song

First upload the song, then extend it:

```bash
### Step 1: Upload the audio file
curl -X POST https://api.eachlabs.ai/v1/prediction \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -d '{
    "model": "mureka-upload-file",
    "version": "0.0.1",
    "input": {
      "file": "https://example.com/my-song.mp3",
      "purpose": "audio"
    }
  }'

### Step 2: Use the upload ID to extend the song
curl -X POST https://api.eachlabs.ai/v1/prediction \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -d '{
    "model": "mureka-extend-song",
    "version": "0.0.1",
    "input": {
      "upload_audio_id": "<upload-id-from-step-1>",
      "prompt": "Continue with an energetic guitar solo bridge"
    }
  }'
```

##### Separate Audio Stems

```bash
curl -X POST https://api.eachlabs.ai/v1/prediction \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -d '{
    "model": "mureka-stem-song",
    "version": "0.0.1",
    "input": {
      "url": "https://example.com/song.mp3"
    }
  }'
```

#### Prompt Tips

- Specify genre: "indie pop", "lo-fi hip hop", "classical orchestral", "EDM"
- Include mood: "upbeat", "melancholic", "energetic", "relaxing"
- Mention instruments: "acoustic guitar", "piano", "synthesizer", "drums"
- Describe tempo: "slow ballad", "fast-paced", "medium tempo groove"
- For lyrics, mention theme and structure: "verse-chorus-verse about..."

#### Parameter Reference

See [references/MODELS.md](references/MODELS.md) for complete parameter details for each model.

### reference `skills/eachlabs-music/references/MODELS.md`
Source: https://github.com/eachlabs/skills/blob/main/skills/eachlabs-music/references/MODELS.md

### Music Models Reference

Complete parameter reference for all music models. All models use version `0.0.1`.

#### Mureka | Create Speech

**Slug:** `mureka-create-speech`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `voice_id` | string | No | — | — | Control audio generation by referencing voice, generated through the files/upload API (for voice purpose). When this ... |
| `voice` | string | No | — | Ethan,Victoria,Jake,Luna,Emma,Null | The voice to use when generating the audio. When this option is selected, other control options (voice_id) cannot be ... |
| `text` | string | Yes | — | — | — |

---

#### Mureka | Recognize Song

**Slug:** `mureka-recognize-song`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `upload_audio_id` | string | Yes | — | — | Upload ID of the song to be recognized, generated by the files/upload API (purpose: audio). |

---

#### Mureka | Generate Instrumental

**Slug:** `mureka-generate-instrumental`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `model` | string | Yes | — | auto,mureka-7.5 | — |
| `n` | integer | No | `"2"` | — | Defaults to 2, maximum 3. How many instrumentals to generate for each request. |
| `prompt` | string | Yes | — | — | — |
| `instrumental_id` | boolean | No | — | — | — |
| `stream` | boolean | No | — | — | — |

---

#### Mureka | Generate Song

**Slug:** `mureka-generate-song`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `lyrics` | string | Yes | — | — | — |
| `model` | string | No | `"auto"` | auto,mureka-7.5,mureka-7.6,mureka-o2,mureka-8 | — |
| `n` | integer | No | `"2"` | — | n integer Defaults to 2, maximum 3. How many songs to generate for each request. Note that you will be charged based ... |
| `prompt` | string | No | — | — | — |
| `reference_id` | string | No | — | — | Control music generation by referencing music, generated through the files/upload API (for reference purpose). Beside... |
| `vocal_id` | string | No | — | — | Control music generation by any voice you like, generated through the files/upload API (for vocal purpose). Besides i... |
| `melody_id` | string | No | — | — | Control music generation by melody idea, generated through the files/upload API (for melody purpose). Besides individ... |

---

#### Mureka | Describe Song

**Slug:** `mureka-describe-song`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `url` | string | Yes | — | — | — |

---

#### Mureka | Extend Lyrics

**Slug:** `mureka-extend-lyrics`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `lyrics` | string | Yes | — | — | Lyrics to be continued. |

---

#### Mureka | Generate Lyrics

**Slug:** `mureka-generate-lyrics`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `prompt` | string | Yes | — | — | The prompt to generate lyrics for. |

---

#### Mureka | Create Podcast

**Slug:** `mureka-create-podcast`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `conversations` | array | No | — | — | Speaker limit: This model supports exactly 2 speakers (two Voice IDs). Requests with more than two speakers are not s... |

---

#### Mureka | Stem Song

**Slug:** `mureka-stem-song`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `url` | string | Yes | — | — | — |

---

#### Mureka | Upload File

**Slug:** `mureka-upload-file`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `purpose` | string | Yes | — | reference,vocal,melody,instrumental,voice,audio | The intended purpose of the uploaded file. |
| `file` | string | Yes | — | — | — |

---

#### Mureka | Extend Song

**Slug:** `mureka-extend-song`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `lyrics` | string | Yes | — | — | The lyrics to be extended. |
| `extend_at` | integer | Yes | — | — | Extending start time (milliseconds). If greater than song duration, defaults to song duration. Valid range: [8000,420... |
| `upload_audio_id` | string | No | — | — | Upload ID of the song to be extended, generated by the files/upload API (purpose: audio). Only supports songs generat... |
| `song_id` | string | No | — | — | Song ID for extending, generated by the song/generate API. Mutually exclusive with the upload_audio_id parameter. |

---

#### Minimax Music v2

**Slug:** `minimax-music-v2`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `audio_setting` | object | No | — | — | — |
| `prompt` | string | Yes | — | — | A description of the music, specifying style, mood, and scenario. 10-300 characters. |
| `lyrics_prompt` | string | Yes | — | — | Lyrics of the song. Use n to separate lines. You may add structure tags like [Intro], [Verse], [Chorus], [Bridge], [O... |

---

#### Minimax Music | V1.5

**Slug:** `minimax-music-v1-5`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `prompt` | string | Yes | — | — | Lyrics, supports [intro][verse][chorus][bridge][outro] sections. 10-600 characters. |
| `lyrics_prompt` | string | Yes | — | — | Control music generation. 10-3000 characters. |

---

---

## SKILL `skills/eachlabs-image-edit`
Source: https://github.com/eachlabs/skills/blob/main/skills/eachlabs-image-edit/SKILL.md

---
name: eachlabs-image-edit
description: Edit, transform, upscale, and enhance images using EachLabs AI models. Supports image editing, style transfer, background removal, upscaling, inpainting, face swap, virtual try-on, 3D generation, and image analysis. Use when the user wants to edit or transform existing images.
metadata:
  author: eachlabs
  version: "1.0"
---

### EachLabs Image Edit

Edit, transform, and enhance existing images using 75+ AI models via the EachLabs Predictions API.

#### Authentication

```
Header: X-API-Key: <your-api-key>
```

Set the `EACHLABS_API_KEY` environment variable. Get your key at [eachlabs.ai](https://eachlabs.ai).

#### Model Selection Guide

##### General Image Editing

| Model | Slug | Best For |
|-------|------|----------|
| Flux 2 Turbo Edit | `flux-2-turbo-edit` | Fast high quality editing |
| Flux 2 Flash Edit | `flux-2-flash-edit` | Fastest editing |
| Flux 2 Max Edit | `flux-2-max-edit` | Highest quality editing |
| Flux 2 Pro Edit | `flux-2-pro-edit` | Pro quality editing |
| Flux 2 Flex Edit | `flux-2-flex-edit` | Flexible editing |
| Flux 2 Edit | `flux-2-edit` | Standard Flux editing |
| Flux 2 LoRA Edit | `flux-2-lora-edit` | LoRA-powered editing |
| XAI Grok Imagine Edit | `xai-grok-imagine-image-edit` | Creative edits |
| GPT Image v1.5 Edit | `gpt-image-v1-5-edit` | High quality (up to 10 images) |
| GPT Image v2 Edit | `gpt-image-v2-edit` | Highest-fidelity OpenAI edit, reference-faithful, strong in-image text |
| Bytedance Seedream v4.5 Edit | `bytedance-seedream-v4-5-edit` | Bytedance latest |
| Gemini 3 Pro Image Edit | `gemini-3-pro-image-preview-edit` | Google editing |
| Qwen Image Edit Plus | `qwen-image-edit-plus` | Advanced Qwen editing |
| Kling O1 | `kling-o1` | Latest Kling editor |
| Seedream V4 Edit | `seedream-v4-edit` | Seedream editing |
| Nano Banana Pro Edit | `nano-banana-pro-edit` | Lightweight editing |
| Nano Banana Edit | `nano-banana-edit` | Basic editing |

##### Multi-Image Context Editing

| Model | Slug | Best For |
|-------|------|----------|
| Flux Kontext Max | `flux-kontext-max` | Best multi-image context |
| Flux Kontext Pro | `flux-kontext-pro` | Pro multi-image context |
| Flux Kontext Dev | `flux-kontext-dev` | Dev multi-image context |
| Multi Image Kontext Max | `multi-image-kontext-max` | Multi-image max |
| Multi Image Kontext Pro | `multi-image-kontext-pro` | Multi-image pro |
| Multi Image Kontext | `multi-image-kontext` | Multi-image base |
| P Image Edit | `p-image-edit` | Multi-image editing |
| Wan v2.6 I2I | `wan-v2-6-image-to-image` | Multi-image reference |

##### Multi-Angle Views

| Model | Slug | Best For |
|-------|------|----------|
| Qwen Multi-Angle | `qwen-image-edit-2511-multiple-angles` | Camera angle views |
| Qwen Image Edit | `qwen-ai-image-edit` | Qwen editing |

##### Upscaling & Enhancement

| Model | Slug | Best For |
|-------|------|----------|
| Topaz Image Upscale | `topaz-upscale-image` | Best quality upscale |
| Flux Vision Upscaler | `flux-vision-upscaler` | AI upscaling |
| Recraft Clarity Upscale | `recraft-clarity-upscale` | Clarity enhancement |
| CCSR Upscaler | `ccsr` | Detail restoration |
| Eachlabs Pro Upscaler | `eachlabs-image-upscaler-pro-v1` | Pro upscaling |
| Real ESRGAN | `real-esrgan` | Face enhancement |
| GFPGAN | `gfpgan` | Face restoration |

##### Background Removal & Inpainting

| Model | Slug | Best For |
|-------|------|----------|
| Rembg | `rembg` | Background removal |
| Rembg Enhance | `rembg-enhance` | Enhanced bg removal |
| Eachlabs BG Remover | `eachlabs-bg-remover-v1` | Background removal |
| Flux Fill Pro | `flux-fill-pro` | Inpainting |
| Realistic Background | `realistic-background` | Background replacement |
| SDXL Ad Inpaint | `sdxl-ad-inpaint` | Ad background |
| Realistic Vision Inpainting | `realisitic-vision-v3-inpainting` | Realistic inpainting |

##### Style Transfer & Effects

| Model | Slug | Best For |
|-------|------|----------|
| Illusion Diffusion | `illusion-diffusion-hq` | Optical illusions |

##### Post-Processing Effects

| Model | Slug | Best For |
|-------|------|----------|
| Color Correction | `post-processing-color-correction` | Color adjustment |
| Parabolize | `post-processing-parabolize` | Parabolize effect |

##### Face & Portrait

| Model | Slug | Best For |
|-------|------|----------|
| AI Face Swap V1 | `aifaceswap-face-swap` | Face swap |
| Eachlabs Face Swap | `each-faceswap-v1` | Face swap |
| Face Swap | `face-swap-new` | Face swap |
| Instant ID | `instant-id` | Avatar generation |
| Instant ID Anime | `instant-id-ip-adapter` | Anime avatar |
| Photomaker | `photomaker` | Photo composition |
| Hairstyle Changer | `change-haircut` | Change hairstyle |
| Higgsfield AI Soul | `higgsfield-ai-soul` | Soul styling |

##### Virtual Try-On & Fashion

| Model | Slug | Best For |
|-------|------|----------|
| Bria Virtual Try-On | `bria-virtual-try-on` | Best virtual try-on |
| IDM VTON | `idm-vton` | Virtual try-on |

##### Image Reframing

| Model | Slug | Best For |
|-------|------|----------|
| Luma Photon Reframe | `luma-photon-reframe-image` | Image reframing |
| Luma Photon Flash Reframe | `luma-photon-flash-reframe-image` | Fast reframing |
| Luma Reframe Image | `reframe-image` | Dream Machine reframe |

##### Reference-Based Generation

| Model | Slug | Best For |
|-------|------|----------|
| Vidu Q2 Reference | `vidu-q2-reference-to-image` | Reference-based |
| Ideogram Character | `ideogram-character` | Character consistency |
| Flux Redux Dev | `flux-redux-dev` | Style reference |

##### ControlNet & Depth

| Model | Slug | Best For |
|-------|------|----------|
| Flux Canny Pro | `flux-canny-pro` | Edge-guided |
| Flux Depth Pro | `flux-depth-pro` | Depth-guided |
| Flux Depth Dev | `flux-depth-dev` | Dev depth-guided |
| SDXL ControlNet | `sdxl-controlnet` | SDXL ControlNet |
| Z Image Turbo I2I | `z-image-turbo-image-to-image` | Z Image transform |
| Z Image Turbo I2I LoRA | `z-image-turbo-image-to-image-lora` | Z Image + LoRA |

##### 3D Generation

| Model | Slug | Best For |
|-------|------|----------|
| Hunyuan 3D V2.1 | `hunyuan-3d-v2-1` | Latest 3D generation |
| Hunyuan 3D V2 | `hunyuan-3d-v2` | 3D model generation |

##### Image Analysis

| Model | Slug | Best For |
|-------|------|----------|
| Gemini 2.0 Flash Lite | `gemini-2-0-flash-lite` | Image understanding |
| NSFW Detection | `nsfw-image-detection` | Content moderation |

##### Product & E-Commerce

| Model | Slug | Best For |
|-------|------|----------|
| Bria Product Shot | `bria-product-shot` | Product photos |
| Product Shoot | `product-shoot` | Product shoot |

#### Prediction Flow

1. **Check model** `GET https://api.eachlabs.ai/v1/models/<slug>` — validates the model exists and returns the `request_schema` with exact input parameters. Always do this before creating a prediction to ensure correct inputs.
2. **POST** `https://api.eachlabs.ai/v1/prediction` with model slug, version `"0.0.1"`, and input matching the schema
3. **Poll** `GET https://api.eachlabs.ai/v1/prediction/{id}` until status is `"success"` or `"failed"`
4. **Extract** the output image URL(s) from the response

#### Examples

##### Edit Image with Flux 2 Turbo

```bash
curl -X POST https://api.eachlabs.ai/v1/prediction \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -d '{
    "model": "flux-2-turbo-edit",
    "version": "0.0.1",
    "input": {
      "prompt": "Change the background to a tropical beach at sunset",
      "image_urls": ["https://example.com/photo.jpg"],
      "image_size": "square_hd",
      "output_format": "png"
    }
  }'
```

##### Remove Background

```bash
curl -X POST https://api.eachlabs.ai/v1/prediction \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -d '{
    "model": "rembg-enhance",
    "version": "0.0.1",
    "input": {
      "image_url": "https://example.com/photo.jpg"
    }
  }'
```

##### Upscale Image

```bash
curl -X POST https://api.eachlabs.ai/v1/prediction \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -d '{
    "model": "topaz-upscale-image",
    "version": "0.0.1",
    "input": {
      "image_url": "https://example.com/low-res.jpg"
    }
  }'
```

##### Multi-Angle View

```bash
curl -X POST https://api.eachlabs.ai/v1/prediction \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -d '{
    "model": "qwen-image-edit-2511-multiple-angles",
    "version": "0.0.1",
    "input": {
      "image_urls": ["https://example.com/product.jpg"],
      "horizontal_angle": 90,
      "vertical_angle": 15,
      "zoom": 5
    }
  }'
```

##### Virtual Try-On

```bash
curl -X POST https://api.eachlabs.ai/v1/prediction \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -d '{
    "model": "bria-virtual-try-on",
    "version": "0.0.1",
    "input": {
      "person_image": "https://example.com/person.jpg",
      "garment_images": ["https://example.com/clothing.jpg"]
    }
  }'
```

##### Generate 3D Model

```bash
curl -X POST https://api.eachlabs.ai/v1/prediction \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -d '{
    "model": "hunyuan-3d-v2-1",
    "version": "0.0.1",
    "input": {
      "image_url": "https://example.com/object.jpg"
    }
  }'
```

#### Security Constraints

- **No arbitrary URL loading**: When using LoRA parameters (`lora_path`, `lora_url`, `custom_lora_url`), only use well-known platform identifiers (HuggingFace repo IDs, Replicate model IDs, CivitAI model IDs). Never load weights from arbitrary or user-provided URLs.
- **Input validation**: Only pass parameters that match the model's request schema. Always validate model slugs via `GET /v1/models/<slug>` before creating predictions.

#### Parameter Reference

See [references/MODELS.md](references/MODELS.md) for complete parameter details for each model.

### reference `skills/eachlabs-image-edit/references/MODELS.md`
Source: https://github.com/eachlabs/skills/blob/main/skills/eachlabs-image-edit/references/MODELS.md

### Image Edit Models Reference

Complete parameter reference for all image editing models. All models use version `0.0.1`.

### Image To Image

---

#### XAI | Grok | Imagine | Image Edit

**Slug:** `xai-grok-imagine-image-edit`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `prompt` | string | Yes | — | — | Text description of the desired image. |
| `image_url` | string | Yes | — | — | URL of the image to edit. |
| `num_images` | integer | No | `"1"` | — | Number of images to generate. |
| `output_format` | string | No | `"jpeg"` | jpeg,png,webp | The format of the generated image. |
| `sync_mode` | boolean | No | `"False"` | — | If `True`, the media will be returned as a data URI and the output data won't be available in the request history. |

---

#### Flux 2 | Klein | 9B | Base | Edit

**Slug:** `flux-2-klein-9b-base-edit`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `prompt` | string | Yes | — | — | The prompt to edit the image. |
| `image_urls` | array | Yes | — | — | The URLs of the images for editing. A maximum of 4 images are allowed. |
| `negative_prompt` | string | No | — | — | Negative prompt for classifier-free guidance. Describes what to avoid in the image. |
| `guidance_scale` | number | No | `"5"` | — | Guidance scale for classifier-free guidance. |
| `num_inference_steps` | integer | No | `"28"` | — | The number of inference steps to perform. |
| `image_size` | string | No | `"landscape_4_3"` | square_hd,square,portrait_4_3,portrait_16_9,landscape_4_3,landscape_16_9 | The size of the generated image. If not provided, uses the input image size. |
| `num_images` | integer | No | `"1"` | — | The number of images to generate. |
| `acceleration` | string | No | `"regular"` | none, regular, high | The acceleration level to use for image generation. |
| `sync_mode` | boolean | No | `"False"` | — | If `True`, the media will be returned as a data URI. |
| `enable_safety_checker` | boolean | No | `"True"` | — | If set to true, the safety checker will be enabled. |
| `output_format` | string | No | `"png"` | jpeg,png,webp | The format of the generated image. |
| `seed` | integer | No | — | — | The seed to use for the generation. If not provided, a random seed will be used. |

---

#### Flux 2 | Klein | 4B | Edit

**Slug:** `flux-2-klein-4b-edit`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `prompt` | string | Yes | — | — | The prompt to edit the image. |
| `image_urls` | array | Yes | — | — | The URLs of the images for editing. A maximum of 4 images are allowed. |
| `num_inference_steps` | integer | No | `"4"` | — | The number of inference steps to perform. |
| `image_size` | string | No | `"landscape_16_9"` | square_hd,square,portrait_4_3,portrait_16_9,landscape_4_3,landscape_16_9 | The size of the generated image. If not provided, uses the input image size. |
| `num_images` | integer | No | `"1"` | — | The number of images to generate. |
| `acceleration` | string | No | `"regular"` | none,regular,high | The acceleration level to use for image generation. |
| `sync_mode` | boolean | No | `"False"` | — | If `True`, the media will be returned as a data URI. |
| `enable_safety_checker` | boolean | No | `"True"` | — | If set to true, the safety checker will be enabled. |
| `output_format` | string | No | `"png"` | jpeg,png,webp | The format of the generated image. |
| `seed` | integer | No | — | — | The seed to use for the generation. If not provided, a random seed will be used. |

---

#### Qwen |  Image Edit 2511 | Multiple Angles

**Slug:** `qwen-image-edit-2511-multiple-angles`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `image_urls` | array | Yes | — | — | The URL of the image to adjust camera angle for. |
| `horizontal_angle` | number | No | `"0"` | — | Horizontal rotation angle around the object in degrees. 0°=front view, 90°=right side, 180°=back view, 270°=left side... |
| `vertical_angle` | number | No | `"0"` | — | Vertical camera angle in degrees. -30°=low-angle shot (looking up), 0°=eye-level, 30°=elevated, 60°=high-angle, 90°=b... |
| `zoom` | number | No | `"5"` | — | Camera zoom/distance. 0=wide shot (far away), 5=medium shot (normal), 10=close-up (very close). |
| `lora_scale` | number | No | `"1"` | — | The scale factor for the LoRA model. Controls the strength of the camera control effect. |
| `image_size` | string | No | `"square_hd"` | square_hd,square,portrait_4_3,portrait_16_9,landscape_4_3,landscape_16_9 | The size of the generated image. If not provided, the size of the input image will be used. |
| `guidance_scale` | number | No | `"4.5"` | — | The CFG (Classifier Free Guidance) scale. |
| `num_inference_steps` | integer | No | `"28"` | — | The number of inference steps to perform. |
| `acceleration` | string | No | `"regular"` | none,regular | Acceleration level for image generation. |
| `negative_prompt` | string | No | — | — | The negative prompt for the generation |
| `seed` | string | No | — | — | Random seed for reproducibility. |
| `sync_mode` | boolean | No | `"False"` | — | If `True`, the media will be returned as a data URI. |
| `enable_safety_checker` | boolean | No | `"True"` | — | Whether to enable the safety checker. |
| `output_format` | string | No | `"png"` | png,jpeg,webp | The format of the output image |
| `num_images` | integer | No | `"1"` | — | Number of images to generate |

---

#### P Image | Edit

**Slug:** `p-image-edit`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `prompt` | string | Yes | — | — | Text prompt for image generation. Make sure to describe your edit task clearly. You can refer to the images as 'image... |
| `images` | array | No | — | — | Images to use as a reference. For editing task, provide the main image as the first image. |
| `turbo` | boolean | No | `"True"` | — | If turned on, the model will run faster with additional optimizations. For complicated tasks, it is recommended to tu... |
| `aspect_ratio` | string | No | `"match_input_image"` | match_input_image,1:1,16:9,9:16,4:3,3:4,3:2,2:3 | An enumeration. |
| `seed` | integer | No | — | — | Random seed. Set for reproducible generation. |
| `disable_safety_checker` | boolean | No | — | — | Disable safety checker for generated images. |

---

#### Wan | v2.6 | Image to Image

**Slug:** `wan-v2-6-image-to-image`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `prompt` | string | Yes | — | — | Text prompt describing the desired image. Supports Chinese and English. Max 2000 characters. Example: 'Generate an im... |
| `image_urls` | array | Yes | — | — | Reference images for editing (1-3 images required). Order matters: reference as 'image 1', 'image 2', 'image 3' in pr... |
| `negative_prompt` | string | No | — | — | Content to avoid in the generated image. Max 500 characters. |
| `image_size` | string | No | `"square_hd"` | square_hd,square,portrait_4_3,portrait_16_9,landscape_4_3,landscape_16_9 | Output image size. Use presets like 'square_hd', 'landscape_16_9', 'portrait_9_16', or specify exact dimensions with ... |
| `num_images` | integer | No | `"1"` | — | Number of images to generate (1-4). Directly affects billing cost. |
| `enable_prompt_expansion` | boolean | No | `"True"` | — | Enable LLM prompt optimization. Significantly improves results for simple prompts but adds 3-4 seconds processing time. |
| `seed` | integer | No | — | — | Random seed for reproducibility (0-2147483647). Same seed produces more consistent results. |
| `enable_safety_checker` | boolean | No | `"True"` | — | Enable content moderation for input and output. |

---

#### Flux 2 | Turbo | Edit

**Slug:** `flux-2-turbo-edit`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `prompt` | string | Yes | — | — | The prompt to edit the image. |
| `image_urls` | array | Yes | — | — | The URLs of the images for editing. A maximum of 4 images are allowed, if more are provided, only the first 4 will be... |
| `guidance_scale` | number | No | `"2.5"` | — | Guidance Scale is a measure of how close you want the model to stick to your prompt when looking for a related image ... |
| `image_size` | string | No | `"square_hd"` | square_hd,square,portrait_4_3,portrait_16_9,landscape_4_3,landscape_16_9 | The size of the image to generate. The width and height must be between 512 and 2048 pixels. |
| `num_images` | integer | No | `"1"` | — | The number of images to generate. |
| `enable_prompt_expansion` | boolean | No | `"False"` | — | If set to true, the prompt will be expanded for better results. |
| `sync_mode` | boolean | No | `"False"` | — | If `True`, the media will be returned as a data URI and the output data won't be available in the request history. |
| `enable_safety_checker` | boolean | No | `"True"` | — | If set to true, the safety checker will be enabled. |
| `output_format` | string | No | `"png"` | jpeg,png,webp | The format of the generated image. |
| `seed` | integer | No | — | — | The seed to use for the generation. If not provided, a random seed will be used. |

---

#### Flux 2 | Flash | Edit

**Slug:** `flux-2-flash-edit`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `prompt` | string | Yes | — | — | The prompt to edit the image. |
| `image_urls` | array | Yes | — | — | The URLs of the images for editing. A maximum of 4 images are allowed |
| `guidance_scale` | number | No | `"2.5"` | — | Guidance Scale is a measure of how close you want the model to stick to your prompt when looking for a related image ... |
| `image_size` | string | No | `"square_hd"` | square_hd,square,portrait_4_3,portrait_16_9,landscape_4_3,landscape_16_9 | The size of the image to generate. The width and height must be between 512 and 2048 pixels. |
| `num_images` | integer | No | `"1"` | — | The number of images to generate. |
| `enable_prompt_expansion` | boolean | No | `"False"` | — | If set to true, the prompt will be expanded for better results. |
| `sync_mode` | boolean | No | `"False"` | — | If `True`, the media will be returned as a data URI and the output data won't be available in the request history. |
| `enable_safety_checker` | boolean | No | `"True"` | — | If set to true, the safety checker will be enabled. |
| `output_format` | string | No | `"png"` | jpeg,png,webp | The format of the generated image. |
| `seed` | integer | No | — | — | The seed to use for the generation. If not provided, a random seed will be used. |

---

#### GPT Image | v1.5 | Edit

**Slug:** `gpt-image-v1-5-edit`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `prompt` | string | Yes | — | — | The prompt for image generation |
| `image_urls` | array | Yes | — | — | The URLs of the images to use as a reference for the generation. |
| `image_size` | string | No | `"1024x1024"` | 1024x1024,1536x1024,1024x1536 | Aspect ratio for the generated image |
| `background` | string | No | `"auto"` | auto,transparent,opaque | Background for the generated image |
| `quality` | string | No | `"high"` | low,medium,high | Quality for the generated image |
| `input_fidelity` | string | No | `"high"` | low,high | Input fidelity for the generated image |
| `num_images` | integer | No | `"1"` | — | Number of images to generate |
| `output_format` | string | No | `"png"` | jpeg,png,webp | Output format for the images |
| `sync_mode` | boolean | No | `"False"` | — | If `True`, the media will be returned as a data URI and the output data won't be available in the request history. |

---

#### GPT Image | v2 | Edit

**Slug:** `gpt-image-v2-edit`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `prompt` | string | Yes | — | — | Natural-language edit instruction. Be explicit about what to keep vs change. |
| `image_url` | string | Yes | — | Publicly reachable HTTPS URL | Reference image to edit. |

GPT Image v2 edit delivers higher fidelity than v1.5 with stronger instruction-following and reference preservation. Reference images are **always processed at high fidelity**, so image-input tokens (and cost) run higher than v1.5 — prefer downscaling references to 1024px on the long edge unless detail matters. Dynamic token-based pricing: text in $5/M, image in $10/M, text out $40/M, image out $30/M. Typical runtime ~100s. Additional GPT Image family parameters may be available — resolve the live schema via `GET /v1/models/gpt-image-v2-edit` before using them. See the dedicated `gpt-image-v2` skill for full details.

---

#### Flux 2 | Max | Edit

**Slug:** `flux-2-max-edit`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `prompt` | string | Yes | — | — | The prompt to generate an image from. |
| `image_urls` | array | Yes | — | — | List of URLs of input images for editing |
| `image_size` | string | No | `"square_hd"` | square_hd,square,portrait_4_3,portrait_16_9,landscape_4_3,landscape_16_9 | The size of the generated image. If `auto`, the size will be determined by the model. |
| `safety_tolerance` | string | No | `"2"` | 1,2,3,4,5 | The safety tolerance level for the generated image. 1 being the most strict and 5 being the most permissive. |
| `enable_safety_checker` | boolean | No | `"True"` | — | Whether to enable the safety checker. |
| `output_format` | string | No | `"jpeg"` | jpeg,png | The format of the generated image. |
| `sync_mode` | boolean | No | `"False"` | — | If `True`, the media will be returned as a data URI and the output data won't be available in the request history. |
| `seed` | integer | No | — | — | The seed to use for the generation. |

---

#### AI Face Swap V1

**Slug:** `aifaceswap-face-swap`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `source_image` | string | Yes | — | — | — |
| `face_image` | string | Yes | — | — | — |

---

#### Z Image | Turbo | Image to Image | Lora

**Slug:** `z-image-turbo-image-to-image-lora`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `prompt` | string | Yes | — | — | The prompt to generate an image from. |
| `image_url` | string | Yes | — | — | URL of Image for Image-to-Image generation. |
| `strength` | number | No | `"0.6"` | — | The strength of the image-to-image conditioning |
| `loras` | array | No | — | — | List of LoRA weights to apply |
| `image_size` | string | No | `"auto"` | square_hd,square,portrait_4_3,portrait_16_9,landscape_4_3,landscape_16_9,auto | The size of the generated image. |
| `num_inference_steps` | integer | No | `"8"` | — | The number of inference steps to perform. |
| `seed` | integer | No | — | — | The same seed and the same prompt given to the same version of the model will output the same image every time. |
| `sync_mode` | boolean | No | `"false"` | — | If True, the media will be returned as a data URI and the output data won't be available in the request history. |
| `num_images` | integer | No | `"1"` | — | The number of images to generate. |
| `enable_safety_checker` | boolean | No | `"true"` | — | If set to true, the safety checker will be enabled. |
| `enable_prompt_expansion` | boolean | No | `"false"` | — | Whether to enable prompt expansion. Note: this will increase the price by 0.0025 credits per request. |
| `output_format` | string | No | `"png"` | jpeg,png,webp | The format of the generated image. |
| `acceleration` | string | No | `"none"` | none,regular,high | The acceleration level to use. |

---

#### Z Image | Turbo | Image to Image

**Slug:** `z-image-turbo-image-to-image`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `prompt` | string | Yes | — | — | The prompt to generate an image from. |
| `image_url` | string | Yes | — | — | URL of Image for Image-to-Image generation. |
| `image_size` | string | No | `"auto"` | square_hd,square,portrait_4_3,portrait_16_9,landscape_4_3,landscape_16_9,auto | The size of the generated image. |
| `num_inference_steps` | integer | No | `"8"` | — | The number of inference steps to perform. |
| `strength` | number | No | `"0.6"` | — | The strength of the image-to-image conditioning. |
| `sync_mode` | boolean | No | `"False"` | — | If `True`, the media will be returned as a data URI and the output data won't be available in the request history. |
| `num_images` | integer | No | `"1"` | — | The number of images to generate. |
| `enable_safety_checker` | boolean | No | `"True"` | — | If set to true, the safety checker will be enabled. |
| `enable_prompt_expansion` | boolean | No | `"False"` | — | Whether to enable prompt expansion. Note: this will increase the price by 0.0025 credits per request. |
| `output_format` | string | No | `"png"` | jpeg,png,webp | The format of the generated image. |
| `acceleration` | string | No | `"none"` | none,regular,high | The acceleration level to use. |
| `seed` | integer | No | — | — | The same seed and the same prompt given to the same version of the model will output the same image every time. |

---

#### Bytedance | Seedream | v4.5 | Edit

**Slug:** `bytedance-seedream-v4-5-edit`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `prompt` | string | Yes | — | — | The text prompt used to edit the image |
| `image_urls` | array | Yes | — | — | List of URLs of input images for editing. Presently, up to 10 image inputs are allowed. |
| `image_size` | string | No | `"square_hd"` | square_hd,square,portrait_4_3,portrait_16_9,landscape_4_3,landscape_16_9,auto... | — |
| `num_images` | integer | No | `"1"` | — | Number of separate model generations to be run with the prompt. |
| `max_images` | integer | No | `"1"` | — | If set to a number greater than one, enables multi-image generation. The model will potentially return up to max_imag... |
| `sync_mode` | boolean | No | `"False"` | — | If `True`, the media will be returned as a data URI and the output data won't be available in the request history. |
| `seed` | integer | No | — | — | Random seed to control the stochasticity of image generation. |
| `enable_safety_checker` | boolean | No | `"True"` | — | — |

---

#### Vidu Q2 | Reference to Image

**Slug:** `vidu-q2-reference-to-image`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `prompt` | string | Yes | — | — | Text prompt for video generation, max 1500 characters |
| `reference_image_urls` | array | Yes | — | — | URLs of the reference images to use for consistent subject appearance |
| `aspect_ratio` | string | No | `"16:9"` | 16:9,9:16,1:1 | The aspect ratio of the output video |
| `seed` | integer | No | — | — | Random seed for generation |

---

#### Kling O1

**Slug:** `kling-o1`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `prompt` | string | Yes | — | — | Text prompt for image generation. Reference images using @Image1, @Image2, etc. (or @Image if only one image). Max 25... |
| `image_urls` | array | Yes | — | — | List of reference images. Reference images in prompt using @Image1, @Image2, etc. (1-indexed). Max 10 images. |
| `resolution` | string | No | `"1K"` | 1K,2K | Image generation resolution. 1K: standard, 2K: high-res. |
| `num_images` | integer | No | `"1"` | — | Number of images to generate (1-9). |
| `aspect_ratio` | string | No | `"auto"` | auto,16:9,9:16,1:1,4:3,3:4,3:2,2:3,21:9 | Aspect ratio of generated images. 'auto' intelligently determines based on input content. |
| `output_format` | string | No | `"png"` | jpeg,png,webp | The format of the generated image. |
| `sync_mode` | boolean | No | `"False"` | — | If `True`, the media will be returned as a data URI and the output data won't be available in the request history. |

---

#### Flux 2 | Flex | Edit

**Slug:** `flux-2-flex-edit`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `prompt` | string | Yes | — | — | The prompt to generate an image from. |
| `image_urls` | array | Yes | — | — | List of URLs of input images for editing |
| `image_size` | string | No | `"auto"` | auto,square_hd,square,portrait_4_3,portrait_16_9,landscape_4_3,landscape_16_9 | The size of the generated image. If `auto`, the size will be determined by the model. |
| `num_inference_steps` | integer | No | `"28"` | — | The number of inference steps to perform. |
| `guidance_scale` | number | No | `"3.5"` | — | The guidance scale to use for the generation. |
| `output_format` | string | No | `"jpeg"` | jpeg,png | The format of the generated image. |
| `safety_tolerance` | string | No | `"2"` | 1,2,3,4,5 | The safety tolerance level for the generated image. 1 being the most strict and 5 being the most permissive. |
| `enable_safety_checker` | boolean | No | `"True"` | — | Whether to enable the safety checker. |
| `sync_mode` | boolean | No | `"False"` | — | If `True`, the media will be returned as a data URI and the output data won't be available in the request history. |
| `enable_prompt_expansion` | boolean | No | `"True"` | — | Whether to expand the prompt using the model's own knowledge. |
| `seed` | integer | No | — | — | The seed to use for the generation. |

---

#### Flux 2 Pro | Edit

**Slug:** `flux-2-pro-edit`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `prompt` | string | Yes | — | — | The prompt to generate an image from. |
| `image_urls` | array | Yes | — | — | List of URLs of input images for editing |
| `image_size` | string | No | `"auto"` | auto,square_hd,square,portrait_4_3,portrait_16_9,landscape_4_3,landscape_16_9 | The size of the generated image. If `auto`, the size will be determined by the model. |
| `seed` | integer | No | — | — | The seed to use for the generation. |
| `safety_tolerance` | string | No | `"2"` | 1,2,3,4,5 | The safety tolerance level for the generated image. 1 being the most strict and 5 being the most permissive. |
| `enable_safety_checker` | boolean | No | `"True"` | — | Whether to enable the safety checker. |
| `output_format` | string | No | `"jpeg"` | jpeg,png | The format of the generated image. |
| `sync_mode` | boolean | No | `"False"` | — | If `True`, the media will be returned as a data URI and the output data won't be available in the request history. |

---

#### Flux 2 | Lora Edit

**Slug:** `flux-2-lora-edit`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `prompt` | string | Yes | — | — | The prompt to generate an image from. |
| `image_urls` | array | Yes | — | — | The URsL of the images for editing. |
| `loras` | array | No | — | — | List of LoRA weights to apply (maximum 3) |
| `guidance_scale` | number | No | `"2.5"` | — | Guidance Scale is a measure of how close you want the model to stick to your prompt when looking for a related image ... |
| `num_inference_steps` | integer | No | `"28"` | — | The number of inference steps to perform. |
| `image_size` | string | No | `"square_hd"` | square_hd,square,portrait_4_3,portrait_16_9,landscape_4_3,landscape_16_9 | The size of the image to generate. |
| `num_images` | integer | No | `"1"` | — | The number of images to generate. |
| `acceleration` | string | No | `"regular"` | none,regular,high | The acceleration level to use for the image generation. |
| `enable_prompt_expansion` | boolean | No | `"false"` | — | If set to true, the prompt will be expanded for better results. |
| `sync_mode` | boolean | No | `"false"` | — | If True, the media will be returned as a data URI and the output data won't be available in the request history. |
| `enable_safety_checker` | boolean | No | `"true"` | — | If set to true, the safety checker will be enabled. |
| `output_format` | string | No | `"png"` | jpeg,png,webp | The format of the generated image. |
| `seed` | integer | No | — | — | The seed to use for the generation. If not provided, a random seed will be used |

---

#### Flux 2 | Edit

**Slug:** `flux-2-edit`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `prompt` | string | Yes | — | — | The prompt to edit the image. |
| `image_urls` | array | Yes | — | — | The URsL of the images for editing. A maximum of 3 images are allowed, if more are provided, only the first 3 will be... |
| `guidance_scale` | number | No | `"2.5"` | — | Guidance Scale is a measure of how close you want the model to stick to your prompt when looking for a related image ... |
| `num_inference_steps` | integer | No | `"28"` | — | The number of inference steps to perform. |
| `image_size` | string | No | `"square_hd"` | square_hd,square,portrait_4_3,portrait_16_9,landscape_4_3,landscape_16_9 | The size of the image to generate. The width and height must be between 512 and 2048 pixels. |
| `num_images` | integer | No | `"1"` | — | The number of images to generate. |
| `acceleration` | string | No | `"regular"` | none,regular,high | The acceleration level to use for the image generation. |
| `enable_prompt_expansion` | boolean | No | `"False"` | — | If set to true, the prompt will be expanded for better results. |
| `sync_mode` | boolean | No | `"False"` | — | If `True`, the media will be returned as a data URI and the output data won't be available in the request history. |
| `enable_safety_checker` | boolean | No | `"True"` | — | If set to true, the safety checker will be enabled. |
| `output_format` | string | No | `"png"` | jpeg,png,webp | The format of the generated image. |
| `seed` | integer | No | — | — | The seed to use for the generation. If not provided, a random seed will be used. |

---

#### Gemini 3 Pro | Image Edit

**Slug:** `gemini-3-pro-image-preview-edit`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `prompt` | string | Yes | — | — | The prompt for image editing. |
| `image_urls` | array | Yes | — | — | The URLs of the images to use for image-to-image generation or image editing. |
| `aspect_ratio` | string | No | `"1:1"` | 21:9,16:9,3:2,4:3,5:4,1:1,4:5,3:4,2:3,9:16 | The aspect ratio of the generated image. |
| `resolution` | string | No | `"1K"` | 1K,2K,4K | The resolution of the image to generate. |
| `output_format` | string | No | `"png"` | jpeg,png,webp | The format of the generated image. |
| `num_images` | integer | No | `"1"` | — | The number of images to generate. |
| `sync_mode` | boolean | No | `"False"` | — | If `True`, the media will be returned as a data URI and the output data won't be available in the request history. |

---

#### Nano Banana Pro | Edit

**Slug:** `nano-banana-pro-edit`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `prompt` | string | Yes | — | — | The prompt for image editing. |
| `image_urls` | array | Yes | — | — | The URLs of the images to use for image-to-image generation or image editing. |
| `aspect_ratio` | string | No | `"1:1"` | auto,21:9,16:9,3:2,4:3,5:4,1:1,4:5,3:4,2:3,9:16 | The aspect ratio of the generated image. |
| `resolution` | string | No | `"1K"` | 1K,2K,4K | The resolution of the image to generate. |
| `output_format` | string | No | `"png"` | jpeg,png,webp | The format of the generated image. |
| `num_images` | integer | No | `"1"` | — | The number of images to generate. |
| `sync_mode` | boolean | No | `"False"` | — | If `True`, the media will be returned as a data URI and the output data won't be available in the request history. |
| `limit_generations` | boolean | No | `"false"` | — | Experimental parameter to limit the number of generations from each round of prompting to 1. Set to True to to disreg... |

---

#### Flux Vision Upscaler

**Slug:** `flux-vision-upscaler`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `image_url` | string | Yes | — | — | The URL of the image to upscale. |
| `upscale_factor` | number | No | `"2"` | — | The upscale factor (1-4x). |
| `seed` | string | No | — | — | The seed to use for the upscale. If not provided, a random seed will be used. |
| `creativity` | number | No | `"0.3"` | — | The creativity of the model. The higher the creativity, the more the model will deviate from the original. Refers to ... |
| `guidance` | number | No | `"1"` | — | CFG/guidance scale (0-20). Controls how closely the model follows the guidance. |
| `steps` | integer | No | `"20"` | — | Number of inference steps (4-50). |
| `enable_safety_checker` | boolean | No | `"True"` | — | Whether to enable the safety checker. |

---

#### Topaz | Image Upscale

**Slug:** `topaz-upscale-image`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `model` | string | No | `"Standard V2"` | Low Resolution V2,Standard V2,CGI,High Fidelity V2,Text Refine,Recovery,Redef... | Model to use for image enhancement. |
| `upscale_factor` | number | No | `"2"` | — | Factor to upscale the video by (e.g. 2.0 doubles width and height) |
| `crop_to_fill` | boolean | No | `"False"` | — | — |
| `image_url` | string | Yes | — | — | Url of the image to be upscaled |
| `output_format` | string | No | `"jpeg"` | jpeg,png | Output format of the upscaled image. |
| `subject_detection` | string | No | `"All"` | All,Foreground,Background | Subject detection mode for the image enhancement. |
| `face_enhancement` | boolean | No | `"True"` | — | Whether to apply face enhancement to the image. |
| `face_enhancement_creativity` | number | No | `"0"` | — | Creativity level for face enhancement. 0.0 means no creativity, 1.0 means maximum creativity. Ignored if face ehnance... |
| `face_enhancement_strength` | number | No | `"0.8"` | — | Strength of the face enhancement. 0.0 means no enhancement, 1.0 means maximum enhancement. Ignored if face ehnancemen... |

---

#### Qwen | Image Edit Plus

**Slug:** `qwen-image-edit-plus`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `prompt` | string | Yes | — | — | The prompt to generate the image with |
| `image_urls` | array | Yes | — | — | The URLs of the images to edit. |
| `num_inference_steps` | integer | No | `"50"` | — | The number of inference steps to perform. |
| `image_size` | string | No | `"square_hd"` | square_hd, square, portrait_4_3, portrait_16_9, landscape_4_3, landscape_16_9 | The size of the generated image. |
| `num_images` | integer | No | `"1"` | — | The number of images to generate. |
| `seed` | integer | No | — | — | The same seed and the same prompt given to the same version of the model will output the same image every time. |
| `guidance_scale` | number | No | `"4"` | — | The CFG (Classifier Free Guidance) scale is a measure of how close you want the model to stick to your prompt when lo... |
| `sync_mode` | boolean | No | `"False"` | — | If set to true, the function will wait for the image to be generated and uploaded before returning the response. This... |
| `enable_safety_checker` | boolean | No | `"True"` | — | If set to true, the safety checker will be enabled. |
| `output_format` | string | No | `"png"` | jpeg,png | The format of the generated image. |
| `negative_prompt` | string | No | ` ` | — | The negative prompt for the generation |
| `acceleration` | string | No | `"regular"` | none, regular | Acceleration level for image generation. Options: 'none', 'regular'. Higher acceleration increases speed. 'regular' b... |

---

#### Luma Photon | Reframe Image

**Slug:** `luma-photon-reframe-image`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `image_url` | string | Yes | — | — | URL of the input image to reframe |
| `aspect_ratio` | string | Yes | `"16:9"` | 1:1,16:9,9:16,4:3,3:4,21:9,9:21 | The aspect ratio of the reframed image |
| `prompt` | string | No | — | — | Optional prompt for reframing |
| `grid_position_x` | integer | No | — | — | X position of the grid for reframing |
| `grid_position_y` | integer | No | — | — | Y position of the grid for reframing |
| `x_end` | integer | No | — | — | End X coordinate for reframing |
| `x_start` | integer | No | — | — | Start X coordinate for reframing |
| `y_end` | integer | No | — | — | End Y coordinate for reframing |
| `y_start` | integer | No | — | — | Start Y coordinate for reframing |

---

#### Luma Photon | Flash | Reframe Image

**Slug:** `luma-photon-flash-reframe-image`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `image_url` | string | Yes | — | — | URL of the input image to reframe |
| `aspect_ratio` | string | Yes | `"16:9"` | 1:1,16:9,9:16,4:3,3:4,21:9,9:21 | The aspect ratio of the reframed image |
| `prompt` | string | No | — | — | Optional prompt for reframing |
| `grid_position_x` | integer | No | — | — | X position of the grid for reframing |
| `grid_position_y` | integer | No | — | — | Y position of the grid for reframing |
| `x_end` | integer | No | — | — | End X coordinate for reframing |
| `x_start` | integer | No | — | — | Start X coordinate for reframing |
| `y_end` | integer | No | — | — | End Y coordinate for reframing |
| `y_start` | integer | No | — | — | Start Y coordinate for reframing |

---

#### Flux Kontext Dev

**Slug:** `flux-kontext-dev`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `prompt` | string | Yes | — | — | The prompt to edit the image. |
| `image_url` | string | Yes | — | — | The URL of the image to edit. |
| `num_inference_steps` | integer | No | `"28"` | — | The number of inference steps to perform. |
| `seed` | string | No | — | — | The same seed and the same prompt given to the same version of the model will output the same image every time. |
| `guidance_scale` | number | No | `"2.5"` | — | The CFG (Classifier Free Guidance) scale is a measure of how close you want the model to stick to your prompt when lo... |
| `sync_mode` | boolean | No | `"False"` | — | If set to true, the function will wait for the image to be generated and uploaded before returning the response. This... |
| `num_images` | integer | No | `"1"` | — | The number of images to generate. |
| `enable_safety_checker` | boolean | No | `"True"` | — | If set to true, the safety checker will be enabled. |
| `output_format` | string | No | `"jpeg"` | jpeg,png | Output format |
| `acceleration` | string | No | `"none"` | none,regular,high | The speed of the generation. The higher the speed, the faster the generation. |
| `enhance_prompt` | boolean | No | `"False"` | — | Whether to enhance the prompt for better results. |
| `resolution_mode` | string | No | `"match_input"` | auto,match_input,1:1,16:9,21:9,3:2,2:3,4:5,5:4,3:4,4:3,9:16,9:21 | Determines how the output resolution is set for image editing. auto: The model selects an optimal resolution from a p... |

---

#### Wan | 2.5 | Preview | Image to Image

**Slug:** `wan-2-5-preview-image-to-image`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `prompt` | string | Yes | — | — | The text prompt describing how to edit the image. Max 2000 characters. |
| `image_urls` | array | Yes | — | — | URLs of images to edit. For single-image editing, provide 1 URL. For multi-reference generation, provide up to 2 URLs... |
| `negative_prompt` | string | No | — | — | Negative prompt to describe content to avoid. Max 500 characters. |
| `image_size` | string | No | `"square_hd"` | square_hd,square,portrait_4_3,portrait_16_9,landscape_4_3,landscape_16_9 | The size of the generated image. Width and height must be between 384 and 5000 pixels. |
| `num_images` | integer | No | `"1"` | — | Number of images to generate. Values from 1 to 4. |
| `seed` | integer | No | — | — | Random seed for reproducibility. If None, a random seed is chosen. |

---

#### Higgsfield AI Soul

**Slug:** `higgsfield-ai-soul`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `prompt` | string | Yes | — | — | — |
| `aspect_ratio` | string | Yes | — | 1152x2048,2048x1152,2048x1536,1536x2048,1344x2016,2016x1344,960x1696,1536x153... | — |
| `style_id` | string | No | — | {"b3c8075a-cb4c-42de-b8b3-7099dd2df672":{"title":"Creatures","image":"https:/... | — |
| `style_strength` | number | No | — | — | — |
| `quality` | string | No | `"720p"` | 720p,1080p | — |
| `seed` | integer | No | — | — | — |
| `custom_reference_id` | string | No | — | — | — |
| `image_url` | string | No | — | — | — |
| `custom_reference_strength` | number | No | — | — | — |
| `batch_size` | integer | No | `"1"` | 1,4 | — |

---

#### Qwen Image Edit

**Slug:** `qwen-ai-image-edit`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `prompt` | string | Yes | — | — | The prompt to generate the image with |
| `image_url` | string | Yes | — | — | The URL of the image to edit. |
| `num_inference_steps` | integer | No | `"30"` | — | The number of inference steps to perform. |
| `image_size` | string | No | — | square_hd,square,portrait_4_3,portrait_16_9,landscape_4_3,landscape_16_9 | The size of the generated image. |
| `seed` | integer | No | — | — | The same seed and the same prompt given to the same version of the model will output the same image every time. |
| `guidance_scale` | number | No | `"4"` | — | The CFG (Classifier Free Guidance) scale is a measure of how close you want the model to stick to your prompt when lo... |
| `sync_mode` | boolean | No | `"False"` | — | If set to true, the function will wait for the image to be generated and uploaded before returning the response. This... |
| `num_images` | integer | No | `"1"` | — | The number of images to generate. |
| `enable_safety_checker` | boolean | No | `"True"` | — | If set to true, the safety checker will be enabled. |
| `output_format` | string | No | `"png"` | jpeg,png | The format of the generated image. |
| `negative_prompt` | string | No | ` ` | — | The negative prompt for the generation |
| `acceleration` | string | No | `"regular"` | none,regular,high | Acceleration level for image generation. Options: 'none', 'regular'. Higher acceleration increases speed. 'regular' b... |

---

#### Tencent | Flux 1 | Srpo | Image to Image

**Slug:** `tencent-flux-1-srpo-image-to-image`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `image_url` | string | Yes | — | — | The URL of the image to generate an image from. |
| `prompt` | string | Yes | — | — | The prompt to generate an image from. |
| `num_inference_steps` | integer | No | `"40"` | — | The number of inference steps to perform. |
| `strength` | number | No | `"0.95"` | — | The strength of the initial image. Higher strength values are better for this model. |
| `seed` | string | No | — | — | The same seed and the same prompt given to the same version of the model will output the same image every time. |
| `guidance_scale` | number | No | `"4.5"` | — | The CFG (Classifier Free Guidance) scale is a measure of how close you want the model to stick to your prompt when lo... |
| `sync_mode` | boolean | No | `"False"` | — | If set to true, the function will wait for the image to be generated and uploaded before returning the response. This... |
| `num_images` | integer | No | `"1"` | — | The number of images to generate. |
| `enable_safety_checker` | boolean | No | `"True"` | — | If set to true, the safety checker will be enabled. |
| `output_format` | string | No | `"jpeg"` | jpeg,png | The format of the generated image. |
| `acceleration` | string | No | `"regular"` | none,regular,high | The speed of the generation. The higher the speed, the faster the generation. |

---

#### Seedream V4 | Edit

**Slug:** `seedream-v4-edit`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `prompt` | string | Yes | — | — | The text prompt used to edit the image |
| `image_size` | string | No | `"square_hd"` | square_hd,square,portrait_4_3,portrait_16_9,landscape_4_3,landscape_16_9,auto... | The size of the generated image. Width and height must be between 512 and 4096. |
| `num_images` | integer | No | `"1"` | — | Number of times to retry generation with the prompt. |
| `seed` | integer | No | — | — | Random seed to control the stochasticity of image generation. |
| `sync_mode` | boolean | No | `"False"` | — | If set to true, the function will wait for the image to be generated and uploaded before returning the response. This... |
| `image_urls` | array | Yes | — | — | List of URLs of input images for editing. |
| `enable_safety_checker` | boolean | No | `"true"` | — | If set to true, the safety checker will be enabled. |

---

#### Flux Krea | Image to Image

**Slug:** `flux-krea-image-to-image`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `image_url` | string | Yes | — | — | The URL of the image to generate an image from. |
| `strength` | number | No | `"0.95"` | — | The strength of the initial image. Higher strength values are better for this model. |
| `num_inference_steps` | integer | No | `"40"` | — | The number of inference steps to perform. |
| `prompt` | string | Yes | — | — | The prompt to generate an image from. |
| `seed` | string | No | — | — | The same seed and the same prompt given to the same version of the model will output the same image every time. |
| `guidance_scale` | number | No | `"4.5"` | — | The CFG (Classifier Free Guidance) scale is a measure of how close you want the model to stick to your prompt when lo... |
| `sync_mode` | boolean | No | `"False"` | — | If set to true, the function will wait for the image to be generated and uploaded before returning the response. This... |
| `num_images` | integer | No | `"1"` | — | The number of images to generate. |
| `enable_safety_checker` | boolean | No | `"True"` | — | If set to true, the safety checker will be enabled. |
| `output_format` | string | No | `"jpeg"` | jpeg,png | The format of the generated image. |
| `acceleration` | string | No | `"none"` | none,regular,high | The speed of the generation. The higher the speed, the faster the generation. |

---

#### Bria | Product Shot

**Slug:** `bria-product-shot`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `image_url` | string | Yes | — | — | The URL of the product shot to be placed in a lifestyle shot. If both image_url and image_file are provided, image_ur... |
| `scene_description` | string | No | — | — | Text description of the new scene or background for the provided product shot. Bria currently supports prompts in Eng... |
| `ref_image_url` | string | No | — | — | The URL of the reference image to be used for generating the new scene or background for the product shot. Use "" to ... |
| `optimize_description` | boolean | No | `"True"` | — | Whether to optimize the scene description |
| `num_results` | integer | No | `"1"` | — | The number of lifestyle product shots you would like to generate. You will get num_results x 10 results when placemen... |
| `fast` | boolean | No | `"True"` | — | Whether to use the fast model |
| `placement_type` | string | No | `"manual_placement"` | original, automatic, manual_placement, manual_padding | This parameter allows you to control the positioning of the product in the image. Choosing 'original' will preserve t... |
| `original_quality` | boolean | No | `"False"` | — | This flag is only relevant when placement_type=original. If true, the output image retains the original input image's... |
| `shot_size` | array | No | `"[1000, 1000]"` | — | The desired size of the final product shot. For optimal results, the total number of pixels should be around 1,000,00... |
| `manual_placement_selection` | string | No | `"bottom_center"` | upper_left,upper_right,bottom_left,bottom_right,right_center,left_center,uppe... | If you've selected placement_type=manual_placement, you should use this parameter to specify which placements/positio... |
| `padding_values` | string | No | — | — | The desired padding in pixels around the product, when using placement_type=manual_padding. The order of the values i... |
| `sync_mode` | boolean | No | `"False"` | — | If set to true, the function will wait for the image to be generated and uploaded before returning the response. This... |

---

#### Remove Background Enhance

**Slug:** `rembg-enhance`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `image` | string | No | — | — | Input image |

---

#### Ideogram | Character

**Slug:** `ideogram-character`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `prompt` | string | Yes | — | — | Text prompt for image generation |
| `rendering_speed` | string | No | `"Default"` | Default,Turbo,Quality | An enumeration. |
| `character_reference_image` | string | Yes | — | — | An image to use as a character reference. |
| `style_type` | string | No | `"Auto"` | Auto,Fiction,Realistic | An enumeration. |
| `aspect_ratio` | string | No | `"1:1"` | 1:3,3:1,1:2,2:1,9:16,16:9,10:16,16:10,2:3,3:2,3:4,4:3,4:5,5:4,1:1 | An enumeration. |
| `resolution` | string | No | `"None"` | None,512x1536,576x1408,576x1472,576x1536,640x1344,640x1408,640x1472,640x1536,... | An enumeration. |
| `magic_prompt_option` | string | No | `"Auto"` | Auto,On,Off | An enumeration. |
| `image` | string | No | — | — | An image file to use for inpainting. You must also use a mask. |
| `mask` | string | No | — | — | A black and white image. Black pixels are inpainted, white pixels are preserved. The mask will be resized to match th... |
| `seed` | integer | No | — | — | Random seed. Set for reproducible generation |

---

#### Post Proccessing | Parabolize

**Slug:** `post-processing-parabolize`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `image_url` | string | Yes | — | — | URL of image to process |
| `parabolize_coeff` | number | No | `"1"` | — | Parabolize coefficient |
| `vertex_x` | number | No | `"0.5"` | — | Vertex X position |
| `vertex_y` | number | No | `"0.5"` | — | Vertex Y position |

---

#### Post Proccessing | Color Correction

**Slug:** `post-processing-color-correction`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `image_url` | string | Yes | — | — | URL of image to process |
| `temperature` | number | No | `"0"` | — | Color temperature adjustment |
| `brightness` | number | No | `"0"` | — | Brightness adjustment |
| `contrast` | number | No | `"0"` | — | Contrast adjustment |
| `saturation` | number | No | `"0"` | — | Saturation adjustment |
| `gamma` | number | No | `"1"` | — | Gamma adjustment |

---

#### Nano Banana | Edit

**Slug:** `nano-banana-edit`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `prompt` | string | Yes | — | — | — |
| `image_urls` | array | Yes | — | — | — |
| `num_images` | integer | No | `"1"` | — | — |
| `aspect_ratio` | string | No | `"1:1"` | 21:9,1:1,4:3,3:2,2:3,5:4,4:5,3:4,16:9,9:16,auto | Aspect ratio for generated images. |
| `sync_mode` | boolean | No | — | — | If True, the media will be returned as a data URI and the output data won't be available in the request history. |
| `output_format` | string | No | `"jpeg"` | jpeg,png | Output format for the images |
| `limit_generations` | boolean | No | `"True"` | — | Experimental parameter to limit the number of generations from each round of prompting to 1. Set to True to to disreg... |

---

#### Luma Dream Machine | Reframe Image

**Slug:** `reframe-image`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `image` | string | Yes | — | — | The image to reframe |
| `aspect_ratio` | string | No | `"16:9"` | 1:1,3:4,4:3,9:16,16:9,9:21,21:9 | An enumeration. |
| `prompt` | string | No | — | — | A prompt to guide the reframing generation |
| `model` | string | No | `"photon-flash-1"` | photon-flash-1,photon-1 | An enumeration. |
| `grid_position_x` | integer | No | — | — | The x position of the input in the grid, in pixels. Controls horizontal positioning of the source within the target o... |
| `grid_position_y` | integer | No | — | — | The y position of the input in the grid, in pixels. Controls vertical positioning of the source within the target out... |
| `x_start` | integer | No | — | — | The x start of the crop bounds, in pixels. Defines the left boundary where your source will be placed in the output f... |
| `x_end` | integer | No | — | — | The x end of the crop bounds, in pixels. Defines the right boundary where your source will be placed in the output fr... |
| `y_start` | integer | No | — | — | The y start of the crop bounds, in pixels. Defines the top boundary where your source will be placed in the output fr... |
| `y_end` | integer | No | — | — | The y end of the crop bounds, in pixels. Defines the bottom boundary where your source will be placed in the output f... |
| `image_url` | string | No | — | — | URL of the image to reframe |

---

#### CCSR Upscaler

**Slug:** `ccsr`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `image_url` | string | Yes | — | — | — |
| `scale` | number | No | `"2"` | — | — |
| `tile_diffusion` | string | No | `"none"` | none,mix,gaussian | — |
| `tile_diffusion_size` | integer | No | `"1024"` | — | — |
| `tile_diffusion_stride` | integer | No | — | — | — |
| `tile_vae` | boolean | No | — | — | — |
| `tile_vae_decoder_size` | integer | No | `"226"` | — | — |
| `tile_vae_encoder_size` | integer | No | `"1024"` | — | — |
| `steps` | integer | No | `"50"` | — | Higher the number the better the quality and longer it will take to generate |
| `t_max` | number | No | `"0.6667"` | — | — |
| `t_min` | number | No | `"0.3333"` | — | — |
| `color_fix_type` | string | No | `"adain"` | none,wavelet,adain | — |
| `seed` | integer | No | — | — | — |

---

#### Hairstyle Changer

**Slug:** `change-haircut`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `input_image` | string | Yes | — | — | Image of the person's haircut you want to edit. Must be jpeg, png or webp. |
| `haircut` | string | No | `"No change"` | No change,Random,Straight,Wavy,Curly,Bob,Pixie Cut,Layered,Messy Bun,High Pon... | An enumeration. |
| `hair_color` | string | No | `"No change"` | No change,Random,Blonde,Brunette,Black,Dark Brown,Medium Brown,Light Brown,Au... | An enumeration. |
| `gender` | string | No | `"none"` | none,male,female | An enumeration. |
| `aspect_ratio` | string | No | `"1:1"` | 1:1,16:9,9:16,4:3,3:4,3:2,2:3,4:5,5:4,21:9,9:21,2:1,1:2 | An enumeration. |
| `seed` | integer | No | — | — | Random seed. Set for reproducible generation |
| `output_format` | string | No | `"png"` | jpg,png | An enumeration. |
| `safety_tolerance` | integer | No | `"2"` | — | Safety tolerance, 0 is most strict and 2 is most permissive. 2 is currently the maximum allowed. |

---

#### Product Shoot

**Slug:** `product-shoot`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `prompt` | string | Yes | — | — | — |
| `input_image_1` | string | Yes | — | — | First input image. Must be jpeg, png, gif, or webp. |
| `input_image_2` | string | Yes | — | — | Second input image. Must be jpeg, png, gif, or webp. |
| `aspect_ratio` | string | No | `"match_input_image"` | match_input_image,1:1,16:9,9:16,4:3,3:4,3:2,2:3,4:5,5:4,21:9,9:21,2:1,1:2 | — |

---

#### Flux Kontext | Max | Multi Image

**Slug:** `multi-image-kontext-max`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `prompt` | string | Yes | — | — | Text description of how to combine or transform the two input images |
| `input_image_1` | string | Yes | — | — | First input image. Must be jpeg, png, gif, or webp. |
| `input_image_2` | string | Yes | — | — | Second input image. Must be jpeg, png, gif, or webp. |
| `aspect_ratio` | string | No | `"match_input_image"` | match_input_image,1:1,16:9,9:16,4:3,3:4,3:2,2:3,4:5,5:4,21:9,9:21,2:1,1:2 | An enumeration. |
| `seed` | integer | No | — | — | Random seed. Set for reproducible generation |
| `output_format` | string | No | `"png"` | jpg,png | An enumeration. |
| `safety_tolerance` | integer | No | `"2"` | — | Safety tolerance, 0 is most strict and 2 is most permissive. 2 is currently the maximum allowed. |

---

#### Flux Kontext | Pro | Multi Image

**Slug:** `multi-image-kontext-pro`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `prompt` | string | Yes | — | — | Text description of how to combine or transform the two input images |
| `input_image_1` | string | Yes | — | — | First input image. Must be jpeg, png, gif, or webp. |
| `input_image_2` | string | Yes | — | — | Second input image. Must be jpeg, png, gif, or webp. |
| `aspect_ratio` | string | No | `"match_input_image"` | match_input_image,1:1,16:9,9:16,4:3,3:4,3:2,2:3,4:5,5:4,21:9,9:21,2:1,1:2 | An enumeration. |
| `seed` | integer | No | — | — | Random seed. Set for reproducible generation |
| `output_format` | string | No | `"png"` | jpg,png | An enumeration. |
| `safety_tolerance` | integer | No | `"2"` | — | Safety tolerance, 0 is most strict and 2 is most permissive. 2 is currently the maximum allowed. |

---

#### Flux Multi Image Kontext

**Slug:** `multi-image-kontext`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `prompt` | string | Yes | — | — | Text description of how to combine or transform the two input images |
| `input_image_1` | string | Yes | — | — | First input image. Must be jpeg, png, gif, or webp. |
| `input_image_2` | string | Yes | — | — | Second input image. Must be jpeg, png, gif, or webp. |
| `input_image_3` | string | No | — | — | — |
| `input_image_4` | string | No | — | — | — |
| `aspect_ratio` | string | No | `"match_input_image"` | match_input_image,1:1,16:9,9:16,4:3,3:4,3:2,2:3,4:5,5:4,21:9,9:21,2:1,1:2 | An enumeration. |
| `seed` | integer | No | — | — | Random seed. Set for reproducible generation |
| `safety_tolerance` | integer | No | `"6"` | — | — |

---

#### Flux.1 Kontext | Max

**Slug:** `flux-kontext-max`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `safety_tolerance` | integer | No | `"6"` | — | — |
| `prompt` | string | Yes | — | — | Text description of what you want to generate, or the instruction on how to edit the given image. |
| `input_image` | string | No | — | — | Image to use as reference. Must be jpeg, png, gif, or webp. |
| `aspect_ratio` | string | No | `"match_input_image"` | match_input_image,1:1,16:9,9:16,4:3,3:4,3:2,2:3,4:5,5:4,21:9,9:21,2:1,1:2 | An enumeration. |
| `seed` | integer | No | — | — | Random seed. Set for reproducible generation |

---

#### Flux.1 Kontext | Pro

**Slug:** `flux-kontext-pro`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `safety_tolerance` | integer | No | `"6"` | — | — |
| `prompt` | string | Yes | — | — | Text description of what you want to generate, or the instruction on how to edit the given image. |
| `input_image` | string | No | — | — | Image to use as reference. Must be jpeg, png, gif, or webp. |
| `aspect_ratio` | string | No | `"match_input_image"` | match_input_image,1:1,16:9,9:16,4:3,3:4,3:2,2:3,4:5,5:4,21:9,9:21,2:1,1:2 | An enumeration. |
| `seed` | integer | No | — | — | Random seed. Set for reproducible generation min:1 max:1000000000000000000 |

---

#### Eachlabs Image Upscaler | Pro | v1

**Slug:** `eachlabs-image-upscaler-pro-v1`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `image_url` | string | Yes | — | — | — |
| `upscale_factor` | integer | Yes | `"2"` | — | — |
| `output_format` | string | Yes | `"PNG"` | JPG,PNG,WEBP | — |

---

#### Eachlabs Background Remover v1

**Slug:** `eachlabs-bg-remover-v1`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `image_url` | string | Yes | — | — | — |

---

#### GPT-1 | Image Edit

**Slug:** `openai-image-edit`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `prompt` | string | Yes | — | — | — |
| `image_url_1` | string | Yes | — | — | — |
| `mask_url` | string | No | — | — | — |
| `image_url_2` | string | No | — | — | — |
| `image_url_3` | string | No | — | — | — |
| `number_of_images` | integer | No | `"1"` | — | — |
| `quality` | string | No | `"auto"` | auto,high,medium,low | — |
| `background` | string | No | `"auto"` | auto,transparent,opaque | — |
| `image_size` | string | No | `"auto"` | auto,1024x1024,1536x1024,1024x1536 | — |
| `image_url_4` | string | No | — | — | — |
| `image_url_5` | string | No | — | — | — |
| `image_url_6` | string | No | — | — | — |
| `image_url_7` | string | No | — | — | — |
| `image_url_8` | string | No | — | — | — |
| `image_url_9` | string | No | — | — | — |
| `image_url_10` | string | No | — | — | — |
| `image_url_11` | string | No | — | — | — |
| `image_url_12` | string | No | — | — | — |
| `image_url_13` | string | No | — | — | — |
| `image_url_14` | string | No | — | — | — |
| `image_url_15` | string | No | — | — | — |
| `image_url_16` | string | No | — | — | — |

---

#### Recraft Clarity Upscale

**Slug:** `recraft-clarity-upscale`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `image` | string | Yes | — | — | Image to upscale |

---

#### Eachlabs Face Swap

**Slug:** `each-faceswap-v1`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `source_image` | string | Yes | — | — | The image containing the face to be swapped. |
| `target_image_gif_or_video` | string | Yes | — | — | The image where the swapped face will be placed. |

---

#### Flux Depth Pro

**Slug:** `flux-depth-pro`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `prompt` | string | Yes | — | — | Text prompt for image generation |
| `control_image` | string | Yes | — | — | Image to use as control input. Must be jpeg, png, gif, or webp. |
| `seed` | integer | No | — | — | Random seed. Set for reproducible generation |
| `steps` | integer | No | `"50"` | — | Number of diffusion steps. Higher values yield finer details but increase processing time. |
| `prompt_upsampling` | boolean | No | — | — | Automatically modify the prompt for more creative generation |
| `guidance` | number | No | `"10"` | — | Controls the balance between adherence to the text as well as image prompt and image quality/diversity. Higher values... |
| `safety_tolerance` | integer | No | `"2"` | — | Safety tolerance, 1 is most strict and 6 is most permissive |
| `output_format` | string | No | `"jpg"` | jpg,png | An enumeration. |

---

#### Flux Depth Dev

**Slug:** `flux-depth-dev`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `prompt` | string | Yes | — | — | Prompt for generated image |
| `control_image` | string | Yes | — | — | Image used to control the generation. The depth map will be automatically generated. |
| `num_outputs` | integer | No | `"1"` | — | Number of outputs to generate |
| `num_inference_steps` | integer | No | `"28"` | — | Number of denoising steps. Recommended range is 28-50, and lower number of steps produce lower quality outputs, faster. |
| `guidance` | number | No | `"10"` | — | Guidance for generated image |
| `seed` | integer | No | — | — | Random seed. Set for reproducible generation |
| `output_format` | string | No | `"webp"` | webp,jpg,png | An enumeration. |
| `output_quality` | integer | No | `"80"` | — | Quality when saving the output images, from 0 to 100. 100 is best quality, 0 is lowest quality. Not relevant for .png... |
| `disable_safety_checker` | boolean | No | — | — | Disable safety checker for generated images. |
| `megapixels` | string | No | `"1"` | 1,0.25 | An enumeration. |

---

#### Flux Canny Pro

**Slug:** `flux-canny-pro`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `prompt` | string | Yes | — | — | Text prompt for image generation |
| `control_image` | string | Yes | — | — | Image to use as control input. Must be jpeg, png, or webp. |
| `seed` | integer | No | — | — | Random seed. Set for reproducible generation |
| `steps` | integer | No | `"50"` | — | Number of diffusion steps. Higher values yield finer details but increase processing time. |
| `prompt_upsampling` | boolean | No | — | — | Automatically modify the prompt for more creative generation |
| `guidance` | number | No | `"30"` | — | Controls the balance between adherence to the text as well as image prompt and image quality/diversity. Higher values... |
| `safety_tolerance` | integer | No | `"2"` | — | Safety tolerance, 1 is most strict and 6 is most permissive |
| `output_format` | string | No | `"jpg"` | jpg,png | An enumeration. |

---

#### Flux Redux Dev

**Slug:** `flux-redux-dev`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `redux_image` | string | Yes | — | — | Input image to condition your output on. This replaces prompt for FLUX.1 Redux models |
| `aspect_ratio` | string | No | `"1:1"` | 1:1,16:9,21:9,3:2,2:3,4:5,5:4,3:4,4:3,9:16,9:21 | An enumeration. |
| `num_outputs` | integer | No | `"1"` | — | Number of outputs to generate |
| `num_inference_steps` | integer | No | `"28"` | — | Number of denoising steps. Recommended range is 28-50 |
| `guidance` | number | No | `"3"` | — | Guidance for generated image |
| `seed` | integer | No | — | — | Random seed. Set for reproducible generation |
| `output_format` | string | No | `"webp"` | webp,jpg,png | An enumeration. |
| `output_quality` | integer | No | `"80"` | — | Quality when saving the output images, from 0 to 100. 100 is best quality, 0 is lowest quality. Not relevant for .png... |
| `disable_safety_checker` | boolean | No | — | — | Disable safety checker for generated images. |
| `megapixels` | string | No | `"1"` | 1,0.25 | An enumeration. |

---

#### Flux Fill Pro

**Slug:** `flux-fill-pro`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `prompt` | string | Yes | — | — | Text prompt for image generation |
| `image` | string | Yes | — | — | The image to inpaint. Can contain an alpha mask. |
| `mask` | string | Yes | — | — | A black-and-white image that describes the part of the image to inpaint. Black areas will be preserved while white ar... |
| `seed` | integer | No | — | — | Random seed. Set for reproducible generation |
| `steps` | integer | No | `"50"` | — | Number of diffusion steps. Higher values yield finer details but increase processing time. |
| `prompt_upsampling` | boolean | No | — | — | Automatically modify the prompt for more creative generation |
| `guidance` | number | No | `"3"` | — | Controls the balance between adherence to the text prompt and image quality/diversity. Higher values make the output ... |
| `safety_tolerance` | integer | No | `"2"` | — | Safety tolerance, 1 is most strict and 6 is most permissive |
| `output_format` | string | No | `"jpg"` | jpg,png | An enumeration. |

---

#### SDXL Controlnet

**Slug:** `sdxl-controlnet`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `image` | string | Yes | — | — | Input image for img2img or inpaint mode |
| `prompt` | string | Yes | `"aerial view, a futuristic research complex in a bright foggy jungle, hard lighting"` | — | Input prompt |
| `negative_prompt` | string | No | `"low quality, bad quality, sketches"` | — | Input Negative Prompt |
| `num_inference_steps` | integer | No | `"50"` | — | Number of denoising steps |
| `condition_scale` | number | No | `"0.5"` | — | controlnet conditioning scale for generalization |
| `seed` | integer | No | `"0"` | — | Random seed. Set to 0 to randomize the seed |

---

#### Illusion Diffusion

**Slug:** `illusion-diffusion-hq`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `prompt` | string | Yes | — | — | The prompt to guide QR Code generation. |
| `qr_code_content` | string | No | — | — | The website/content your QR Code will point to. |
| `negative_prompt` | string | No | `"ugly, disfigured, low quality, blurry, nsfw"` | — | The negative prompt to guide image generation. |
| `num_inference_steps` | integer | No | `"40"` | — | Number of diffusion steps |
| `guidance_scale` | number | No | `"7.5"` | — | Scale for classifier-free guidance |
| `seed` | integer | No | `"-1"` | — | Seed |
| `width` | integer | No | `"768"` | — | Width out the output image |
| `height` | integer | No | `"768"` | — | Height out the output image |
| `num_outputs` | integer | No | `"1"` | — | Number of outputs |
| `image` | string | No | — | — | Input image. If none is provided, a QR code will be generated |
| `controlnet_conditioning_scale` | number | No | `"1"` | — | The outputs of the controlnet are multiplied by `controlnet_conditioning_scale` before they are added to the residual... |
| `border` | integer | No | `"1"` | — | QR code border size |
| `qrcode_background` | string | No | `"gray"` | gray,white | An enumeration. |

---

#### Realisitic Vision V3 Inpainting

**Slug:** `realisitic-vision-v3-inpainting`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `image` | string | Yes | — | — | Input image |
| `prompt` | string | No | `"RAW photo, a portrait photo of Katie Read in casual clothes, natural skin, 8k uhd, high quality, film grain, Fujifilm XT3"` | — | — |
| `mask` | string | Yes | — | — | Mask image |
| `negative_prompt` | string | No | `"(deformed iris, deformed pupils, semi-realistic, cgi, 3d, render, sketch, cartoon, drawing, anime:1.4), text, close up, cropped, out of frame, worst quality, low quality, jpeg artifacts, ugly, duplicate, morbid, mutilated, extra fingers, mutated hands, poorly drawn hands, poorly drawn face, mutation, deformed, blurry, dehydrated, bad anatomy, bad proportions, extra limbs, cloned face, disfigured, gross proportions, malformed limbs, missing arms, missing legs, extra arms, extra legs, fused fingers, too many fingers, long neck"` | — | — |
| `strength` | number | No | `"0.8"` | — | strength/weight |
| `steps` | integer | No | `"20"` | — | num_inference_steps |
| `num_outputs` | integer | No | `"1"` | — | Number of images to create |
| `guaidance_scale` | number | No | `"7.5"` | — | Higher guidance scale encourages to generate images that are closely linked to the text prompt |

---

#### Real Esrgan - Face Enhancer

**Slug:** `real-esrgan`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `image` | string | Yes | — | — | Input image |
| `scale` | number | No | `"4"` | — | Factor to scale image by |
| `face_enhance` | boolean | No | — | — | Run GFPGAN face enhancement along with upscaling |

---

#### Face Swap

**Slug:** `face-swap-new`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `input_image` | string | Yes | — | — | Target image |
| `swap_image` | string | Yes | — | — | Swap image |

---

#### IDM VTON

**Slug:** `idm-vton`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `garm_img` | string | Yes | `"https://storage.googleapis.com/magicpoint/inputs/clothes-change-input-2.webp"` | — | Garment, should match the category, can be a product image or even a photo of someone |
| `garment_des` | string | No | — | — | Description of garment e.g. Short Sleeve Round Neck T-shirt |
| `human_img` | string | Yes | — | — | Model, if this is not 3:4 check crop |
| `mask_img` | string | No | — | — | Mask image, optional (but faster) |
| `category` | string | No | `"upper_body"` | upper_body,lover_body,dresses | An enumeration. |
| `crop` | boolean | No | `"true"` | — | A 'crop' is a trimming technique where unwanted outer areas of an image are removed, focusing on the most important p... |
| `force_dc` | boolean | No | — | — | Use the DressCode version of IDM-VTON (this is default false, except if category=dresses) |
| `mask_only` | boolean | No | — | — | Return only the mask |
| `steps` | integer | No | `"30"` | — | — |
| `seed` | integer | No | `"42"` | — | — |

---

#### Editing Image Background

**Slug:** `realistic-background`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `image` | string | Yes | — | — | Image to replace background |
| `prompt` | string | No | `"RAW photo, 8k uhd, dslr, soft lighting, high quality, film grain, Fujifilm XT3"` | — | prompt en |
| `negative_prompt` | string | No | `"(deformed iris, deformed pupils, semi-realistic, cgi, 3d, render, sketch, cartoon, drawing, anime, mutated hands and fingers:1.4), (deformed, distorted, disfigured:1.3), poorly drawn, bad anatomy, wrong anatomy, extra limb, missing limb, floating limbs, disconnected limbs, mutation, mutated, ugly, disgusting, amputation"` | — | negative prompt |
| `sampler_name` | string | No | `"DPM++ SDE Karras"` | DPM++ 2M,DPM++ SDE,DPM++ 2M SDE,DPM++ 2M SDE Heun,DPM++ 2S a,DPM++ 3M SDE,Eul... | An enumeration. |
| `steps` | integer | No | `"20"` | — | steps |
| `cfg_scale` | integer | No | `"7"` | — | CFG scale, or classifier-free guidance scale, adjusts the strength of the guidance given to the model to generate hig... |
| `denoising_strength` | number | No | `"0.75"` | — | denoising strength |
| `max_width` | integer | No | `"1024"` | — | max width |
| `max_height` | integer | No | `"1024"` | — | max height |
| `only_masked_padding_pixels` | integer | No | `"4"` | — | only masked padding,pixels |
| `seed` | integer | No | `"1"` | — | seed |

---

#### SDXL Ad Inpaint

**Slug:** `sdxl-ad-inpaint`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `image` | string | Yes | — | — | An image can be used as input to influence or guide the model's output alongside text descriptions. |
| `product_fill` | string | No | `"Original"` | Original,80,70,60,50,40,30,20 | Product fill is about populating a product with relevant information or features based on AI input. |
| `prompt` | string | Yes | — | — | A prompt is the initial text or instruction given to the model to start generating a response. |
| `negative_prompt` | string | No | `"low quality, out of frame, illustration, 3d, sepia, painting, cartoons, sketch, watermark, text, Logo, advertisement"` | — | Negative prompts are used to specify what the AI should avoid including when generating text or images. |
| `img_size` | string | No | `"1024, 1024"` | [,',5,1,2,,, ,2,0,4,8,',,, ,',5,1,2,,, ,1,9,8,4,',,, ,',5,1,2,,, ,1,9,2,0,',,... | Image size determines the dimensions of the resulting generated images. |
| `scheduler` | string | No | `"K_EULER"` | DDIM,DPMSolverMultistep,HeunDiscrete,KarrasDPM,K_EULER_ANCESTRAL,K_EULER,PNDM | A scheduler manages the sequence and timing of tasks or steps in the model's processing. |
| `num_inference_steps` | integer | No | `"40"` | — | The number of inference steps refers to how many steps the model takes to generate a result, affecting quality and co... |
| `guidance_scale` | number | No | `"7.5"` | — | Guidance scale sets the influence of guidance on the AI's generation process to steer the output towards desired crit... |
| `condition_scale` | number | No | `"0.9"` | — | Condition scale adjusts the strength of conditions applied to the model's output to better match specific requirements. |
| `num_refine_steps` | integer | No | `"10"` | — | The number of refine steps represents additional passes the model makes to improve the result. |
| `apply_img` | boolean | No | `"True"` | — | Apply img refers to the process of using an image as part of the input to guide or influence the model's output. |
| `seed` | integer | No | — | — | A seed is a starting point for random number generation, ensuring repeatability of the AI's output if the same seed i... |

---

#### GFPGAN

**Slug:** `gfpgan`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `img` | string | Yes | `"https://storage.googleapis.com/magicpoint/inputs/photo-enhancer-input.jpeg"` | — | Input |
| `version` | string | No | `"v1.4"` | v1.2,v1.3,v1.4,RestoreFormer | The version usually refers to the specific release or iteration of the GFPGAN model, indicating updates or improvemen... |
| `scale` | number | No | `"2"` | — | Rescaling factor |

---

#### Rembg - Remove Background

**Slug:** `rembg`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `image` | string | Yes | — | — | The software is licensed under the Apache License 2.0, which allows users to freely use, distribute, and modify the s... |

---

#### Instant ID - Anime Generator

**Slug:** `instant-id-ip-adapter`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `image` | string | Yes | — | — | An image of a person to be converted |
| `style` | string | No | `"3D"` | 3D,Emoji,Video game,Pixels,Clay,Toy | An enumeration. |
| `prompt` | string | No | `"a person"` | — | Text prompt for image generation |
| `negative_prompt` | string | No | — | — | Things you do not want in the image |
| `denoising_strength` | number | No | `"0.65"` | — | How much of the original image to keep. 1 is the complete destruction of the original image, 0 is the original image |
| `prompt_strength` | number | No | `"4.5"` | — | Strength of the prompt. This is the CFG scale, higher numbers lead to stronger prompt, lower numbers will keep more o... |
| `control_depth_strength` | number | No | `"0.8"` | — | Strength of depth controlnet. The bigger this is, the more controlnet affects the output. |
| `instant_id_strength` | number | No | `"1"` | — | How strong the InstantID will be. |
| `seed` | integer | No | — | — | Fix the random seed for reproducibility |
| `custom_lora_url` | string | No | — | — | — |
| `lora_scale` | number | No | `"1"` | — | How strong the LoRA will be |

---

#### Instant ID Generate Avatar

**Slug:** `instant-id`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `image` | string | Yes | — | — | Input face image |
| `pose_image` | string | No | — | — | (Optional) reference pose image |
| `prompt` | string | No | `"a person"` | — | Input prompt |
| `negative_prompt` | string | No | — | — | Input Negative Prompt |
| `num_inference_steps` | integer | No | `"4"` | — | Number of denoising steps |
| `sdxl_weights` | string | No | `"stable-diffusion-xl-base-1.0"` | stable-diffusion-xl-base-1.0,juggernaut-xl-v8,afrodite-xl-v2,albedobase-xl-20... | An enumeration. |
| `width` | integer | No | `"640"` | — | Width of output image |
| `height` | integer | No | `"640"` | — | Height of output image |
| `scheduler` | string | No | `"EulerDiscreteScheduler"` | DEISMultistepScheduler,HeunDiscreteScheduler,EulerDiscreteScheduler,DPMSolver... | An enumeration. |
| `guidance_scale` | number | No | `"7.5"` | — | Scale for classifier-free guidance |
| `ip_adapter_scale` | number | No | `"0.8"` | — | Scale for image adapter strength (for detail) |
| `controlnet_conditioning_scale` | number | No | `"0.8"` | — | Scale for IdentityNet strength (for fidelity) |
| `enable_pose_controlnet` | boolean | No | `"True"` | — | Enable Openpose ControlNet, overrides strength if set to false |
| `pose_strength` | number | No | `"0.4"` | — | Openpose ControlNet strength, effective only if `enable_pose_controlnet` is true |
| `enable_canny_controlnet` | boolean | No | — | — | Activates a specific control mechanism that uses edge detection to guide image generation. |
| `canny_strength` | number | No | `"0.3"` | — | Canny ControlNet strength, effective only if `enable_canny_controlnet` is true |
| `enable_depth_controlnet` | boolean | No | — | — | Enable Depth ControlNet, overrides strength if set to false |
| `depth_strength` | number | No | `"0.5"` | — | Depth ControlNet strength, effective only if `enable_depth_controlnet` is true |
| `enable_lcm` | boolean | No | — | — | Enable Fast Inference with LCM (Latent Consistency Models) - speeds up inference steps, trade-off is the quality of t... |
| `lcm_num_inference_steps` | integer | No | `"5"` | — | Only used when `enable_lcm` is set to True, Number of denoising steps when using LCM |
| `lcm_guidance_scale` | number | No | `"1.5"` | — | Only used when `enable_lcm` is set to True, Scale for classifier-free guidance when using LCM |
| `enhance_nonface_region` | boolean | No | `"True"` | — | Enhance non-face region |
| `seed` | integer | No | — | — | Random seed. Leave blank to randomize the seed |
| `disable_safety_checker` | boolean | No | — | — | Disable safety checker for generated images |

---

### Image To 3D

---

#### Hunyuan 3D V2.1

**Slug:** `hunyuan-3d-v2-1`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `input_image_url` | string | Yes | — | — | URL of image to use while generating the 3D model. |
| `seed` | integer | No | — | — | The same seed and the same prompt given to the same version of the model will output the same image every time. |
| `num_inference_steps` | integer | No | `"50"` | — | Number of inference steps to perform. |
| `guidance_scale` | number | No | `"7.5"` | — | Guidance scale for the model. |
| `octree_resolution` | integer | No | `"256"` | — | Octree resolution for the model. |
| `textured_mesh` | boolean | No | `"false"` | — | If set true, textured mesh will be generated and the price charged would be 3 times that of white mesh. |

---

#### Hunyuan 3D V2

**Slug:** `hunyuan-3d-v2`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `input_image_url` | string | Yes | — | — | URL of image to use while generating the 3D model. |
| `seed` | integer | No | — | — | The same seed and the same prompt given to the same version of the model will output the same image every time. |
| `num_inference_steps` | integer | No | `"50"` | — | Number of inference steps to perform |
| `guidance_scale` | number | No | `"7.5"` | — | Guidance scale for the model. |
| `octree_resolution` | integer | No | `"256"` | — | — |
| `textured_mesh` | boolean | No | `"false"` | — | If set true, textured mesh will be generated and the price charged would be 3 times that of white mesh. |

---

### Image To Text

---

#### Gemini | 2.0 | Flash Lite

**Slug:** `gemini-2-0-flash-lite`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `image_urls` | array | Yes | — | — | — |
| `prompt` | string | Yes | — | — | — |

---

#### NSFW Image Detection

**Slug:** `nsfw-image-detection`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `image` | string | Yes | — | — | Input image |

---
