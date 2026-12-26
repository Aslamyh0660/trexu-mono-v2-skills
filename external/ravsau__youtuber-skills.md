# External skill bundle · ravsau/youtuber-skills

| | |
|---|---|
| Source | https://github.com/ravsau/youtuber-skills (branch `main`) |
| Licence | MIT |
| Copyright | Copyright (c) 2026 CloudYeti |
| Fetched | 2026-12-26 (shallow clone) |
| Pipeline step | Script, packaging, title/description, tags, retention, analytics, pre-publish gate |
| Mode | vendored text, unmodified, under the licence above |

> **Precedence:** `STYLE_MONO_V2.md`, `TASTE.md`, `CHANNEL.md` and Hossein's rules always override anything below. Use this for technique, process, QA and code — never to change the look (strictly 2D paper/ink, ONE accent, no 3D/shaders/glow, Persian RTL, voice-first audio, real licensed music only, thumbnail §0.6).

## Contents

- `skills/youtube-channel-audit` — https://github.com/ravsau/youtuber-skills/tree/main/skills/youtube-channel-audit
- `skills/youtube-comments-to-ideas` — https://github.com/ravsau/youtuber-skills/tree/main/skills/youtube-comments-to-ideas
- `skills/youtube-connect` — https://github.com/ravsau/youtuber-skills/tree/main/skills/youtube-connect
- `skills/youtube-description` — https://github.com/ravsau/youtuber-skills/tree/main/skills/youtube-description
- `skills/youtube-edit-list` — https://github.com/ravsau/youtuber-skills/tree/main/skills/youtube-edit-list
- `skills/youtube-lane` — https://github.com/ravsau/youtuber-skills/tree/main/skills/youtube-lane
- `skills/youtube-monetization` — https://github.com/ravsau/youtuber-skills/tree/main/skills/youtube-monetization
- `skills/youtube-outliers` — https://github.com/ravsau/youtuber-skills/tree/main/skills/youtube-outliers
- `skills/youtube-packaging` — https://github.com/ravsau/youtuber-skills/tree/main/skills/youtube-packaging
- `skills/youtube-retention` — https://github.com/ravsau/youtuber-skills/tree/main/skills/youtube-retention
- `skills/youtube-script` — https://github.com/ravsau/youtuber-skills/tree/main/skills/youtube-script
- `skills/youtube-shorts` — https://github.com/ravsau/youtuber-skills/tree/main/skills/youtube-shorts
- `skills/youtube-tags` — https://github.com/ravsau/youtuber-skills/tree/main/skills/youtube-tags
- `skills/youtube-virality-gate` — https://github.com/ravsau/youtuber-skills/tree/main/skills/youtube-virality-gate


---

## SKILL `skills/youtube-channel-audit`
Source: https://github.com/ravsau/youtuber-skills/blob/main/skills/youtube-channel-audit/SKILL.md

---
name: youtube-channel-audit
description: "Channel-page and upload-history audit with a top-20% publish bar, views per subscriber, and one fix per surface. Use when growth stalls, before a relaunch, or when asked to audit a channel."
argument-hint: "[channel name or URL] [last 10-20 uploads: title, views, date] [optional: subs, banner text, trailer title, playlists, bio]"
---

### YouTube Channel Audit

Input: the channel, its last 10-20 uploads with views and dates, and the channel page elements if known.
Data source: if `~/.youtube-skills/metrics/channel.json` exists (see `youtube-connect`), read the uploads, views, and subscribers from it. Else ask the user to paste them.
Output: the publish bar, the outlier variable to test next, one fix per channel surface, and a 30-day order of work.

#### Steps

1. Compute the baseline. Median views of the last 10-20 uploads, not the mean. Mark every video above 3x median as an outlier and every video under 0.5x as a miss.
2. Set the publish bar. Galloway's rule: never publish a video you would not rank in the channel's top 20%. Name the view count that marks the top 20% today. Every future packaging pick is judged against it.
3. Isolate the outlier variable. For each outlier, name the one thing that differs from the baseline: topic, title shape, thumbnail type, format, or timing. If two variables differ, the test is invalid; say so. Pick the single variable to repeat next.
4. Compute views per subscriber for the last 10 uploads (views divided by subs at upload). Under 0.1 means the channel is fed by subscribers only. Above 1.0 means browse or search is carrying it. State which.
5. Audit the channel page, one line each: banner (says who it is for and what they get), trailer (an outlier, not the newest upload), bio (buyer question in the first line), playlists (one per lane, outlier first), links (one offer at the top).
6. Write the 30-day order: the one variable to test, the one page fix, the one upload to remove or unlist if it drags the median.

#### Rules

- Median beats mean. One viral video hides nine misses in a mean.
- One variable per test. A new topic with a new thumbnail style proves nothing.
- The trailer is the best proof the channel has, not the latest video.
- A miss is only worth unlisting if it is under 0.3x median and older than 90 days. Do not delete; unlist.
- Mark every number that comes from an estimate, not from Studio or a supplied export.

#### Output format

```markdown
#### Audit: [channel]

Baseline: median [N] views over [K] uploads. Top-20% bar: [N] views.
Outliers: "[title]" [Nx], variable: [topic | title | thumbnail | format | timing]
Misses: "[title]" [0.Nx], "[title]" [0.Nx]
Views per subscriber: [0.NN]. Fed by: [subscribers | browse | search]

| Surface | Now | Fix |
|---------|-----|-----|
| Banner | ... | ... |
| Trailer | ... | ... |
| Bio | ... | ... |
| Playlists | ... | ... |
| Links | ... | ... |

##### 30 days
1. Test: repeat [variable] in the next upload. Pass if it clears [N] views in 7 days.
2. Page: [one fix]
3. Clean: unlist "[title]" | none
```

#### Example

Input: `CloudYeti; 12 uploads, median 4,100 views; "I Ran 12 Coding Agents on One Mac" 31,000; "Kubernetes Basics Part 3" 900; 41,000 subs; trailer is the newest upload`

Baseline: median 4,100 views over 12 uploads. Top-20% bar: 9,500 views.
Outliers: "I Ran 12 Coding Agents on One Mac" 7.6x, variable: format (a live limit test, the rest are explainers).
Misses: "Kubernetes Basics Part 3" 0.2x.
Views per subscriber: 0.10. Fed by: subscribers.

Trailer: newest upload, 3,200 views. Fix: swap to the 12-agents video.
30 days: 1. Test: one more live limit test, same thumbnail style, new topic. Pass if it clears 9,500 in 7 days. 2. Page: trailer swap. 3. Clean: unlist "Kubernetes Basics Part 3", 0.2x and 14 months old.

