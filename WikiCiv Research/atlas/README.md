# The atlas: where rebuilding knowledge is, and what it costs to collect

This is a map, not a manual. It covers **662 topics in 8 branches** and answers three questions for each one: which works exist, which look useful, and how many AI tokens it would take to turn them into something a community can use. AI did the judging. No human expert has checked it.

**New: the [world map](world/README.md)** covers regional colleges, theses, reports and farm-advice offices in 40 languages, and the [crop tables](crops/README.md) show what grows where.

## The five things we learned

1. **A shelf chosen on purpose beats an automatic search.** When a script picked the sources for "build a wagon wheel", 12 documents gave 9 top-rated facts, and the two old books it chose were about cars. Five books picked by the larger AI model gave 17. For growing wheat, 12 automatic documents gave 28 and six chosen books gave 18, about a third more per document. That is only two tests, but the cards are clearly better too: compare [wheel 28](../index/cards/28-wagon-wheel.md) with [wheel 46](../index/cards/46-wagon-wheel-chosen-shelf.md).
2. **No single kind of source wins everywhere.** Handbooks won for canning, earth walls and building checks. Papers won for crop trials, test methods, medicines and smelting iron. Hobby and appropriate-technology wikis were the best source for generators and wagon parts. Good cards mix them.
3. **The method gives the same answer twice.** We ran the canning question again from scratch. The ranking of sources was the same (top-rated facts 37, 13, 3 the first time and 40, 17, 3 the second).
4. **The double check works, but forgets warnings.** The second AI caught 87 of 95 errors we planted. It was weaker when a warning had been dropped (15 of 18). Whole dangers also go missing when no source mentions them. The well-digging card never said not to climb down after someone who has collapsed. A larger model has now added such warnings to the test cards, clearly labelled.

   Worst of all, one wrong line got past both checks. A canning card gave a boiling-water time for green beans. The book meant a pressure canner, and following the card could have caused fatal botulism. The time was quoted correctly, but the method had been added by the AI. It is corrected now. Similar mistakes may remain, so **check every dangerous number in its source.**
5. **Pictures matter.** 239 of the 885 practical handbooks lean on their drawings. Text alone loses the shape of a joint, a knot or a harness.

## What each branch looks like

"Rich" means 6 or more practical handbooks mapped, "fair" 2 to 5, "thin" 0 or 1. Useful works are an estimate from small random samples, and a work can be counted more than once.

| Branch | Topics | Rich / fair / thin | Works found | Likely useful | Tokens for one good card per topic |
|---|---|---|---|---|---|
| [Buildings](branches/buildings.md) | 66 | 24 / 27 / 15 | 0.6M | 23k | 24M |
| [Transport](branches/transport.md) | 45 | 6 / 13 / 26 | 0.1M | 4k | 16M |
| [Livestock](branches/livestock.md) | 68 | 25 / 24 / 19 | 0.7M | 25k | 24M |
| [Agriculture](branches/agriculture.md) | 105 | 25 / 46 / 34 | 1.9M | 61k | 37M |
| [Tools and materials](branches/tools-and-materials.md) | 112 | 21 / 40 / 51 | 0.6M | 14k | 40M |
| [Power and electricity](branches/power-and-electricity.md) | 70 | 6 / 29 / 35 | 0.9M | 19k | 25M |
| [Organization](branches/organization.md) | 98 | 4 / 23 / 71 | 2.3M | 32k | 35M |
| [Health](branches/health.md) | 98 | 19 / 28 / 51 | 2.4M | 54k | 35M |
| **All** | **662** | **130 / 230 / 302** | **about 9.6M** | **about 230k** | **about 240M** |

Reading every useful work would take about 7 billion tokens. Judging every title alone would take about 2.3 billion. Neither is worth doing. One good card per topic, from about ten documents, is the sensible target, and well-chosen shelves of five or six could bring it nearer 140M.

## Where to look first

| Library | Works that looked useful, top results / random dips | Good for |
|---|---|---|
| Internet Archive and Open Library | 27 to 30% / 15% | Old trade and farm handbooks, military and school manuals |
| OpenAlex (research papers) | 24% / 3% | Test methods and measured numbers. Search narrowly |
| WHO | 21% / 1% | Health and water |
| CGIAR's CGSpace | 16% / 1% | Farming in poor and dry places |
| ERIC | 15% / 6% | Trade-school course books |
| Project Gutenberg | 95 of the 153 books we mapped were practical | Clean text that is free to copy |
| Peace Corps manuals | 11 of the 12 we mapped were practical | Farming, water and building, written for beginners |

In the bean test, Portuguese and Spanish papers were as rich as English ones. Add those languages first. No Chinese paper could be opened then. In a later test 12 of 40 could.

## What to do next, in order

1. **Have experts check the 25 life cards** (48 to 72), most of all the medical ones. They are written, but reading them turned up unsafe advice that came straight from the books, and only a person who does the work can find the rest. A new card costs about 240,000 Haiku tokens in all.
2. **Read the best foreign works.** The [world map](world/README.md) lists 11,454 titles that look directly usable. The crop trials now feed [76 crop cards](../index/crop-cards.md). Next come animals, building and health.
3. **Save the local archives before they vanish.** Start with the 195 practical ones in [keepers.csv](world/keepers.csv).
4. **Fill the trades by title.** Blacksmith, wheelwright, harness, foundry and boat books exist, but the automatic search missed them. Fourteen such topics now have a [card from a hand-chosen shelf](../index/README.md), and these numbers were counted before that. 226 thin topics still have no promising title at all.
5. **Keep the pictures.** Save the page images for the 239 books that depend on drawings.
6. **Change the approach for Organization.** Handbooks are nearly absent (71 of 98 topics are thin). Papers gave the better results, together with case histories.
7. **Have people check.** One nurse, one builder and one farmer reading ten cards each would tell us more than another million tokens.

## Shopping list

- **Gingery's workshop books** (building a foundry, lathe and other machines from scrap). They are in copyright, and their bookstore has said it closes on 31 December 2026.
- Books in copyright that Internet Archive only lends, and FAO's own catalog, which refuses scripts. A person can open both in a browser.
- HathiTrust, the Biodiversity Heritage Library, Gallica and the US farm library also refuse scripts.

## Files

| File | What it holds |
|---|---|
| `world/` | Who knows what, by language and country, with colleges, archives and 43,389 useful titles |
| `crops/` | What grows where, planting dates and plant limits, from free public tables |
| `branches/` | One readable page per branch: every topic, its best books, and what it needs first |
| `cost-map.csv` | Every topic with its counts, estimates and costs |
| `topics.json` | The topic tree. 20 of the 682 entries are marked as repeats |
| `handbooks.csv` | 1,963 books mapped by their contents page: topics, quality, drawings, warnings |
| `series.csv` | 1,281 books and bulletins from famous series, matched to topics by title only |
| `records.csv` | 26,892 works judged from title and summary |
| `sources.csv` | 408 libraries and collections, with access and licence |
| `wikipedia.csv` | Wikipedia articles matched to topics |
| `counts.csv` | How many works each library says it has per topic |
| `probes/` | Results of the source races and the planted-error test |

## How far to trust it

- "Useful" is a small model's opinion, mostly from titles and summaries. It is good for comparing topics, not for exact counts.
- The random dips are small. The low and high figures in `cost-map.csv` show how wide the doubt is.
- "Thin" can mean that we searched badly, not that nothing exists. The wagon wheel is the proof.
- Top-rated facts were scored without showing the scorer where they came from, but still by an AI. Canning alone gives almost half of the handbooks' top scores, so do not add up the totals across questions.
