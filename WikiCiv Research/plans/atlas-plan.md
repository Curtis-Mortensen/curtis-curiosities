# Plan: the atlas of practical knowledge (30M tokens)

> Approved 2026-12-24 with 30M **new** tokens, on top of the 9.8M already used. No review stop. This plan changes as we learn: see "What changed along the way" at the end.

## The goal

The last run asked "what do the books say about 21 questions?" This run asks a bigger question first:

**For every subject a rebuilding community needs, where is the most practical knowledge, how much is there, and what would it cost to finish the job?**

The main product is an **atlas**, not more cards. Each of about 400 topics gets one row:

| Column | Example (invented, to show the shape) |
|---|---|
| Topic and place in Curtis's tree | Agriculture > saving seed > drying |
| Best places to look, ranked | FAO manuals, then seed bank guides, then papers |
| How much exists, and how much is likely useful | 2,400 documents, 150 to 400 useful |
| What kind | 40% instructions, 35% data, 25% tests |
| Can we open it, copy it, read it? | Mostly open, English and Spanish, 1 in 5 is a scan |
| Tokens to list, to summarize, to finish | 0.1M, 1M, 4M |
| How sure we are | Low, medium or high, and why |

No budget can read it all. Five broad searches alone matched 387,537 works. Reading each once at our measured cost would take about 12 billion tokens. So we **count with scripts, sample with AI, and read deeply only where it teaches us something.**

## What the last run really showed

I said 1,941 papers gave few practical facts. **That was too strong.** The numbers:

- We screened titles and summaries, not whole papers. **505 of 1,941 looked useful. We read only 31 of those.** Just 130 were marked as having text a script could open.
- Papers we did read, including ones found by web search, gave as many facts as WHO manuals. Fewer made it onto a card.
- Papers gave the **most test methods**, which matters more now that testing is a goal.

| Source | Documents tried | Facts each | Facts each that reached a card | Test methods each |
|---|---|---|---|---|
| Old public-domain books | 23 | 13.2 | 10.5 | 0.8 |
| FAO | 58 | 10.2 | 6.9 | 0.8 |
| WHO | 54 | 9.4 | 6.2 | 0.3 |
| Journal papers | 35 | 9.4 | 3.4 | 1.1 |
| US energy and NASA reports | 25 | 4.7 | 2.8 | 0.3 |

This is not a fair race. Papers were mostly used on the science-heavy questions, and most of the handbooks were read later with better instructions. My working guess is that **handbooks are best for steps, papers for tests, and databases for numbers**. Stage 2 tests that properly.

## Stages

| Stage | What happens | Tokens |
|---|---|---|
| 1. Tools and topic tree | Repair the tools, list about 450 topics | 0.7M |
| 2. First probes | Deep looks that test our assumptions | 2.5M |
| 3. Source atlas | Grow 92 sources to about 400 and profile each | 3.5M |
| 4. Count and sample | Scripts count everything, AI judges samples and contents pages | 10.0M |
| 5. Second probes | About 28 deep looks, chosen from the map | 7.0M |
| 6. Follow the evidence | Kept open on purpose | 3.5M |
| 7. Finish the atlas | Topic pages, cost map, next plan | 1.8M |
| Reserve | Failures and re-checks | 1.0M |
| **Total** | | **30.0M** |

The sections below give the first draft's figures, made for 20M. The table above replaces them.

### 1. Tools and topic tree (0.7M)
- Fix known faults: mixed-up two-column PDFs, and one budget limit per stage so no stage can eat another's share.
- Start from Curtis's eight branches: buildings, transport, livestock, agriculture, tools, power, organization, health.
- Then hunt for what we forgot. Compare the tree with library classifications, FAO's farming vocabulary, and the category lists of Appropedia and WikiCiv.
- Label each topic by what it needs: **data, instructions, tests, or history**. Add "what must I have first?" links, which become the tech tree.