CRITICAL: Never recommend a page change before the publish bar is set. The page follows the videos, not the other way.

---

## SKILL `skills/youtube-comments-to-ideas`
Source: https://github.com/ravsau/youtuber-skills/blob/main/skills/youtube-comments-to-ideas/SKILL.md

---
name: youtube-comments-to-ideas
description: "5 video ideas from pasted comments, each tied to the comment that proves demand. Use when asked what viewers want next."
argument-hint: "[pasted comments, or a video URL if the agent can fetch comments]"
---

### YouTube Comments to Ideas

Input: pasted comments from one or more videos. A video URL works if the agent can fetch comments.
Data source: if `youtube-connect` is set up, fetch the comments with the Data API. Else ask the user to paste them.
Output: 5 video ideas, each with the quoted comment, the buyer, a working title, and a demand count.

#### Steps

1. Read every comment. Drop praise, spam, and replies to other viewers.
2. Group the rest by the question or complaint under them. Count comments per group.
3. Keep the 5 largest groups that the creator can answer with a demo.
4. For each group, quote the clearest comment and write one title that answers it.
5. Rank by count, then by how well the title packages.

#### Rules

- One idea per group. Never split one question into two videos.
- The title must answer the comment, not restate it.
- Quote the comment word for word. Trim, never paraphrase.
- Say "1 comment" when demand is one comment. Do not round up.

CRITICAL: an idea with no quoted comment is a guess and does not belong in the output.

#### Output format

```markdown
#### Ideas from [N] comments

| # | Idea title | Count | Buyer | Proof comment |
|---|-----------|-------|-------|---------------|
| 1 | ... | 7 | ... | "..." |

##### Do first: #N
Why: one line.
```

#### Example

Input: `42 comments from "I Ran 12 Coding Agents on One Mac. It Broke at 9"`

| # | Idea title | Count | Buyer | Proof comment |
|---|-----------|-------|-------|---------------|
| 1 | The Setting That Got Me From 9 Agents to 11 | 9 | Dev with a 128GB Mac | "what did you change to get past 9, mine dies at 6" |
| 2 | 64GB Mac, Same Test: Where It Breaks | 6 | Dev deciding on RAM | "would love to see this on 64gb before I buy" |
| 3 | Do Agents Break the Same Way on Linux? | 4 | Linux dev | "is this a macOS memory thing or would a linux box do the same" |
| 4 | One Agent, 12 Tabs: Is It Cheaper? | 3 | Cost-aware dev | "why not one agent with 12 worktrees, what does that cost" |
| 5 | Swap vs RAM: What Actually Slowed It Down | 1 | Curious viewer | "was it swap or cpu, activity monitor looked odd" |

Do first: #1. Nine viewers asked the same question, and the answer is a 5-minute demo.

---

## SKILL `skills/youtube-connect`
Source: https://github.com/ravsau/youtuber-skills/blob/main/skills/youtube-connect/SKILL.md

---
name: youtube-connect
description: "Connect a YouTube channel so the other skills read real numbers instead of pasted ones. Sets up read-only Google API access with the browser, then pulls views, impressions, CTR, average view duration, the retention curve, and comments. Use when asked to connect YouTube, pull metrics, or get the retention curve."
argument-hint: "[setup | pull VIDEO_ID | pull --recent 20 | comments VIDEO_ID]"
---

### YouTube Connect

Input: a Google account that owns the channel. For a pull, a video ID or a count of recent uploads.
Output: read-only API access saved once, then a `metrics/<VIDEO_ID>.json` per video that the other skills read.

This skill ships no code. The agent writes one short script in the user's own folder when needed, shows it, and runs it. Both scopes are read-only. Nothing in this flow can edit, upload, or delete a video.

#### Step 1: Google Cloud setup (browser, once)

Drive the Cloud Console with a browser or computer-use tool. Stop at any Google sign-in page and ask the user to sign in. Never type a password. Without a browser tool, give this list as text.

1. Open `console.cloud.google.com/projectcreate`. Name the project `youtube-skills`. Create it and select it.
2. Open `console.cloud.google.com/apis/library`. Enable **YouTube Data API v3** and **YouTube Analytics API**.
3. Open `console.cloud.google.com/auth/overview`. Audience **External**. App name `youtube-skills`. The user's email as both contacts. Save.
4. Open `console.cloud.google.com/auth/audience`. Add the user's email under Test users. Keep the app in Testing. Do not publish it.
5. Open `console.cloud.google.com/auth/clients`. Create a client of type **Desktop app**. Download the JSON.
6. Save the download as `~/.youtube-skills/client_secret.json`.

Confirm with a screenshot of the Clients page. Print the saved path.

#### Step 2: Authorize (terminal, once)

Write `youtube_auth.py` in the user's folder with these facts. Show it before you run it.

- Packages: `google-api-python-client`, `google-auth-oauthlib`.
- Scopes: `https://www.googleapis.com/auth/youtube.readonly` and `https://www.googleapis.com/auth/yt-analytics.readonly`.
- Flow: `InstalledAppFlow.from_client_secrets_file(...).run_local_server(port=0, prompt="consent")`.
- Save the token as `~/.youtube-skills/token.json` with mode 600. Refresh it with `Request()` on later runs.
- Print the channel from `youtube.channels().list(part="snippet,statistics,contentDetails", mine=True)`.

The user picks the account or brand channel in the chooser and clicks **Allow**. Google shows an "unverified app" screen for Testing apps. Tell the user to click **Continue**. If the printed channel is wrong, delete the token and run again.

#### Step 3: Pull (terminal, any time)

Write `youtube_pull.py` in the same folder. Every call uses `ids="channel==<CHANNEL_ID>"`, `startDate` = publish date, `endDate` = today, `filters="video==<VIDEO_ID>"`.

| Want | API | Call |
|------|-----|------|
| Recent uploads | Data v3 | `playlistItems.list` on `contentDetails.relatedPlaylists.uploads` |
| Title, duration, publish date | Data v3 | `videos.list(part="snippet,contentDetails,statistics")` |
| Views, AVD, AVD %, subs, likes, comments, shares | Analytics v2 | `metrics="views,averageViewDuration,averageViewPercentage,subscribersGained,likes,comments,shares"` |
| Impressions, CTR, traffic split | Analytics v2 | `metrics="views,impressions,impressionsClickThroughRate"`, `dimensions="insightTrafficSourceType"` |
| Retention curve, 101 points | Analytics v2 | `metrics="audienceWatchRatio,relativeRetentionPerformance"`, `dimensions="elapsedVideoTimeRatio"`, `sort="elapsedVideoTimeRatio"` |
| Comments | Data v3 | `commentThreads.list(part="snippet", videoId=..., order="relevance", maxResults=100)` |

