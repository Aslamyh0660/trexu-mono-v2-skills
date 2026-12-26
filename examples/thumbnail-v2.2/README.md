# Thumbnail v2.2 — approved formula (Japan AI, 2026-12-26)

> **Example only.** The robot samurai, flag, OpenAI logo and seigaiha belong to THIS video. Follow the fixed rules in `skills/thumbnail/SKILL.md` §0.6 A and invent a new hero / marks / pattern for every other video.

- `final-thumbnail-16x9.jpg` — the version Hossein approved ("عالی شد").
- `evolution-board.jpg` — every version from first to final, with why each was rejected.
- `thumb_samurai.py` — standalone template (Pillow with RAQM, numpy, cairosvg). Edit the constants at the top: `ACCENT`, `HERO`, `LOGO`, `LINE1`, `PUNCH`, `SUB1`, `SUB2`, `KEY`.
- `hero-robot-samurai.png` — the hero illustration (generated, transparent). `openai.svg` — Simple Icons.
- Rules: `skills/thumbnail/SKILL.md` §0.6.

## Hero prompt pattern (image generation) — fill the brackets with THIS video's own fusion idea
> Bold 2D editorial poster illustration, bust portrait of a **[fusion character, e.g. robot samurai: humanoid robot face with metal faceplate, glowing slit eyes, mechanical jaw and neck cables, wearing a samurai kabuto with crescent maedate and shoulder armor]**. Three-quarter view facing right. Crisp black ink line art with fine halftone dot shading, white highlights, ONE accent colour **[ACCENT hex]** only on **[eye glow]**. Highly detailed, accurate anatomy, Swiss editorial print / premium magazine cover look. Isolated on solid chroma green #00FF00. No text, no logos, no watermark, no other colours.

Face the hero toward the text column (right). Check it reads at 320 px wide.
