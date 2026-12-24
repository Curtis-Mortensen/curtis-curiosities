# Claude Code for research indexing (checked 2026-12-24)
V = read on the cited page today; P = partly; U = unverified. C = https://code.claude.com/docs/en

**Time-sensitive (V):** Holiday promo, Dec 21 11am PT to Jan 3 4pm PT: usage counts half against 5-hour and weekly limits (Pro/Max/Ultra/Team, accounts made before Dec 21; not API or usage credits). Eligible plans also get a one-time limit reset that must be used by **Dec 24 11:59pm PT** (Settings > Usage). https://support.claude.com/en/articles/19096155-holiday-2026-usage-promotion

| Feature | How it saves (or costs) | URL | |
|---|---|---|---|
| Limits | 5-hour + weekly, shared with claude.ai; verified Ultra weekly only; Max/Ultra have separate Fable weekly limit. Per-model weights not published there | https://support.claude.com/en/articles/11145838-use-claude-code-with-your-pro-max-or-ultra-plan | V |
| Usage credits | Metered overage past limits. An `ANTHROPIC_API_KEY` in env silently switches to API billing | same; C/costs | V |
| Subagents | Verbose searching stays out of main context; set `model: haiku`, `effort`, `maxTurns`, limited tools. `CLAUDE_CODE_SUBAGENT_MODEL` plus `_FORCE=1` forces all. Built-in Explore runs Opus on subscriptions unless overridden | C/sub-agents | V |
| Workflows | Scripted fan-out; results stay in script variables; resumable; pauses at usage limit (interactive). Caps: 16 concurrent, 1,000 per run. Warns past 25 agents/1.5M tokens. Set size `small`, pilot on a slice. `/deep-research` built in. Pro: enable in /config | C/workflows | V |
| Agent teams | Experimental; about 7x tokens in plan mode. Avoid | C/agent-teams, C/costs | V (via costs) |
| Headless `claude -p` | Script batches; `--output-format json` gives cost; `--json-schema` for compact records. `--bare` needs an API key (no subscription login). Workflows don't wait out limits in -p | C/headless | V |
| Hooks / scripts | Filter output before Claude reads it. Doing fetch, dedupe, ranking in plain Python costs no tokens | C/costs, C/hooks-guide | V |
| Skills | Body loads on use; bundled scripts execute without loading; `model`, `effort`, `context: fork`. Keep CLAUDE.md under 200 lines | C/skills | V |
| Plugins/marketplaces | `/plugin`; official `claude-plugins-official`; third-party ones unreviewed | C/plugins/anthropic-marketplaces | V |
| MCP | Tool definitions deferred by default; CLI/API scripts cheaper still; disable unused | C/mcp, C/costs | V (via costs) |
| Cloud sessions | Runs with laptop closed; same plan limits, no VM charge; GitHub repos. Network limited by default: allow research API domains | C/claude-code-on-the-web | V |
| Scheduled tasks (routines) | Research preview; cron-like, API or GitHub triggers; draws plan usage; rejected at limit unless credits on. 100 scheduled runs/hour | C/routines | V |
| Prompt caching | Automatic. TTL: main 1h on subscription, subagents 5 min (`subagentPromptCacheTtl`). Don't switch model mid-session | C/prompt-caching | V |
| /usage | Plan bars; attribution by subagent/skill/MCP | C/costs | V |
| /cost | Not confirmed as separate command | C/commands | U |
| /clear, /compact | /clear is free; compaction is itself a large request | C/costs | V |

## API prices, $/MTok (V) https://platform.claude.com/docs/en/about-claude/pricing
| Model | In | Out | Cache read | Batch in/out |
|---|---|---|---|---|
| Fable 5.2 | 8 | 40 | 0.20 | 4/20 |
| Opus 5.6 | 4 | 20 | 0.20 | 2/10 |
| Sonnet 5.6 | 2 | 10 | 0.10 | 1/5 |
| Haiku 5.5, prompt ≤100k | 0.10 | 0.50 | 0.01 | 0.05/0.25 |
| Haiku 5.5, >100k | 0.50 | 2.50 | 0.05 | 0.25/1.25 |

Web search $10/1,000; web fetch free beyond tokens. Batch (50% off) is API only, billed separately from the subscription. Keep Haiku prompts under 100k.

## Third-party research tools
- **OpenAlex** plugin/MCP by OurResearch, listed "Verified" (identity only): 250M+ works; free account, $1/day API budget free. https://claude.com/marketplace/plugins/openalex (V, listing)
- openalex-research-mcp (community): https://github.com/oksure/openalex-research-mcp (U)
- semantic-scholar-mcp (community): https://pypi.org/project/semantic-scholar-mcp/0.3.1/ (U)

For bulk indexing, calling these APIs from a script is likely cheaper than MCP (inference).
