<!--
ELI5: A diary for this folder. Each entry says what changed, what was assumed, and
what went wrong, so the next person (or agent) does not have to guess.
-->

# Newsletter Feed dev log

## 2026-12-01: Step 1 of Issue #61 (feed list + RSS instructions)

- Draft PR #60 (three options, Gmail-based instructions) was closed without merging. Curtis
  approved the plan in Issue #61: RSS-first, weekly email folded into the Sunday job-openings
  scheduled task, coding agents and research ranked highest.
- Added `feeds.opml` with 15 feeds. Every feed was fetched on 2026-12-01 and returned valid RSS
  with posts from late November 2026, except the xAI community feed (newest item Sep 28, 2026,
  so it may be stale).
- No official RSS exists for Anthropic, Cursor's blog, or xAI, so those use the community feeds
  in the Olshansk/rss-feeds GitHub project. Cursor's changelog does have an official feed.
- Decision by Claude (Curtis asked it to pick): the five Substacks are Latent Space, Interconnects,
  Import AI, Ahead of AI, and One Useful Thing. They were picked as well-known AI newsletters that
  fit his topics, not from a subscriber ranking (none was checked).
- The Substack feeds, Kilo and OpenAI returned 403 to a plain Python request but loaded with curl;
  the instructions mention using a browser-like user agent.
- Curtis then added an **AI economics** topic (investment, jobs, IPOs, economic data, countries
  outside the US, especially developing nations) and genuinely novel AI products, and allowed up to
  10 extra sources. Added Exponential View, Noahpinion, ChinaTalk, Ben's Bites, and Rest of World
  (a news site, not a Substack, picked because it covers tech in developing countries). 20 feeds
  total, all loading on 2026-12-01. SemiAnalysis was checked but skipped: its public feed's newest
  post was from Sep 2025.
- Rewrote `AGENT-INSTRUCTIONS.md` for RSS and removed the Gmail filter steps. Removed the draft
  plan file (`.cursor/plans/`) because the plan now lives in the Issue.
