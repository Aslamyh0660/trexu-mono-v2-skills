# External skill bundle · greg-prospyr/thumbcraft-skills

| | |
|---|---|
| Source | https://github.com/greg-prospyr/thumbcraft-skills (branch `main`) |
| Licence | MIT |
| Copyright | Copyright (c) 2025 Thumbcraft |
| Fetched | 2026-12-26 (shallow clone) |
| Pipeline step | Thumbnail |
| Mode | vendored text, unmodified, under the licence above |

> **Precedence:** `STYLE_MONO_V2.md`, `TASTE.md`, `CHANNEL.md` and Hossein's rules always override anything below. Use this for technique, process, QA and code — never to change the look (strictly 2D paper/ink, ONE accent, no 3D/shaders/glow, Persian RTL, voice-first audio, real licensed music only, thumbnail §0.6).

## Contents

- `thumbnail-creator` — https://github.com/greg-prospyr/thumbcraft-skills/tree/main/thumbnail-creator


---

## SKILL `thumbnail-creator`
Source: https://github.com/greg-prospyr/thumbcraft-skills/blob/main/thumbnail-creator/SKILL.md

---
name: thumbnail-creator
description: Generate AI-powered YouTube thumbnails, analyze videos for thumbnail ideas, manage styles/faces/brands, and create SEO-optimized titles and descriptions. Use when users want to create thumbnails, need thumbnail ideas for a video, want to clone a thumbnail style, or need YouTube SEO content.
triggers:
  - thumbnail
  - youtube thumbnail
  - create thumbnail
  - generate thumbnail
  - video thumbnail
  - thumbnail ideas
  - analyze video
  - thumbnail style
  - SEO titles
  - video description
  - click-worthy
---

### Thumbnail Creator

Generate professional YouTube thumbnails using AI. This skill connects to the Thumbnail Creator API to create thumbnails, analyze videos, manage creative assets, and generate SEO content.

#### Setup

Before using this skill, ensure you have:
1. A Thumbnail Creator account at https://app.thumbcraft.io
2. An API key from Settings → Developers → API Keys

##### MCP Configuration (Recommended)

Add to your Claude Desktop config (`~/Library/Application Support/Claude/claude_desktop_config.json` on macOS):

```json
{
  "mcpServers": {
    "thumbnail-creator": {
      "url": "https://app.thumbcraft.io/api/mcp",
      "headers": {
        "Authorization": "Bearer YOUR_API_KEY"
      }
    }
  }
}
```

##### REST API

Base URL: `https://app.thumbcraft.io/api/v1`

All requests require the header:
```
Authorization: Bearer YOUR_API_KEY
```

#### Available Tools

##### Thumbnail Generation

###### `generate_thumbnail`
Create a thumbnail from a text description.

**Parameters:**
- `prompt` (required): Detailed description of the thumbnail
- `youtube_url` (optional): YouTube URL for context
- `style_id` (optional): Apply a saved style
- `face_ids` (optional): Array of face IDs to include
- `brand_id` (optional): Brand ID for colors/logo
- `aspect_ratio` (optional): "16:9" (default) or "9:16"

**Best practices for prompts:**
- Be specific about composition, colors, and emotions
- Mention text overlays explicitly if needed
- Describe the main subject's expression and pose
- Include background details

**Example:**
```
Generate a thumbnail with a surprised man looking at a giant golden trophy.
Bold yellow text says "I WON". Dark gradient background with sparkles.
Photorealistic style, dramatic lighting.
```

###### `analyze_video`
Analyze a YouTube video and get 5 thumbnail concepts with prompts.

**Parameters:**
- `youtube_url` (required): Full YouTube URL

**Returns:** Video summary and 5 thumbnail concepts with:
- Title and description
- Ready-to-use generation prompt
- Emotional hook explanation

##### Asset Management

###### `list_faces`
Get uploaded face models for personalized thumbnails.

**Parameters:**
- `active_only` (optional): Only return trained faces

###### `create_face`
Create a new face from an image URL. Requires training before use.

**Parameters:**
- `name` (required): Display name
- `image_url` (required): Clear face photo URL

###### `list_styles`
Get saved thumbnail styles to apply to generations.

###### `list_brands`
Get brand assets (logos, colors) for consistent branding.

###### `list_thumbnails`
Get recent generated thumbnails.

**Parameters:**
- `limit` (optional): Number to return (default: 10)

##### SEO Tools

###### `generate_seo_titles`
Generate 10 SEO-optimized video titles from a YouTube URL.

**Parameters:**
- `youtube_url` (required): YouTube video URL

**Returns:** 10 titles with style labels:
- Search-Driven (keyword-focused)
- Curiosity/Viral (click-driving)
- Authority/Expertise (trust-building)
- Emotional/Story (connection)
- Contrarian/Controversial (attention-grabbing)

