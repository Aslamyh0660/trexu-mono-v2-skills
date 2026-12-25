// style.ts · the ONE accent colour of this film — a per-film VARIABLE, never a default.
// MANDATORY Step 0 of every project: ask Hossein what the single accent should be,
// or derive it from the video's thumbnail:
//   python tools/accent_from_thumb.py thumbnail.jpg
// The video and its thumbnail share the exact same hex; the Python reference engine
// uses the same value as ACC. Never assume an accent for a new film
// (the Japan AI example in examples/trexu-mono-v2 used #E11D48 — that film only).
// Placeholder below: replace before rendering a new film.
export const ACCENT = '#FF4F00';
