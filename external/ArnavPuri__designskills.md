# External skill bundle · ArnavPuri/designskills

| | |
|---|---|
| Source | https://github.com/ArnavPuri/designskills (branch `main`) |
| Licence | MIT |
| Copyright | Copyright (c) 2026 Arnav Puri |
| Fetched | 2026-12-26 (shallow clone) |
| Pipeline step | Thumbnail + design QA (thumbnail, type, colour, layout, critique, motion design, infographic) |
| Mode | vendored text, unmodified, under the licence above |

> **Precedence:** `STYLE_MONO_V2.md`, `TASTE.md`, `CHANNEL.md` and Hossein's rules always override anything below. Use this for technique, process, QA and code — never to change the look (strictly 2D paper/ink, ONE accent, no 3D/shaders/glow, Persian RTL, voice-first audio, real licensed music only, thumbnail §0.6).

## Contents

- `skills/thumbnail-design` — https://github.com/ArnavPuri/designskills/tree/main/skills/thumbnail-design
- `skills/typography` — https://github.com/ArnavPuri/designskills/tree/main/skills/typography
- `skills/color-palette` — https://github.com/ArnavPuri/designskills/tree/main/skills/color-palette
- `skills/layout-composition` — https://github.com/ArnavPuri/designskills/tree/main/skills/layout-composition
- `skills/design-critique` — https://github.com/ArnavPuri/designskills/tree/main/skills/design-critique
- `skills/motion-design` — https://github.com/ArnavPuri/designskills/tree/main/skills/motion-design
- `skills/infographic` — https://github.com/ArnavPuri/designskills/tree/main/skills/infographic


---

## SKILL `skills/thumbnail-design`
Source: https://github.com/ArnavPuri/designskills/blob/main/skills/thumbnail-design/SKILL.md

---
name: thumbnail-design
description: >
  YouTube thumbnails, video/podcast/course covers, blog headers, and Open Graph (link-preview)
  images via AI image generation (default) or HTML/CSS. Optimized for high
  contrast, small-size readability, and click-through rate. Use when the image represents a
  video, episode, or article; for feed posts use social-media-graphic, for paid ads use
  ad-creative-design.
  Trigger phrases: "design a thumbnail", "YouTube thumbnail", "video thumbnail",
  "article header image", "OG image", "create a thumbnail", "blog header",
  "video cover image".
license: MIT
---

### Thumbnail Design

Create high-impact thumbnails optimized for clicks and readability at small sizes. Covers YouTube thumbnails, article headers, OG images, and video covers.

---

#### Step 1: Load Design Context

1. Read `.agents/design-context.md` first -- brand colors (hex), fonts, style archetype
2. If missing, use the `design-context` Default Fallbacks and tell the user defaults were used
3. Thumbnails prioritize readability and impact over strict brand guidelines -- but brand colors create channel recognition

---

#### AI Image Generation Path

Pipeline/CLI: `image-generation`. Prompt craft, cropping, and text-overlay fallback: `graphic-design` Step 3.

1. Generate at the ratio in the Step 2 table; crop with `--resize WxH` (e.g. `--aspect-ratio 16:9 --resize 1280x720`)
2. Real people: pass their photo with `--image` and say "keep this person's face and identity unchanged". Don't invent likenesses of real people
3. Read the output PNG, then check it shrunk: `python -c "from PIL import Image; Image.open('thumb.png').resize((168,94), Image.LANCZOS).save('thumb_small.png')"` and Read `thumb_small.png`. Text must still be readable and the face expression visible. Fix one issue per follow-up turn

##### Example Prompts

- **YouTube Thumbnail:** "Create a YouTube thumbnail (16:9). [subject] on the left side with [expression/pose]. Bold text '[title]' in [color] with dark outline on the right. [background style]. High contrast, readable at small size."
- **Article Header:** "Create a landscape article header image. Abstract [color palette] gradient background. Title '[headline]' in bold white sans-serif, centered. Subtle geometric shapes. Clean, editorial feel."
- **OG Image:** "Create a landscape Open Graph image for [brand/site]. Keep all text inside the central 80%. Logo top-left, title '[text]' large and centered, tagline below in lighter weight. [brand color] gradient background. Professional, shareable."

---

#### Step 2: Identify Format and Dimensions

| Format | Dimensions | Aspect Ratio | Gen. ratio | Notes |
|--------|-----------|--------------|--------------|-------|
| YouTube Thumbnail | 1280 x 720 | 16:9 | 16:9 | Min 640px wide; JPG/PNG under 2 MB; must read at 168x94 |
| YouTube Shorts Cover | 1080 x 1920 | 9:16 | 9:16 | Shelf shows a center crop -- keep text mid-frame |
| Article Header / Hero | 1200 x 630 | 1.91:1 | 16:9 + crop | Blog post header |
| OG Image (Open Graph) | 1200 x 630 | 1.91:1 | 16:9 + crop | Link previews on FB, LinkedIn, Slack, X |
| X large-image card | 1200 x 628 | ~1.91:1 | 16:9 + crop | X can crop toward 2:1 -- keep margins |
| Podcast Cover | 3000 x 3000 | 1:1 | 1:1 (4K) | Apple: 1400-3000px square, JPG/PNG, RGB |
| Course Thumbnail | 1280 x 720 (Udemy min 750 x 422) | 16:9 | 16:9 | Udemy, Skillshare |
| Vimeo Thumbnail | 1280 x 720 | 16:9 | 16:9 | Same as YouTube |

---

#### Step 3: Thumbnail Composition Principles

##### The 3-Second Rule
A thumbnail must communicate its message in under 3 seconds. If someone cannot understand the topic at a glance, the thumbnail fails.

##### Readability at Small Sizes
YouTube thumbnails display as small as 168x94 pixels in the sidebar. Test every design mentally at that size.

Rules:
- Maximum 5-7 words of text
- Font size minimum: 60px at 1280x720 (equivalent to ~8px at sidebar size)
- No thin fonts -- use bold or black weights only
- High contrast between text and background (always)
- No small details that vanish at reduced size

##### The Three-Element Maximum
The best thumbnails have at most 3 visual elements:
1. A face or focal image
2. Bold text (2-5 words)
3. A supporting visual element (icon, arrow, emoji, product)

More than 3 elements creates clutter.

---

#### Step 4: Click-Worthy Composition Frameworks

##### Curiosity Gap
Show enough to intrigue but not enough to satisfy. The viewer must click to learn more.

```
Layout:
- Left side: Expressive face (surprise, shock, excitement)
- Right side: Bold text with ONE missing piece
- Example: "I tried [PRODUCT] for 30 days..." with shocked face
- Use "?" or "..." to create open loops
```

##### Before / After
Show transformation. The contrast drives clicks.

```css
.before-after {
  display: grid;
  grid-template-columns: 1fr 1fr;
  height: 100%;
}
.before {
  background: #E5E7EB; /* muted, desaturated */
  filter: grayscale(30%);
  display: flex;
  align-items: center;
  justify-content: center;
}
.after {
  background: linear-gradient(135deg, var(--primary), var(--accent));
  display: flex;
  align-items: center;
  justify-content: center;
}
.divider-arrow {
  position: absolute;
  left: 50%;
  top: 50%;
  transform: translate(-50%, -50%);
  font-size: 64px;
  z-index: 10;
  /* Large arrow pointing right: → */
}
```

##### Numbers / Lists
Numbers grab attention. "7 Tips", "$10K", "100 Days".

```
Layout:
- Giant number: 120-200px, bold, gradient or accent color
- Supporting text: 36-48px next to or below number
- Background: clean gradient, not busy
- Optional icon related to the topic
```

##### Reaction / Emotion
Human faces expressing emotion are the highest-performing thumbnail element.

```
Layout:
- Face/headshot: 60% of frame, positioned left or right
- Expressive emotion: surprise, excitement, disbelief, joy
- 2-3 words of text on the opposite side
- Colored border or glow behind the face to separate from background
```

##### Versus / Comparison
Two things side by side with "VS" in the middle.

```css
.versus {
  display: grid;
  grid-template-columns: 1fr auto 1fr;
  align-items: center;
  height: 100%;
}
.vs-badge {
  font-size: 72px;
  font-weight: 900;
  color: var(--accent);
  text-shadow: 0 0 30px rgba(var(--accent-rgb), 0.5);
  z-index: 2;
}
.side-a { background: linear-gradient(135deg, #1a1a2e, #16213e); }
.side-b { background: linear-gradient(135deg, #2d1b00, #462300); }
```

---

#### Step 5: Text Treatment for Thumbnails

##### Maximum Impact Text

```css
/* Primary thumbnail text */
.thumb-text {
  font-family: 'Inter', 'Arial Black', sans-serif;
  font-size: 80px;
  font-weight: 900;
  color: #FFFFFF;
  text-transform: uppercase;
  line-height: 0.95;
  letter-spacing: -0.02em;

  /* Always add stroke + shadow for readability over any background */
  -webkit-text-stroke: 3px rgba(0, 0, 0, 0.8);
  paint-order: stroke fill;
  text-shadow:
    4px 4px 0 rgba(0, 0, 0, 0.9),
    0 0 20px rgba(0, 0, 0, 0.5);
}

/* Accent word highlight */
.thumb-text .highlight {
  color: var(--accent);
  -webkit-text-stroke-color: rgba(0, 0, 0, 0.9);
}
```

##### Text Background Techniques

```css
/* Solid pill behind text */
.text-pill {
  display: inline-block;
  background: var(--primary);
  padding: 8px 24px;
  border-radius: 8px;
  font-weight: 800;
  font-size: 48px;
}

/* Angled highlight bar */
.text-bar {
  display: inline-block;
  background: var(--accent);
  padding: 8px 20px;
  transform: skewX(-5deg);
}
.text-bar span {
  display: inline-block;
  transform: skewX(5deg); /* counter-skew for straight text */
}

/* Blurred backdrop */
.text-backdrop {
  background: rgba(0, 0, 0, 0.6);
  backdrop-filter: blur(8px);
  padding: 12px 24px;
  border-radius: 8px;
}
```

---

#### Step 6: Face and Emotion Techniques

##### Face Cutout with Glow
```css
.face-container {
  position: relative;
  z-index: 2;
}
.face-container img {
  /* Remove background in advance or use object-fit */
  height: 100%;
  object-fit: contain;
  object-position: bottom;
  filter: drop-shadow(0 0 30px rgba(var(--primary-rgb), 0.6));
}
/* Glow ring behind face */
.face-container::before {
  content: '';
  position: absolute;
  width: 80%;
  height: 80%;
  top: 10%;
  left: 10%;
  border-radius: 50%;
  background: radial-gradient(circle, rgba(var(--primary-rgb), 0.4), transparent 70%);
  z-index: -1;
}
```

##### Emoji Accents (When No Face Available)
Use oversized emojis as visual anchors when no photo is available:

```css
.emoji-accent {
  font-size: 120px;
  position: absolute;
  /* Slight rotation adds energy */
  transform: rotate(-10deg);
  filter: drop-shadow(4px 4px 0 rgba(0,0,0,0.3));
}
```

---

#### Step 7: Color Psychology for Thumbnails