###### `generate_seo_description`
Generate a complete video description.

**Parameters:**
- `youtube_url` (required): YouTube video URL

**Returns structured description with:**
- Hook (2 engaging sentences)
- About This Video (150-200 word summary)
- Key Takeaways (3-5 bullet points)
- Timestamps/Chapters (6-10 sections)
- Notable Quotes (1-2)
- SEO Hashtags (3-5)

###### `get_credits`
Check remaining credit balance.

#### Workflows

##### Generate Thumbnail from YouTube Video

1. Call `analyze_video` with the YouTube URL
2. Present the 5 concepts to the user
3. Let user pick a concept or provide feedback
4. Call `generate_thumbnail` with the chosen concept's prompt
5. Optionally apply a style or include faces

##### Create Thumbnails with Consistent Style

1. Call `list_styles` to show available styles
2. Let user pick a style or describe a new one
3. Call `generate_thumbnail` with `style_id` parameter

##### Full YouTube Optimization

1. Call `analyze_video` for thumbnail concepts
2. Generate thumbnail with `generate_thumbnail`
3. Call `generate_seo_titles` for title options
4. Call `generate_seo_description` for the description
5. Present complete package: thumbnail + title + description

#### Tips for Best Results

##### Thumbnail Prompts
- **Be specific**: "A woman with wide eyes and open mouth" > "surprised person"
- **Describe lighting**: "dramatic side lighting", "soft natural light"
- **Mention style**: "photorealistic", "3D rendered", "illustrated"
- **Include text carefully**: Specify exact text, font style, and placement
- **Consider contrast**: High contrast between subject and background

##### Using Faces
- Faces must be trained before use (check `trainingStatus`)
- Use `face_ids` array to include multiple people
- The AI will match the face to the described expression

##### Using Styles
- Styles capture visual aesthetics from reference images
- Great for maintaining channel consistency
- Combine with custom prompts for unique results

#### Error Handling

Common errors:
- `401 Unauthorized`: Check API key
- `402 Payment Required`: Out of credits
- `429 Too Many Requests`: Rate limited, wait and retry
- `Invalid YouTube URL`: Ensure full URL format

#### Credits

Operations that consume credits:
- `generate_thumbnail`: 1 credit
- All other operations: Free

Check balance with `get_credits` before generating.

### reference `thumbnail-creator/references/prompt-examples.md`
Source: https://github.com/greg-prospyr/thumbcraft-skills/blob/main/thumbnail-creator/references/prompt-examples.md

### Thumbnail Prompt Examples

#### High-Performing Prompt Patterns

##### Reaction/Emotion Thumbnails
```
A [person description] with [extreme emotion] expression, [specific pose].
[Background description]. [Text overlay with exact words].
[Style: photorealistic/illustrated]. [Lighting description].
```

**Example:**
```
A young man with shocked wide eyes and jaw dropped, hands on cheeks.
Blurred city background with golden light. Bold white text "NO WAY"
in top right corner. Photorealistic, cinematic lighting with lens flare.
```

##### Before/After Thumbnails
```
Split image: left side shows [before state], right side shows [after state].
Clear dividing line with [arrow/text]. [Subject consistent across both].
High contrast, clean composition.
```

**Example:**
```
Split thumbnail: left side shows messy cluttered desk with stressed person,
right side shows minimalist organized workspace with same person smiling.
Red arrow pointing right between them. Text "30 DAYS" at bottom.
Clean, bright lighting on both sides.
```

##### Tutorial/How-To Thumbnails
```
[Main subject/product] in center, [person pointing or gesturing at it].
[Step numbers or key benefit as text]. Clean background with [brand colors].
Professional, educational feel.
```

**Example:**
```
MacBook Pro displaying code editor in center, confident developer
pointing at screen with smile. Text "5 TRICKS" in bold red at top.
Clean white studio background, soft professional lighting.
```

##### Listicle/Number Thumbnails
```
Large bold number [X] as focal point, surrounded by [related imagery].
[Subject reacting to or presenting the content]. Vibrant colors,
high energy composition.
```

**Example:**
```
Giant "10" in 3D metallic gold, floating above pile of money.
Excited person in corner with pointing gesture. Dark gradient
background with money flying. Vegas-style lighting.
```

##### Controversy/Drama Thumbnails
```
Two opposing [people/things] facing each other with [tension].
Versus or conflict imagery. [Dramatic text]. High contrast,
dramatic lighting, cinematic feel.
```

**Example:**
```
Two tech CEOs facing each other in profile, tense expressions.
Lightning bolt between them. Text "THE FIGHT" in bold red.
Dark stormy background, dramatic rim lighting on faces.
```

