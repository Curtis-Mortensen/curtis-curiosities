<!--
ELI5: This file is a DRAFT plan. It explains three ways to turn email newsletters
(like Substack AI news) into a calm, curated "feed" that an AI agent reads for you
and boils down to highlights. Nothing here is approved yet. If the human likes one
option, it gets copied into master-plan.md. It lives next to AGENT-INSTRUCTIONS.md,
which is the "how an agent actually does it" half.
-->

# Newsletter Feed: draft plan

Status: **draft, not approved.** Date: 2026-12-01.

## Goal

Get better AI news from newsletters, keep it out of the main inbox, and have an
agent hand back highlights instead of a pile of emails. Think "social media feed,
but made only of sources I chose."

## What was checked (and what was not)

- **Substack feeds:** every Substack publication has a public RSS feed at
  `<publication>/feed`, including custom domains. Free posts come through; paid
  posts show only a preview unless you use your personal private feed link, which
  works like a password and must never be committed to this repo. (Web sources, Dec 2026.)
- **Kilo Code's blog:** it is a Substack. `https://blog.kilo.ai/feed` is a valid
  RSS 2.0 feed and its newest items carry the full article text, not just a
  teaser. (Fetched 2026-12-01.)
- **Email:** Substack normally emails the whole post for free posts and for posts
  you pay for. Some writers send only a teaser. This was not re-checked per publication.
- **What Claude can reach:** public web pages and feeds, yes. Signing into
  Substack, no (there is no Substack connector). Gmail, yes through the connector,
  but only to read and label mail. The connector cannot create Gmail filters or
  press unsubscribe.

## Option A: Stay in Gmail, add a label, agent writes the digest

- A Gmail filter sends chosen newsletters to a label (for example `Newsletters/AI`)
  and skips the inbox. You make the filter by hand once.
- A scheduled agent reads that label and writes the highlights.
- Setup: about 15 minutes. Steps are in `AGENT-INSTRUCTIONS.md`.
- Good: works today, full text arrives by email, no new accounts.
- Not so good: newsletters still live in Gmail, which is the thing you wanted to move away from.

## Option B: RSS first, out of Gmail

- A small list of feed URLs (`feeds.txt`) is the source of truth. The agent fetches
  the feeds and summarizes what is new.
- Newsletters with no feed can be bridged with an email-to-feed service, or left
  out. (A bridge is a third party that sees the mail; not vetted here.)
- Good: nothing touches Gmail, full text for free posts, easy to add or drop a source.
- Not so good: paid posts need the private feed link, some newsletters have no feed,
  and the agent has to be able to reach the web (works in Claude chat, not from this sandbox's shell).

## Option C: Hybrid "feed page" (A + B together)

- Sources come from both: feeds where they exist, the Gmail label for the rest.
- The agent merges them, removes repeats of the same story, ranks by your interests,
  and publishes one page per day or week with: top 5 with a one-line "why this matters",
  everything else as single lines, and a link to each original.
- A small `interests.md` and a "skipped / liked" note let it learn what you want.
- Good: closest to a real feed.
- Not so good: most moving parts; worth it only if A or B proves useful first.

## Recommendation

Start with **A today** (it is only a filter), add **Kilo's feed from B** as the first
feed to prove the RSS path, then decide on C after a week of digests. This keeps the
first step tiny, which fits the repo's barebones rule.

## Open questions for the human

1. Digest cadence: daily, or weekly?
2. Delivery: in a Claude chat, as a published page, or emailed to yourself?
3. Which topics and which sources count as "AI news" for you?
4. Any paid newsletters in the mix (affects whether private feed links are needed)?
5. Do you want to leave Gmail for this entirely (B or C), or is a quiet label enough (A)?

## Steps if approved (Option A first)

1. Human creates the label and the Gmail filter (`AGENT-INSTRUCTIONS.md`, section 1).
2. Agent runs one manual digest and the human checks the result.
3. If good, schedule it.
4. Record the decision in `dev-decisions.md` and log it in `dev-log.md`.