Write `~/.youtube-skills/metrics/<VIDEO_ID>.json` with: title, duration, publish date, window, views, impressions, CTR, AVD, AVD %, subscribers gained, likes, comments, shares, traffic sources, the curve, and `retention` with watch ratio at 0:30, 25%, 50%, 75%, end, plus the 3 steepest non-overlapping 5-point drops as timestamps. Write `channel.json` with the channel name, subscribers, median views, and one row per video. Print a 4-line summary per video.

#### Hand off

- `youtube-retention`: reads `retention` and `curve`. No paste needed.
- `youtube-channel-audit`: reads `channel.json`. Median and outliers come from real views.
- `youtube-description`: reads `traffic_sources` to make the search-vs-browse call.
- `youtube-comments-to-ideas`: reads the fetched comments.

#### Rules

- Analytics data exists only for channels the signed-in account owns. Competitor numbers still come from public Data API fields or a paste.
- Impressions, CTR, and the curve return no rows for videos under 48 hours old or with very few views. Say "not returned". Never write zero.
- Data API quota is 10,000 units per day. Twenty videos with comments cost about 60 units. Analytics calls cost no Data API quota.
- Keep the token and client secret under the home directory. Never inside a repo. Add `client_secret.json` and `token.json` to `.gitignore` if the user moves them.
- Mark every number with its window. Studio may differ by a few percent from the API for the last 2 days.

#### Common errors

| Error | Fix |
|-------|-----|
| `access_denied`, "app has not completed verification" | The email is not a test user. Redo Step 1, item 4. |
| `invalid_client` | Wrong client type. Redo Step 1, item 5 with type Desktop app. |
| `accessNotConfigured` | An API is not enabled. Redo Step 1, item 2. |
| `insufficientPermissions` on a curve query | The token has one scope only. Delete the token and redo Step 2. |
| Wrong channel printed | The user picked the personal account. Delete the token and pick the brand account. |

#### Example

Input: `pull dQw4w9WgXcQ`

Output:

```
Saved ~/.youtube-skills/metrics/dQw4w9WgXcQ.json
"MLX vs GGUF on the Same Mac"  9:12  published 2026-08-30  window 2026-08-30..2026-09-21
views 4,210  impressions 61,300  CTR 5.4%  AVD 2:34 (28%)  subs +41
retention: 0:30 62%  25% 41%  50% 30%  75% 22%  end 14%
cliffs: 0:04-0:31 (-38 pts)  6:40-7:05 (-6 pts)  8:50-9:12 (-5 pts)
```

---

## SKILL `skills/youtube-description`
Source: https://github.com/ravsau/youtuber-skills/blob/main/skills/youtube-description/SKILL.md

---
name: youtube-description
description: "Search-or-browse call, then a full YouTube description with title check, tags, and a fixed footer. Use before upload, or when views stall and the metadata needs an audit."
argument-hint: "[title] [transcript, notes or chapter list] [optional: surface (browse | search), CTR / retention, products and links for the footer]"
---

### YouTube Description