**You get:** the topic tree as a file and a graph. A quick look from you here is useful, but the run does not have to wait.

### 2. First probes (2.0M)
Eight probes at about 0.25M each. Each one tries to **prove an assumption wrong**. They come early because they decide how everything later is sampled.

| Probe | The assumption being tested | Subject |
|---|---|---|
| 1. Fair race | Handbooks beat papers. Same questions, same instructions, equal numbers of each | Material composition |
| 2. Fair race | The same, for farming | Crop variety trials |
| 3. Numbers without AI | Scripts can load whole tables for almost no tokens | Food nutrients, crop needs, metal weights |
| 4. Can we trust the checkers? | The double check catches most errors. We plant 60 false facts and count how many slip through | All subjects |
| 5. Old books | Old books are safe to use. Compare each with a modern source | Wound care, canning, boilers |
| 6. Other languages | English is enough. Read Portuguese, Spanish, French, Russian and Chinese sources | Beans, small farm machines |
| 7. Pictures | Text is enough. Find out what is lost when the knowledge is in drawings | Timber joints, wagon wheels |
| 8. Tests | We can find out how often a cheap field test is wrong | Seed dryness, soil, water |

### 3. Source atlas (3.0M)
- Find sources by country, language and type: farm advice services, army manuals, trade school books, standards, seed banks, museums, craft guilds, patents, and other people's offline libraries.
- Profile each one: what it holds, how big, how to get it, licence, language, and whether a script can fetch it.
- Open each source and check it. Mark the ones we could not open. The first list had many unchecked entries.

### 4. Count and sample (5.5M)
This is the heart of the run.

- **Count (almost free).** Scripts ask each catalog how much it holds on each topic, and collect up to a million titles.
- **Sample (about 2.7M).** Haiku judges about 10,000 **randomly picked** records, not just the top search results. That lets us estimate how many useful ones exist, with a range. A second check on some of them measures how often Haiku is wrong.
- **Read contents pages (about 2.8M).** For about 900 handbooks, read only the table of contents and sample pages. A large manual can be mapped to topics for about 3,000 tokens instead of 32,000. This also covers old books, which have no summary to screen.

### 5. Second probes (3.5M)
Fourteen probes, chosen from the map. Likely ones:

- **Empty branches:** working horses, starting a poultry flock, building on poor ground, earthquake-safe earth walls, wagons and wheels, bicycle repair.
- **Organization:** group size, choosing and replacing leaders, record keeping. These use historical cases, including failures, rather than one answer.
- **Electronics and power:** is electricity worth it for 1,000 people? Motor and battery salvage.
- **Repeat test:** make one card twice from scratch and see how different the two are.

Each probe produces four things: an **answer card**, a **fork** for the decision tree, a **test sheet**, and a one-page **probe report** saying what we assumed, what we found, what it cost, and what to change.

### 6. Follow the evidence (3.0M)
Not planned in detail, because the point is to learn first. If papers win the fair race, it goes to papers. If drawings turn out vital, it goes to reading images. If a language is a gold mine, it goes there.

### 7. Finish the atlas (1.3M)
- One page per subject: the best sources, what they cover, what is missing.
- A **cost map**: tokens to list, summarize and finish each subject, with low and high figures.
- A shopping list of works to download, buy or ask permission for.
- A ranked plan for the next run.

## What you would have at the end

| | Now | After |
|---|---|---|
| Sources profiled | 92, many unchecked | About 400, each opened or marked as closed |
| Topics mapped | 21 questions | About 400 topics |
| Records judged | 1,941, from top results | About 12,000, mostly random samples |
| Handbooks mapped by contents | 0 | About 900 |
| Answer cards | 21 | About 40 |
| Test sheets | 0 | About 20 |
| Cost to finish each subject | Unknown | Estimated, with a range |