| Color | Association | Best For |
|-------|-------------|----------|
| **Red** (#EF4444) | Urgency, excitement, danger | Breaking news, warnings, hot takes |
| **Yellow** (#EAB308) | Attention, optimism, energy | Tips, positive content, highlights |
| **Blue** (#3B82F6) | Trust, calm, professionalism | Tutorials, educational, tech |
| **Green** (#22C55E) | Growth, success, money | Finance, results, positive outcomes |
| **Orange** (#F97316) | Energy, creativity, warmth | Creative content, DIY, food |
| **Purple** (#8B5CF6) | Premium, mystery, wisdom | Luxury, deep dives, advanced topics |
| **Black** (#000000) | Power, elegance, sophistication | Dramatic reveals, premium content |
| **White** (#FFFFFF) | Clean, minimal, modern | Minimalist channels, Apple-style |

##### Contrast Pairings That Pop
- Yellow text on dark blue background
- White text on deep red or purple
- Black text on bright yellow
- Cyan accent on dark background
- Red accent on dark gray/charcoal

---

#### Step 8: YouTube-Specific Optimization

##### Sidebar Readability Test
The thumbnail will appear at roughly 168x94px in the sidebar. At this size:
- Only bold, high-contrast text is readable
- Faces must be large enough to show expression
- Details vanish -- keep it simple
- The overall color scheme must be distinct from surrounding thumbnails

##### Overlay Zones
YouTube overlays the video duration in the bottom-right corner (dark pill with white text), a red watch-progress bar along the bottom edge for watched videos, and hover icons (Watch Later, Add to queue) in the top-right. Keep critical content out of all three.

```css
/* Duration overlay safe zone */
.youtube-safe {
  /* Avoid content in this area */
  position: absolute;
  bottom: 0;
  right: 0;
  width: 120px;
  height: 40px;
  /* This zone is covered by YouTube's duration badge */
}
```

##### Channel Consistency
Create a thumbnail system with recurring elements:
- Consistent background color or gradient per series
- Same font treatment across all thumbnails
- Recurring layout structure (face left + text right, or vice versa)
- Brand color as a signature element (colored border, text highlight)

---

#### Step 9: Article Header / OG Image Design

##### OG Image Requirements
- Dimensions: 1200 x 630 (recommended by most platforms); declare them with `og:image:width` / `og:image:height` meta tags
- File size: under 1MB for fast loading (platform caps are higher, e.g. 5-8MB)
- Use an absolute HTTPS URL in `og:image`; add `twitter:card` = `summary_large_image` for X
- Text: readable when scaled to ~600x315 (half size in some feeds)
- Avoid text in the outer 10% margins (may be cropped)

##### Article Header Layout
```css
.article-header {
  width: 1200px;
  height: 630px;
  position: relative;
  display: flex;
  align-items: center;
  padding: 60px 80px;
  background: linear-gradient(135deg, #0F172A, #1E293B);
  overflow: hidden;
}

.article-header .title {
  font-family: var(--font-heading);
  font-size: 56px;
  font-weight: 800;
  color: #F8FAFC;
  line-height: 1.15;
  max-width: 700px;
  text-wrap: balance;
}

.article-header .meta {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-top: 24px;
  font-size: 18px;
  color: rgba(248, 250, 252, 0.7);
}

.article-header .brand {
  position: absolute;
  bottom: 40px;
  right: 60px;
  font-size: 20px;
  font-weight: 700;
  color: var(--primary);
}

/* Decorative accent */
.article-header::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 6px;
  background: linear-gradient(90deg, var(--primary), var(--accent));
}
```

---

#### Step 10: Output and Export

Generate as self-contained HTML with fixed dimensions:

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@700;800;900&display=swap" rel="stylesheet">
  <style>
    body { margin: 0; padding: 0; display: flex; justify-content: center; align-items: center;
           min-height: 100vh; background: #1a1a1a; }
    .thumbnail {
      width: 1280px;
      height: 720px;
      position: relative;
      overflow: hidden;
      /* ... design styles ... */
    }
  </style>
</head>
<body>
  <div class="thumbnail">
    <!-- Thumbnail content -->
  </div>
</body>
</html>
<!-- Export (window size = canvas size, so the centered canvas fills the frame exactly):
     node <graphic-design>/scripts/render.mjs thumb.html --size 1280x720 --out thumb.png
     (without the graphic-design skill: chromium --headless --hide-scrollbars --window-size=1280,720 --screenshot=thumb.png thumb.html) -->
```

Then Read the PNG and run the same 168x94 shrink test as for generated output.

---

#### Quality Checklist

- [ ] Output PNG was Read at full size and shrunk to 168x94px -- text spelled right and readable
- [ ] Maximum 5-7 words of text
- [ ] 3 or fewer visual elements
- [ ] High contrast text (stroke + shadow for safety)
- [ ] Clear focal point that communicates the topic
- [ ] Bottom-right corner, bottom edge, and top-right are clear (duration badge, progress bar, hover icons)
- [ ] Colors are distinct from platform UI (avoid pure white or YouTube red)
- [ ] Brand consistency with other thumbnails in the series
- [ ] Emotional hook -- face, number, or curiosity element
- [ ] Design-context colors and fonts are applied where appropriate

---

## SKILL `skills/typography`
Source: https://github.com/ArnavPuri/designskills/blob/main/skills/typography/SKILL.md

---
name: typography
description: >
  Typography for web and UI: modular type scales, font pairing, heading hierarchy,
  readable body text, fluid clamp() sizing, variable fonts, font loading, and text
  effects. Use when the task is about fonts or text styling. Trigger phrases:
  "typography", "font pairing", "type scale", "heading sizes", "responsive text",
  "font combination", "text style", "variable fonts", "fluid typography", "google fonts",
  "line height", "font loading". For a full token system (spacing, color, components)
  use design-system, which consumes the scale defined here.
license: MIT
---

### Typography Mastery

Create beautiful, readable, and systematic typography for any web project.

#### Prerequisites

Before setting typography, check for existing design context:
- Read `.agents/design-context.md` (see `design-context`): Heading/Body/Mono Font, Base Size, Scale Ratio, Heading/Body Weight. Use them unless the user is explicitly changing them.
- If a design system exists in the codebase, align with its type scale and font stack.
- Note: the design-context "Type Scale Reference" (12/14/16/18/20/24/30/36/48/60/72) is Tailwind's hand-tuned scale, not a strict 1.25 progression. If the project already uses it, keep it; for new work, generate a true modular scale from the saved Scale Ratio (Step 1) and say which one you used.

---

#### Step 1: Choose a Type Scale Ratio

The type scale ratio determines the mathematical relationship between sizes. Pick based on the content density and visual character of the project.

| Ratio           | Nickname | Value | Best for                           |
|-----------------|----------|-------|------------------------------------|
| Minor second    | Tight   | 1.067 | Dense data UIs, dashboards         |
| Major second    | Compact | 1.125 | Apps, tools, compact layouts       |
| Minor third     | Default | 1.200 | General web, blogs, marketing      |
| Major third     | Relaxed | 1.250 | Editorial, magazines               |
| Perfect fourth  | Bold    | 1.333 | Marketing sites, landing pages     |
| Augmented fourth| Impact  | 1.414 | Bold headlines, creative sites     |
| Perfect fifth   | Drama   | 1.500 | High-impact hero sections          |
| Golden ratio    | Grand   | 1.618 | Art, luxury, editorial             |

##### Generate a Scale

```css
:root {
  --type-ratio: 1.25;   /* major third */
  --type-base: 1rem;    /* 16px */

  /* Each step = previous * ratio, so changing --type-ratio updates the whole scale */
  --text-xs:   max(0.75rem, calc(var(--text-sm) / var(--type-ratio))); /* 0.64rem = 10.24px -> floored to 12px */
  --text-sm:   calc(var(--type-base) / var(--type-ratio));  /* 0.8rem   = 12.8px */
  --text-base: var(--type-base);                             /* 1rem     = 16px   */
  --text-lg:   calc(var(--text-base) * var(--type-ratio));   /* 1.25rem  = 20px   */
  --text-xl:   calc(var(--text-lg) * var(--type-ratio));     /* 1.563rem = 25px   */
  --text-2xl:  calc(var(--text-xl) * var(--type-ratio));     /* 1.953rem = 31.25px */
  --text-3xl:  calc(var(--text-2xl) * var(--type-ratio));    /* 2.441rem = 39px   */
  --text-4xl:  calc(var(--text-3xl) * var(--type-ratio));    /* 3.052rem = 48.8px */
  --text-5xl:  calc(var(--text-4xl) * var(--type-ratio));    /* 3.815rem = 61px   */
}
```

Formula: `size(n) = base × ratio^n`. Comments above are for ratio 1.25; recompute them if you change the ratio. Keep functional text (captions, labels) at 12px or larger.

---

#### Step 2: Font Pairing Rules

##### Core Pairing Strategies

1. **Serif headings + Sans body**: Classic editorial feel. High contrast in structure.
2. **Geometric sans headings + Humanist sans body**: Modern but warm.
3. **Slab serif headings + Sans body**: Bold, confident.
4. **Mono headings + Sans body**: Technical, developer-oriented.
5. **Same family, different weights**: Safest option. Use 700+ for headings, 400 for body.

##### What to Avoid

- Two fonts from the same category with similar proportions (e.g., two geometric sans).
- More than 2 typefaces on a single page (3 max if one is monospace for code).
- Decorative/display fonts for body text.

---

#### Step 3: Curated Google Fonts Pairings

These are tested, production-ready combinations.

##### Editorial / Content-heavy

1. **Playfair Display + Source Sans 3**
   Elegant serif headings, clean sans body. Great for magazines, blogs.

2. **Lora + Inter**
   Warm transitional serif + neutral modern sans. Excellent readability.

3. **Fraunces + Commissioner**
   Variable "soft" serif with personality + low-contrast humanist sans. Distinctive editorial.

##### Modern / SaaS

4. **Inter + Inter**
   Single-family system. Use 700 for headings, 400 for body. Extremely versatile.

5. **DM Sans + DM Sans**
   Geometric, modern. Slightly more personality than Inter.

6. **Manrope + Source Sans 3**
   Semi-condensed geometric grotesque + humanist sans. Friendly tech feel.

##### Bold / Marketing

7. **Space Grotesk + General Sans** (Fontshare, self-host) or **Space Grotesk + DM Sans**
   Monospace-influenced sans + clean geometric. Techy and bold.

8. **Bricolage Grotesque + Inter**
   Quirky variable sans for headings + reliable body text. Playful but professional.

9. **Cabinet Grotesk + Satoshi** (both Fontshare, self-host -- see Licensing)
   Modern geometric pair. Premium startup aesthetic.

##### Specialized

10. **JetBrains Mono + Inter**
    Monospace headings/code + sans body. Developer tools, documentation.

11. **Instrument Serif + Instrument Sans**
    Companion serif/sans designed together. Low-risk pairing (Instrument Serif is display-weight only -- headings, not body).

12. **Sora + Newsreader**
    Geometric sans headings + readable serif body. Inverted classic pattern.

##### CSS Import Pattern

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Playfair+Display:wght@700;800&display=swap" rel="stylesheet">
```

```css
:root {
  --font-heading: 'Playfair Display', Georgia, serif;
  --font-body: 'Inter', system-ui, sans-serif;
  --font-mono: 'JetBrains Mono', 'Fira Code', monospace;
}
```

---

#### Step 4: Heading Hierarchy

##### Recommended Defaults (1.25 ratio, base 16px)

```css
h1 {
  font-family: var(--font-heading);
  font-size: var(--text-5xl);   /* ~3.8rem / 61px */
  font-weight: 800;
  line-height: 1.1;
  letter-spacing: -0.025em;
  margin-bottom: 0.5em;
}

h2 {
  font-family: var(--font-heading);
  font-size: var(--text-4xl);   /* ~3.05rem / 49px */
  font-weight: 700;
  line-height: 1.15;
  letter-spacing: -0.02em;
  margin-bottom: 0.5em;
}

h3 {
  font-family: var(--font-heading);
  font-size: var(--text-3xl);   /* ~2.44rem / 39px */
  font-weight: 700;
  line-height: 1.2;
  letter-spacing: -0.015em;
  margin-bottom: 0.5em;
}

h4 {
  font-size: var(--text-2xl);   /* ~1.95rem / 31px */
  font-weight: 600;
  line-height: 1.25;
  letter-spacing: -0.01em;
}

h5 {
  font-size: var(--text-xl);    /* ~1.56rem / 25px */
  font-weight: 600;
  line-height: 1.3;
}

h6 {
  font-size: var(--text-lg);    /* ~1.25rem / 20px */
  font-weight: 600;
  line-height: 1.4;
  text-transform: uppercase;
  letter-spacing: 0.05em;
}
```

##### Key Rules

- Negative letter-spacing for large headings (-0.01em to -0.03em).
- Tighter line-height for headings (1.1-1.3) than body text.
- Never skip heading levels to get a smaller size (h1 -> h3). Heading levels are document structure for screen readers; decouple looks with classes (`<h2 class="h4">`).

---

#### Step 5: Body Text Optimization

##### The Golden Rules

- **Font size**: 16px minimum, 18px preferred for long-form content.
- **Line height**: 1.5 for UI, 1.6-1.75 for long-form reading.
- **Line length**: 45-75 characters per line (65ch is ideal).
- **Paragraph spacing**: 1em-1.5em between paragraphs.

```css
body {
  font-family: var(--font-body);
  font-size: 1.125rem;        /* 18px */
  line-height: 1.65;
  color: var(--text-primary, var(--gray-900)); /* design-context: Neutral 800 body / 900 headings */
  -webkit-font-smoothing: antialiased;  /* macOS only; harmless elsewhere */
  text-rendering: optimizeLegibility;
}

.prose {
  max-width: 65ch;
  margin-inline: auto;
}

.prose p + p {
  margin-top: 1.25em;
}

.prose > * + * {
  margin-top: 1em;
}
```

---

#### Step 6: Responsive Typography with clamp()

Use `clamp()` for fluid scaling between breakpoints without media queries.

##### Formula

```
clamp(min, preferred, max)
slope     = (maxSize - minSize) / (maxViewport - minViewport)      e.g. (24 - 20) / (1280 - 360) = 0.004348
preferred = (slope * 100)vw + (minSize - slope * minViewport)/16 rem
          = 0.4348vw + 1.152rem   ->  clamp(1.25rem, 0.4348vw + 1.152rem, 1.5rem)
```

Always keep a `rem` term in the preferred value: pure `vw` sizes do not grow with browser zoom and fail WCAG 1.4.4 (Resize Text).

##### Practical Fluid Scale

This **replaces** the static scale from Step 1 (use one or the other, not both). Max values approximate a 1.25-1.33 progression at desktop widths; min values stay close to the mobile static scale.

```css
:root {
  --text-base: clamp(1rem, 0.5vw + 0.875rem, 1.125rem);
  --text-lg:   clamp(1.125rem, 0.75vw + 0.9rem, 1.35rem);
  --text-xl:   clamp(1.25rem, 1vw + 0.95rem, 1.75rem);
  --text-2xl:  clamp(1.5rem, 1.5vw + 1rem, 2.25rem);
  --text-3xl:  clamp(1.875rem, 2vw + 1.1rem, 3rem);
  --text-4xl:  clamp(2.25rem, 3vw + 1rem, 4rem);
  --text-5xl:  clamp(2.75rem, 4vw + 1rem, 5.5rem);
}
```

##### Hero Headline Pattern

```css
.hero-title {
  font-size: clamp(2.5rem, 5vw + 1rem, 6rem);
  font-weight: 800;
  line-height: 1.05;
  letter-spacing: -0.03em;
  text-wrap: balance; /* evens out line lengths in short headings */
}
```

---

#### Step 7: Text Treatments and Effects

##### Gradient Text

```css
.gradient-text {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}
```

##### Outlined / Stroke Text

```css
.outlined-text {
  -webkit-text-stroke: 2px currentColor;
  -webkit-text-fill-color: transparent;
  font-weight: 800;
  font-size: 5rem;
}
```

##### Text Shadow and Text Over Images

```css
.text-shadow-soft { text-shadow: 0 2px 4px rgba(0,0,0,0.1); }
.text-shadow-hard { text-shadow: 3px 3px 0 rgba(0,0,0,0.15); }
.text-over-image  { text-shadow: 0 2px 16px rgba(0,0,0,0.5); } /* or a backdrop: */
.text-backdrop    { background: rgba(0,0,0,0.5); backdrop-filter: blur(4px); padding: 0.5em 1em; border-radius: 0.25em; }
```

Gradient, outlined, and image-backed text must still meet contrast: measure the lightest part of the gradient/photo behind the text, and keep outlined text to display sizes.

---

#### Step 8: Variable Fonts

##### Common Axes

| Axis  | CSS property      | Range (typical) |
|-------|-------------------|-----------------|
| wght  | font-weight       | 100-900         |
| wdth  | font-stretch      | 75%-125%        |
| slnt  | font-style: oblique Xdeg | -12 to 0 (varies) |
| ital  | font-style: italic | 0 or 1         |
| opsz  | font-optical-sizing: auto | varies (Inter 14-32) |

```css
@font-face {
  font-family: 'Inter Variable';
  src: url('/fonts/InterVariable.woff2') format('woff2');
  font-weight: 100 900;
  font-display: swap;
}

.heading {
  font-family: 'Inter Variable', sans-serif;
  font-weight: 750;           /* precise weight */
  font-optical-sizing: auto;  /* uses Inter's opsz axis automatically */
}

/* Width only works if the font HAS a wdth axis (e.g. Roboto Flex, Mona Sans; Inter has none) */
.heading-wide { font-stretch: 110%; }
```

Prefer the high-level properties (`font-weight`, `font-stretch`, `font-style`, `font-optical-sizing`) over `font-variation-settings`, which overrides all axes at once and does not inherit per-axis. Check a font's axes on its Google Fonts page before using them.

---

#### Step 9: Letter-Spacing and Word-Spacing Guidelines

| Context              | letter-spacing | Rationale                    |
|----------------------|----------------|------------------------------|
| Large headings (3rem+)| -0.02 to -0.03em | Tighten for visual density|
| Small headings        | -0.01em        | Slight tightening            |
| Body text             | normal (0)     | Default is optimized         |
| All-caps text         | +0.05 to +0.1em| Caps need room to breathe   |
| Small/caption text    | +0.01 to +0.02em| Improve legibility at small sizes|
| Monospace             | normal         | Already evenly spaced        |

```css
.caps-label {
  text-transform: uppercase;
  letter-spacing: 0.08em;
  font-size: var(--text-sm);
  font-weight: 600;
}
```

---

#### Step 10: Font Loading Strategy

##### Recommended Approach

Pick ONE: Google Fonts CDN (Option A) or self-hosting (Option B, better for performance and privacy/GDPR).

```html
<!-- Option A: Google Fonts CDN -- preconnect, then the stylesheet from Step 3 -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>

<!-- Option B: self-hosted -- preload only the 1-2 files needed above the fold -->
<link rel="preload" as="font" type="font/woff2"
      href="/fonts/inter-var.woff2" crossorigin>
```

```css
@font-face {
  font-family: 'Inter';
  src: url('/fonts/inter-var.woff2') format('woff2');
  font-weight: 100 900;
  font-display: swap;  /* Show fallback immediately, swap when loaded */
}
```

##### font-display Values

| Value    | Behavior                              | Use when                      |
|----------|---------------------------------------|-------------------------------|
| swap     | Fallback shown immediately, swaps     | Body text, most cases         |
| optional | Brief block, may skip custom font     | Non-critical decorative fonts |
| fallback | Short block, short swap period        | Balance of swap + optional    |
| block    | Invisible text for up to 3s           | Icon fonts only               |

##### System Font Stack Fallback

```css
:root {
  --font-system: system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI',
                 Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
}
```

##### Preventing Layout Shift

Use `size-adjust`, `ascent-override`, and `descent-override` to match fallback metrics:

```css
@font-face {
  font-family: 'Inter Fallback';
  src: local('Arial');
  size-adjust: 107%;
  ascent-override: 90%;
  descent-override: 22%;
  line-gap-override: 0%;
}

body { font-family: 'Inter', 'Inter Fallback', sans-serif; }
```

These override values are for Inter over Arial; for other fonts generate them (e.g. Fontaine, Capsize, or `next/font`, which does it automatically).

##### Licensing

- Google Fonts families are open source (almost all SIL OFL 1.1, a few Apache 2.0): free for commercial use, embedding, and self-hosting.
- Fontshare fonts (Satoshi, General Sans, Cabinet Grotesk) are free for commercial use under the ITF Free Font License, but are not on Google Fonts; download and self-host them.
- Commercial foundry fonts need a web license (often priced by pageviews). Never self-host a font file pulled from a design tool or OS without confirming the license.

---

#### Quick Reference Checklist

1. Pick a type scale ratio appropriate to the project.
2. Choose max 2 typefaces (3 if including monospace).
3. Set body text to 16-18px with 1.5-1.75 line-height.
4. Constrain line length to 45-75 characters.
5. Use `clamp()` for fluid responsive sizing.
6. Apply negative letter-spacing to large headings.
7. Use positive letter-spacing for uppercase text.
8. Preload critical fonts; use `font-display: swap`.
9. Set up a system font fallback stack.
10. Use `text-wrap: balance` on headings and `text-wrap: pretty` on paragraphs to avoid orphans.

#### Verify and Save

1. **Render a type specimen**: write an HTML page (scratchpad) showing h1-h6, body paragraph (~3 lines at real width), caption, label, code, and a long unbroken heading, using the actual fonts. Screenshot at 375px and 1280px wide (`npx playwright screenshot --viewport-size=375,800 --full-page "file://$PWD/specimen.html" mobile.png`) and look at both with Read. Check: fonts actually loaded (not fallback), clear step between each level, body line length 45-75 characters, no heading wider than the viewport.
2. **Offer to write back** to `.agents/design-context.md`: update only the changed Typography fields (Heading Font, Body Font, Mono Font, Base Size, Scale Ratio, Heading Weight, Body Weight) as full font stacks. Show the diff and ask before saving.

---

## SKILL `skills/color-palette`
Source: https://github.com/ArnavPuri/designskills/blob/main/skills/color-palette/SKILL.md

---
name: color-palette
description: >
  Generate accessible color palettes: OKLCH shade scales (50-950), tinted neutrals,
  semantic colors, WCAG contrast checks, dark-mode color remaps, gradients, and
  CSS/Tailwind color output. Use when the task is ONLY about color. Trigger phrases:
  "color palette", "color scheme", "generate colors", "shade scale", "color tokens",
  "color system", "accessible colors", "contrast ratio", "semantic colors", "palette from hex".
  For logo + fonts + guidelines use brand-identity; for full token/component systems
  (spacing, radius, components) use design-system; for complete dark themes use dark-mode.
license: MIT
---

### Color Palette Generation

Generate harmonious, accessible, and production-ready color systems from any starting point.

#### Prerequisites

Before generating colors, check for existing design context:
- Read `.agents/design-context.md` (see the `design-context` skill). If it has a Color System, treat those hex values as the source of truth and extend them rather than replacing them.
- If a design system already exists in the codebase (CSS variables, Tailwind theme, `tokens.json`), extend it rather than replacing it.

**Naming convention (shared with design-system, layout-composition, etc.):** primitive scales are `--brand-50 … --brand-950`, `--gray-50 … --gray-950`, `--success-*`, `--warning-*`, `--error-*`, `--info-*`; semantic tokens are `--bg-*`, `--text-*`, `--border-*`, `--interactive-*`, plus the brand aliases `--color-primary`, `--color-secondary`, `--color-accent`.

---

#### Step 1: Understand Color Theory Fundamentals

Generate palettes in **OKLCH**. Its lightness channel is perceptually even, so a fixed L step looks like the same visual step at every hue (in HSL, `hsl(60 100% 50%)` yellow is far lighter than `hsl(240 100% 50%)` blue at the "same" lightness). Use HSL only when a legacy tool forces it. Note that high-chroma OKLCH values can fall outside sRGB; reduce chroma (keep L and H) when converting to hex.

##### Color Wheel Relationships

| Harmony        | Angle(s) from base | Feel                        |
|----------------|--------------------|-----------------------------|
| Complementary  | 180°               | High contrast, energetic    |
| Analogous      | ±30°               | Harmonious, natural         |
| Triadic        | 120°, 240°         | Vibrant, balanced           |
| Split-comp.    | 150°, 210°         | Contrast with less tension  |
| Tetradic       | 90°, 180°, 270°    | Rich, needs careful balance |

##### Generating Harmonies in OKLCH

```css
:root {
  /* Base brand color in oklch */
  --brand-hue: 250;         /* hue angle */
  --brand-chroma: 0.15;     /* chroma (not HSL saturation) */
  --brand-l: 0.55;          /* lightness */

  --color-primary:       oklch(var(--brand-l) var(--brand-chroma) var(--brand-hue));
  --color-complement:    oklch(var(--brand-l) var(--brand-chroma) calc(var(--brand-hue) + 180));
  --color-analogous-1:   oklch(var(--brand-l) var(--brand-chroma) calc(var(--brand-hue) + 30));
  --color-analogous-2:   oklch(var(--brand-l) var(--brand-chroma) calc(var(--brand-hue) - 30));
  --color-triadic-1:     oklch(var(--brand-l) var(--brand-chroma) calc(var(--brand-hue) + 120));
  --color-triadic-2:     oklch(var(--brand-l) var(--brand-chroma) calc(var(--brand-hue) + 240));
  --color-split-comp-1:  oklch(var(--brand-l) var(--brand-chroma) calc(var(--brand-hue) + 150));
  --color-split-comp-2:  oklch(var(--brand-l) var(--brand-chroma) calc(var(--brand-hue) + 210));
}
```

---

#### Step 2: Generate a Full Shade Scale (50-950)

From a single brand color, generate an 11-step lightness scale (50, 100-900, 950). In OKLCH, vary lightness while keeping hue stable and slightly reducing chroma at extremes.

##### Lightness Map

| Token | OKLCH Lightness | Usage                    |
|-------|-----------------|--------------------------|
| 50    | 0.97            | Tinted background        |
| 100   | 0.93            | Hover background         |
| 200   | 0.87            | Active background        |
| 300   | 0.78            | Borders                  |
| 400   | 0.68            | Placeholder text         |
| 500   | 0.55            | Base / primary actions   |
| 600   | 0.48            | Hover on primary         |
| 700   | 0.40            | Active on primary        |
| 800   | 0.32            | Headings on light bg     |
| 900   | 0.24            | Body text on light bg    |
| 950   | 0.16            | High-contrast text       |

##### CSS Implementation

```css
:root {
  --brand-hue: 250;
  --brand-chroma: 0.15;

  --brand-50:  oklch(0.97 calc(var(--brand-chroma) * 0.3) var(--brand-hue));
  --brand-100: oklch(0.93 calc(var(--brand-chroma) * 0.4) var(--brand-hue));
  --brand-200: oklch(0.87 calc(var(--brand-chroma) * 0.5) var(--brand-hue));
  --brand-300: oklch(0.78 calc(var(--brand-chroma) * 0.7) var(--brand-hue));
  --brand-400: oklch(0.68 calc(var(--brand-chroma) * 0.85) var(--brand-hue));
  --brand-500: oklch(0.55 var(--brand-chroma) var(--brand-hue));
  --brand-600: oklch(0.48 var(--brand-chroma) var(--brand-hue));
  --brand-700: oklch(0.40 var(--brand-chroma) var(--brand-hue));
  --brand-800: oklch(0.32 calc(var(--brand-chroma) * 0.9) var(--brand-hue));
  --brand-900: oklch(0.24 calc(var(--brand-chroma) * 0.8) var(--brand-hue));
  --brand-950: oklch(0.16 calc(var(--brand-chroma) * 0.7) var(--brand-hue));
}
```

---

#### Step 3: Define Semantic Colors

Map purpose-driven tokens to your palette or define independent hues.

##### Recommended Semantic Hues

| Role    | Hue (OKLCH) | Rationale              |
|---------|-------------|------------------------|
| Success | 145         | Green, universal "go"  |
| Warning | 85          | Amber/yellow, caution  |
| Error   | 25          | Red, urgency           |
| Info    | 230         | Blue, neutral info     |

```css
:root {
  /* Semantic: success */
  --success-50:  oklch(0.97 0.04 145);
  --success-400: oklch(0.68 0.15 145);  /* dark-mode foreground */
  --success-500: oklch(0.55 0.16 145);
  --success-700: oklch(0.40 0.14 145);

  /* Semantic: warning */
  --warning-50:  oklch(0.97 0.04 85);
  --warning-400: oklch(0.72 0.15 85);
  --warning-500: oklch(0.60 0.16 85);   /* ~4:1 on white: use dark text ON it, 700 for warning TEXT */
  --warning-700: oklch(0.45 0.14 85);

  /* Semantic: error */
  --error-50:  oklch(0.97 0.04 25);
  --error-400: oklch(0.68 0.16 25);
  --error-500: oklch(0.55 0.18 25);
  --error-700: oklch(0.40 0.16 25);

  /* Semantic: info */
  --info-50:  oklch(0.97 0.04 230);
  --info-400: oklch(0.68 0.12 230);
  --info-500: oklch(0.55 0.14 230);
  --info-700: oklch(0.40 0.12 230);
}
```

Generate the full 50-950 scale for a semantic hue only if the product needs it (alerts, badges, charts); 50/400/500/700 covers most UI.

---

#### Step 4: Generate a Neutral Scale

Neutrals are the backbone. Add a slight hue tint from the brand for warmth.

```css
:root {
  --neutral-hue: var(--brand-hue);
  --neutral-chroma: 0.01; /* barely tinted */

  --gray-50:  oklch(0.98 var(--neutral-chroma) var(--neutral-hue));
  --gray-100: oklch(0.96 var(--neutral-chroma) var(--neutral-hue));
  --gray-200: oklch(0.90 var(--neutral-chroma) var(--neutral-hue));
  --gray-300: oklch(0.83 var(--neutral-chroma) var(--neutral-hue));
  --gray-400: oklch(0.71 var(--neutral-chroma) var(--neutral-hue));
  --gray-500: oklch(0.55 var(--neutral-chroma) var(--neutral-hue));
  --gray-600: oklch(0.45 var(--neutral-chroma) var(--neutral-hue));
  --gray-700: oklch(0.37 var(--neutral-chroma) var(--neutral-hue));
  --gray-800: oklch(0.27 var(--neutral-chroma) var(--neutral-hue));
  --gray-900: oklch(0.20 var(--neutral-chroma) var(--neutral-hue));
  --gray-950: oklch(0.13 var(--neutral-chroma) var(--neutral-hue));
}
```

---

#### Step 5: Ensure WCAG Accessibility

##### Contrast Requirements (WCAG 2.2 -- the current legal/industry standard)

| Level    | Normal text | Large text (≥24px, or ≥18.66px / 14pt bold) | Non-text UI (icons, borders, focus rings, chart marks) |
|----------|-------------|---------------------------------------------|--------------------------------------------------------|
| WCAG AA  | 4.5:1       | 3:1                                         | 3:1 against adjacent colors (SC 1.4.11)               |
| WCAG AAA | 7:1         | 4.5:1                                       | --                                                     |

Contrast ratio = `(L1 + 0.05) / (L2 + 0.05)`, where L1/L2 are the lighter/darker **relative luminance** (`0.2126 R + 0.7152 G + 0.0722 B` on linearized sRGB). Ratios are not rounded up: 4.49:1 fails. APCA (Lc values) is a draft candidate for WCAG 3 -- useful as a second opinion, especially for dark mode, but never report it as the compliance standard.

##### Practical Rules

- **Body text on light bg**: use 900 or 950 shade (passes AA comfortably with the lightness map above).
- **Body text on dark bg**: use 50 or 100 shade.
- **Primary buttons**: white text on 500+ shade *usually* passes (L 0.55 blue ≈ 4.9:1), but yellows/ambers/cyans at L 0.55-0.65 often fail -- use dark text on those. Always measure.
- **Disabled states**: use 400 shade on light bg. Disabled elements are exempt from WCAG but should still be distinguishable.
- **Links**: must be distinguishable from surrounding text by more than color alone -- underline them, or give them 3:1 contrast against the surrounding text *plus* a non-color cue on hover/focus.

##### Quick Contrast Check via OKLCH Lightness

For near-neutral colors, relative luminance ≈ L³, so a lightness gap of about **0.42-0.45+** is needed for 4.5:1 at the extremes (and more in the mid-range). Use it only to pick candidates, then measure.

```
text L 0.20 | bg L 0.97 | diff 0.77 -> ~16.6:1, passes AAA
text L 0.55 | bg L 0.97 | diff 0.42 -> ~4.5:1, borderline AA -- measure; safe for large text
text L 0.57 | bg L 0.97 | diff 0.40 -> ~4.1:1, FAILS AA for normal text
```

##### Measure, Don't Guess

Browsers render OKLCH directly, but design-context stores hex and contrast must be computed on sRGB. Use the bundled scripts (`<color-palette>` and `<design-context>` are those skills' directories):

```bash
python <color-palette>/scripts/palette.py --from "#2563eb"                 # scale around a brand color
python <color-palette>/scripts/palette.py 250 0.15 --name brand --css      # hue + chroma -> CSS vars
python <color-palette>/scripts/palette.py 250 0.02 --name gray --json      # neutrals as JSON
python <design-context>/scripts/contrast.py "#ffffff" "#2563eb"             # any real pairing
```

`palette.py` prints each step's hex and contrast on white/black, marked `AA` (4.5:1), `large/UI` (3:1) or `-`. Out-of-gamut steps lose chroma, never lightness or hue. `contrast.py` exits 1 on a failure and suggests the nearest passing shade.

Also check every real text/background pairing you ship (text on `--bg-*`, button label on `--interactive-*`, dark-mode pairs), not just against pure white/black.

---

#### Step 6: Dark Mode Adaptation

Do NOT simply invert the scale. Instead, remap semantic usage.

##### Dark Mode Strategy

```css
[data-theme="dark"] {
  /* Backgrounds: use 900/950 instead of 50/white */
  --bg-primary:   var(--gray-950);
  --bg-secondary: var(--gray-900);
  --bg-tertiary:  var(--gray-800);

  /* Text: use 50/100 instead of 900/950 */
  --text-primary:   var(--gray-50);
  --text-secondary: var(--gray-300);
  --text-tertiary:  var(--gray-400);

  /* Surfaces: slightly lighter than bg */
  --surface:       var(--gray-900);
  --surface-hover: var(--gray-800);

  /* Borders: use 700 instead of 200 */
  --border-default: var(--gray-700);

  /* Brand colors: increase lightness for dark bg */
  --interactive-primary: var(--brand-400); /* lighter than 500 */

  /* Semantic: bump to lighter shades */
  --color-success: var(--success-400);
  --color-warning: var(--warning-400);
  --color-error:   var(--error-400);
}
```

These names must match the light-mode Layer 2 tokens in Step 10 -- dark mode only remaps them. For a full dark theme (elevation surfaces, images, toggles) hand off to the `dark-mode` skill.

##### Key Principles

1. Reduce contrast slightly -- pure white on pure black is harsh. Use gray-50 on gray-950.
2. Reduce chroma slightly in dark mode -- saturated colors glow on dark backgrounds.
3. Elevations in dark mode use lighter surfaces (opposite of light mode shadows).

---

#### Step 7: Color Psychology by Industry

| Industry      | Primary colors          | Why                               |
|---------------|------------------------|------------------------------------|
| Finance       | Navy, dark blue, green | Trust, stability, growth           |
| Health        | Blue, teal, white      | Calm, cleanliness, trust           |
| Food          | Red, orange, yellow    | Appetite, energy, warmth           |
| Tech/SaaS     | Blue, violet, cyan     | Innovation, reliability            |
| Luxury        | Black, gold, deep purple| Elegance, exclusivity             |
| Eco/Green     | Green, earth tones     | Nature, sustainability             |
| Education     | Blue, orange, green    | Trust, enthusiasm, growth          |
| Creative      | Bold primaries, neons  | Energy, expression, fun            |

---

#### Step 8: Gradient Combinations

##### Rules for Effective Gradients

1. Stay within 60 degrees of hue rotation for subtle gradients.
2. Use 90-180 degrees for vibrant, energetic gradients.
3. Writing stops in `oklch()` does NOT make the gradient interpolate in OKLCH. Without an interpolation hint, browsers use Oklab for modern colors and sRGB for hex/rgb/hsl stops -- both go straight through the color space and can pass through gray between distant hues. Add `in oklch` to interpolate around the hue wheel (add `longer hue` for rainbow sweeps).
4. Or add a mid stop with a slight chroma boost to avoid the "gray dead zone."

```css
/* Subtle brand gradient */
.gradient-subtle {
  background: linear-gradient(
    135deg in oklch,
    oklch(0.55 0.15 250),
    oklch(0.55 0.15 280)
  );
}

/* Vibrant hero gradient */
.gradient-vibrant {
  background: linear-gradient(
    135deg in oklch,
    oklch(0.65 0.20 280),
    oklch(0.60 0.22 330),
    oklch(0.65 0.20 20)
  );
}

/* Mesh gradient (modern trend) */
.gradient-mesh {
  background:
    radial-gradient(at 0% 0%, oklch(0.70 0.15 280) 0%, transparent 50%),
    radial-gradient(at 100% 0%, oklch(0.70 0.15 200) 0%, transparent 50%),
    radial-gradient(at 100% 100%, oklch(0.70 0.15 330) 0%, transparent 50%),
    oklch(0.97 0.01 250);
}
```

---

#### Step 9: Tailwind Config Generation

**Tailwind v4** (CSS-first) -- put the scale in `@theme`, which generates `bg-brand-500`, `text-brand-900`, etc.:

```css
@import "tailwindcss";
@theme {
  --color-brand-50:  oklch(0.97 0.045 250);
  --color-brand-500: oklch(0.55 0.15 250);
  --color-brand-900: oklch(0.24 0.12 250);
  /* ...every step 50-950, plus success/warning/error/info */
}
```

**Tailwind v3** (`tailwind.config.js`):

```js
// tailwind.config.js
const brand = {
  50:  'oklch(0.97 0.045 250)',
  100: 'oklch(0.93 0.06 250)',
  200: 'oklch(0.87 0.075 250)',
  300: 'oklch(0.78 0.105 250)',
  400: 'oklch(0.68 0.1275 250)',
  500: 'oklch(0.55 0.15 250)',
  600: 'oklch(0.48 0.15 250)',
  700: 'oklch(0.40 0.15 250)',
  800: 'oklch(0.32 0.135 250)',
  900: 'oklch(0.24 0.12 250)',
  950: 'oklch(0.16 0.105 250)',
};

module.exports = {
  theme: {
    extend: {
      colors: {
        brand,
        success: { /* ... same pattern, hue 145 */ },
        warning: { /* ... same pattern, hue 85 */ },
        error:   { /* ... same pattern, hue 25 */ },
        info:    { /* ... same pattern, hue 230 */ },
      },
    },
  },
};
```

---

#### Step 10: CSS Custom Properties Architecture

Structure tokens in three layers:

```css
/* Layer 1: Primitive (raw values) */
:root {
  --brand-500: oklch(0.55 0.15 250);
  --error-500: oklch(0.55 0.18 25);
  /* ...full --brand-*, --gray-*, semantic scales from Steps 2-4 */
}

/* Layer 2: Semantic (purpose) -- same names design-system uses */
:root {
  --color-primary:       var(--brand-500);
  --interactive-primary: var(--brand-500);
  --color-error:         var(--error-500);
  --bg-primary:          var(--gray-50);
  --text-primary:        var(--gray-900);
  --border-default:      var(--gray-200);
}

/* Layer 3: Component (scoped) */
.btn-primary {
  background: var(--interactive-primary);
  color: white; /* verified >= 4.5:1 against brand-500 */
}
```

This three-layer approach makes theming and dark mode trivial -- you only remap Layer 2.

---

#### Step 11: Verify Visually and Save to Design Context

1. **Render a swatch sheet**: write a small HTML file (scratchpad) showing each scale as a row of swatches labeled with token, hex, and contrast vs white/black, plus sample text/button pairings in light AND dark mode. Screenshot it (e.g. `npx playwright screenshot --full-page "file://$PWD/swatches.html" swatches.png`; add `--color-scheme=dark` for the dark pass) and look at the image with Read. Check that steps look evenly spaced, no step is muddy or neon, and neutrals read as neutral.
2. **Offer to write back** to `.agents/design-context.md` (the `design-context` skill's file). Update only the Color System rows that changed; never rewrite the whole file. Map the scale to the design-context roles as hex:

| design-context role | Take from |
|---------------------|-----------|
| Primary | `--brand-500` (or 600 if 500 fails 4.5:1 with white text) |
| Primary Light / Primary Dark | `--brand-400` / `--brand-700` |
| Secondary / Accent | 500 step of the secondary / accent hue |
| Neutral 50 / 100 / 200 / 500 / 800 / 900 | matching `--gray-*` steps |
| Success / Warning / Error | `--success-500` / `--warning-500` / `--error-500` |

Show the user a before/after diff of the changed rows and ask before saving.

---

#### Quick Reference: Palette from a Single Hex

1. Read `.agents/design-context.md`; convert the brand hex to OKLCH.
2. Extract hue. This is your brand hue.
3. Generate 50-950 scale using the lightness map in Step 2.
4. Generate neutrals tinted with brand hue (Step 4).
5. Pick semantic hues (Step 3).
6. Measure contrast with `palette.py` / `contrast.py` (Step 5) -- fix failures before continuing.
7. Build dark mode remap (Step 6).
8. Export as CSS custom properties or Tailwind config.
9. Render and inspect a swatch sheet; offer to save hex values to design-context (Step 11).

---

## SKILL `skills/layout-composition`
Source: https://github.com/ArnavPuri/designskills/blob/main/skills/layout-composition/SKILL.md

---
name: layout-composition
description: >
  Grid systems, visual hierarchy, whitespace, and modern CSS layout patterns
  (grid, flexbox, bento, container queries) for web pages and UI. Use when arranging
  content on a page or screen. For spacing/radius tokens themselves use design-system;
  for slide layouts use presentation-design. Trigger phrases: "layout", "grid", "bento grid", "visual hierarchy",
  "page layout", "flexbox layout", "whitespace", "responsive layout",
  "composition", "css grid", "container queries"
license: MIT
---

### Layout and Composition

Build structured, visually compelling layouts using modern CSS.

#### Prerequisites

- Read `.agents/design-context.md` (see `design-context`) for Spacing System (4px/8px base), Border Radius, style archetype, and platform priority. Spacing tokens below follow the design-system scale (`--space-N` = N × 4px); colors use the shared `--brand-*` / `--gray-*` primitives from color-palette.
- Identify the content types (text-heavy, media-heavy, dashboard, marketing) to choose the right patterns.

---

#### Step 1: CSS Grid Patterns

##### 12-Column Grid

```css
.grid-12 {
  display: grid; grid-template-columns: repeat(12, 1fr);
  gap: 1.5rem; max-width: 1280px; margin-inline: auto; padding-inline: 1.5rem;
}
.col-full    { grid-column: 1 / -1; }
.col-half    { grid-column: span 6; }
.col-third   { grid-column: span 4; }
.col-quarter { grid-column: span 3; }
@media (max-width: 768px) { .grid-12 > * { grid-column: 1 / -1; } }
```

##### Auto-Fit Grid (no media queries needed)

```css
.grid-auto { display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 1.5rem; }
```

##### Named Grid Areas

```css
.page-layout {
  display: grid; grid-template-columns: 250px 1fr 300px;
  grid-template-rows: auto 1fr auto; min-height: 100dvh;
  grid-template-areas: "header header header" "sidebar main aside" "footer footer footer";
}
.header { grid-area: header; } .sidebar { grid-area: sidebar; }
.main { grid-area: main; } .aside { grid-area: aside; } .footer { grid-area: footer; }
@media (max-width: 1024px) {
  .page-layout { grid-template-columns: 1fr; grid-template-areas: "header" "main" "sidebar" "aside" "footer"; }
}
```

---

#### Step 2: Flexbox Layout Patterns

##### Navbar
```css
.navbar { display: flex; align-items: center; justify-content: space-between; padding: 1rem 2rem; gap: 2rem; }
```

##### Centered Content Page
```css
.centered-page { display: flex; flex-direction: column; align-items: center; min-height: 100dvh; }
.centered-page main { flex: 1; width: 100%; max-width: 65ch; padding: 2rem; }
```

##### Card Row with Equal Heights
```css
.card-row { display: flex; flex-wrap: wrap; gap: 1.5rem; }
.card-row > * { flex: 1 1 260px; display: flex; flex-direction: column; } /* wraps instead of squashing on mobile */
.card-row .card-footer { margin-top: auto; }
```

---

#### Step 3: Bento Grid Layouts

##### Basic Bento

```css
.bento { display: grid; grid-template-columns: repeat(4, 1fr); grid-auto-rows: 200px; gap: 1rem; }
.bento-large { grid-column: span 2; grid-row: span 2; }
.bento-wide  { grid-column: span 2; }
.bento-tall  { grid-row: span 2; }
```

##### Feature Showcase Bento

```css
.bento-showcase {
  display: grid; grid-template-columns: repeat(6, 1fr);
  grid-template-rows: repeat(4, 180px); gap: 1rem; padding: 1rem;
}
.bento-showcase > :nth-child(1) { grid-column: 1 / 4; grid-row: 1 / 3; }
.bento-showcase > :nth-child(2) { grid-column: 4 / 7; grid-row: 1 / 2; }
.bento-showcase > :nth-child(5) { grid-column: 1 / 3; grid-row: 3 / 5; }
.bento-showcase > * { border-radius: 1rem; padding: 1.5rem; overflow: hidden; background: var(--gray-100); }
@media (max-width: 768px) {
  .bento-showcase { grid-template-columns: 1fr 1fr; grid-template-rows: auto; }
  .bento-showcase > * { grid-column: auto !important; grid-row: auto !important; }
}
```

##### Bento Card Styling

```css
.bento-card { border-radius: 1.25rem; padding: 2rem; overflow: hidden; position: relative; display: flex; flex-direction: column; justify-content: space-between; }
.bento-card--gradient { background: linear-gradient(135deg, var(--brand-100), var(--brand-50)); }
.bento-card--dark { background: var(--gray-900); color: var(--gray-50); }
```

---

#### Step 4: Whitespace as a Design Element

##### Spacing Scale

Same scale as the design-system skill: `--space-N` = N × 4px. Do not redefine it if the project already has one.

```css
:root {
  --space-1: 0.25rem; --space-2: 0.5rem; --space-3: 0.75rem; --space-4: 1rem;
  --space-5: 1.25rem; --space-6: 1.5rem; --space-8: 2rem; --space-10: 2.5rem;
  --space-12: 3rem; --space-16: 4rem; --space-20: 5rem; --space-24: 6rem;
}
section { padding-block: clamp(4rem, 8vw, 8rem); }
.hero { padding-block: clamp(6rem, 12vw, 12rem); }
```

##### Density Guidelines
- Dense UI (dashboards): 4-8px gaps, 12-16px padding
- Standard UI (apps): 8-16px gaps, 16-24px padding
- Marketing / editorial: 16-32px gaps, 32-64px section padding
- Luxury / premium: double everything

---

#### Step 5: Visual Hierarchy Techniques

Ranked by impact (strongest to weakest):

1. **Size** -- Make the most important element the largest
2. **Color and Contrast** -- High contrast draws the eye; brand color for CTAs, muted grays for secondary
3. **Weight and Typeface** -- Bold signals importance
4. **Position** -- Top-left gets read first (LTR); place key content above the fold
5. **Proximity and Grouping** -- Related items close together, clear separation for unrelated
6. **Negative Space** -- Whitespace increases visual weight

##### Section Header Pattern

```css
.section-header { max-width: 600px; margin-inline: auto; text-align: center; margin-bottom: var(--space-16); }
.section-label { font-size: var(--text-sm); font-weight: 600; text-transform: uppercase; letter-spacing: 0.08em; color: var(--brand-600); margin-bottom: var(--space-3); } /* 600: small text needs 4.5:1 */
.section-title { font-size: var(--text-4xl); font-weight: 800; line-height: 1.1; color: var(--gray-900); margin-bottom: var(--space-4); }
.section-description { font-size: var(--text-lg); color: var(--gray-500); line-height: 1.6; }
```

---

#### Step 6: Reading Patterns

##### F-Pattern (Text-Heavy Pages)
Users scan across the top, partway across the middle, then down the left. Place key info in first two paragraphs, start sections with bold keywords, use left-aligned headings.

##### Z-Pattern (Landing Pages)
Users scan: top-left logo > top-right nav > diagonal to center CTA > bottom. Build landing pages along this diagonal.

---

#### Step 7: Rule of Thirds and Asymmetric Layouts

Place focal points at 1/3 intersections, not dead center. Slightly off-center placement feels more dynamic.

```css
.hero-content { display: grid; grid-template-columns: 2fr 1fr; align-items: center; min-height: 80vh; }
```

##### Asymmetric Split (60/40)

```css
.asymmetric { display: grid; grid-template-columns: 1.5fr 1fr; gap: 4rem; align-items: center; }
.asymmetric--reversed { grid-template-columns: 1fr 1.5fr; }
```

##### Offset Grid

```css
.offset-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 2rem; }
.offset-grid > :nth-child(3n+2) { transform: translateY(3rem); }
.offset-grid { padding-bottom: 3rem; } /* transform doesn't reserve space */
@media (max-width: 768px) { .offset-grid { grid-template-columns: 1fr; } .offset-grid > * { transform: none; } }
```

---

#### Step 8: Responsive Strategies

##### Stack Pattern (auto-responsive)
```css
.layout { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 350px), 1fr)); gap: 1.5rem; }
```

##### Reflow Pattern
```css
.reflow { display: grid; grid-template-columns: repeat(3, 1fr); gap: 1.5rem; }
@media (max-width: 768px) { .reflow { grid-template-columns: repeat(2, 1fr); } }
@media (max-width: 480px) { .reflow { grid-template-columns: 1fr; } }
```

---

#### Step 9: Container Query Layouts

```css
.card-container { container-type: inline-size; container-name: card; }
.card { display: flex; flex-direction: column; }
@container card (min-width: 500px) {
  .card { flex-direction: row; align-items: center; gap: 2rem; }
  .card-image { flex: 0 0 200px; }
}
```

---

#### Step 10: Aspect Ratio for Consistent Media

```css
.thumbnail { aspect-ratio: 16 / 9; object-fit: cover; border-radius: 0.75rem; width: 100%; }
.avatar { aspect-ratio: 1; object-fit: cover; border-radius: 50%; }
/* Common ratios: 1:1 avatars, 4:3 cards, 16:9 video, 3:2 photos, 21:9 cinematic */
```

---

#### Quick Reference: Layout Selection Guide

| Content type          | Recommended layout                 |
|-----------------------|------------------------------------|
| Landing page          | Single column + full-width sections|
| Blog / article        | Centered single column, max 65ch   |
| Dashboard             | 12-column grid or sidebar + main   |
| Feature showcase      | Bento grid                         |
| Card listing          | Auto-fit grid                      |
| Portfolio             | Masonry or offset grid             |
| Documentation         | Sidebar nav + centered content     |
| E-commerce product    | 2-col asymmetric (image + details) |

---

#### Verify the Layout

Never ship a layout you haven't looked at. Render the page and screenshot it at three widths, then view each image with Read:

```bash
for w in 375 768 1440; do
  npx playwright screenshot --full-page --viewport-size=$w,900 "file://$PWD/index.html" layout-$w.png
done
```

Check each screenshot for: one clear focal point per section, consistent left edges and gutters, no horizontal overflow (in the browser: `document.documentElement.scrollWidth > innerWidth` must be false), sensible stacking order on mobile (DOM order = reading order; don't reorder visually with `order`/grid placement in a way that breaks keyboard tab order), and no orphaned single card on the last grid row. Fix and re-screenshot until clean.

---

## SKILL `skills/design-critique`
Source: https://github.com/ArnavPuri/designskills/blob/main/skills/design-critique/SKILL.md

---
name: design-critique
description: >
  Critique an existing design (web page, HTML/React UI, screenshot, generated image,
  or Figma frame) with a repeatable procedure: capture it (Playwright screenshots or
  Read for images), run automated checks (axe, style inventory), score against a
  weighted rubric, and output severity-ranked fixes with code, then re-verify.
  Use after any design is produced or when asked to review one. Trigger phrases: "design critique", "review design",
  "improve design", "design audit", "design feedback", "evaluate UI",
  "design score", "accessibility audit", "visual review", "design assessment"
license: MIT
---

### Design Critique

Systematically evaluate existing designs and provide specific, actionable improvements with code.

#### Prerequisites

- Read `.agents/design-context.md` (see `design-context`) for brand colors, fonts, style archetype, audience, and tone. "On-brand" is judged against this file, not taste. If it doesn't exist, say the Consistency/Aesthetics scores are judged without brand context.
- Understand the project's purpose, audience, and the one action the design should drive.
- Never critique from source code alone. Look at the rendered result first (Step 0).

---

#### Step 0: Capture the Artifact (Always First)

| Artifact | How to look at it |
|----------|-------------------|
| HTML file / local dev server / URL | Run the capture script below, then Read every PNG it writes |
| PNG/JPG/WebP (screenshot, generated image, poster) | Read the file. For small details, crop/zoom with Pillow (`Image.open(p).crop(box).resize(...)`) and Read the crop |
| Figma frame | Figma MCP `get_screenshot` (plus `get_variable_defs` for tokens) if connected; otherwise ask for an export |
| React/Vue component | Render it in the project's dev server or Storybook, then treat as a URL |

**Capture script** -- bundled at `<design-critique>/scripts/audit.mjs` (`<design-critique>` is this skill's directory). Needs Playwright with Chromium; `npm i -D axe-core` enables offline accessibility checks (otherwise it loads axe from a CDN):

```bash
node <design-critique>/scripts/audit.mjs <url-or-html-file> audit/            # 375, 768, 1440 px
node <design-critique>/scripts/audit.mjs http://localhost:3000 audit/ --widths 390,1280
```

It writes `{mobile,tablet,desktop}-fold.png` (first impression), `*-full.png`, `desktop-dark-fold.png`, and `report.json` (also printed), containing:

| Section | What it measures |
|---------|------------------|
| `widths.<name>` | Horizontal overflow, font sizes / families / text colors in use (consistency), off-4px-grid spacing, tap targets under 24px, text failing WCAG contrast against its nearest solid background, text sitting on images (check those by eye) |
| `darkMode` | Contrast failures with `prefers-color-scheme: dark` |
| `structure` | `lang`, viewport meta, h1 count, skipped heading levels, images without `alt`, unlabeled form controls, lazy-loaded images in the first viewport (LCP risk), animation with no `prefers-reduced-motion` rule |
| `axe` | axe-core violations: rule id, impact, count, first selector |

Treat the numbers as evidence, not verdicts: a contrast "failure" on a disabled control or decorative text may be fine; say so explicitly.

**Procedure** (same order every time, so critiques are comparable):
1. Look at `desktop-fold.png` for 5 seconds' worth: write down what you noticed first, second, third, and what the page is asking you to do. That is your hierarchy evidence.
2. Walk Steps 1-7 using the screenshots plus the JSON. Every finding must cite evidence: a screenshot region, a measured value, or an axe rule id.
3. Assign severity (Step 8), score (Step 10), and write the report.
4. After fixes are applied, re-run the capture and compare before/after screenshots (Step 9).

For static images (posters, ads, social graphics, generated images) there is no DOM: skip keyboard/performance checks, estimate contrast by sampling pixel colors with Pillow (`im.getpixel((x, y))`) and the WCAG formula, and also judge the image at its real display size (e.g. downscale a thumbnail to 320px wide and Read it). To fix a generated image, give concrete edit instructions for the `image-generation` skill rather than CSS.

---

#### Step 1: Visual Hierarchy Assessment

Evaluate how effectively the design guides the user's eye.

##### Checklist

- [ ] **Primary focal point**: Is there one clear element that draws attention first?
- [ ] **Secondary elements**: Can you identify a clear 2nd and 3rd level of importance?
- [ ] **Size contrast**: Is the most important element the largest? Is there enough size difference between levels?
- [ ] **Color contrast**: Does the primary CTA use the strongest color? Are secondary elements visually receded?
- [ ] **Weight contrast**: Do headings feel heavier than body text?
- [ ] **Whitespace**: Does the most important element have the most breathing room?
- [ ] **Reading flow**: Does the layout follow an F-pattern (content) or Z-pattern (landing page)?

##### Common Fixes

```css
/* Problem: All elements same visual weight */
/* Fix: Create clear hierarchy with size and color */

/* Before: flat hierarchy */
.heading { font-size: 1.5rem; color: #333; }
.subheading { font-size: 1.25rem; color: #333; }
.body { font-size: 1rem; color: #333; }

/* After: clear hierarchy */
.heading { font-size: 2.5rem; font-weight: 800; color: var(--gray-900); letter-spacing: -0.02em; }
.subheading { font-size: 1.25rem; font-weight: 500; color: var(--gray-500); }
.body { font-size: 1rem; font-weight: 400; color: var(--gray-700); line-height: 1.65; }
```

---

#### Step 2: Color Usage Evaluation

##### Checklist

- [ ] **Palette cohesion**: Are all colors from the same family/system or do some feel random?
- [ ] **Meaningful color**: Does each color serve a purpose (brand, semantic, decorative)?
- [ ] **Color count**: Are there too many colors? (Aim for 1-2 brand + 4 semantic + neutrals.)
- [ ] **Contrast ratios**: Does all text meet WCAG AA (4.5:1 normal; 3:1 for ≥24px or ≥18.66px bold)? Use axe's `color-contrast` results; for text over images/gradients, measure the worst spot in the screenshot.
- [ ] **Consistent semantic colors**: Is red always error? Green always success?
- [ ] **Dark mode**: If present, are colors adapted (not just inverted)?
- [ ] **Color-only information**: Is any information conveyed by color alone? (It should not be.)

##### Common Fixes

```css
/* Problem: Text fails contrast check */
/* Before: light gray on white */
.muted-text { color: #aaa; } /* ~2.3:1 on white -- FAILS AA */

/* Fix: darken until AA passes */
.muted-text { color: #737373; } /* 4.74:1 on white -- passes AA (design-context Neutral 500) */

/* Problem: Link indistinguishable from text */
/* Fix: underline + color */
a { color: var(--brand-500); text-decoration: underline; text-underline-offset: 2px; }
```

---

#### Step 3: Typography Consistency Check

##### Checklist

- [ ] **Font count**: Max 2 typefaces (3 with monospace). More feels chaotic.
- [ ] **Size scale**: Do sizes follow a consistent scale ratio or are they arbitrary?
- [ ] **Weight usage**: Are only 2-3 weights used? (400, 600, 700 is a good set.)
- [ ] **Line height**: Is body text 1.5-1.75? Are headings 1.1-1.3?
- [ ] **Line length**: Is body text constrained to 45-75 characters per line?
- [ ] **Consistency**: Same element types use same styles throughout?
- [ ] **Text wrap**: Are headings using `text-wrap: balance` (no single-word last lines)?
- [ ] **Scale evidence**: The capture JSON `fontSizes` should show roughly 5-8 distinct sizes; 12+ means no scale.
- [ ] **Responsive**: Does text scale appropriately on mobile?

##### Common Fixes

```css
/* Problem: Line length too long */
/* Before: text spans full 1400px container */
.content { max-width: 1400px; }

/* Fix: constrain prose */
.content { max-width: 1400px; }
.content .prose { max-width: 65ch; }

/* Problem: Arbitrary font sizes -- Fix: adopt the typography skill's modular scale */
:root {
  --type-ratio: 1.25; /* design-context Scale Ratio */
  --text-base: 1rem;
  --text-lg: calc(var(--text-base) * var(--type-ratio));
  --text-xl: calc(var(--text-lg) * var(--type-ratio)); /* ...see typography Step 1 */
}
```

---

#### Step 4: Spacing and Alignment Audit

##### Checklist

- [ ] **Consistent spacing**: Are gaps between similar elements the same?
- [ ] **Spacing scale**: Do spacings use a base unit (4px or 8px multiples)?
- [ ] **Alignment**: Are elements aligned to a grid? Left edges lining up?
- [ ] **Proximity**: Are related items closer together than unrelated items?
- [ ] **Padding balance**: Is internal padding consistent within components?
- [ ] **Vertical rhythm**: Is there a consistent rhythm to the vertical spacing?
- [ ] **Edge consistency**: Are page margins consistent across sections?

##### Common Fixes

```css
/* Problem: Inconsistent spacing */
/* Before: random pixel values */
.card { padding: 17px; margin-bottom: 23px; }
.section { padding: 45px 30px; }

/* Fix: use a 4px/8px scale */
.card { padding: var(--space-5); margin-bottom: var(--space-6); }
.section { padding: var(--space-12) var(--space-8); }

/* Problem: Misaligned elements */
/* Fix: use consistent padding and max-width */
.container {
  max-width: 1200px;
  margin-inline: auto;
  padding-inline: var(--space-6);
}
```

---

#### Step 5: Accessibility Review

##### Contrast

- [ ] Normal text: 4.5:1 minimum contrast ratio.
- [ ] Large text (≥24px, or ≥18.66px bold): 3:1 minimum.
- [ ] UI components (borders, icons): 3:1 against adjacent colors.
- [ ] Focus indicators: 3:1 against adjacent background.

##### Keyboard Navigation

- [ ] All interactive elements are focusable.
- [ ] Focus order follows visual order.
- [ ] Focus indicator is visible and has sufficient contrast.
- [ ] No keyboard traps (user can always tab away).
- [ ] Skip-to-content link exists.

##### Screen Reader

- [ ] Images have meaningful alt text (or `alt=""` if decorative).
- [ ] Form inputs have associated labels.
- [ ] Icon-only buttons have `aria-label`.
- [ ] Headings form a logical outline (no skipped levels).
- [ ] Dynamic content changes are announced (aria-live regions).

##### Common Fixes

```css
/* Problem: Custom focus style removed */
/* Before */
*:focus { outline: none; } /* NEVER DO THIS */

/* Fix: custom but visible focus */
*:focus-visible {
  outline: 2px solid var(--brand-500);
  outline-offset: 2px;
}

/* Problem: No skip link */
/* Fix: */
.skip-link {
  position: absolute;
  top: -100%;
  left: 0;
  padding: 0.5rem 1rem;
  background: var(--brand-500);
  color: white;
  z-index: 9999;
}

.skip-link:focus {
  top: 0;
}
```

```html
<a href="#main-content" class="skip-link">Skip to main content</a>
```

---

#### Step 6: Responsive Behavior Check

##### Checklist

- [ ] **Mobile layout**: Does the layout stack sensibly on small screens?
- [ ] **Touch targets**: At least 24x24px (WCAG 2.2 AA, SC 2.5.8; see `smallTargets` in the JSON); 44x44px recommended on mobile.
- [ ] **Text readability**: Is body text at least 16px on mobile (no zoom needed)?
- [ ] **Horizontal scroll**: Is there any horizontal overflow?
- [ ] **Images**: Do images resize appropriately (max-width: 100%)?
- [ ] **Navigation**: Is mobile navigation accessible and usable?
- [ ] **Breakpoints**: Do layouts transition smoothly between breakpoints?

##### Common Fixes

```css
/* Problem: Fixed widths cause overflow */
/* Before */
.card { width: 400px; }

/* Fix: flexible with max */
.card { width: 100%; max-width: 400px; }

/* Problem: Small touch targets */
/* Before */
.icon-button { width: 24px; height: 24px; }

/* Fix: larger hit area, same visual icon (works with box-sizing: border-box) */
.icon-button {
  min-width: 44px;
  min-height: 44px;
  display: inline-grid;
  place-items: center;
}

/* Problem: Images overflow container */
img {
  max-width: 100%;
  height: auto;
}
```

---

#### Step 7: Performance Impact Assessment

##### Checklist

- [ ] **Font loading**: Using `font-display: swap`? Preloading critical fonts?
- [ ] **Image formats**: Using AVIF/WebP with fallbacks, and `srcset` + `sizes` so phones don't download desktop images?
- [ ] **Image sizing**: Are images sized appropriately (not 4000px for a 400px display)?
- [ ] **Animation performance**: Animations using only `transform` and `opacity`?
- [ ] **CSS efficiency**: Any redundant or overriding styles?
- [ ] **Layout shifts**: Are dimensions reserved for images/embeds (aspect-ratio, width/height)?
- [ ] **Excessive shadows/blurs**: Are there complex box-shadows on frequently painted elements?

##### Common Fixes

```css
/* Problem: Animation causes layout recalculation */
/* Before */
.card:hover { margin-top: -5px; }  /* triggers layout */

/* Fix: use transform */
.card:hover { transform: translateY(-5px); }  /* GPU composited */

/* Problem: Layout shift from images */
/* Fix: put the intrinsic size in HTML (<img width="1600" height="900">), then: */
img { max-width: 100%; height: auto; }
```

---

#### Step 8: Severity and Recommendation Format

##### Severity Levels (assign exactly one per issue)

| Severity | Criteria | Examples |
|----------|----------|----------|
| **Critical** | Blocks a user from completing the core task, or fails WCAG A/AA on core content | Body text 2.3:1, CTA invisible on mobile, keyboard trap, horizontal scroll on mobile, missing labels on form fields |
| **High** | Core task works but is noticeably harder, or the design undermines its main goal | No clear primary CTA, competing focal points, off-brand colors/fonts, tap targets < 24px |
| **Medium** | Visible polish/consistency problem most users feel but can work around | 10+ font sizes, off-grid spacing, inconsistent radii, weak secondary hierarchy |
| **Low** | Refinement a designer would notice | Heading widows, slightly loose letter-spacing, minor alignment drift |

Order the fix list by severity, then by impact ÷ effort within a severity.

##### Recommendation Format

```
##### [Severity] Issue: [What's wrong]
**Category**: Hierarchy | Color | Typography | Spacing | Accessibility | Responsive | Performance
**Evidence**: [screenshot + region, measured value, or axe rule id]
**Problem**: [1-2 sentences: what's wrong and why it matters]
**Fix**: [Specific CSS/HTML using the project's tokens]
**Impact**: [What improves]
```

##### Example

```
##### [High] Issue: Hero headline, subtitle, and CTA compete for attention
**Category**: Hierarchy
**Evidence**: desktop-fold.png -- headline 28px/600, subtitle 24px/600, CTA is a gray outline button
**Problem**: Nothing reads first, and the only action looks secondary.
**Fix**: .hero-headline { font-size: clamp(2.5rem, 5vw + 1rem, 5rem); font-weight: 800; }
         .hero-subtitle { font-size: var(--text-xl); color: var(--text-secondary); max-width: 50ch; }
         .hero-cta { background: var(--interactive-primary); color: white; }
**Impact**: Headline -> value prop -> CTA reads in order within 3 seconds.
```

---

#### Step 9: Before/After Verification

A critique is not done until the fixes are checked on the rendered page.

1. For each fix, show the current CSS (before) and the improved CSS (after), and say what changed and why. Use existing tokens (`--space-*`, `--text-*`, `--bg-*`, `--text-primary`, `--interactive-primary`, `--radius-*`, `--shadow-*`); never introduce new hard-coded values.
2. If you applied the fixes, re-run the capture script into a new folder and Read the before and after screenshots of the same viewport side by side.
3. Confirm every Critical/High issue is resolved (axe violations gone, overflow false, targets ≥ 24px) and nothing regressed at the other widths or in dark mode. Re-score only after this check.

---

#### Step 10: Scoring Framework

Rate the design across these dimensions (1-10 scale):

##### Categories

| Category       | Weight | What to evaluate (checklist steps)                 |
|----------------|--------|---------------------------------------------------|
| **Hierarchy**  | 25%    | Clear focal points, scannable, directed flow (Step 1, 5-second test) |
| **Consistency**| 25%    | Spacing scale, color system, type system, brand match (Steps 2-4, capture JSON) |
| **Aesthetics** | 25%    | Color harmony, whitespace, polish, fit to style archetype |
| **Usability**  | 25%    | Accessibility, responsiveness, clarity, performance (Steps 5-7, axe) |

Overall = weighted average, rounded to one decimal. **Caps** keep scores honest: any open Critical issue caps its category at 4 and the overall at 6; any open High issue caps its category at 7. Aesthetics must cite at least one concrete observation, not just "looks modern."

##### Scoring Rubric

| Score | Meaning                                               |
|-------|-------------------------------------------------------|
| 1-2   | Fundamentally broken. Major rework needed.            |
| 3-4   | Significant issues. Multiple areas need attention.    |
| 5-6   | Functional but unpolished. Clear improvement areas.   |
| 7-8   | Good. Minor refinements would elevate it.             |
| 9-10  | Excellent. Professional quality, well-executed.       |

##### Report Template

```
#### Design Critique Report

##### Overall Score: X/10

| Category    | Score | Notes                                |
|-------------|-------|--------------------------------------|
| Hierarchy   | X/10  | [brief note]                         |
| Consistency | X/10  | [brief note]                         |
| Aesthetics  | X/10  | [brief note]                         |
| Usability   | X/10  | [brief note]                         |

##### Top 3 Strengths
1. [What's working well]
2. [What's working well]
3. [What's working well]

##### Issues by Severity
| # | Severity | Category | Issue | Evidence |
|---|----------|----------|-------|----------|
| 1 | Critical | ...      | ...   | ...      |

##### Fixes (in priority order, with code -- Step 8 format)

##### Quick Wins (< 5 min each)
- [Small change, big impact]
- [Small change, big impact]
```

---

#### Critique Process Summary

0. **Capture** the artifact (Step 0) and look at the screenshots before reading code.
1. **Read design context** and understand goals.
2. **Assess visual hierarchy**: Is there a clear 1-2-3 priority?
3. **Evaluate colors**: Cohesive? Accessible? Purposeful?
4. **Check typography**: Consistent scale? Good line length? Readable?
5. **Audit spacing**: Using a system? Aligned? Consistent?
6. **Review accessibility**: Contrast, focus, labels, keyboard?
7. **Test responsive**: Mobile stacking, touch targets, overflow?
8. **Check performance**: Animations efficient? Images sized? Fonts loaded?
9. **Provide specific fixes**: Always include code, never just describe.
10. **Score and prioritize**: Assign severity, apply caps, rank fixes.
11. **Re-verify**: Re-capture after fixes and confirm Critical/High issues are gone (Step 9).

---

## SKILL `skills/motion-design`
Source: https://github.com/ArnavPuri/designskills/blob/main/skills/motion-design/SKILL.md

---
name: motion-design
description: >
  UI animation and micro-interactions in CSS/JS: duration and easing tokens,
  hover/press feedback, page and view transitions, scroll-driven reveals, loaders,
  staggering, reduced-motion handling, and performance. Use for motion in web/app
  interfaces (not video or animated image generation). Trigger phrases: "animation", "micro-interaction",
  "motion design", "page transition", "scroll animation", "loading animation",
  "css animation", "hover effect", "skeleton loader", "stagger animation"
license: MIT
---

### Motion Design

Add purposeful animation and micro-interactions that enhance UX without compromising performance.

#### Prerequisites

- Read `.agents/design-context.md` (see `design-context`): the style archetype sets motion character (Minimal/Corporate = short, no overshoot; Playful = springs allowed; Luxurious = slower, smooth ease-out).
- If a design system exists, use its transition tokens. The token names below (`--duration-*`, `--ease-*`) are the same ones the design-system skill defines.
- Always respect `prefers-reduced-motion`.

---

#### Step 1: Animation Principles for UI

##### The Three Rules
1. **Every animation must have a purpose**: Guide attention, provide feedback, show relationships, or convey state change.
2. **Faster is almost always better**: UI animations should be 100-500ms.
3. **Animate what changes**: Only animate properties that are actually changing.

##### Duration Guidelines

| Action                    | Duration    |
|---------------------------|-------------|
| Button hover/press        | 100-150ms   |
| Toggle/switch             | 200ms       |
| Dropdown/menu open        | 200-250ms   |
| Modal/dialog appear       | 250-300ms   |
| Page transition           | 300-400ms   |
| Expand/collapse           | 250-350ms   |
| Loading spinner cycle     | 700-1200ms  |

Exits should be ~20-30% shorter than the matching entrance (e.g. modal in 250ms, out 200ms). Large or long-distance movement takes longer than small; mobile durations are typically shorter than desktop/tablet.

##### Easing Functions

```css
:root {
  --duration-fast: 100ms; --duration-normal: 200ms; --duration-slow: 300ms; --duration-slower: 500ms;

  --ease-out: cubic-bezier(0, 0, 0.2, 1);        /* Decelerate: ENTER */
  --ease-in: cubic-bezier(0.4, 0, 1, 1);          /* Accelerate: EXIT */
  --ease-in-out: cubic-bezier(0.4, 0, 0.2, 1);    /* Standard: MOVE */
  --ease-spring: cubic-bezier(0.34, 1.56, 0.64, 1);    /* Bouncy overshoot */
  --ease-bounce: cubic-bezier(0.68, -0.55, 0.27, 1.55); /* Strong bounce */
}
```

Use ease-out for entrances, ease-in for exits, ease-in-out for moves, spring for playful feedback.

---

#### Step 2: Micro-Interaction Patterns

##### Button Press

```css
.btn {
  transition: transform 0.1s var(--ease-out), background-color 0.15s var(--ease-out), box-shadow 0.15s var(--ease-out);
}
.btn:hover { box-shadow: 0 4px 12px oklch(from var(--interactive-primary) l c h / 0.3); }
.btn:active { transform: scale(0.97); }
```

##### Toggle Switch

```css
.toggle-track { width: 44px; height: 24px; background: var(--gray-300); border-radius: 12px; padding: 2px; cursor: pointer; transition: background-color 0.2s var(--ease-out); }
.toggle-thumb { width: 20px; height: 20px; background: white; border-radius: 50%; transition: transform 0.2s var(--ease-spring); }
.toggle-input:checked + .toggle-track { background: var(--brand-500); }
.toggle-input:checked + .toggle-track .toggle-thumb { transform: translateX(20px); }
.toggle-input:focus-visible + .toggle-track { outline: 2px solid var(--interactive-primary); outline-offset: 2px; }
```

`.toggle-input` must be a real `<input type="checkbox" role="switch">` inside a `<label>`, visually hidden (not `display: none`) so it stays keyboard- and screen-reader-operable.

##### Like/Heart Animation

```css
.like-btn.is-liked .heart-icon { animation: like-pop 0.4s var(--ease-spring); color: #ef4444; fill: currentColor; }
@keyframes like-pop { 0% { transform: scale(1); } 30% { transform: scale(1.3); } 60% { transform: scale(0.9); } 100% { transform: scale(1); } }
```

---

#### Step 3: Page Transition Animations

##### Slide Up and Fade

```css
.page-enter { animation: slideUpFade 0.4s var(--ease-out) both; }
@keyframes slideUpFade {
  from { opacity: 0; transform: translateY(20px); }
  to   { opacity: 1; transform: translateY(0); }
}
```

##### View Transitions API (Modern)

```css
/* Cross-document (MPA, same origin): opt in on BOTH pages */
@view-transition { navigation: auto; }
::view-transition-old(root) { animation: vt-fade-out 0.2s var(--ease-in) both; }
::view-transition-new(root) { animation: vt-fade-in 0.3s var(--ease-out) both; }
@keyframes vt-fade-out { to { opacity: 0; } }
@keyframes vt-fade-in { from { opacity: 0; } }
.hero-image { view-transition-name: hero; } /* must be unique on the page */
@media (prefers-reduced-motion: reduce) { ::view-transition-group(*), ::view-transition-old(*), ::view-transition-new(*) { animation: none !important; } }
```

For SPAs, wrap the DOM update: `document.startViewTransition ? document.startViewTransition(update) : update();`. Browsers without support simply skip the animation.

---

#### Step 4: Scroll-Triggered Animations

##### CSS-Only with `animation-timeline`

```css
@supports (animation-timeline: view()) {
  @media (prefers-reduced-motion: no-preference) {
    .scroll-reveal { animation: reveal linear both; animation-timeline: view(); animation-range: entry 0% entry 100%; }
  }
}
@keyframes reveal { from { opacity: 0; transform: translateY(40px); } to { opacity: 1; transform: translateY(0); } }
```

`animation-timeline` must come after the `animation` shorthand (the shorthand resets it). Content stays fully visible where scroll-driven animations are unsupported.

##### Intersection Observer Approach

```css
/* Hide only when JS is running, so content is never lost without JS */
.js .reveal { opacity: 0; transform: translateY(30px); transition: opacity 0.6s var(--ease-out), transform 0.6s var(--ease-out); }
.js .reveal.is-visible { opacity: 1; transform: translateY(0); }
```

```js
document.documentElement.classList.add('js');
const observer = new IntersectionObserver((entries) => {
  entries.forEach(entry => {
    if (entry.isIntersecting) { entry.target.classList.add('is-visible'); observer.unobserve(entry.target); }
  });
}, { threshold: 0.1 });
document.querySelectorAll('.reveal').forEach(el => observer.observe(el));
```

---

#### Step 5: Loading Animations

##### Skeleton Loader

```css
.skeleton { background: var(--gray-200); border-radius: var(--radius-md); position: relative; overflow: hidden; }
.skeleton::after {
  content: ''; position: absolute; inset: 0;
  background: linear-gradient(90deg, transparent, oklch(1 0 0 / 0.4), transparent);
  animation: shimmer 1.5s infinite;
}
@keyframes shimmer { from { transform: translateX(-100%); } to { transform: translateX(100%); } }
.skeleton-text { height: 1em; margin-bottom: 0.75em; }
.skeleton-text:last-child { width: 60%; }
.skeleton-avatar { width: 48px; height: 48px; border-radius: 50%; }
```

##### Spinner

```css
.spinner { width: 24px; height: 24px; border: 3px solid var(--gray-200); border-top-color: var(--brand-500); border-radius: 50%; animation: spin 0.7s linear infinite; }
@keyframes spin { to { transform: rotate(360deg); } }
```

##### Three-Dot Bounce

```css
.dots-loader { display: flex; gap: 4px; }
.dots-loader span { width: 8px; height: 8px; background: var(--brand-500); border-radius: 50%; animation: dot-bounce 1.2s ease-in-out infinite; }
.dots-loader span:nth-child(2) { animation-delay: 0.15s; }
.dots-loader span:nth-child(3) { animation-delay: 0.3s; }
@keyframes dot-bounce { 0%, 80%, 100% { transform: scale(0.6); opacity: 0.4; } 40% { transform: scale(1); opacity: 1; } }
```

---

#### Step 6: CSS Animation Techniques

##### Transition vs Animation
- **`transition`**: For state changes (hover, focus, class toggle). A-to-B.
- **`animation`**: For multi-step sequences, continuous effects, or entrance animations.

##### Animation Fill Modes

| Value     | Behavior                                              |
|-----------|-------------------------------------------------------|
| none      | Reverts to original state after animation             |
| forwards  | Stays at the last keyframe                            |
| backwards | Applies first keyframe during delay period            |
| both      | Combines forwards + backwards. Usually what you want  |

---

#### Step 7: Spring Physics with CSS

```css
:root {
  --spring-gentle: cubic-bezier(0.34, 1.2, 0.64, 1);   /* Slight overshoot */
  --spring-medium: cubic-bezier(0.34, 1.56, 0.64, 1);   /* Noticeable bounce */
  --spring-strong: cubic-bezier(0.22, 1.8, 0.36, 1);    /* Dramatic bounce */
  --spring-snappy: cubic-bezier(0.075, 0.82, 0.165, 1); /* Not a spring: fast ease-out (easeOutCirc), no overshoot */
}
```

For multi-bounce, use keyframes:

```css
@keyframes spring-bounce {
  0% { transform: scale(0.8); } 40% { transform: scale(1.08); }
  60% { transform: scale(0.97); } 80% { transform: scale(1.02); } 100% { transform: scale(1); }
}
```

---

#### Step 8: Reduced Motion

##### Global Reduced Motion

```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important; animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important; scroll-behavior: auto !important;
  }
}
```

Preferred approach: replace motion with non-motion transitions (e.g., opacity changes instead of transforms). The global rule above is a safety net: it also stops spinners after one turn, so give loaders a non-rotating fallback (pulsing opacity or "Loading…" text).

For JS-driven animation (Web Animations API, GSAP, Framer Motion), check the preference and listen for changes:

```js
const reduce = matchMedia('(prefers-reduced-motion: reduce)');
const duration = () => (reduce.matches ? 0 : 300);
reduce.addEventListener('change', () => { /* re-read duration(), stop autoplaying loops */ });
```

Also: no flashing more than 3 times per second (WCAG 2.3.1), and any auto-playing motion lasting over 5 seconds needs a pause control (WCAG 2.2.2).

---

#### Step 9: Performance Optimization

##### The Golden Rule
Only animate `transform` and `opacity`. These are GPU-composited and do not trigger layout or paint.

##### Property Cost

| Property        | Layout | Paint | Composite | Performance |
|-----------------|--------|-------|-----------|-------------|
| transform       | No     | No    | Yes       | Excellent   |
| opacity         | No     | No    | Yes       | Excellent   |
| filter          | No     | Often | Varies    | Good (blur is costly on large areas) |
| box-shadow      | No     | Yes   | No        | Moderate    |
| width/height    | Yes    | Yes   | No        | Poor        |
| top/left        | Yes    | Yes   | No        | Poor        |

Use `will-change` sparingly -- only on elements about to animate, remove when done. Do NOT set on many elements permanently.

---

#### Step 10: Stagger Animations for Lists

##### Dynamic Stagger with Custom Properties

```css
.stagger-list > * {
  animation: stagger-in 0.4s var(--ease-out) both;
  animation-delay: calc(var(--index, 0) * 60ms);
}
@keyframes stagger-in { from { opacity: 0; transform: translateY(20px); } to { opacity: 1; transform: translateY(0); } }
```

```html
<ul class="stagger-list">
  <li style="--index: 0">Item 1</li>
  <li style="--index: 1">Item 2</li>
  <li style="--index: 2">Item 3</li>
</ul>
```

##### Stagger Rules
- Total stagger time should not exceed 600ms
- Per-item delay: 40-80ms between items
- Cap the delay after 8-10 items (they can all appear together): `animation-delay: calc(min(var(--index, 0), 8) * 60ms);`

---

#### Quick Reference

1. Every animation needs a purpose: feedback, guidance, or state change.
2. Keep durations short: 100-400ms for most UI interactions.
3. Use ease-out for entrances, ease-in for exits, ease-in-out for moves.
4. Only animate `transform` and `opacity` for best performance.
5. Always implement `prefers-reduced-motion`.
6. Use skeleton loaders for content loading, spinners for actions.
7. Stagger list animations at 40-80ms intervals, total under 600ms.
8. Use `animation: ... both` to maintain end state.
9. Spring easings (`cubic-bezier` with values >1) add personality.
10. Test on low-end devices -- animation that jitters is worse than no animation.

#### Verify the Motion

Motion can't be judged from code. Check it before handing off:

1. **Frames**: with Playwright, capture the element mid-animation and at rest (e.g. `page.screenshot()` right after triggering, then after `await page.waitForTimeout(duration + 50)`), and view both with Read. Confirm the start and end states are correct and nothing jumps or overflows.
2. **Reduced motion**: re-run with `await page.emulateMedia({ reducedMotion: 'reduce' })` (or `browser.newContext({ reducedMotion: 'reduce' })`) and confirm content is visible and static immediately.
3. **Performance**: in DevTools Performance (or `chrome://tracing`), look for long frames and "Layout" during the animation; if present, switch to `transform`/`opacity`.

---

## SKILL `skills/infographic`
Source: https://github.com/ArnavPuri/designskills/blob/main/skills/infographic/SKILL.md

---
name: infographic
description: >
  Standalone infographics that explain data, processes, comparisons, and timelines as a
  shareable graphic, via HTML/CSS/SVG (default when numbers must be exact) or AI image
  generation (illustrative, low-text pieces). Covers color coding, stat
  highlights, SVG charts, and layout templates. Use for a one-piece visual explainer; for
  interactive app dashboards use dashboard-design, for a feed stat post use
  social-media-graphic.
  Trigger phrases: "create an infographic", "design a chart", "data visualization",
  "process flow", "comparison infographic", "timeline design", "stats graphic",
  "infographic design", "visualize data".
license: MIT
---

### Infographic Design

Create compelling data visualizations and infographics. Transform numbers, processes, and comparisons into visually engaging graphics.

**Choosing the path:** chart geometry and numbers drawn by image models are illustrative, not accurate -- bar heights won't match data and digits get garbled. Use HTML/CSS/SVG whenever the graphic plots real data or has more than ~8 short text labels. Use AI generation for illustrated, low-text pieces (icons, scenes, a few big stats), or generate illustrations (`--transparent` cut-outs work well) and lay out data in code around them.

---

#### Step 1: Load Design Context

1. Read `.agents/design-context.md` first -- brand colors (hex), fonts, style archetype
2. If missing, use the `design-context` Default Fallbacks and tell the user defaults were used
3. Infographics rely heavily on a consistent color system for data categories

---

#### AI Image Generation Path

Pipeline/CLI: `image-generation`. Prompt craft, cropping, and text-overlay fallback: `graphic-design` Step 3.

1. Ratios: 2:3 or 9:16 for vertical (Pinterest-style), 1:4 for long-form scroll, 4:5 or 1:1 for feeds, 16:9 for slides. Use `--size 2K` or `4K` -- tall ratios make text tiny
2. Quote every number and label exactly; keep to ~8 short labels. Split long infographics into sections generated separately and stacked in code
3. Read the output PNG and check every number, label, and unit against the source data. Any mismatch is a defect: fix it in a follow-up turn or move that text to a code overlay

##### Example Prompts

- **Statistics Infographic:** "Create an infographic showing [topic] statistics. [number] key metrics displayed as large numbers with icons. [color palette] color scheme. Clean grid layout with section headers. Professional, data-driven design."
- **Process Flow:** "Create a process flow infographic for [process name]. [number] steps connected by arrows. Each step has an icon, title, and one-line description. [color] gradient progression from start to finish. Vertical layout, modern style."
- **Timeline:** "Create a timeline infographic for [subject]. [number] milestones from [start year] to [end year]. Alternating left-right layout along a vertical line. [color palette]. Key dates and brief descriptions at each point."

---

#### Step 2: Identify Infographic Type

| Type | Best For | Layout |
|------|----------|--------|
| **Process Flow** | Step-by-step procedures | Horizontal or vertical chain |
| **Comparison** | Two or more options | Columns or split layout |
| **Statistics** | Key numbers and metrics | Grid of stat cards |
| **Timeline** | Chronological events | Vertical or horizontal line |
| **List / Ranking** | Top N items | Numbered vertical list |
| **Data Chart** | Quantitative data | Bar, pie, line via SVG |
| **Icon Grid** | Category overview | Grid of icon + label pairs |

---

#### Step 3: Color Coding System

Assign colors systematically. Never use random colors for data categories.

##### Palette Types

```css
/* Sequential (ordered data) */
:root { --data-1: #EFF6FF; --data-2: #BFDBFE; --data-3: #60A5FA; --data-4: #2563EB; --data-5: #1E40AF; }

/* Categorical (distinct categories) */
:root { --cat-a: #6366F1; --cat-b: #EC4899; --cat-c: #F59E0B; --cat-d: #10B981; --cat-e: #8B5CF6; --cat-f: #EF4444; }

/* Diverging (positive/negative) */
:root { --neg-strong: #EF4444; --neg-light: #FCA5A5; --neutral: #E5E7EB; --pos-light: #86EFAC; --pos-strong: #22C55E; }
```

##### Color Rules
- Use brand primary for the most important data point
- Use neutrals (gray scale) for context/baseline data
- Chart marks (bars, lines, slices) need 3:1 contrast against the background and adjacent marks (WCAG 1.4.11). Light palette steps (e.g. `--data-1`, `--cat-c` amber) fail on white -- add a darker outline or use them only on dark backgrounds
- Text needs 4.5:1 (3:1 if >=24px or >=18.66px bold)
- Never rely on color alone: label series directly or add patterns/icons (WCAG 1.4.1)
- Maximum 6 distinct colors in a single chart

---

#### Step 4: Process Flow Diagrams

##### Horizontal Process Flow

```css
.process-flow { display: flex; align-items: flex-start; gap: 0; padding: 40px; }
.step { flex: 1; text-align: center; position: relative; padding: 0 20px; }
.step-icon {
  width: 48px; height: 48px; border-radius: 50%; background: var(--primary);
  color: #fff; display: flex; align-items: center; justify-content: center;
  font-size: 18px; font-weight: 700; margin: 0 auto 16px; position: relative; z-index: 2;
}
.step-connector {
  position: absolute; top: 24px; left: calc(50% + 24px); right: calc(-50% + 24px);
  height: 2px; background: var(--primary); opacity: 0.3; z-index: 1;
}
.step:last-child .step-connector { display: none; }
```

##### Vertical Process Flow
Use `flex-direction: column` with a `::before` pseudo-element as the connecting line (absolute positioned left of items).

---

#### Step 5: Comparison Charts

##### Side-by-Side Feature Comparison

```css
.comparison-table { width: 100%; border-collapse: separate; border-spacing: 0; }
.comparison-table thead th { padding: 20px; font-size: 18px; font-weight: 700; text-align: center; border-bottom: 2px solid #E5E7EB; }
.comparison-table thead th.highlighted { background: var(--primary); color: #fff; border-radius: 12px 12px 0 0; }
.comparison-table td { padding: 14px 20px; text-align: center; border-bottom: 1px solid #F3F4F6; font-size: 14px; }
.check { color: #15803D; } .cross { color: #6B7280; } /* >=3:1 on white; pair with ✓/✗ glyphs, not color alone */
```

##### Versus Comparison
Use a three-column grid: `grid-template-columns: 1fr auto 1fr` with a large "VS" element centered between two option cards.

---

#### Step 6: Statistics and Number Highlights

##### Big Number Card

```css
.stat-card { text-align: center; padding: 32px; border-radius: 16px; background: rgba(255,255,255,0.05); border: 1px solid rgba(255,255,255,0.1); }
.stat-number {
  font-size: 56px; font-weight: 800;
  background: linear-gradient(135deg, var(--primary), var(--accent));
  -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text;
  line-height: 1; margin-bottom: 8px;
}
.stat-label { font-size: 14px; font-weight: 500; color: #9CA3AF; text-transform: uppercase; letter-spacing: 0.05em; }
```

##### Progress Indicators

```css
/* Percentage bar */
.percent-bar { height: 8px; background: #E5E7EB; border-radius: 4px; overflow: hidden; }
.percent-bar .fill { height: 100%; background: linear-gradient(90deg, var(--primary), var(--accent)); border-radius: 4px; animation: fillBar 1.5s ease-out; }
@keyframes fillBar { from { width: 0; } }

/* Circular progress - conic-gradient; set a unitless --progress, e.g. style="--progress: 72" */
.circle-progress {
  width: 120px; height: 120px; border-radius: 50%;
  background: conic-gradient(var(--primary) 0deg, var(--primary) calc(var(--progress) * 3.6deg), #E5E7EB calc(var(--progress) * 3.6deg));
  display: flex; align-items: center; justify-content: center;
}
```

---

#### Step 7: Timeline Infographics

##### Vertical Timeline

```css
.timeline { position: relative; padding: 20px 0; max-width: 600px; margin: 0 auto; }
.timeline::before {
  content: ''; position: absolute; left: 50%; top: 0; bottom: 0; width: 2px;
  background: linear-gradient(180deg, transparent, var(--primary), var(--primary), transparent);
  transform: translateX(-50%);
}
.timeline-item { display: flex; align-items: flex-start; margin-bottom: 40px; position: relative; }
.timeline-item:nth-child(odd) { padding-right: calc(50% + 30px); text-align: right; }
.timeline-item:nth-child(even) { flex-direction: row-reverse; padding-left: calc(50% + 30px); text-align: left; }
.timeline-dot {
  position: absolute; left: 50%; transform: translateX(-50%);
  width: 16px; height: 16px; border-radius: 50%; background: var(--primary);
  border: 3px solid var(--bg-color); z-index: 2;
}
.timeline-content { padding: 16px 20px; background: rgba(255,255,255,0.05); border-radius: 12px; border: 1px solid rgba(255,255,255,0.1); }
```

##### Horizontal Timeline
Use `display: flex` with a `::before` horizontal line. Each item has a dot and content below.

---

#### Step 8: SVG-Based Charts

##### Bar Chart
Use `<rect>` elements positioned on a y-axis baseline. Add `<animate>` for entrance animation on height/y attributes. Include `<text>` for axis labels and `<line>` for gridlines.

##### Donut Chart
Use `<circle>` elements with `stroke-dasharray` and `stroke-dashoffset` to create segments. Transform with `rotate(-90)` to start from top. Add center `<text>` for the key metric.

##### Line Chart
Use `<polyline>` for the data line, `<path>` with `fill` for the area beneath, and `<circle>` elements for data points. Add a `<linearGradient>` for the area fill.

Key pattern for all SVG charts:
```html
<svg viewBox="0 0 400 250" width="400" height="250" xmlns="http://www.w3.org/2000/svg">
  <!-- Grid lines, axes, labels -->
  <!-- Data elements with optional <animate> -->
  <!-- Gradient definitions in <defs> -->
</svg>
```

---

#### Step 9: Icon-Driven Data Points

##### Icon + Stat Layout

```css
.icon-stats { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 32px; padding: 40px; }
.icon-stat { display: flex; align-items: flex-start; gap: 16px; }
.icon-stat .icon-circle {
  width: 48px; height: 48px; border-radius: 12px;
  background: rgba(var(--primary-rgb), 0.1); display: flex; align-items: center; justify-content: center; flex-shrink: 0;
}
.icon-stat .value { font-size: 28px; font-weight: 800; line-height: 1; margin-bottom: 4px; }
.icon-stat .label { font-size: 13px; color: #6B7280; }
```

---

#### Step 10: Infographic Layout Templates

##### Long-Form Vertical
Width: 800px (web) or 1000px (print). Structure: Header > Section 1 > Divider > Section 2 > Divider > Section 3 > Takeaway > Footer. Use 60px spacing between sections.

##### Dashboard-Style Grid

```css
.info-dashboard { display: grid; grid-template-columns: repeat(3, 1fr); gap: 20px; padding: 40px; }
.info-dashboard .header { grid-column: 1 / -1; }
.info-dashboard .chart-main { grid-column: 1 / 3; }
.info-dashboard .chart-side { grid-column: 3; }
.info-dashboard .footer { grid-column: 1 / -1; }
```

---

#### Quality Checklist

- Data is accurately represented (numbers match visuals; bar/slice sizes computed from data, not eyeballed)
- Output PNG (generated or rendered code) was Read and every number, label, and unit checked against the source
- Color coding is consistent and meaningful (max 6 colors)
- Clear labels on all data points
- Visual hierarchy guides the reader through the information
- Source attribution included where appropriate
- Brand colors from design-context applied
- SVG charts have a proper viewBox and scale (CSS `width: 100%; height: auto` when responsive)
- Text and chart marks meet contrast rules; color is not the only encoding
- Animations are subtle and enhance understanding
- Sufficient whitespace between sections