Input: title, transcript or notes, surface and metrics if known. If `~/.youtube-skills/metrics/<VIDEO_ID>.json` exists (see `youtube-connect`), read CTR and `traffic_sources` from it. Output: the surface call, the title check, one paste-ready description (head, body in the surface's shape, fixed footer), a separate note for the Studio Tags field, and 3 search phrases for planning.

The [description audit and tag research](../../RESEARCH.md) explain these choices.

#### Steps

1. Name the buyer query. Write the exact phrase a viewer types when they need this video. If no phrase exists, the surface is browse.
2. Pick the surface. Search: the query exists and the channel can beat the top 3 results. Browse: the topic is a want, not a need, and the viewer came from the feed or a Short.
3. Check the title. Search: keyword inside the first 40 characters. Browse: keep the packaging line as is. Never keep a keyword the video does not answer in the first two minutes.
4. Write the head: the one offer for this video (sponsor, product or booking), one line, `label → url`. Money above the fold.
5. Write the objection line: name the top comment before it exists (what was estimated, not measured, or skipped). Mandatory.
6. Write the body in the surface's shape (template below), then paste the fixed footer. Never edit the footer per video. Search body line 1 is keyword + claim, line 2 is what the viewer gets.
7. Leave Studio tags blank by default (see `youtube-tags`). If viewers commonly misspell a name or term in the video, add the spelling they use.
8. If metrics were given, name the one problem: CTR under 4% is packaging, midpoint retention is editing, no session continuation is the end screen.
9. Check: one objection line, one comment question, zero subscribe requests, no hand-written CTA inside the body.

#### Rules

- One surface per video. A video that tries to win both usually wins neither.
- Long-tail beats broad. "Claude Code weekly limit reset time" beats "Claude Code tips".
- The footer never changes. A changing footer reads as a pitch; a fixed one reads as the brand.
- Browse shape: no chapters, no question block. Search shape: chapters as micro-promises (a number, a comparison, a finding).
- One `?utm_source=<video_id>` on owned links only. Business email once, at the bottom. Add a #hashtag to the description only if its topic page would help the viewer.
- Every video ends with an end screen that names one specific next video. Label AI-generated content in the upload settings.

#### Template

Surface: [search | browse]. Buyer query: "[phrase]". Title: "[title]" ([chars] chars, keyword at char [n])

```text
[HEAD] <offer label> → <url>?utm_source=<video_id>

[BODY, browse]                          [BODY, search]
<one premise line, restates the title>  <line 1: keyword + claim>
<objection line>                        <line 2: what the viewer gets>
<sources line, only if a number is quoted>  <objection line>
<one comment question>                  ▶ CHAPTERS  0:00 <micro-promise> ...
                                        ▶ QUESTIONS ANSWERED  <4-8 the video answers>
                                        ▶ LINKS AND SOURCES  <repo first>
                                        <one comment question>
                                        <optional topic hashtag>

[FOOTER, identical on every upload]
🎓 <product 1> → <url>?utm_source=<video_id>
🧪 <product 2> → <url>?utm_source=<video_id>
💻 Code → <repo url>
🐦 X → <url>    💼 LinkedIn → <url>
📧 Sponsorship inquiries: <email>
```

- Studio tags: [leave blank, or enter a common spelling variant]
- Search planning: "[phrase]" | "[phrase]" | "[phrase]"
- Problem to fix first: [packaging | editing | end screen | none]

#### Example

Input: `"$20 or $100 or $200 AI plan: here's how to decide"; chapters given; CTR 3.1%`

Surface: search. Buyer query: "which claude plan should I buy". Title: keyword at char 0, kept.

```text
📞 I'll help you make the $200 plan pay back, 55 min → https://example.io/meet?utm_source=abc123

I used $300 of tokens in one day on the $100 plan. This is the decision ladder: when $20 is enough, when $100 and $200 pay for themselves, and how limit resets change the math.
The token values per plan come from a third-party estimate, not from the vendor.

▶ CHAPTERS  0:00 $300 of tokens in one day, on a $100 plan | 1:35 The full ladder: 4x the limits for 2x the price
▶ QUESTIONS ANSWERED  Is the $100 plan worth it? When should you leave the $20 plan?
▶ LINKS AND SOURCES  Prompt pack: https://github.com/example/reset-prompts
Which plan are you on, and did it pay back? Tell me in the comments.
#codex #claudecode

🎓 All courses → https://learn.example.io/courses?utm_source=abc123
💻 Code from my videos → https://github.com/example
📧 Sponsorship inquiries: hello@example.io
```

- Studio tags: leave blank
- Search planning: "claude max plan worth it" | "claude pro vs max" | "claude code weekly limit"
- Problem to fix first: packaging. CTR sits under 4%, so the thumbnail must show the price ladder.

---

## SKILL `skills/youtube-edit-list`
Source: https://github.com/ravsau/youtuber-skills/blob/main/skills/youtube-edit-list/SKILL.md

---
name: youtube-edit-list
description: "Edit decision list from a transcript, with an optional retention curve: cuts, holds, state changes, caption chunks, chapters, and the end frame. Use when handing a rough cut to an editor or re-cutting a video that lost viewers."
argument-hint: "[timestamped transcript or rough-cut notes] [optional: retention drops from youtube-retention, target length, cutting pattern]"
---

### YouTube Edit List

Input: a timestamped transcript or rough-cut notes, plus the retention drops and cutting pattern if the video is a re-cut.
Data source: if `~/.youtube-skills/metrics/<VIDEO_ID>.json` exists (see `youtube-connect`), take the drops from its `retention.cliffs`.
Output: an edit decision list an editor can execute without watching the whole file, chapters, and the end frame.

#### Steps

1. Mark the first cut. Speech or the payoff frame starts by 0:02.5. Everything before it is removed. Name the first on-screen change and its timestamp.
2. Walk the transcript in order. At every span of 8 seconds with no change of state (cut, zoom, graphic, b-roll, text, music), write one. At every span under 3 seconds with more than one change, remove one. Change of state means the viewer sees something new, not a jump cut on the same frame.
3. Apply the cutting pattern from youtube-retention if given. Otherwise pick it from the video type: tutorial is hybrid tempo, explainer is progressive rhythm, commentary is contrast.
4. If retention drops were given, treat each drop timestamp as a hard cut point: remove or move the span the retention skill named. The fix list from that skill becomes rows in this list.
5. Write the chapters. One per segment payoff, worded as a micro-promise with a number, a comparison, or a finding. Never "Intro" or "Outro".
6. Set the caption chunks: 1-5 words per screen, break on the spoken pause, keep the filler words that carry rhythm.
7. Mark the end frame. The video ends on the payoff or the pointer to the next video. No outro, no logo hold.

#### Rules

- Every row names a timestamp, an action, and what the viewer sees after it. A row without a timestamp is a note, not an edit.
- Remove, do not speed up. A 1.3x segment still reads as slow.
- Hold up to 40 seconds only during a live example the viewer is reading. Hold nothing else past 15 seconds.
- Keep the mistake if it is the story. Cut it if it is only a stumble.
- Retention drops outrank pattern rules. When they conflict, the drop wins.

#### Actions

| Action | Means |
|--------|-------|
| CUT | Remove the span |
| MOVE | Place the span at a new timestamp |
| B-ROLL | Cover the span with named footage or a screen |
| GFX | Add text, a number, a diagram, or a callout |
| ZOOM | Punch in on the named region |
| HOLD | Keep the span uncut, state why |

#### Output format

```markdown
#### Edit list: "[title]"  (rough [N] min, target [N] min)
Pattern: [name]. First change: [m:ss], [what].

| Time | Action | Detail | Viewer sees |
|------|--------|--------|-------------|
| 0:00-0:04 | CUT | greeting | opens on the two numbers side by side |
| ... | ... | ... | ... |

##### Chapters
0:00 [micro-promise] | m:ss [micro-promise] | ...

##### Captions
[N] words per screen, break on pauses. Style: [one line].

##### End frame: [m:ss], [payoff or next-video pointer]. Nothing after it.
```

#### Example

Input: `MLX vs GGUF transcript, 11:20 rough; retention drops: 0:00-0:30 explains MLX before any number, 7:30 summary; pattern hybrid tempo; target 9:00`

Pattern: hybrid tempo. First change: 0:02, the two tok/s numbers appear side by side.

| Time | Action | Detail | Viewer sees |
|------|--------|--------|-------------|
| 0:00-0:28 | CUT | MLX definition | the result first, definition moves to 1:10 as GFX |
| 0:02 | GFX | "MLX 48 tok/s vs GGUF 24 tok/s" | the gap the title promised |
| 3:10-3:48 | HOLD | live quant setting change | the setting flips, number changes on screen |
| 6:40 | ZOOM | terminal output | the line that doubled the speed |
| 7:30-8:05 | MOVE | summary to 8:10 | payoff lands after the 8-minute mark |

Chapters: 0:00 2x faster on the same Mac | 1:10 What MLX changes | 3:10 The one setting | 6:40 Why it doubled | 8:10 Which to pick
End frame: 8:55, side-by-side numbers with the next-video card. Nothing after it.

CRITICAL: Never add a row the transcript cannot support. If the footage does not exist, write "SHOOT: [what]" instead of B-ROLL.

---

## SKILL `skills/youtube-lane`
Source: https://github.com/ravsau/youtuber-skills/blob/main/skills/youtube-lane/SKILL.md

---
name: youtube-lane
description: "3 content lanes for a channel with buyer, engine, proof titles, and a kill test. Use when asked what to make or which niche to pick."
argument-hint: "[channel or niche] [3 videos you liked making] [your skills] [what you sell, if anything]"
---

### YouTube Lane

Input: the channel or niche, 3 videos you liked making, your skills, and what you sell if anything.
Output: 3 candidate lanes, scored, with one recommended lane and its 60-day kill test.

#### Steps

1. Write the creator's edge in one line: what they can show that most channels in the niche cannot.
2. List 3 lanes where that edge meets a buyer with a repeated question. Name the buyer in 5 words.
3. For each lane, find 5 titles from other channels that did 3x their channel average. Note the format each used.
4. Set the engine per lane: search (the buyer types the question) or browse (the packaging wins the click).
5. Score each lane 1-5 on edge, demand, and sale path. Recommend the highest sum.
6. Write the kill test: 4 videos in 60 days, the one number to beat, and what happens on a miss.

#### Rules

- A lane is a repeated buyer question, never a topic list.
- Every lane needs 5 outlier titles as proof. No proof, no lane.
- One lane at a time. The other two wait for the kill test result.
- The sale path can be "none yet". Say so instead of inventing one.

CRITICAL: never recommend a lane the creator cannot film with what they own today.

#### Output format

```markdown
#### Lanes for: [channel]

Edge: [one line]

| # | Lane | Buyer | Engine | Edge | Demand | Sale | Total |
|---|------|-------|--------|------|--------|------|-------|
| 1 | ... | ... | search | 4 | 5 | 3 | 12 |

##### Pick: lane N
Proof (5 outlier titles): ...
Kill test: 4 videos by [date]. Beat [number]. On a miss: move to lane M.
```

#### Example

Input: `local AI channel; liked: a 128GB Mac agent test, a token-cost breakdown, a Claude Code settings walkthrough; skills: cloud infra, cost math; sells: 1:1 setup calls`

| # | Lane | Buyer | Engine | Edge | Demand | Sale | Total |
|---|------|-------|--------|------|--------|------|-------|
| 1 | What does this AI setup cost to run | Solo dev picking a setup | search | 5 | 4 | 4 | 13 |
| 2 | Local vs cloud, tested on real work | Dev with a Mac deciding | browse | 4 | 5 | 3 | 12 |
| 3 | Coding agent config fixes | Dev whose agent misbehaves | search | 3 | 4 | 2 | 9 |

Pick: lane 1. Proof: 5 titles from 3 channels in the niche, each a cost number in the title, each 3x their average.
Kill test: 4 videos by day 60. Beat the channel's 30-day median views. On a miss: move to lane 2.

---

## SKILL `skills/youtube-monetization`
Source: https://github.com/ravsau/youtuber-skills/blob/main/skills/youtube-monetization/SKILL.md

---
name: youtube-monetization
description: "Ranked revenue stack and 90-day plan from niche, subs, and current revenue. Use when asked how to make money from a channel."
argument-hint: "[niche] [subscriber count] [current revenue sources with monthly amounts, or 'none']"
---

### YouTube Monetization

Input: the niche, the subscriber count, and each current revenue source with its monthly amount.
Output: a control table for current revenue, a ranked stack of 3-5 streams, and a 90-day plan.

#### Steps

1. Name the one audience the channel serves and the one change it promises them.
2. Rate each current source on control: low (ad revenue), medium (brand deals), high (own products, services, list).
3. Pick 3-5 streams the audience already pays for elsewhere. Rank by control first, then by time to first dollar.
4. For each stream write why it fits, what must exist first, and when it earns.
5. Write the 90-day plan. Month 1 ships one stream, month 2 measures it, month 3 adds the next.

#### Rules

- Treat ad revenue as a bonus. Never plan around it.
- Prefer a platform where the creator keeps most of the revenue over a marketplace split.
- Under 1K subscribers, sell a service or a small product before ad eligibility.
- Every stream must map to a topic the channel already covers.
- Give each potential amount as a range and mark it as an estimate.

#### Output format

```markdown
#### Monetization Stack: [channel or niche]

| Source | Monthly | Control |
|--------|---------|---------|
| ... | $... | low / medium / high |

##### Stack (ranked)
1. **[stream]**: $[low]-[high]/mo estimate. Why: ... Needs: ... Earns from: ...
2. ...

##### 90-day plan
| Month | Ship | Measure |
|-------|------|---------|
| 1 | ... | ... |
| 2 | ... | ... |
| 3 | ... | ... |
```

#### Example

Input: `local AI on Mac tutorials; 9K subs; AdSense $180/mo, one affiliate link $40/mo`

| Source | Monthly | Control |
|--------|---------|---------|
| AdSense | $180 | low |
| Affiliate (RAM upgrade kit) | $40 | medium |

1. **Setup call, 45 minutes**: $600-1,200/mo estimate. Why: comments ask "will this run on my machine". Needs: a booking page and one demo video that ends on it. Earns from: week 2.
2. **Paid hardware buying guide (PDF)**: $200-500/mo estimate. Why: the tier-map videos already drive the question. Needs: one page per RAM tier. Earns from: month 2.
3. **Tool sponsor, one slot per video**: $300-800/mo estimate. Why: every video names an inference tool. Needs: a one-page media kit. Earns from: month 3.

| Month | Ship | Measure |
|-------|------|---------|
| 1 | Booking page, CTA in the next 4 videos | Calls booked per 1K views |
| 2 | Buying guide, linked from the tier-map video | Sales per 1K views |
| 3 | Media kit sent to 5 tools | Replies and one signed slot |

CRITICAL: never present an estimate as a result the channel has earned.

---

## SKILL `skills/youtube-outliers`
Source: https://github.com/ravsau/youtuber-skills/blob/main/skills/youtube-outliers/SKILL.md

---
name: youtube-outliers
description: "3x outlier videos in a niche, their format, and 3 adaptations. Use when picking the next video or asked what is working in a lane."
argument-hint: "[your niche] [optional: channels to study, your last 3 video titles]"
---

### YouTube Outliers

Input: a niche, and if given, channels to study and the creator's own recent titles.
Output: an outlier table, the formats behind them, and 3 adaptations ready to package.

#### Steps

1. List 5-8 channels: direct niche, adjacent niche, one unrelated niche with the same audience age.
2. For each channel, take the last 20 videos and compute the average views. Flag any video at 3x or more.
3. Drop outliers caused by news events or collabs. Keep format-driven ones.
4. For each kept outlier, strip the topic and write the format as one sentence with blanks.
5. Write 3 adaptations that fill the blanks with the creator's niche, angle, and budget.
6. Rank them by fit, then hand the top one to youtube-packaging.

#### Rules

- A format is a structure, never a topic. "[Tool A] vs [Tool B], tested for [N] days" is a format.
- Keep the tension of the original and shrink the spend to the creator's budget.
- Every adaptation must add something the original cannot: expertise, data, or access.
- If public view counts are unavailable, say so and ask for the creator's own numbers.
- Never list an outlier without its multiple.

#### Output format

```markdown
#### Outliers: [niche]

| Video | Channel | Views | Channel avg | Multiple | Format |
|-------|---------|-------|-------------|----------|--------|
| ... | ... | ... | ... | 4.2x | ... |

##### Adaptations
1. **[title idea]** from [format]. Angle: ... Budget: ...
2. ...
3. ...

Top pick: #N. Why: one line.
```

#### Example

Input: `local AI on Mac; channels: two hardware reviewers, one ML tutorial channel`

| Video | Channel | Views | Channel avg | Multiple | Format |
|-------|---------|-------|-------------|----------|--------|
| "I bought every M4 Mac to find the best one" | HardwareChannelA | 1.2M | 210K | 5.7x | Buy the full range, one task, one winner |
| "Llama runs on a Raspberry Pi. Here is how slow" | MLChannelB | 480K | 60K | 8.0x | Big model on the smallest box, show the pain |

##### Adaptations
1. **Every Mac RAM tier runs the same coding agent. One wins.** from "full range, one task". Angle: agent latency, not benchmarks. Budget: borrow the machines.
2. **Claude Code on an 8GB Mac with a local model** from "smallest box, show the pain". Angle: what breaks first. Budget: zero.
3. **One 128GB Mac vs five cheap Minis for a team of agents** from "full range, one task". Angle: cost per agent. Budget: rental.

Top pick: #2. Cheapest to film and the pain is the thumbnail.

CRITICAL: never present a guessed view count as measured. Mark estimates.

---

## SKILL `skills/youtube-packaging`
Source: https://github.com/ravsau/youtuber-skills/blob/main/skills/youtube-packaging/SKILL.md

---
name: youtube-packaging
description: "5 title + thumbnail pairs with paste-ready image prompts from a topic. Use before recording or when asked to package a video."
argument-hint: "[topic or rough title] [optional: niche, footage/assets, who is on camera, proven data]"
---

### YouTube Packaging

Input: a topic plus any available footage, assets, audience, and proven data.
Output: 5 title + thumbnail pairs, one image prompt per pair, and one recommended pick.
Use these skill-specific defaults for package output; apply broader style heuristics only when they fit the actual video.

#### Steps

1. State the viewer promise in one sentence. Note what the planned video can actually show.
2. Draft 5 concise, front-loaded titles. Use varied angles supported by the footage; numbers, fear, and curiosity are optional, never filler. Make one of the 5 fit the Galloway formula: subject + quantified result + timeframe + mechanism promise ("How Beluga Gained 4M Subs in 3 Months (Genius Strategy)").
3. Sketch distinct concepts for the same promise (for example, real proof, the workflow, or a consequence) before refining crops, colors, or text. Each thumbnail should add useful information; it may repeat a necessary name or unit.
4. Apply the truth, legibility, feed-context, and comprehension checks in [Visual checks and example](VISUAL-CHECKS.md). Truth and readable meaning are hard gates.
5. Compare passing pairs on appeal, clarity, distinctiveness, and brand fit. These are subjective editorial judgments, not CTR predictions. Recommend the strongest fit; explain the choice briefly.
6. Name the backup. Title and thumbnail are a critical component (MrBeast handbook): the pick ships, the runner-up is the swap if the first-day CTR disappoints. Upload up to 3 thumbnails to YouTube Test & Compare; it picks the winner on watch-time share, not clicks.

When metrics are available, do not diagnose packaging from a universal CTR cutoff. Read CTR alongside traffic source, impressions, audience, timing, and comparable channel history.

#### Title and thumbnail defaults

- Keep titles succinct and put the main promise early. 45–55 characters is a drafting preference, not a minimum; do not pad a clear title.
- Prefer plain words and active voice. Avoid "Nobody Tells You," "Ultimate Guide," and exclamation marks.
- Use at most 3 main visual elements. Text is optional; default to 4 words or fewer, with a little more allowed when it stays plainly readable.
- A face is optional. Choose a supplied, real photo only when the person's identity or expression helps; an object-led image can carry the story.
- During filming, capture useful real frames of the face, hardware, and result when available. For image prompts, specify subject/object, any exact text, background, framing, and the real asset to use. Never invent the creator's identity, footage, data, screenshots, benchmarks, or results. Conceptual illustrations and fictional people are allowed when clearly illustrative and not presented as captured evidence.

#### Output format

Use a table with title, character count, thumbnail concept, image text, truth/readability gate, and brief editorial notes. Then give the pick and one image prompt per pair. Never recommend a pair that fails a hard gate.

#### Changelog

- 2026-09-20: Added evidence, concept, comprehension, and feed-context gates; made style rules contextual and editorial scores explicitly subjective.
- 2026-09-21: Added the Galloway title formula slot, the backup pair rule, Test & Compare, and the vidIQ 2026 breakout medians as a checklist in VISUAL-CHECKS.md.

---

## SKILL `skills/youtube-retention`
Source: https://github.com/ravsau/youtuber-skills/blob/main/skills/youtube-retention/SKILL.md

---
name: youtube-retention
description: "Timestamped fix list from a retention curve. Use when a video loses viewers and you paste the curve or the drop points."
argument-hint: "[paste the retention curve points, or describe the video and its average view duration]"
---

### YouTube Retention

Input: retention curve points or a description of the video and its average view duration.
Data source: if `~/.youtube-skills/metrics/<VIDEO_ID>.json` exists (see `youtube-connect`), read `retention` and `curve` from it. Else ask the user to paste the curve points from Studio.
Output: the curve shape, the problem timestamps, one cutting pattern, and a fix list in priority order.

#### Steps

1. Name the curve shape. Cliff: most of the loss is in the first 30 seconds. Gradual: steady loss. Bump: a spike where viewers rewatch. Flat: holds all the way.
2. Compare the average retention with the benchmark table below and label it good, great, or a problem.
3. Audit the first 30 seconds: promise delivered by 0:05, no preamble, action started by 0:15, an interrupt at 0:25.
4. Mark each timestamp where the curve drops faster than the segments around it. Write what happens on screen there.
5. Pick one cutting pattern from the table below for the re-edit.
6. If the video runs past 8 minutes, place a payoff just after 8:00.

#### Benchmarks (average retention)

| Length | Good | Great | Problem |
|--------|------|-------|---------|
| Under 5 min | 50% | 60% | Under 40% |
| 5-15 min | 40% | 50% | Under 30% |
| 15-30 min | 30% | 40% | Under 25% |
| Over 30 min | 25% | 35% | Under 20% |
| Shorts | 70% | 90% | Under 50% |

#### Cutting patterns

| Pattern | Fits | Rule |
|---------|------|------|
| Progressive rhythm | Explainer | Fast cuts to 3:00, then slower with b-roll, then bursts after 8:00 |
| Contrast | Commentary | Calm 15-25 s cuts, a burst of 5-10 quick cuts every 2-3 min |
| Narrative loop | Challenge, story | Restate the premise every 2-3 min |
| Hybrid tempo | Tutorial | Cuts every 10-15 s while explaining, holds up to 40 s during examples |
| Anchor | Personal, documentary | Cut on emotional beats, hold through full statements |

#### Output format

```markdown
#### Retention: "[title]"
Shape: [cliff / gradual / bump / flat]. Average: [X]%, [good / great / problem] for [length].

##### Drops
1. [m:ss] what happens on screen, why viewers leave
2. ...

##### Pattern: [name]. Why: one line.

##### Fix list
1. First 30 seconds: [rewrite]
2. [m:ss]: [fix]
3. ...

##### Rewatch spike: [m:ss or none]. Clip it as a Short: [yes / no]

Hand the drops and the pattern to youtube-edit-list for the cut rows.
```

#### Example

Input: `9-minute video, "MLX vs GGUF on the Same Mac"; 28% average; loses 38% by 0:30, flat to 6:00, bump at 6:40, slow fade after`

Shape: cliff, then a bump. 28% is a problem for 5-15 min (under 30%). Drops: 0:00-0:30, the creator explains what MLX is before showing a number. Pattern: hybrid tempo, it is a tutorial. Fix list: 1. open on the two tok/s numbers side by side, then explain. 2. 6:40 has the rewatch spike where the quant setting flips, clip it as a Short. 3. Move the 7:30 summary to 8:10.

CRITICAL: Every fix names a timestamp and one on-screen change. A fix without a timestamp is not a fix.

---

## SKILL `skills/youtube-script`
Source: https://github.com/ravsau/youtuber-skills/blob/main/skills/youtube-script/SKILL.md

---
name: youtube-script
description: "Hook plus setup-tension-payoff script from a packaged title. Use when asked to script, open, or write the talking points for a video."
argument-hint: "[title] [key points or the number the video proves] [optional: target length]"
---

### YouTube Script

Input: a title, the key points, and if given, the target length in minutes.
Output: a timed script with a hook, one segment per key point, an end screen, and a b-roll list.

#### Steps

1. Write the hook in three parts. Target: who this is for and why now, in up to 3 sentences. Transformation: the one measurable outcome, 1 sentence. Stakes: one bold claim or question, 1 sentence.
2. Place a pattern interrupt at 0:25 (cut, zoom, graphic, or music change) and name it.
3. Split the key points into segments of 60-90 seconds. Each segment has a setup (10-15 s), a tension build (40-60 s), and a payoff (10-15 s).
4. End each payoff with the next segment's setup, so there is no gap.
5. Place re-engagement beats on the MrBeast minute map: the first spectacle at 3:00, the second at 6:00, then one every 3-5 minutes after. Each beat is a new constraint, a failure, a reveal, or a format change. Minutes 3-6 run fast scene changes; after 6:00 the back half needs its own payoff, not a summary.
6. Write the end screen: one next video and the exact line that points to it.

#### Rules

- The first 5 seconds show what the viewer gains or loses. No greeting, no channel intro.
- State the payoff of the title inside the first 30 seconds.
- Do not open with "today we will talk about". Show the result instead.
- Never say "this is complicated" or "bear with me" in the hook.
- Banned words: imagine, streamline, realm, game-changer, unlock, discover, skyrocket, revolutionize.
- Every segment ends with something the viewer did not have at its start.

#### Output format

```markdown
#### Script: "[title]"  ([N] min)

##### Hook (0:00-0:30)
Target: ...
Transformation: ...
Stakes: ...
Interrupt at 0:25: ...

##### Segment 1: [name] (0:30-2:00)
Setup: ...
Tension: ...
Payoff: ...

[one block per segment]

##### End screen
Next video: ...
Line: "..."

##### B-roll and overlays
- ...
```

#### Example

Input: `Claude Code Read My Rules and Ignored Them; points: the rule it skipped, why the file loads late, the one-line fix; 6 min`

Hook. Target: You wrote an AGENTS.md. You told the agent to never touch the tests folder. It touched the tests folder. Transformation: In six minutes you will see why the file loads late and the one line that makes it hold. Stakes: The file is not broken. Your order of operations is. Interrupt at 0:25: cut to the diff where the test file changes.

Segment 1, The skip (0:30-2:00). Setup: replay the exact prompt. Tension: watch the agent read the file, then edit tests anyway. Payoff: the log line shows the rule was loaded after the plan was made.

CRITICAL: Every segment payoff must be true on screen. If the video cannot show it, cut the segment.

---

## SKILL `skills/youtube-shorts`
Source: https://github.com/ravsau/youtuber-skills/blob/main/skills/youtube-shorts/SKILL.md

---
name: youtube-shorts
description: "Shorts, long-form, or both for a topic, with a small calendar. Use when deciding format or planning a week of uploads."
argument-hint: "[topic or video idea] [optional: channel goal, current subs, upload capacity per week]"
---

### YouTube Shorts

Input: a topic or video idea, plus the channel goal and weekly upload capacity if known.
Output: one format call with the reason, the slices to cut, and a one-week calendar.

#### Steps

1. State the viewer's job. A need with depth is long-form. A single tip or a reaction is a Short.
2. Score the topic on the trade-off table below. Pick the column that wins on the channel's current goal.
3. If long-form, list 3-6 moments that stand alone as Shorts.
4. If Shorts only, set the length and the first-second hook. Write the hook in reverse (Jenny Hoyos): open on the payoff, then show how you got there. The opening line must hold both a "but" and a "then"; rewrite until it does.
5. Fill the one-week calendar within the upload capacity.

#### Trade-off

| Factor | Shorts | Long-form |
|--------|--------|-----------|
| Role | Discovery | Revenue and authority |
| Audience | Cold, browsing | Warm, subscribed |
| Retention target | Loops above 100% | Above half at midpoint |
| Evergreen value | Low | High |
| Production | Low effort, high volume | High effort, fewer uploads |

#### Rules

- Shorts: new niche, topic test before a long video, best moment of a long video, a tip under 60 seconds.
- Long-form: needs depth, needs ad revenue, builds authority, needs watch hours.
- Both is the default when capacity allows. Long-form first, then cut the Shorts from it.
- A Short opens on the payoff in the first second. No greeting, no context.
- Use a hashtag in the description when its topic page would help the viewer. Otherwise skip it.
- Swipe-away in the first 2 seconds is the filter. Target 90%+ retention; under 70% means the hook, not the topic, failed.
- Any vertical or square upload of 3 minutes or less is a Short by YouTube's rule. Cut to 2:59 or shoot horizontal if you want long-form treatment.

#### Output format

```markdown
#### Format: [topic]

Call: [Shorts | Long-form | Both]. Why: one line.
Long-form: [length] min, evergreen [high | medium | low]
Shorts to cut: 1. ... 2. ... 3. ...
Short spec: [length]s, hook "[first line]", [optional topic hashtag]

| Day | Format | Angle |
|-----|--------|-------|
| Mon | Long-form | ... |
| Wed | Short | ... |
```

#### Example

Input: `MLX vs GGUF on the same Mac, which format is faster; goal: subscribers; capacity 1 long + 3 Shorts a week`

Call: Both. Why: the benchmark needs the full run, and the single number is a Short.
Long-form: 9 min, evergreen high
Shorts to cut: 1. the final tok/s number side by side 2. the one setting that changed the result
Short spec: 30s, hook "Same Mac, same model, but one file format ran 2x faster, then I found the one setting behind it", hashtags #mlx #gguf #localai

| Day | Format | Angle |
|-----|--------|-------|
| Mon | Long-form | MLX vs GGUF, full benchmark |
| Tue | Short | the final number |
| Thu | Short | the one setting |

CRITICAL: Never post a Short that promises a result the long-form video does not show.

---

## SKILL `skills/youtube-tags`
Source: https://github.com/ravsau/youtuber-skills/blob/main/skills/youtube-tags/SKILL.md

---
name: youtube-tags
description: "Decide what goes in the YouTube Studio Tags box (separate from description hashtags). Defaults to blank and adds only real misspellings or spelling variants within the 500-character limit."
argument-hint: "[title or topic] [optional: channel name, product/person names, existing tags to audit]"
---

### YouTube Tags

Input: video title or topic, plus any channel, person, or product names (or existing Studio tags to audit). Output: `leave blank` or a paste-ready comma list for the YouTube Studio Tags box, with the API character count.

Based on the [tag research](../../RESEARCH.md#youtube-tags) (YouTube Help, Creator Insider, 24 popular videos across 8 channels).

#### Steps

1. Check every channel, person, brand, or technical term in the video: do viewers commonly misspell it or write it another way?
2. If not, return `leave blank` and stop.
3. If yes, list only those real misspellings or spelling variants (and the canonical name only if it helps disambiguate). Check total length against YouTube's 500-character limit, counting commas and quotes around multi-word tags.
4. If auditing existing tags, cut generic filler, hashtags, and unrelated keywords; keep only useful spelling variants or clear the box.

#### Rules

- Default is blank. YouTube states tags play a minimal role in discovery unless content is commonly misspelled.
- Studio Tags only. Never put `#hashtags` here — topic hashtags belong in the description.
- No padding to hit a count. Zero tags is normal (MrBeast and 3Blue1Brown use 0; sampled median was 4).
- No ordering tricks. Evidence shows no ranking gain from tag order; put the main variant first for readability only.
- 60 seconds max. Put the rest of your time into title, thumbnail, and description.

#### Template

```text
Studio tags: [leave blank | tag1, tag2, ...]
API length: [n]/500 chars
Why: [one line]
```

#### Examples

Input: `"Why 16GB VRAM Is Not Enough for Local LLMs"`

```text
Studio tags: leave blank
API length: 0/500 chars
Why: No commonly misspelled names or terms; title and description cover the topic.
```

Input: `"How Ali Abdaal Runs His Studio"; channel name often misspelled "Ali abdal"`

```text
Studio tags: Ali abdal, Ali Abdaal
API length: 24/500 chars
Why: Covers the common spelling variant viewers type in search.
```

---

## SKILL `skills/youtube-virality-gate`
Source: https://github.com/ravsau/youtuber-skills/blob/main/skills/youtube-virality-gate/SKILL.md

---
name: youtube-virality-gate
description: "8-gate pre-publish check with a SHIP, FIX, or KILL verdict. Use before uploading or when asked if a video is ready."
argument-hint: "[title + thumbnail description + first 30 seconds, or a link to the script]"
---

### YouTube Virality Gate

Input: the title, the thumbnail description, the first 30 seconds, and the video length.
Output: 8 gate results, a verdict, and the fix list in priority order.

#### Steps

1. Read the packaging and the opening. Ask for any missing piece before scoring.
2. Score each gate PASS or FAIL. Write the fix on every FAIL as a command.
3. Count passes and give the verdict: 8 = SHIP, 6-7 = FIX, 5 or fewer = KILL.

#### Gates

| # | Gate | Passes when | Fails like |
|---|------|-------------|------------|
| 1 | Title trigger | The title opens a gap, promises a gain, or warns of a loss | "How to Set Up a Local Model" |
| 2 | Thumbnail adds | The thumbnail shows something the title does not say | Thumbnail text repeats the title |
| 3 | First 5 seconds | The viewer sees the gain or loss before any greeting | "Hey everyone, welcome back" |
| 4 | Promise kept | The video delivers exactly what the title claims | Title says "tested", video only explains |
| 5 | Retention shape | A payoff lands every 60-90 seconds and stakes rise | A 4-minute setup section with no result |
| 6 | Only you | A viewer could not get this from 50 other channels | Generic tool overview with no numbers |
| 7 | Format proven | The format has an outlier in this or an adjacent niche | Untested format, no reference |
| 8 | Creator wants it | The creator would watch it and is proud of it | "I need to upload something" |

#### Rules

- One fix per failed gate, written as a command with the exact change.
- Do not soften a KILL. A low ceiling costs more than a skipped upload.
- Shorts use gates 1-4 and 6 only. Shorts verdict: 5 = SHIP, 4 = FIX, 3 or fewer = KILL.
- Batch check: if this video shares a template, voice, or structure with 3+ recent uploads, name the human addition (own test, own numbers, own footage). YouTube's July 2025 inauthentic content policy demonetizes templated mass uploads with no added value. A blank answer is a FIX.

#### Output format

```markdown
#### Gate: "[title]"

| # | Gate | Result | Fix |
|---|------|--------|-----|
| 1 | Title trigger | PASS | |
| 2 | Thumbnail adds | FAIL | Replace the title text with the failing memory bar |

Verdict: FIX (6/8)
Do first: ...
```

#### Example

Input: `title "Running 9 Agents on a Mac Studio", thumbnail: Mac Studio with the text "9 agents", opens on the frozen terminal, 11 minutes`

| # | Gate | Result | Fix |
|---|------|--------|-----|
| 1 | Title trigger | FAIL | Add the outcome: "I Ran 9 Agents on One Mac. It Broke at 7" |
| 2 | Thumbnail adds | FAIL | Drop "9 agents". Show the red memory bar and the wince |
| 3 | First 5 seconds | PASS | |
| 4 | Promise kept | PASS | |
| 5 | Retention shape | PASS | |
| 6 | Only you | PASS | |
| 7 | Format proven | PASS | |
| 8 | Creator wants it | PASS | |

Verdict: FIX (6/8)
Do first: the title. It moves the ceiling more than the thumbnail.

CRITICAL: a verdict without a fix line for every FAIL is incomplete.
