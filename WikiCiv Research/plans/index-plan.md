# Plan: an index of data and testing methods for restarting civilization (2026-12-24)

> First draft. Its token figures are superseded by `cost-benefit.md` and the report.

No index has been built.

## Recommendation
Do not try to index whole fields. Index **sources** first, then **answers to concrete questions**. Run it in Claude Code against a GitHub repo, with scripts doing the harvesting so that bulk records never pass through a model.

## Check before starting
- **WikiCiv is being filled by a bot.** 485 of its latest 500 edits and new pages (11-17 Dec) are by WikicivBot, drafting from what its edit notes call "index-10000". Ask on their Discord who runs it, what the list is, and what their AI policy is (none found on the wiki). Size: 943 articles, CC BY-SA 4.0. https://wikiciv.org
- **Gingery's bookstore closes 31 Dec 2026** (small-workshop machine-building books). https://gingerybookstore.com
- Other neighbors: Appropedia (25k articles), Village Earth AT Library (1,050+ books, paid), CD3WD, ALLFED, Survivor Library. None that was read links instructions, data and test methods with license information.

## What one entry records
Question it answers, domain, type (data / test method / instructions), tools needed, language, link and identifier, license, hazard level, who verified it.

## Domains and where to start
| Domain | Open, harvestable first | Harder |
|---|---|---|
| Farming | FAO AGRIS, Genesys, ISRIC WoSIS, CGSpace, Embrapa | US extension and experiment stations, China, India's KrishiKosh |
| Materials and manufacturing | NASA NTRS, OSTI, HathiTrust metadata, NIST | NIMS (bans mass download), ASM, MatWeb, CNKI, Wanfang |
| Medicine | WHO IRIS, PubMed/PMC, MSF guidelines (link only), public-domain military manuals | Current pharmacopoeias |
| Power and machines | Pre-1931 engineering books, patents | Current boiler codes |
| Electronics | Navy and Army training manuals, patents, Bitsavers | Not assessed in this draft |

Cross-cutting indexes: OpenAlex, OpenCitations, DataCite, re3data.

Example dataset: IAEA tropical soil-to-plant transfer factors, more than 7,000 records as CSV (the portal flags a validation problem). https://data.iaea.org/dataset/modaria

## Stages (original estimate)
1. Source catalog, 0.5-0.8M tokens
2. About 200 ranked questions, 0.1-0.2M
3. One pilot question end to end, 0.5-1M
4. Harvest scripts, 0.5-1.5M
5. Screening 25k-100k candidates, 9-35M
6. Script-built citation map, under 0.5M
7. Spot checks, about 0.5M

## Publishing on GitHub
Publish the source catalog, question list, filtered entries and harvest scripts, not whole databases. Add a list of openly licensed files to mirror offline, with sizes and checksums.

## Weaknesses
1. Citations measure academic attention, not usefulness.
2. Screening by title and abstract fails on old books.
3. The most valuable farm data may have no index.
4. Non-English coverage will be weak.
5. Key handbooks and standards are paywalled.
6. Craft skill and process recipes are often never written down.
7. Finding a source does not make it correct.
8. The scouting was thin.

## Most useful and least reachable (a judgment)
1. Unpublished local crop trial data.
2. Process know-how: heat treatment, casting, alloy recipes.
3. Craft skill held by people.
