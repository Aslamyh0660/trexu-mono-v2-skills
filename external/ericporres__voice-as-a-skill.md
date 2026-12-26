# External skill bundle · ericporres/voice-as-a-skill

| | |
|---|---|
| Source | https://github.com/ericporres/voice-as-a-skill (branch `main`) |
| Licence | Apache-2.0 |
| Copyright | Copyright Eric Porres (Apache License 2.0) |
| Fetched | 2026-12-26 (shallow clone) |
| Pipeline step | Narration voice (writing voice / tone skill scaffold — NOT audio) |
| Mode | vendored text, unmodified, under the licence above |

> **Precedence:** `STYLE_MONO_V2.md`, `TASTE.md`, `CHANNEL.md` and Hossein's rules always override anything below. Use this for technique, process, QA and code — never to change the look (strictly 2D paper/ink, ONE accent, no 3D/shaders/glow, Persian RTL, voice-first audio, real licensed music only, thumbnail §0.6).

> **Note:** This is a *writing-voice* skill (how Hossein's scripts sound on the page), not TTS.

## Contents

- `.` — https://github.com/ericporres/voice-as-a-skill/tree/main


---

## SKILL `voice-as-a-skill`
Source: https://github.com/ericporres/voice-as-a-skill/blob/main/SKILL.md

---
name: voice-skill-creator
description: |
  Self-applied interviewer that walks a first-time agent user (Cowork, Codex, Claude Code, or any Skills-aware system) through producing a v1 voice SKILL.md scaffold of their own. Conducts a structured interview across identity, modes, sample harvest, pattern extraction, tropes, and worked examples; then generates a starter voice skill file plus an optional tropes companion plus install instructions. Output is explicitly v1 — the skill ships with a built-in expectation that the user runs harvest cycles for 8+ weeks before treating any of it as canonical. Reverse-engineered from Eric Porres's eric-porres-voice and tropes skills, abstracted to be applicable to any user.

  Triggers: "create my voice skill", "build my voice skill", "I want my own voice skill", "extract my voice", "/voice-creator", "/build-my-voice", "make a voice skill for me", "scaffold a voice skill", "I just got Cowork and want my voice", "help me write in my voice", "voice skill from scratch"
version: 1.0
created_by: "Eric Porres — eric@porres.com"
last_updated: 2026-05-08
---

### voice-skill-creator — Self-Applied Voice-Skill Scaffolder (v1)

#### What This Is

A meta-skill. Most skills *do* something. This one *produces another skill* — specifically, a starter voice skill the user can install in their own plugin namespace.

It is designed for the first-time agent user. Picture someone who just installed Cowork (or set up Codex, or installed a Claude Code skills folder) and wants Claude or another LLM to write in their voice — emails, posts, documents, social — without sounding generic. They have writing samples but no skill yet. This meta-skill walks them through the interview, harvests samples, extracts patterns, and produces a v1 SKILL.md they install and then evolve over time.

It is NOT:
- An automatic voice-extraction tool that takes one prompt and produces a finished skill (that produces shallow tells baked in as if they were signature moves)
- A way to extract someone else's voice (self-applied only — the interviewee is the writer)
- A replacement for accumulated harvest cycles (eric-porres-voice represents 3+ years of `/cos` harvests; the v1 output of this skill is a starting hypothesis, not a finished product)

#### Honest Expectations (read this first)

The output is v1, not v∞. A voice skill that compounds in value gets evolved over months. What you get from one interview is a hypothesis to refine, not a canonical document.

Samples are required. Pattern extraction without writing samples produces hallucinated voice; the agent will pattern-match on its own training distribution and call it yours. Five samples across modes is the minimum, and the skill refuses to proceed below that threshold.

The tropes section is half the value. What you actively avoid writing is as defining as what you write, and skipping the tropes interview produces a thinner skill no matter how thorough the rest of the pass is.

Install, harvest, iterate. After the skill outputs a v1 SKILL.md, the user installs it, uses it for four to eight weeks while running `/cos harvest`-style cycles (or the equivalent in whatever agentic system they're in), and updates it as the LLM-owned middle layer accumulates evidence. The version that actually sounds like you is the version that's been used for a year.

The skill surfaces these expectations to the user at the start of the interview and will not ship without samples.

#### The Three-Layer Model (context for the user)

Voice skills live in the human canonical layer of Karpathy's three-layer model:

| Layer | Role | Example |
|---|---|---|
| Raw verbatim store | Append-only firehose of conversations and writing | Deep memory ingest, history of drafts |
| LLM-owned middle | Dated observations and proposed refinements | `<voice-skill>/learnings/` directory written by harvest cycles |
| Human canonical | The skill itself, ships in plugins | `<voice-skill>/SKILL.md` |

The v1 output of voice-skill-creator IS the human canonical layer. This skill creates the canonical scaffold. The user evolves it through the middle layer over time.

#### When to Run

- A user just got their first agentic system and wants the LLM to write in their voice
- A user has been writing for years, has accumulated samples, and wants to formalize their voice as a skill instead of re-explaining it every session
- A user has an LLM-generated voice doc that doesn't sound like them and wants to ground a real one in actual samples
- A team or organization wants to scaffold voice skills for executives, founders, or thought leaders who write under their own name

Trigger phrases listed in frontmatter. Slash command: `/voice-creator` or `/build-my-voice`.

#### Workflow

The interview runs in 8 phases. Each phase has a clear input ask, a structured output, and a phase boundary the user must explicitly approve before proceeding to the next. This is intentional — the interview is the value, and skipping phases produces a thinner skill.

##### Phase 1 — Setup and expectation-setting

Open with the four honest expectations above. Ask the user to confirm they understand. If they push back ("I just want a skill in 5 minutes"), explain that you can produce a SKILL.md in 5 minutes but it won't sound like them — only the interview produces a voice skill that holds up.

Ask three setup questions:
- What's your name, and what canonical email or handle do you write under?
- What's your professional context — title, organization, what you do? (1–2 sentences; this becomes the identity anchor)
- What system are you installing this skill into? (Cowork plugin, Claude Code skill, Codex, custom — affects install instructions in Phase 8)

##### Phase 2 — Audience and mode mapping

Ask the user to enumerate their primary audiences and the modes they use with each. Examples:

- Internal team at work (peers, reports, manager) — mode: warm, direct, low-stakes
- External professional (clients, partners, board) — mode: formal, structured, higher-stakes
- Family and close friends (partner, kids, close friends) — mode: casual, intimate
- Public audience (Substack, LinkedIn, conference, podcast) — mode: thought leadership, irreverent-but-precise
- Self (own notes, journals, planning docs) — mode: terse, telegraphic

The user picks 2–4 named modes that matter for their writing. Suggested labels: `[WORK]`, `[PERSONAL]`, `[PUBLIC]`, `[INTERNAL]`. They can rename or use their own conventions.

For each mode, capture:
- What it sounds like (one sentence)
- A trigger keyword the user can use to invoke that mode (`[WORK]`, `[PUB]`, etc.)
- The most common output channel (email, Slack, LinkedIn post, etc.)

##### Phase 3 — Sample harvest

This is the heaviest phase, and the one most likely to be skipped. Refuse to skip it. Without samples, the skill is a hallucination.

Ask the user to paste 5–15 writing samples spanning their modes. Specifically:

| Mode | Min samples | Suggested examples |
|---|---|---|
| Work / professional | 2–3 | A peer email, a manager email, an external partner email |
| Casual / personal | 1–2 | A Slack message thread, a WhatsApp message, a casual email |
| Public / thought leadership | 1–2 | A LinkedIn post, a Substack paragraph, a podcast intro |
| Long-form | 1–2 | A blog post, an internal memo, a strategy doc |
| Negative samples (optional but valuable) | 1–2 | A piece NOT in their voice — failed AI draft, ghostwritten content, something a colleague wrote that sounded wrong |

If the user has fewer than 5 samples available, pause the interview, tell them to come back with samples, and stop. Do not proceed.

Store samples internally; do not write them to disk yet. They are private to the interview.

##### Phase 4 — Pattern extraction

Analyze the samples for the following pattern classes. Write each finding back to the user for confirmation; do not assume.

**Lexical patterns**
- Words that appear repeatedly across samples (signature words)
- Words conspicuously absent compared to typical professional prose (signature avoidances)
- Punctuation habits (em-dashes, Oxford comma, semicolons, exclamation marks, ellipses)
- Capitalization conventions (Title Case Habits, ALL-CAPS for emphasis, etc.)

**Sentence-level patterns**
- Average sentence length (short / medium / long / mixed)
- Opener patterns (lead with answer? bury lede? start with a question? a frame?)
- Closer patterns (call to action? rhetorical question? summary? abrupt stop?)
- Triplet structures, "not just X but Y" patterns, list-of-three rhythms

**Structural patterns**
- Paragraph length (terse / standard / long)
- Use of headers, bullets, lists (frequent / rare / mode-dependent)
- Argumentation style (assertion-first / evidence-first / story-led / data-led)
- How they handle disagreement (push back directly / Socratic / hedge / agree-then-pivot)

**Mode-specific patterns**
- How does formal differ from casual? (vocabulary, sentence length, structure)
- How does public differ from internal? (concept density, link-out behavior, hooks)
- Where are the modes most blurred and where are they most distinct?

For each pattern, present three candidate findings to the user with examples from their samples. Ask: is this real and worth encoding, partially-real-but-needs-revision, or wrong? Capture the response.

##### Phase 5 — Tropes interview (the avoid-list)

Tropes are not exclusively AI tells. They are patterns the user actively avoids — writing crutches, industry cliches, hedging language, corporate-speak, business-school jargon, AI-generated tells, and the user's own personal pet-peeve phrases. The voice skill is half what they write and half what they refuse to write.

Walk the user through five sub-categories:

**5a. Personal pet peeves**
What words or phrases make them cringe to read or hear? "Synergy," "leverage as a verb," "going forward," "at the end of the day," "circle back," "double-click on that"? Capture their personal ban list.

**5b. Industry cliches**
What's the corporate-speak in their domain that they've banned themselves from? Tech: "ecosystem," "platform play," "unlock value." Finance: "headwinds," "tailwinds," "inflection point." Marketing: "best-in-class," "value proposition," "north star." Get specific to their industry.

**5c. Hedging and weakness language**
Hedge words ("perhaps," "somewhat," "I think maybe"), apology openers ("I'm not sure if this is right but..."), permission-seeking ("if I might add..."), wishy-washy adjectives ("interesting," "great," "good"). Most writers have a hedging habit they've been trying to break.

**5d. AI-generated tells**
Even before the AI era, certain patterns scream "machine wrote this." Examples (drawn from the Russell/Karpinska/Iyyer ACL 2025 vocabulary list and similar empirical work):
- Vocabulary: "delve," "tapestry," "navigate the landscape," "in the realm of," "showcase," "leverage" (as a verb)
- Sentence rhythm: triples ("X, Y, and Z"), "not just X, it's Y," signposted conclusions ("In conclusion,")
- Structural: bullet-point everything, mandatory header for every paragraph, "It's important to note that..."
- The "Despite Its Challenges..." formula (acknowledge-and-dismiss)
- Pre-summary intros ("In this section, we will...")
- Title-Case headings on everything
- Fictional authority names ("Dr. Sarah Chen, expert in...")

The user picks which AI tells they want banned. Most pick most of the list, but the canonical signal is which ones they explicitly ban — that intentionality is what makes the trope rule load-bearing in their skill.

**5e. Tensions — signature moves that overlap with avoid-list**
This is the subtle one and the most valuable. Some patterns are simultaneously the user's signature move AND on a generic AI tell list. Eric Porres uses "load-bearing" deliberately and frequently — it's a signature word for him, but it's also on some AI vocabulary lists. The right move is not to ban it but to flag it as a tension: "This word is signature for me; the meta-rule is don't stack it three times in one document."

Ask the user: from the avoid-list assembled in 5a–5d, are there any items that you actually use deliberately as signature moves? Capture those as Tensions, not bans.

##### Phase 6 — Mode dial calibration

Take the modes from Phase 2 and the patterns from Phases 4–5. For each mode, write a 3–5 sentence calibration that codifies how the user's voice shifts across modes. Examples:

- `[WORK]`: medium-length sentences, structured, leads with the answer, Oxford comma, no exclamation marks, terse but warm. Banned: corporate-speak from 5b. Allowed: technical density, peer-to-peer directness.
- `[PERSONAL]`: shorter sentences, casual punctuation, em-dashes for asides, occasional fragment for emphasis, more humor and less hedging. Banned: anything formal-sounding.
- `[PUBLIC]`: medium-to-long sentences, irreverent-but-precise, signature words used deliberately, examples from real experience preferred, no corporate prose, lead with a hook not a frame. Banned: pre-summary intros, signposted conclusions, "delve."

Present each mode's calibration to the user for review. Ask which to keep, which to revise, which to drop.

##### Phase 7 — Worked examples library

The single most valuable training signal in a voice skill is concrete before/after pairs. Ask the user to provide 3–5:

- Generic version: "I'm reaching out to follow up on our previous conversation regarding the proposal we discussed. Please let me know your thoughts at your earliest convenience."
- User's version: "Following up on the proposal — what's your read?"

Or:
- AI-style: "Despite its challenges, the project remains on track. Looking forward, we anticipate continued progress."
- User's version: "Three things broke this week. Two are fixed; one is the design constraint we'll have to live with."

These pairs encode mode, vocabulary, sentence rhythm, and avoid-list all at once. They are the single highest-leverage section in the generated SKILL.md.

If the user can't easily generate 3 pairs, prompt with one of their samples and ask: how would generic AI write the same thing? They write the comparison. The before/after gap is the encoding.

##### Phase 8 — Generate v1 SKILL.md

Compile everything into a starter SKILL.md. The output uses the template in `references/voice-skill-template.md` (see Reference Files below). The structure mirrors the eric-porres-voice canonical example, abstracted.

Key sections in the generated file:
1. Frontmatter (name, description, triggers, version 0.1, created_by)
2. Honest expectations and three-layer-model context (so the user remembers this is v1)
3. Identity (from Phase 1)
4. Modes and dials (from Phases 2 + 6)
5. Channel guardrails (from Phase 2's channel mapping)
6. Lexical patterns — USE FREELY list and AVOID list (from Phase 4 lexical + Phase 5)
7. Sentence-level patterns (from Phase 4 sentence-level)
8. Structural patterns (from Phase 4 structural)
9. Tropes section (from Phase 5, all five sub-categories)
10. Tensions list (from Phase 5e)
11. Worked examples library (from Phase 7)
12. How to evolve this skill — pointer to harvest pattern (8+ weeks of `/cos`-style runs before treating any section as canonical)

Output path: `<user-chosen-base-path>/<user-name>-voice/SKILL.md`. Default base path: the directory the user invoked the skill from. Default skill name: `<firstname-lastname>-voice` (kebab-case).

##### Phase 9 — Optional tropes companion

If Phase 5 yielded enough avoid-list content (rule of thumb: 30+ distinct items across 5a–5d), offer to generate a separate `<user-name>-tropes/SKILL.md` companion. The tropes skill is a diagnostic — invoked as a second pass over a draft, it scans for items on the avoid-list and flags them. The voice skill sets the affirmative target; the tropes skill is the ban-list enforcer.

Pattern follows Eric's tropes skill: Tensions section first (signature moves that overlap with bans, must NOT be flagged), then five categorized ban lists, then a usage note ("invoke after the voice check, before shipping").

If avoid-list is thin (<30 items), do not generate a tropes companion. Inline the bans into the voice skill instead. Tell the user explicitly: "Your avoid-list isn't yet rich enough to justify a separate tropes skill — when you've harvested another 20+ bans through use, regenerate."

##### Phase 10 — Install instructions and harvest pattern

Generate `INSTALL.md` in the same directory as the voice skill. Contents depend on the system the user named in Phase 1:

- **Cowork plugin**: Path to drop the skill into a personal plugin, plugin.json bump, marketplace push (or upload via Settings → Plugins → +)
- **Claude Code**: Path to drop into `~/.claude/skills/` or project `.claude/skills/`
- **Codex / generic Skills system**: Path conventions and how the skill gets discovered
- **Anthropic API direct**: How to inject the skill content as a system-prompt prefix

Also generate `HARVEST-CYCLE.md` describing the evolution pattern:
- Run the voice skill on real writing tasks for 4–8 weeks
- Each session, note: did the output sound like you? What did you rewrite? What surprised you (in a good or bad way)?
- Weekly, run a harvest pass — re-read the week's drafts, flag patterns the skill missed or got wrong, write dated learning entries to `<voice-skill>/learnings/YYYY-MM-DD-<slug>.md`
- After 8 weeks, do a distill pass — read all learnings, edit SKILL.md to incorporate accumulated signal
- The pattern continues indefinitely; voice skills are always evolving

##### Phase 11 — Confirm and exit

Tell the user the file paths written. Show the v1 SKILL.md to them in the response and ask them to skim it for obvious errors before they install. Do not write to their plugin namespace or skills folder automatically — they install manually. Final sanity check: refuse to call the skill complete if any phase was skipped.

#### Reference Files

- `references/voice-skill-template.md` — the canonical skeleton for the generated voice SKILL.md
- `references/tropes-skill-template.md` — the canonical skeleton for the optional tropes companion
- `references/install-instructions-template.md` — install paths for Cowork, Claude Code, Codex, and Anthropic API
- `references/harvest-cycle-template.md` — the evolution pattern after install
- `references/eric-porres-voice-as-worked-example.md` — pointer to Eric's actual voice skill, marked as the canonical worked example for this meta-skill (read but do not copy verbatim — abstract the structure, not the content)

The reference templates are loaded per phase as needed. They are not embedded inline in this SKILL.md to keep this file readable.

#### Important Guardrails

- **Refuse to ship without samples.** Phase 3 is non-skippable. If the user can't provide 5+ samples across modes, exit and tell them to come back when they have samples.
- **Refuse to extract someone else's voice.** This is a self-applied skill. If a user pastes someone else's writing and asks for "their voice," refuse and explain why (the empirical samples must come from the person whose voice it is).
- **Set the v1 expectation up front and again at exit.** The most common failure mode is the user treating the v1 output as canonical and never running harvest cycles. Repeat the expectation at the start (Phase 1) and at the end (Phase 11).
- **Do not auto-install.** Generate files in a working directory; let the user install manually. The user must read what they're installing.
- **Do not invent samples.** If the user provides 4 samples and you need a 5th to test a mode, ask for it. Do not synthesize the missing one.
- **Reference but do not copy** Eric's voice skill. The structure abstracts; the content does not transfer.

#### What This Skill Does NOT Do

- Does not produce a finished voice skill — only a v1 scaffold the user evolves
- Does not extract another person's voice — self-applied only
- Does not auto-install into the user's plugin namespace
- Does not run continuously — one-time generator + handoff to harvest pattern
- Does not modify any existing skill, including its own SKILL.md
- Does not work without writing samples — refuses to proceed without them
- Does not include a finished tropes companion when the avoid-list is thin (<30 items)
- Does not lock the user into Eric Porres's specific structure — abstracts the pattern, not the content

#### Worked Example: Eric Porres's Voice

The canonical worked example is `~/ClaudeCode_2026/shared/skills/eric-porres-voice/SKILL.md` (paired with `~/ClaudeCode_2026/shared/skills/tropes/SKILL.md`). It represents 3+ years of harvest cycles on top of an initial scaffold. Reading it before running this meta-skill is helpful — it shows what a mature voice skill looks like — but the v1 output of this meta-skill should NOT mimic its content. The meta-skill abstracts the structure, not the specific signature moves, ban list, or modes.

Specifically, the user should NOT inherit:
- Eric's signature words ("load-bearing," "instrumentation→orchestration," "surface area")
- Eric's mode labels (`[PRO]`, `[PERS]`, `[PUB]`)
- Eric's tone (irreverent-but-precise public, direct-no-corporate-prose work)
- Eric's banned vocabulary (his specific industry-cliche list)

The user SHOULD inherit:
- The structure (identity → modes → channels → patterns → tropes → tensions → examples → harvest pointer)
- The honest-v1 expectation
- The sample-required discipline
- The tropes-as-not-only-AI framing
- The worked-example-pair convention

#### Future Versions (not v1)

- **v1.1 — Sample upload via file references.** Currently the user pastes samples inline. v1.1 lets them point at files in their workspace (`~/Documents/writing/*.md`) and the skill reads them.
- **v2 — Cross-mode triangulation.** v1 treats modes independently. v2 finds patterns that hold across all modes (true signature) vs. patterns mode-specific (true mode dial), producing a more reliable signature/dial separation.
- **v3 — Distill assistant.** After 8+ weeks of harvest, a complementary `/voice-distill` skill reads accumulated learnings and proposes a v2 SKILL.md with explicit diffs against v1.
- **v4 — Multi-author collaboration.** A team of writers building voice skills together, with shared trope rules and per-author signature dials. Useful for organizations.

#### Known Constraints

- **The interview takes 30–60 minutes if done right.** Set the expectation at the start. Users who try to compress it produce thin v1 skills.
- **Sample quality matters more than sample count.** Five real samples beats fifteen-near-duplicates. Push for variety across modes.
- **The user's own awareness is the limiting factor for tropes.** Some users have rich pet-peeve lists; others can barely articulate what they avoid. The interview should help surface unconscious avoidances by showing concrete examples.
- **Tropes are not exclusively AI.** This is a deliberate framing choice. Treating tropes as "only AI tells" misses the larger category — the writer's full ban list across personal, industry, hedging, and AI categories. The eric-porres-voice + tropes pair models this correctly and the meta-skill inherits the framing.
- **Voice skills do not transfer between people.** Two people with similar professional backgrounds will produce very different v1 skills from this meta-skill if their samples differ. That's the design — the samples ARE the voice.

### reference `references/eric-porres-voice-as-worked-example.md`
Source: https://github.com/ericporres/voice-as-a-skill/blob/main/references/eric-porres-voice-as-worked-example.md

### Worked Example — Eric Porres's Voice + Tropes Skills (Structural Abstraction)

#### Why This File Exists

The voice-skill-creator meta-skill was reverse-engineered from Eric Porres's `eric-porres-voice` and `tropes` skills — the only mature, multi-year-harvested voice skill pair the author of this meta-skill had access to during design. This file abstracts the structure of those two skills so the meta-skill (and any reader) can use them as a structural reference WITHOUT inheriting Eric's specific signature words, mode labels, ban lists, anecdote bank, or any other content unique to him.

**Read this file to understand what a mature voice skill looks like at the structural level. Do not copy any specific content from Eric's actual skills.** Eric's voice is Eric's. Anyone running the voice-skill-creator meta-skill is producing their own voice skill from their own samples; the structure transfers, the content does not.

Eric's actual voice + tropes skills are not included in this public repository. They live privately in his personal plugin namespace. This file is the only authorized structural reference.

---

#### Voice Skill — Mature Structure (Eric's pattern, abstracted)

Eric's voice skill is approximately 670 lines, the result of 3+ years of harvest cycles on top of an initial scaffold. The structural pattern below is what the v1 scaffold from this meta-skill should aim toward, but at v1 it will be much shorter (~200–300 lines), thinner in each section, and with most of the depth coming through harvest over time.

The order matters. Each section builds on the prior. Do not reshuffle.

##### 1. Frontmatter

Standard SKILL.md YAML — `name`, `description`, `triggers`, `version`, `created_by`, `last_updated`. Description is a single paragraph (3–6 sentences) that captures who the voice belongs to, what the skill does, and when to use it.

Eric's frontmatter (abstracted): identifies him by role and primary writing surfaces (Substack, LinkedIn, internal comms, presentations), names the modes (PRO / PERS / PUB) and one mode-naming convention (`[PRO]` etc.), and lists trigger phrases including slash command form.

##### 2. Identity anchor — "Who I Am"

3–8 sentences establishing professional context, primary audience, and the writer's posture toward their craft. Not a full bio — the most relevant slice for someone who needs to write *as* this person.

Eric's section is ~5 sentences and includes: current role, prior arc (career history compressed), the dual-axis context (technical + executive), the tone he aims for ("respect for the reader's intelligence"), and the publishing surface that anchors the public mode (his Substack).

##### 3. Core voice attributes — typically 3–7 named

Each attribute is a one-sentence headline followed by a paragraph that explains what it means in practice and how it shows up in writing.

Eric has 5 attributes (abstracted as types, NOT names):
- An attitude attribute (irreverent / earnest / polite / blunt — pick one and own it)
- An analytical attribute (pattern-seeking / first-principles / story-driven — pick one)
- An audience-positioning attribute (for-practitioners / for-executives / for-generalists — pick one)
- A precision attribute (specific-not-vague / numerical / example-driven — pick one)
- An evidence-stance attribute (opinionated-with-receipts / hedge-as-rigor / show-the-work — pick one)

The pattern: each attribute is binary or multi-positional. The writer commits to a position. The voice skill is more useful when these are stark choices than when they're hedged ("balanced," "moderate," "thoughtful" all read as nothing).

##### 4. Modes / mode dials

2–4 named modes with explicit triggers. Eric uses three modes:

- A formal/work mode for internal team and executive audiences
- A personal/casual mode for warm and intimate writing
- A public mode for thought leadership

Each mode has its own:
- Tone description (one sentence)
- Trigger keyword (e.g., `[PRO]`, `[PERS]`, `[PUB]`)
- Channel mapping (which channels default to which mode)
- Length and structure norms
- Allowed/banned elements specific to that mode

The mode list is canonical. The agent looks up which mode to use either from explicit invocation (`[PRO]` in the prompt) or by inferring from channel.

##### 5. Channel guardrails

Per-channel rules that override or specialize mode rules. Channels Eric covers:
- Email (peer / manager / external — different sub-rules)
- Slack / chat
- LinkedIn (post / comment / DM)
- Substack (long / short / headline image)
- Internal documents
- Presentations / decks
- Podcast / spoken-voice (different from written)

For each channel: typical mode default, length norms, formatting rules, and any channel-specific signature moves (e.g., "Substack: lead with a personal anecdote that becomes the structural metaphor of the piece").

##### 6. Always-on constraints

Rules that apply across all modes and channels. Eric's are conventions like Oxford comma policy, no exclamation marks (in PUB mode specifically), avoid corporate prose, prefer concrete-over-abstract. 3–8 items, terse.

##### 7. Writing mechanics

Subdivided into:

**Sentence structure** — Length norms, opener patterns, closer patterns, rhythm preferences (mixed length / consistently short / etc.).

**Formatting philosophy** — Use of headers (frequent / rare), bullets (when / when not), em-dashes, semicolons, capitalization conventions, code formatting if technical.

**Signature patterns** — Specific structural moves the writer uses repeatedly. Eric has ~10 named signature patterns (e.g., "Scene-drop opener," "The Reframe," "Pattern recognition pivot"). At v1, expect 2–4. The list grows through harvest.

##### 8. Lexical sections — USE FREELY, NEVER USE, AI-CLICHÉ WATCHLIST, WORD SWAPS, USE SPARINGLY

**USE FREELY** — signature words the writer uses deliberately. Eric has ~30 items at maturity. Each entry is one word/phrase plus a usage note. Critical: USE FREELY is *permission*, not *instruction*. The meta-rule (see Tropes section) is: don't stack. Three uses of the same signature word in one document is a tell, regardless of whether each individual use is on-voice.

**NEVER USE** — banned vocabulary. Eric has ~15 items. Each entry is the banned word plus a one-line reason or category.

**AI-CLICHÉ WATCHLIST** — vocabulary that screams AI-generated. Eric has ~50 items here, drawn primarily from the Russell/Karpinska/Iyyer (ACL 2025) canonical list plus his own additions. This is the densest section in the file and the one with the strongest empirical backing.

**WORD SWAPS** — pairs that name a banned word and the preferred replacement. Eric has ~5 items. Examples not from Eric's list: "leverage" → "use", "utilize" → "use", "in order to" → "to".

**USE SPARINGLY** — words that are not banned but should not be defaults. Acceptable in moderation; flagged if frequent. ~5 items at maturity.

##### 9. Metaphor domain

A short section establishing the mental-model substrate the writer reaches for. Eric's metaphor domain is martial arts, music, philosophy, and triathlon — drawn from his actual hobbies and background. The section names the domains and gives 2–3 example metaphor patterns from each.

The pattern: metaphors are powerful in writing only when they're consistently from a coherent domain. A writer who reaches for a sports metaphor in one paragraph and a cooking metaphor in the next produces voice incoherence. The metaphor domain section captures the writer's actual mental-model substrate so the LLM doesn't substitute generic LLM-default metaphors.

##### 10. Analytical framework

A section titled like "Questions I Always Ask" or "How I Approach New Problems." Eric has ~7 questions he applies to most analytical writing. The section is short (one line per question) and operationally specific — not philosophical.

##### 11. Prompt DNA / structural prompt pattern (Eric-specific, may not generalize)

Eric has a section called "Prompt DNA: RCToBR" naming his structural pattern for prompting LLMs. This section is unique to him — most users will not have a personal prompt-engineering convention. **The meta-skill should NOT generate this section by default.** Only include if the user explicitly articulates a structural pattern they use repeatedly.

##### 12. Measurement vocabulary (also Eric-specific, often not relevant)

Eric has a section on adoption signals and ROI vocabulary because his domain (Chief AI Officer, prior CMO) demands operational metrics language. Most users will not have this. Skip unless the user explicitly works in a measurement-heavy domain (finance, ops, product, marketing).

##### 13. Content types & adaptations

Per-format rules. Each format gets 1–2 paragraphs covering: typical length, structure conventions, opener and closer patterns, things to lean into, things to avoid. Eric covers ~8 formats. At v1, expect 3–4. The list grows as the writer encounters new formats.

##### 14. Philosophical stances

3–6 short paragraphs articulating positions the writer holds about their craft, their domain, or their audience. Examples (not from Eric's): "I think most strategy writing hides behind frameworks; I aim for arguments instead." Or "I believe AI accountability is a journalism problem before it's a regulatory problem."

This section is harvested-grown. At v1, expect 2–3 stances; growth comes through the writer noticing patterns in what they argue for repeatedly.

##### 15. Canonical anecdote bank

A short list of stories the writer reuses across drafts. Each entry: 2–3 sentences naming the anecdote and what it illustrates. Not the full story — the LLM doesn't need full stories; it needs to know the anecdote exists and what claim it lands.

Eric has ~10 anecdotes at maturity. At v1, expect 2–4 — anecdotes accumulate across years of writing.

##### 16. Worked examples library

5+ short illustrative samples showing the voice in action. Each example is 1–4 lines, named with a label like "Strong opening" or "The reframe" or "Scene-drop." This is the section the LLM cites most often during use — it's the densest training signal in the file.

Eric has ~7 named examples at maturity.

---

#### Tropes Skill — Mature Structure (Eric's pattern, abstracted)

Eric's tropes skill is approximately 220 lines. Shorter than the voice skill because tropes are narrower (a ban list with diagnostic logic, not a full style guide).

The tropes skill is paired with the voice skill but distinct. Voice = affirmative target. Tropes = ban list enforcer. The pair is invoked sequentially: voice check first (does the draft sound like the writer), tropes scan second (does the draft contain banned items).

##### 1. Frontmatter

Standard SKILL.md YAML. Description names the diagnostic role and the pairing with the voice skill explicitly.

##### 2. Tensions with Voice — the load-bearing section

This is the section that prevents the tropes skill from over-flagging signature moves. Eric has 6 tensions:

- A punctuation pattern that's both a signature move and an AI tell (e.g., heavy em-dash use)
- A reframe pattern (e.g., "Not X, but Y") that's both signature and a known AI rhythm
- A tricolon / three-beat rhythm that's both signature and an AI tell
- A fragment-for-emphasis pattern that's both signature and an AI tell
- A historical analogy pattern (signature when grounded, AI tell when generic)
- An opener pattern (e.g., "Here's X") that's both signature and AI tell

For each tension: the meta-rule is "don't ban, count." A signature move used once is on-voice. Used three times in one document is a tell. The cap is per-document, not per-section.

This section's entries should be 5–10 at maturity. At v1, expect 2–4 — tensions are subtle and hard to articulate without harvested evidence.

##### 3. Absorption List — items added to the voice skill's watch

A list of high-leverage AI-cliché items that the writer specifically wants caught on every scan, even though they're not in the writer's USE FREELY or other voice-skill sections. Each entry is 3–4 sentences:
- The pattern name
- Why it's an AI tell
- An example of how it shows up
- The fix or alternative

Eric has ~14 items in his absorption list. Examples (not from his actual list — synthesized):
- Magic adverbs ("quietly," "carefully," "thoughtfully") used as filler
- "Serves as" dodges (avoidance of direct claims)
- Invented concept labels (capitalizing a phrase to imply it's a known framework when it isn't)
- Superficial "-ing" analyses ("By doing X, the team is doing Y")
- False ranges ("This represents a 40% to 60% improvement...")
- Pre-built analogies ("Think of it as..." / "It's like...")
- Counterfactual openers ("Imagine a world where...")
- Stakes inflation ("This isn't just X — it's the future of Y")
- Signposted conclusions ("In conclusion," "To sum up")
- Acknowledge-and-dismiss ("Despite Its Challenges...")
- Bold-first bullets (every list item starts with bold word)
- Unicode arrows and smart quotes (typographic AI tells)
- Fractal summaries (every section ends with a recap of what was just said)
- One-point dilution (a clean argument padded with multiple "examples" that all say the same thing)

At v1, this list will be 4–8 items. Most absorption-list entries grow through tropes-scan harvests where the writer encounters a new tell in their drafts and adds it.

##### 4. Canonical Trope Reference — categorized

A categorized reference list of AI-writing tropes. Eric's categories:

- Word Choice (vocabulary, phrasing)
- Sentence Structure (rhythms, openers, closers)
- Paragraph Structure (length, transitions)
- Tone (sycophancy, hedging, faux-formality)
- Formatting (headers, bullets, bold, capitalization)
- Composition (overall argument shape, recap loops)

Each category has 3–10 items. Each item is one line or a short paragraph naming the pattern.

The empirical anchor for the AI-tells subset is Russell, Karpinska, and Iyyer (ACL 2025) on AI-text detection. Their canonical vocabulary list survived paraphrasing at 88% — this is why vocabulary-banning is the highest-leverage AI-detection intervention.

The Canonical Trope Reference is the section most directly transferable to other users. Most of the AI-specific items will appear in any tropes skill. The Tensions section (item 2 above) and the writer-specific bans in their voice skill are where individuality emerges.

---

#### What to Inherit, What NOT to Inherit

When the meta-skill walks a user through producing their voice + (optional) tropes skills, it should inherit from Eric's pattern:

- The 16-section structure of the voice skill (not all sections will appear at v1, but the order and the section types should match)
- The 4-section structure of the tropes skill
- The voice/tropes pairing pattern (affirmative + diagnostic)
- The "don't ban, count" rule for Tensions
- The honest-v1 expectation
- The harvest-cycle pattern for evolution
- The empirical anchoring of the AI-tells subset (Russell/Karpinska/Iyyer)

It should NOT inherit:

- Eric's specific signature words (they're his — emerged from his samples and his harvests)
- Eric's mode labels (`[PRO]`, `[PERS]`, `[PUB]`) — let users name their own, or default to neutral generic labels
- Eric's tone (irreverent-but-precise, opinionated-with-receipts)
- Eric's metaphor domains (martial arts, music, philosophy, triathlon)
- Eric's anecdote bank
- Eric's signature patterns (Scene-drop, The Reframe, etc.)
- Eric's Prompt DNA section (his RCToBR pattern is his)
- Eric's measurement vocabulary section (most users don't need it)

The structure transfers; the content doesn't. That distinction is the entire point of running the meta-skill instead of copying Eric's files.

---

#### How the Meta-Skill Uses This File

During Phase 8 (Generate v1 SKILL.md), the meta-skill should:

1. Load `references/voice-skill-template.md` as the canonical skeleton.
2. Use this file (the worked example) as the structural depth reference — for each section in the template, this file describes what the mature version looks like, what to include at v1, and what's specific to Eric vs. universal.
3. Cross-reference the Phase 5 tropes interview output against this file's "Tensions with Voice" structural pattern to ensure the user's Tensions section is properly bridged (signature moves that overlap with bans, with the don't-ban-count meta-rule).
4. Use the "What to Inherit, What NOT to Inherit" section above as a final pass before generating output — verify the v1 output is structurally Eric-derived but content-wise the user's.

If the meta-skill ever produces output that contains Eric's signature words, mode labels, or anecdote bank, it has failed the abstraction. The structure should be present; the content should be the user's.

---

#### A Note on Mature Voice Skills as Worked Examples Generally

Eric's voice + tropes skills are the worked example used here because they were available to the meta-skill's author. They are not the only valid mature voice-skill pattern, and they are not universally optimal.

Other writers building toward mature voice skills may diverge structurally — they may not need a metaphor domain section (if metaphors aren't a primary tool), they may need additional sections (e.g., a writer who works heavily in dialogue may need a "How I write voiced characters" section), or they may use radically different mode/channel structures (e.g., a fiction writer's modes are not work/personal/public — they're third-person-omniscient/first-person-protagonist/screenplay-direction).

The meta-skill should treat Eric's pattern as a reasonable default starting point — the structural depth is well-tested across years of use — but should be willing to deviate when the user's interview surfaces patterns that don't fit. A v1 voice skill that adds a section Eric doesn't have, because the user's writing genuinely needs it, is a better v1 than one that forces every user into Eric's exact 16-section structure.

The discipline: structure should serve the writer's voice, not the other way around.

### reference `references/harvest-cycle-template.md`
Source: https://github.com/ericporres/voice-as-a-skill/blob/main/references/harvest-cycle-template.md

### Harvest Cycle Template

Generated alongside the v1 voice skill. Describes the evolution pattern after install.

---

### Harvest Cycle — How Your Voice Skill Compounds in Value

Your voice skill is v1. The version that actually sounds like you is v∞ — and you only get there through use, observation, and dated learnings that compound over weeks.

This document describes the pattern. It's the same pattern Eric Porres uses on `eric-porres-voice` and `tropes` (3+ years and counting), abstracted for your voice skill.

#### The Three-Layer Model

Your voice skill lives in three layers:

| Layer | Role | Where it lives |
|---|---|---|
| Raw verbatim store | Append-only record of what you wrote and what the skill produced | Conversation logs, drafts you saved, deep memory if you have it |
| LLM-owned middle | Dated observations the skill harvested across sessions | `<this-skill-directory>/learnings/` |
| Human canonical | The skill itself | `<this-skill-directory>/SKILL.md` |

The harvest cycle moves signal from the raw layer (what happened) through the middle layer (what was observed about what happened) into the canonical layer (what the skill should encode going forward).

#### The Cycle

##### Daily — Use the skill

Use the voice skill on real writing tasks. Don't manufacture practice writing for the skill — use it on actual emails, posts, documents, messages.

For each session, after the skill produces output, ask three questions silently:

1. **Did the output sound like me?** If yes, no harvest needed. Move on.
2. **What did I rewrite?** If you edited the output before sending, the edit is signal. The pattern you reverted to is more "you" than the pattern the skill produced.
3. **Did anything surprise me?** Either positive ("the skill caught a phrasing I would never have thought to use deliberately, and it landed perfectly") or negative ("the skill insisted on a structure I never use"). Surprises are the highest-value signal.

Do not try to harvest in the moment. Note silently and move on.

##### Weekly — Harvest

Pick a fixed time once a week (Friday afternoon, Saturday morning, whatever fits). Spend 15–30 minutes writing dated learning entries.

Re-read the week's writing where the voice skill was invoked. For each session, ask:

- Was the output on-voice or off-voice?
- If off-voice, what specifically went wrong? Quote the exchange.
- What rule, ban, or pattern in the SKILL.md needs to change to fix it?

Write each observation as a dated entry to `<this-skill-directory>/learnings/YYYY-MM-DD-<slug>.md`. Format:

```markdown
---
date: YYYY-MM-DD
target_skill: <firstname-lastname>-voice
confidence: high | medium | low
source_session: <session identifier — file path, conversation slug, or date>
still_valid_as_of: YYYY-MM-DD (one year out)
status: active
---

### <One-line observation title>

#### What happened
Narrative. Quote the specific exchange. Show what the skill produced and what you wanted.

#### What to potentially change
Concrete suggestion. Name the section of SKILL.md that would change.

#### Evidence
- Specific quotes from the session
- Related prior learnings (if any)

#### Notes for distill pass
Anything the future distill pass should know.
```

A typical week produces 0–5 learnings. Most weeks produce 1–2. Zero is acceptable; manufactured learnings are not. If nothing was off-voice this week, write nothing.

##### Periodic — Distill

Every 8–12 weeks, do a distill pass. Read all the learnings since the last distill. Look for:

- **Recurring observations** — same observation in 3+ learnings probably means the skill needs the change
- **Conflicts** — two learnings that contradict each other; pick a side or note the tension explicitly
- **Aging out** — learnings past their `still_valid_as_of` date or that have been superseded by newer signal

Edit `SKILL.md` to incorporate the recurring observations. Bump the version (0.1 → 0.2 for first distill, 0.2 → 0.3 for second, etc.). Once the skill feels reliable across a wide range of writing tasks — typically 6–12 months of harvests — bump to 1.0.

The distill pass is the most cognitively demanding step in the cycle. Don't rush it. The discipline of refusing to distill on flimsy signal is how the skill stays sharp instead of bloating into a "comprehensive" doc nobody actually uses.

#### What NOT to Do

Don't edit SKILL.md mid-week based on a single bad output. Single observations are noise; recurrence is signal.

Don't manufacture learnings to fill the directory. Empty harvest weeks are correct. Voice skills compound across many weeks of clean signal, not many weeks of padded entries.

Don't delete old learnings. Even superseded learnings are part of the historical record. Mark them archived in frontmatter; never remove.

Don't skip the distill pass. A learnings/ directory with 50 entries that have never been distilled into SKILL.md is a graveyard. The compounding only works if the canonical layer absorbs the signal periodically.

Don't share your voice skill. It belongs to you. Sharing it with another writer produces ghostwriting; voice skills are individual artifacts.

#### When to Stop

You won't. Voice skills evolve as long as you write. Eric Porres's voice skill was scaffolded years ago and is still being harvested on. The expectation is not "ship a finished voice skill"; the expectation is "make the skill better than it was last quarter."

If the cycle becomes burdensome, that's a signal that either (a) the skill is mature enough that weekly harvests aren't producing signal — switch to monthly, or (b) you're not writing enough for a voice skill to be useful — that's fine; voice skills are for people whose writing volume justifies the maintenance.

#### Tools That Help

- **A `/harvest` or `/cos` skill** — automates the weekly harvest pattern. If your agentic system has chief-of-staff style automation, use it. Eric's `chief-of-staff` skill handles the weekly run; it's portable.
- **Deep memory or a transcript archive** — lets you search across past sessions for "where did the skill produce off-voice output." Without one, you're harvesting from short-term recall, which is fine but lower-fidelity.
- **A version-controlled SKILL.md** — git the skill directory. Every distill pass is a commit. Reviewing the diff over time is how you see your own voice evolve.

#### Reference: Eric Porres's pattern

For the canonical worked example of this cycle, see Eric's voice skill at `~/ClaudeCode_2026/shared/skills/eric-porres-voice/SKILL.md` and the harvest log at `~/ClaudeCode_2026/shared/skills/eric-porres-voice/learnings/log.md`. The structure is the same; the content is his. Use it as a model for what mature looks like, not as a template to copy.

### reference `references/install-instructions-template.md`
Source: https://github.com/ericporres/voice-as-a-skill/blob/main/references/install-instructions-template.md

### Install Instructions Template

The meta-skill generates an `INSTALL.md` file alongside the v1 voice skill. The contents depend on the system the user named in Phase 1. Use the section below that matches their target system.

---

#### For Cowork users (Claude Desktop with Cowork mode)

Cowork loads skills via plugins. To install your new voice skill:

##### Option A — Add to an existing personal plugin

If you already have a personal plugin in Cowork (typically named `<yourname>` or `personal`), drop the skill into it:

1. Locate the plugin's `skills/` directory in your plugin source folder.
2. Copy the entire `<firstname-lastname>-voice/` directory (and the optional `<firstname-lastname>-tropes/` directory if you generated one) into `skills/`.
3. Bump the plugin version in `plugin.json` (patch bump for new skill content — e.g., 1.0.0 → 1.0.1).
4. Rebuild the plugin via your build script (if you have one).
5. In Cowork, go to Settings → Plugins → ··· next to your plugin → Check for updates.

##### Option B — Create a new personal plugin for your voice skill

If you don't have a personal plugin yet, the simplest path is:

1. Create a directory `<yourname>-voice-plugin/` somewhere stable in your filesystem (e.g., `~/Documents/cowork-plugins/`).
2. Inside it, create the standard plugin structure:
   ```
   <yourname>-voice-plugin/
   ├── .claude-plugin/
   │   └── plugin.json
   └── skills/
       └── <firstname-lastname>-voice/
           └── SKILL.md
   ```
3. `plugin.json` minimum content:
   ```json
   {
     "name": "<yourname>-voice",
     "version": "0.1.0",
     "description": "<Your name>'s voice and style guide. v1 scaffold from voice-skill-creator.",
     "author": { "name": "<Your name>" }
   }
   ```
4. Zip the plugin directory: `cd <plugin-parent-directory> && zip -r <yourname>-voice-plugin.plugin <yourname>-voice-plugin`
5. In Cowork, go to Settings → Plugins → "+" → Upload plugin → select the `.plugin` file.

##### Option C — Cowork "My skills" (not recommended)

Cowork has a "My skills" feature for individual skill files. This works but creates a snapshot copy that drifts from your canonical source. If you plan to evolve the skill (you should), use Option A or B instead.

---

#### For Claude Code users (Terminal CLI)

Claude Code reads skills from `~/.claude/skills/` (user-level) or `<project-root>/.claude/skills/` (project-level).

##### User-level install (recommended for personal voice)

1. Copy `<firstname-lastname>-voice/` to `~/.claude/skills/`.
2. Verify with: `ls ~/.claude/skills/<firstname-lastname>-voice/SKILL.md`
3. The skill is now available in any Claude Code session.
4. Trigger it by name or by trigger phrase from the SKILL.md frontmatter.

##### Project-level install (if voice is project-specific)

1. From your project root: `mkdir -p .claude/skills`
2. Copy `<firstname-lastname>-voice/` to `<project-root>/.claude/skills/`
3. The skill is available only in this project.

---

#### For Codex users (or other Skills-aware agentic systems)

Codex and similar systems typically read skills from a configured directory. Check your system's documentation for the canonical path.

For most systems following the Anthropic Skills convention:

1. Locate the skills directory (often `~/.codex/skills/`, `~/.skills/`, or system-specific).
2. Copy `<firstname-lastname>-voice/` into it.
3. Verify the system can discover the skill. Most systems list available skills with a command like `codex skills list` or via a UI panel.
4. Trigger via the skill name in the frontmatter.

---

#### For direct Anthropic API use (no Skills system)

If you don't use a Skills-aware client and want to use the voice skill via direct API calls:

1. Read the SKILL.md content into a string.
2. Inject it as a system-prompt prefix:
   ```python
   from anthropic import Anthropic
   client = Anthropic()

   with open("<firstname-lastname>-voice/SKILL.md") as f:
       voice_skill = f.read()

   message = client.messages.create(
       model="claude-sonnet-4-6",
       max_tokens=2048,
       system=f"{voice_skill}\n\nApply this voice to the user's writing tasks.",
       messages=[{"role": "user", "content": "Draft an email to <recipient> about <topic>."}]
   )
   ```
3. The voice rules will apply to that message. For multi-turn conversations, include the system prompt in every call.

This works but is the lowest-fidelity option — Skills-aware clients handle invocation, mode-switching, and triggers more cleanly. Use a Skills client if you can.

---

#### After install — first-use checklist

1. Trigger the skill in a writing session: "Write me a [WORK] mode email to <recipient> about <topic>"
2. Compare the output to what you would have written. Note the gaps in two columns:
   - **What the skill got right** — keep these
   - **What the skill got wrong or missed** — these become your first harvest entries
3. Within the first week, write 2–3 dated learning entries to `<voice-skill>/learnings/YYYY-MM-DD-<slug>.md` capturing observations.
4. Continue using the skill on real writing tasks for 4–8 weeks before treating any section as canonical.

See `HARVEST-CYCLE.md` for the full evolution pattern.

---

#### Troubleshooting

**The skill triggers but the output doesn't sound like me.** This is the v1 problem. Don't try to fix the SKILL.md from a single bad output. Instead, write a learning entry naming what was wrong and why, then keep using the skill. After 4–8 weeks of harvest, distill the learnings into a v1.0 (or v0.2, v0.3 — whatever cadence works for you).

**The skill triggers in modes I didn't intend.** Frontmatter triggers are too broad. Edit the `triggers` field in frontmatter to be more specific to your invocation patterns.

**The skill output reads as AI-generated.** Likely cause: tropes section is too thin or signature words are stacking. Run the tropes companion if you generated one. If not, expand the AVOID list in the voice skill manually based on what you're seeing.

**I want to share my voice skill with my team.** A voice skill belongs to one writer. Sharing it with others produces ghostwriting — fine for some contexts (executive comms team writing on behalf of an exec) but not for individual voice. If your team wants their own voice skills, point each member at this meta-skill.

### reference `references/tropes-skill-template.md`
Source: https://github.com/ericporres/voice-as-a-skill/blob/main/references/tropes-skill-template.md

### Tropes Skill Template

Optional companion to the voice skill. Generated only when the user's avoid-list (Phase 5a–5d) yielded 30+ distinct items. Below that threshold, inline the bans into the voice skill instead.

The tropes skill is a diagnostic — invoked as a second pass over a draft, after the voice check, before shipping. It scans for items on the ban-list and flags them.

---

```markdown
---
name: <firstname-lastname>-tropes
description: |
  Second-pass editor for <First Name>'s writing. Diagnostic skill paired with
  <firstname-lastname>-voice. Where the voice skill sets the affirmative target,
  this skill is the ban-list enforcer — scans drafts for items on the avoid-list
  (personal pet peeves, industry cliches, hedging language, AI tells) and flags
  them. Runs after voice check, before shipping.

  Triggers: "trope scan", "trope check", "ban list scan", "is this on-voice",
  "final pass", "/<firstname>-tropes", any invocation after a draft is complete.
version: 0.1
created_by: "<Full Name> — <canonical email>"
last_updated: <YYYY-MM-DD>
status: v1-scaffold-needs-harvest
---

### <First Name>'s Tropes — v1 Scaffold

> **This is a v1 scaffold.** Generated from the same interview that produced `<firstname-lastname>-voice`. Same evolution pattern: harvest cycles refine the skill over weeks of use.

#### What This Skill Is

A diagnostic skill. Run it on a finished draft as the final pass before shipping. It scans for items the voice skill says to avoid and flags them with location and reason.

It is NOT the voice skill. The voice skill describes what <First Name> writes. This skill describes what they refuse to write. Both are necessary; they serve different functions.

#### When to Run

Run this skill on:
- Any email or message the user is about to send to anyone other than themselves
- Any document, post, or article that ships under the user's name
- Any prose the user is reviewing that was drafted by an LLM (or another person) on their behalf

Skip this skill for:
- Conversational replies in chat
- Internal scratchpad work
- Code comments
- Brainstorm drafts the user is going to rewrite anyway

#### Tensions With the Voice Skill (read first)

Before scanning, know that some patterns appear on the ban list below but are simultaneously signature moves in `<firstname-lastname>-voice`. The rule for these is not "ban" — the rule is "do not stack."

<from Phase 5e Tensions list, with each item explicitly listed and the meta-rule attached>

When scanning a draft, encountering a signature word once is fine. Encountering it three times is a tell. Apply the count-don't-lean rule.

#### Ban Categories

##### 1. Personal pet peeves
<from Phase 5a: full list of words and phrases the user has banned for personal reasons>

##### 2. Industry cliches
<from Phase 5b: full list of domain-specific corporate-speak the user has banned>

##### 3. Hedging and weakness language
<from Phase 5c: full list of hedge words, apology openers, permission-seeking phrases, wishy-washy adjectives>

##### 4. AI-generated tells

**Vocabulary** (most evasion-resistant per Russell/Karpinska/Iyyer ACL 2025 — survived paraphrasing at 88%):
<list from Phase 5d, vocabulary subcategory>

**Sentence rhythm patterns:**
<list: triples, "not just X, it's Y," signposted conclusions, etc.>

**Structural patterns:**
<list: bullet-point everything, "It's important to note that...", pre-summary intros, mandatory headers, "Despite Its Challenges..." formula>

**Naming and authority patterns:**
<list: fictional authority names, "Dr. Sarah Chen" style invented experts, vague attribution>

##### 5. Mode-specific bans

Some bans only apply in certain modes. List per-mode rules here:

- `[<MODE>]` adds: <list of bans that only apply in this mode>
- `[<MODE>]` removes: <list of items that are usually banned but acceptable in this mode>

(from Phase 6 mode calibration, where applicable)

#### Scanning Workflow

When invoked on a draft:

1. **Read the draft once for context.** Identify the mode (`[WORK]`, `[PUB]`, etc.). Note the channel and audience.
2. **Apply the Tensions rule first.** For each Tension item, count occurrences. Flag any that appear 3+ times in the draft.
3. **Scan each ban category.** For each ban list (1–5 above), look for matches. Flag with line/sentence reference and category.
4. **Surface mode-specific bans.** Apply mode-specific rules from category 5.
5. **Output a structured report:**

```
#### Trope scan — <draft filename or first 8 words>

##### Stacking violations (Tensions)
- "<word>" appeared <N> times. Cap is 1 per document. Locations: <line refs>

##### Banned vocabulary
- "<word>" — Category: <ban category>. Location: <line ref>. Suggested replacement: <if obvious>

##### Hedging
- "<phrase>" — Hedge weakening claim. Location: <line ref>. Cut or commit.

##### AI tells
- <pattern> — Category: <vocab / rhythm / structural>. Location: <line ref>.

##### Mode-specific
- <pattern> — In [<MODE>], this is banned. Location: <line ref>.

##### Net assessment
<one or two sentences: how badly does this draft need a revision pass? "Three vocabulary hits, one stacking violation, otherwise clean — quick fix" vs. "Twelve hits across four categories — this draft reads as AI-generated, recommend full rewrite">
```

#### What This Skill Does NOT Do

- Does not rewrite the draft — only flags
- Does not replace the voice skill — they're paired
- Does not catch every problem — judgment-grade items still need a human review
- Does not enforce style preferences (Oxford comma, em-dashes) — those are in the voice skill, not here

#### How to Evolve This Skill

Same harvest pattern as the voice skill. Each time the user runs the trope scan and decides to OVERRIDE a flag (i.e., decides the flagged item should not have been flagged), that's a learning. Conversely, each time they catch a tell the scan missed, that's a learning. Write dated entries to `learnings/`, distill periodically into this SKILL.md.

The skill compounds when used. The v1 here is the starting hypothesis.
```

---

#### Notes for the meta-skill author when filling this template

- The Tensions section is the load-bearing piece — it's what prevents the skill from over-flagging signature moves. Pull directly from Phase 5e.
- Empirical anchors (Russell/Karpinska/Iyyer) are pre-loaded for the AI tells category. The user does not need to derive them; they are canonical for AI-detection literature.
- Mode-specific bans are optional — only include category 5 if the user articulated mode-specific rules in Phase 6 calibration.
- The output format spec at the bottom is the canonical scan report shape. Do not vary it; consistency is the value when the user is reviewing scan output across many drafts.
- If the avoid-list grew beyond ~80 items, suggest splitting the trope skill into two — one for general writing crutches and one specifically for AI tells. Eric's existing pattern is a single skill; the split is a v2 evolution pattern.

### reference `references/voice-skill-template.md`
Source: https://github.com/ericporres/voice-as-a-skill/blob/main/references/voice-skill-template.md

### Voice Skill Template

This is the canonical skeleton the meta-skill uses to generate the user's v1 voice SKILL.md. Fields in `<angle brackets>` are interview-derived. Fields in `[square brackets]` are guidance for what should fill in.

---

```markdown
---
name: <firstname-lastname>-voice
description: |
  Voice, tone, and style guide for <Full Name> — <Professional Context>.
  Use this skill when writing content as <First Name> or in their voice:
  <list of primary surfaces — emails, posts, articles, internal docs>.

  Triggers: "write in <first name>'s voice", "<first name> voice",
  "/<firstname>-voice", "draft for <first name>", "<first name>'s tone"
version: 0.1
created_by: "<Full Name> — <canonical email>"
last_updated: <YYYY-MM-DD>
status: v1-scaffold-needs-harvest
---

### <Full Name>'s Voice — v1 Scaffold

> **This is a v1 scaffold.** It was generated from an interview and a sample harvest. It is a hypothesis to refine, not a canonical document. Run `/cos`-style harvest cycles for 4–8 weeks of real use before treating any section as locked. See `HARVEST-CYCLE.md` in this directory for the evolution pattern.

#### Identity

<2–4 sentences from Phase 1: name, role, organization, what they do, who they write for>

#### Modes

The voice flexes across <N> modes. Use the mode dial to select tone, length, and structure.

##### `[<MODE-1>]` — <name>
<3–5 sentences from Phase 6 calibration: what it sounds like, when to use it, channel mapping, banned and allowed elements>

##### `[<MODE-2>]` — <name>
<3–5 sentences>

##### `[<MODE-3>]` — <name>
<3–5 sentences, if applicable>

If the user does not specify a mode, infer from the channel:
- <Channel> → `[<MODE>]`
- <Channel> → `[<MODE>]`
- (continue for each channel mapped in Phase 2)

#### Lexical Patterns

##### USE FREELY (signature words)

These words are part of <First Name>'s signature voice. Use deliberately, but do not stack — three uses of the same signature word in one document is a tell, regardless of whether each individual use is on-voice.

- <word> — <usage note>
- <word> — <usage note>
- (3–10 items from Phase 4 lexical analysis)

##### AVOID

Banned vocabulary. Do not use these in any mode unless quoting someone else.

- <word> — <reason or category>
- <word> — <reason or category>
- (5–20 items from Phase 5a + 5b + 5c)

#### Sentence-Level Patterns

##### Length and rhythm
<2–3 sentences from Phase 4 sentence-level analysis: average sentence length, mix preference, opener and closer patterns>

##### Punctuation conventions
- Oxford comma: <yes / no>
- Em-dashes: <frequent / occasional / rare>
- Exclamation marks: <never / rare / mode-dependent>
- Semicolons: <frequent / occasional / rare>
- Ellipses: <usage note>

#### Structural Patterns

##### Argumentation style
<from Phase 4 structural: assertion-first / evidence-first / story-led / data-led, with example>

##### Paragraph and section conventions
- Paragraph length: <terse / standard / long>
- Headers: <frequent / rare / mode-dependent>
- Bullets: <when to use, when to avoid>
- Lists of three: <signature move / acceptable / avoid>

##### How <First Name> handles disagreement
<1–2 sentences from Phase 4: direct pushback / Socratic / hedge-then-pivot / agree-then-redirect>

#### Tropes — What <First Name> Refuses to Write

Half of voice is what you avoid. This section is the ban list across five categories.

##### Personal pet peeves
<from Phase 5a: list of words and phrases the user personally cringes at>

##### Industry cliches
<from Phase 5b: domain-specific corporate-speak the user has banned>

##### Hedging and weakness language
<from Phase 5c: hedge words, apology openers, permission-seeking phrases, wishy-washy adjectives>

##### AI-generated tells
<from Phase 5d: vocabulary, sentence rhythm, structural patterns flagged as AI tells>

##### Deeper canonical references
For the empirical anchor on AI tells, see Russell, Karpinska, and Iyyer (ACL 2025) on AI-text detection. The vocabulary list survived paraphrasing in their experiments at 88% — vocabulary-banning is the highest-leverage AI-detection intervention.

#### Tensions — Signature Moves That Overlap with the Avoid-List

Some patterns are simultaneously <First Name>'s signature move AND on a generic AI tell list. The rule is NOT to ban them; the rule is to flag stacking.

<from Phase 5e: tension list with specific guidance per item>

Example format:
- **<word or pattern>** — Signature use is permitted and characteristic. Failure mode is stacking — three uses in one document is a tell. Count, don't lean.

#### Worked Examples

The single highest-leverage section in this skill. These before/after pairs encode the voice better than any prose description.

##### Example 1: <one-line context — e.g., "Following up on a meeting">
**Generic version:**
> <generic AI-style draft>

**<First Name>'s version:**
> <user's actual version from Phase 7>

What changed:
- <one or two sentences naming the specific signature moves applied>

##### Example 2: <context>
<format repeats>

##### Example 3: <context>
<format repeats>

(3–5 pairs from Phase 7)

#### How to Evolve This Skill

This is v1. The pattern from here:

1. **Install and use.** Drop this skill into your agentic system per `INSTALL.md`. Use it for 4–8 weeks on real writing tasks.
2. **Note as you go.** Each session, observe: did the output sound like you? What did you rewrite? What did the skill miss or get wrong?
3. **Weekly harvest.** Once a week, write a dated learning entry to `<this-skill-directory>/learnings/YYYY-MM-DD-<slug>.md`. Format: what was observed, what to potentially change, evidence quote, confidence rating. See `HARVEST-CYCLE.md` for the full pattern.
4. **Distill periodically.** After 8 weeks of harvests, do a distill pass — read all learnings, edit this SKILL.md to incorporate accumulated signal. Bump version to 1.0 when the skill feels reliable. Continue evolving forever.

The skill compounds in value with use. The v1 here is a hypothesis. The v∞ is the version that's been harvested for years and accurately encodes a voice.

#### Companion Skill: <First Name>-Tropes

If the avoid-list in the Tropes section above grew rich enough during the interview (30+ items), a separate `<firstname-lastname>-tropes` skill was generated as a companion. Run it as a second pass over drafts before shipping. The voice skill sets the affirmative target; the tropes skill is the ban-list enforcer.

(Omit this section if no companion was generated.)

#### What This Skill Does NOT Do

- Does not write content automatically — invoked at the top of writing sessions
- Does not enforce a finished voice — the v1 is a starting hypothesis
- Does not replace the harvest cycle — install + use + learn + distill is the pattern
- Does not transfer to other writers — this voice belongs to <First Name>

#### Known Constraints

- v1 was generated from <N> writing samples. More samples produces a more reliable skill — when in doubt, harvest more.
- The Tensions list is the most fragile section. Items that feel like signature moves at v1 may turn out to be AI tells the user inherited unconsciously. The harvest cycle is the right mechanism to surface that.
- This skill assumes the writing context is professional or public. Highly personal modes (private journaling, intimate communication) are typically not encoded here — voice in those contexts is private and shouldn't be agentic anyway.
```

---

#### Notes for the meta-skill author when filling this template

- Quote at least 2 examples from the user's actual samples in the Lexical Patterns and Sentence-Level Patterns sections. Concrete > abstract.
- The Worked Examples section is the section that will be cited most often during use. Pick the strongest 3–5 pairs from Phase 7. Quality over quantity.
- The Modes section is the section users most often skip in early use. Make sure each mode has a clear trigger keyword and channel mapping.
- The Tensions section should be tight (3–7 items). If it grows beyond that, items are probably belonging in either USE FREELY or AVOID, not in the gray zone.
- Frontmatter version starts at 0.1 deliberately — signals v1-scaffold and is below the conventional 1.0 "stable" threshold.
- Reference Eric Porres's voice skill as the worked example for the user, but do NOT copy any specific signature moves, mode labels, or trope items from it. Abstract the structure only.