## Rules for spending
1. Scripts do anything that does not need judgement.
2. Every estimate says how it was made and how sure we are.
3. If a stage gives little new, stop it early and move the tokens to stage 6.
4. The double Haiku check stays on every fact, and the larger model reads every card.
5. A result that proves us wrong is written down as clearly as one that proves us right.

## How the token figures were made
From the last run's ledger: judging a title and summary cost 270 tokens, reading and double-checking one document 32,000, writing and checking a card 37,000, one web search about 22,000. A probe is about 5 documents plus a card and extras. The contents page cost (3,000) and source profile cost (about 6,000) are **guesses**, and stages 3 and 4 start with a small batch to measure them.

Haiku's work on the last run took about 1¼ hours for 9.8M tokens. At that pace, 20M is about 2½ hours of running, plus building and review time, and any waiting for plan limits. The larger model's own tokens are not in these figures.

## Risks
- **Locked libraries.** We could not open Internet Archive's full books last time. It lists about 54 million texts, so this may be the biggest single gap.
- **Usefulness is a judgement.** Haiku agreed with a stronger model on 75% of labels in an earlier test. The atlas will be a good map, not an exact one.
- **Unlisted knowledge.** Craft skill and local trial records are often in no catalog. The atlas can mark those holes but not fill them.
- **Copyright.** The atlas can describe and link to protected works. It cannot copy them.
- **No human expert** has checked any of it yet.

## What changed along the way

- **Before starting:** raised from 20M to 30M and the review stop removed, at Curtis's request. Every website was allowed, which opened the Internet Archive's full books, Appropedia, Energypedia, Hesperian, MSF and USDA. HathiTrust's page viewer, OSHA, Gallica, the Biodiversity Heritage Library and a few others still refuse scripts.
- **Topic tree:** 682 topics instead of 400, 20 of them marked as repeats. The helpers missed growing grain and the history of recovery, so the supervising model added 50 topics by hand.
- **Checker probe:** the second Haiku caught 87 of 95 planted errors (92%). It was weakest where a condition or warning had been dropped: 15 of 18. The checker is now told to look for words like only, unless and do not. It also turned down 11 of 105 true facts, mostly because the quote really was too short.
- **Handbooks beat catalogs for cost.** Reading a contents page and one middle page costs about 3,300 tokens a book. Tokens saved elsewhere go here first.
- **Wikipedia** limits searches, so articles come from its free bulk download instead. No limits and no tokens.
- **Pages:** Curtis added 5M Sonnet tokens for pages made only of extracts. Sonnet picks paragraph numbers and a script copies the text, so nothing on a page is written by an AI except headings.

## How it ended (25 December 2026)

- **Spent:** about 29.8M of the 30M Haiku tokens, and 4.9M of the 5M Sonnet tokens for pages.
- **Built:** 662 topics, 408 libraries, 26,892 works judged, 1,963 books mapped (885 practical), 1,281 more matched by title, 26 test cards with about 3,000 checked facts, and 87 extract pages.
- **A chosen shelf beats automatic searching.** This was not in the plan. Two tests got the wrong books (car manuals for a wagon wheel), so the supervisor chose a shelf by hand and ran them again. The wheel test went from 9 top-rated facts out of 12 documents to 17 out of 5.
- **Handbooks do not always win.** They won clearly for canning, earth walls and building checks. Papers won for trials, tests, medicines and iron. The plan's guess that handbooks are simply better was wrong.
- **Running a question twice gave the same ranking of sources**, so one run per question is enough.
- **Titles of old bulletins hide their subject.** 1,259 were opened by script to read the real title.
- **Dropped:** the test that loads whole number tables without AI, and a separate test of what is lost without pictures. The money went to mapping more books. The count of books that lean on drawings (239 of 885) answers part of the second one.
- **Promise not fully kept:** rule 4 said the larger model reads every card. It read the test cards for missing dangers, some only in part, and did not check every line. Their headers say so.
- **Next:** see the ranked list in `atlas/README.md`.

