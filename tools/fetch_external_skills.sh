#!/usr/bin/env bash
# Clone the full originals of every external skill repo bundled in external/ (v2.3)
# into external/_cache/<owner>__<repo>/ (gitignored), so an agent can read their
# scripts, references and assets locally. Safe to re-run: existing clones are pulled.
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
CACHE="$ROOT/external/_cache"
mkdir -p "$CACHE"
REPOS=(
  iart-ai/motion-skills iart-ai/awesome-motion-skills unclejobs-ai/motion-video-skill
  skillandhq/creative-skills Mort1d/motion-graphics-skills Hmzbo/animation-skills
  Darkshanu/motion-graphics-skills VasiniDevi/motion-skills vibe-motion/skills
  charetterat/awesome-agent-motion-skills
  greg-prospyr/thumbcraft-skills charlie947/social-media-skills ArnavPuri/designskills yihui-dev/skillry-skills
  NoizAI/skills eachlabs/skills MengTo/Skills ericporres/voice-as-a-skill
  ravsau/youtuber-skills Jakeschincariol/youtube-agent-skill michaelboeding/skills
  alirezarezvani/claude-skills anthropics/skills
)
fail=()
for r in "${REPOS[@]}"; do
  d="$CACHE/${r/\//__}"
  if [ -d "$d/.git" ]; then
    echo "pull  $r"; timeout 120 git -C "$d" pull -q --ff-only || fail+=("$r")
  else
    echo "clone $r"; timeout 120 git clone -q --depth 1 "https://github.com/$r.git" "$d" || fail+=("$r")
  fi
done
echo "done → $CACHE"
[ ${#fail[@]} -eq 0 ] || { echo "FAILED: ${fail[*]}"; exit 1; }
