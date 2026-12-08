<!--
ELI5: The front door of the Newsletter-Feed folder. It says what the project is and
points to the real files: the feed list, the agent instructions, and the dev log.
-->

# Newsletter Feed

A weekly AI-news roundup built from RSS feeds instead of a crowded inbox. Every Sunday a
Claude scheduled task reads the feeds, picks the best posts (coding agents, research, and AI economics
around the world), and puts them in one email alongside job openings and a recap of the week.

**Plan:** GitHub Issue #61. **Status:** step 1 (feed list and instructions).

| File | What it is |
|---|---|
| [feeds.opml](feeds.opml) | The list of feeds. Import it into any RSS reader app (NetNewsWire, Feedly, Inoreader) to read them yourself. |
| [AGENT-INSTRUCTIONS.md](AGENT-INSTRUCTIONS.md) | What the agent does each week to write the AI-news section. |
| [dev-log.md](dev-log.md) | What was done and which assumptions were made. |

## Reading the feeds yourself

Download `feeds.opml`, then in your reader app look for "Import OPML" (often under Settings
or File). Every feed in the list shows up, already split into Companies and Substacks.
