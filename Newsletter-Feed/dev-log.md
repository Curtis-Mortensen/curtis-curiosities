<!--
ELI5: A diary for this folder. Each entry says what changed, what was assumed, and
what went wrong, so the next person (or agent) does not have to guess.
-->

# Newsletter Feed dev log

## 2026-12-01: Draft plan and agent instructions

- Added a draft plan with three options (Gmail label, RSS-first, hybrid) and the agent instructions for Option A.
- Checked `https://blog.kilo.ai/feed` on 2026-12-01: valid RSS 2.0, newest items include full text. Only the first part of the feed was read (it is large), so older items are unchecked.
- Substack's public feed behavior (free posts full, paid posts preview-only without a private link) comes from web sources, not from testing a paid feed.
- Assumption: Substack emails carry the full post for free posts. Not verified per publication.
- Assumption: the sender address `kilocode@substack.com` is a guess based on the Kilo sender the human mentioned; the human should confirm the real sender before saving the filter.
- Gmail's `label:` search syntax for nested labels (dashes in place of spaces and slashes) is from the Gmail connector's documented behavior and not yet tried against this account.
- No `master-plan.md` or `dev-decisions.md` exists for this folder yet; the plan stays a draft until the human approves an option.
- A "plan then PR" skill was not found in the available skills; the plan stage followed `AGENTS.md` (draft in `.cursor/plans/`), and the PR is the review step.