##### Transformation/Results Thumbnails
```
[End result/achievement] prominently displayed. Person showing
[pride/excitement]. [Metric or proof] as text overlay.
Aspirational, motivating mood.
```

**Example:**
```
Fit person flexing in mirror with confident smile, before photo
small in corner showing overweight. Text "$0 GYM" in bold.
Gym background, motivational lighting.
```

#### Style Modifiers

##### Photorealistic
- "photorealistic, 8k quality, professional photography"
- "DSLR photo, shallow depth of field, bokeh"
- "studio lighting, commercial photography style"

##### Illustrated/Artistic
- "digital illustration, vibrant colors, cartoon style"
- "3D rendered, Pixar-style, playful aesthetic"
- "anime style, dynamic pose, colorful"

##### Cinematic
- "cinematic, movie poster style, dramatic"
- "film grain, anamorphic lens, Hollywood quality"
- "epic scale, theatrical lighting"

##### Clean/Minimal
- "clean composition, minimal design, modern"
- "flat design, bold colors, simple background"
- "whitespace, professional, corporate"

#### Text Overlay Best Practices

##### Effective Text Placement
- Top third: Works well for main hooks
- Bottom third: Good for context/numbers
- Corners: Ideal for secondary info
- Center: Only for single powerful word/number

##### Text Styling
```
Bold [color] text saying "[exact words]" in [position].
[Font style] with [effect: shadow/outline/glow].
```

**Examples:**
```
Bold yellow text saying "WATCH THIS" in top left corner,
thick black outline for readability.
```

```
Large red "WARNING" centered, white glow effect,
slightly tilted for urgency.
```

#### Common Mistakes to Avoid

1. **Too much text** - Keep to 3-5 words maximum
2. **Low contrast** - Text must pop against background
3. **Cluttered composition** - One clear focal point
4. **Generic expressions** - Exaggerate emotions
5. **Boring backgrounds** - Add depth and interest
6. **Tiny faces** - Faces should be at least 1/3 of thumbnail

### reference `thumbnail-creator/references/rest-api.md`
Source: https://github.com/greg-prospyr/thumbcraft-skills/blob/main/thumbnail-creator/references/rest-api.md

### REST API Reference

Use these endpoints if MCP is not available.

#### Base URL
```
https://app.thumbcraft.io/api/v1
```

#### Authentication
All requests require:
```
Authorization: Bearer YOUR_API_KEY
```

#### Endpoints

##### Generate Thumbnail
```http
POST /thumbnails
Content-Type: application/json

{
  "prompt": "A surprised man looking at camera...",
  "styleId": "style_xxx",
  "brandId": "brand_xxx",
  "faceIds": ["face_xxx"],
  "aspectRatio": "16:9"
}
```

**Response:**
```json
{
  "success": true,
  "thumbnail": {
    "id": "thumb_xxx",
    "pngUrl": "https://...",
    "webpUrl": "https://..."
  }
}
```

##### Analyze Video
```http
POST /videos/analyze
Content-Type: application/json

{
  "youtubeUrl": "https://youtube.com/watch?v=..."
}
```

**Response:**
```json
{
  "success": true,
  "videoTitle": "Original Video Title",
  "videoSummary": "Brief summary...",
  "thumbnailConcepts": [
    {
      "id": "concept_1",
      "title": "Concept Name",
      "description": "Why this works",
      "prompt": "Ready-to-use prompt...",
      "emotionalHook": "The psychology behind it"
    }
  ]
}
```

##### List Styles
```http
GET /styles
```

##### List Faces
```http
GET /faces?activeOnly=true
```

##### List Brands
```http
GET /brands
```

##### Generate SEO Titles
```http
POST /seo/titles
Content-Type: application/json

{
  "youtubeUrl": "https://youtube.com/watch?v=..."
}
```

##### Generate SEO Description
```http
POST /seo/description
Content-Type: application/json

{
  "youtubeUrl": "https://youtube.com/watch?v=..."
}
```

##### Get Credits
```http
GET /credits
```

**Response:**
```json
{
  "tier": "creator",
  "credits": {
    "total": 150,
    "purchased": 50,
    "subscription": 100
  },
  "canGenerate": true
}
```

#### Rate Limits

| Tier | Requests/Minute |
|------|-----------------|
| Free | 20 |
| Starter | 60 |
| Creator | 120 |
| Agency | 300 |

Rate limit headers in responses:
- `X-RateLimit-Limit`
- `X-RateLimit-Remaining`
- `X-RateLimit-Reset`

#### Error Responses

```json
{
  "error": "Error message",
  "code": "ERROR_CODE"
}
```

| Status | Meaning |
|--------|---------|
| 400 | Bad request / Invalid parameters |
| 401 | Missing or invalid API key |
| 402 | Insufficient credits |
| 404 | Resource not found |
| 429 | Rate limit exceeded |
| 500 | Server error |
