# Why this file exists: it turns all the counting, judging and reading into the atlas itself.
# No AI. For every topic it works out:
#   how much exists     the libraries' own counts
#   how much is useful  the share of RANDOM works marked useful, times the count. A handful of works
#                       per topic is far too few to trust alone, so each topic borrows from the
#                       other topics in its branch (this is called shrinking towards the average).
#   how good the books are, how open they are, and what finishing the topic would cost.
# Saves atlas/cost-map.csv, one readable page per branch in atlas/branches/, and the list in pages/README.md.
import csv, math, re
from collections import Counter, defaultdict
from catalogs import CATALOGS
from paths import ATLAS, HERE, load

# Tokens, all measured on this project: judging a title, mapping a book, reading and checking a document, writing a card.
JUDGE, MAP_BOOK, READ, CARD = 240, 3_300, 32_000, 37_000
ENOUGH = 10    # documents that made a good card in the last two runs
BORROW = 25    # how strongly a topic leans on its branch: as if 25 more works had been sampled

def rows(name):
    with open(ATLAS / name, newline="") as f:
        return list(csv.DictReader(f))

def spread(hits, tried):
    """A fair range for a share seen in a small sample (the Wilson interval, 90%)."""
    if not tried:
        return 0, 1
    z, p = 1.645, hits / tried
    middle, half = p + z * z / (2 * tried), z * math.sqrt(p * (1 - p) / tried + z * z / (4 * tried * tried))
    return max(0, (middle - half) / (1 + z * z / tried)), (middle + half) / (1 + z * z / tried)

def short(n):
    return f"{n / 1e6:.1f}M" if n >= 1e6 else f"{n / 1e3:.0f}k" if n >= 10_000 else f"{n:,.0f}"

topics = [t for t in load(ATLAS / "topics.json") if not t["same_as"]]
branch_of = {t["id"]: t["branch"] for t in topics}
records, counts = rows("records.csv"), {r["topic"]: r for r in rows("counts.csv")}
dips = defaultdict(list)
for r in records:
    if r["how_found"] == "random" and r["useful_0_to_2"] and r["topic"] in branch_of:
        dips[r["topic"], r["library"]].append(r["useful_0_to_2"] == "2")
        dips[branch_of[r["topic"]], r["library"]].append(r["useful_0_to_2"] == "2")
kinds = defaultdict(Counter)
for r in records:
    if r["useful_0_to_2"] == "2":
        kinds[r["topic"]][r["kind"]] += 1
books = defaultdict(list)
for b in rows("handbooks.csv"):
    for t in b["topics"].split() if b["practical"] in "23" else []:
        books[t].append(b)
mapped, booklets = {b["link"] for b in rows("handbooks.csv")}, defaultdict(list)
for b in rows("series.csv"):  # books and bulletins from famous series, see series.py and bulletins.py
    if b["link"] not in mapped:
        booklets[b["topic"]].append(b)
wiki = Counter(w["topic"] for w in rows("wikipedia.csv"))
pages = {p.name[:4]: p for p in (HERE.parent / "pages").glob("*/*.md")}

out = []
for t in topics:
    exists = useful = low = high = 0
    best = Counter()
    for library in CATALOGS:
        count = int(counts[t["id"]][library] or 0)
        mine, branch = dips[t["id"], library], dips[t["branch"], library]
        if count and branch:
            average, (least, most) = sum(branch) / len(branch), spread(sum(branch), len(branch))
            guess = lambda share: count * (sum(mine) + BORROW * share) / (len(mine) + BORROW)
            exists, useful, low, high = exists + count, useful + guess(average), low + guess(least), high + guess(most)
            best[library] = guess(average)
    good = sorted(books[t["id"]], key=lambda b: (-int(b["practical"]), b["scan"] != "clean"))
    level = "rich" if len(good) >= 6 else "fair" if len(good) >= 2 else "thin"
    out.append({"topic": t["id"], "branch": t["branch"], "name": t["name"], "question": t["decision"], "needs": ", ".join(t["needs"]), "works_found": exists,
        "likely_useful": round(useful), "useful_low": round(low), "useful_high": round(high), "best_library": best.most_common(1)[0][0] if best else "",
        "mostly": kinds[t["id"]].most_common(1)[0][0] if kinds[t["id"]] else "", "handbooks_mapped": len(good), "wikipedia_articles": wiki[t["id"]], "handbook_cover": level,
        "tokens_to_judge_all": exists * JUDGE, "tokens_for_a_good_card": ENOUGH * READ + CARD, "tokens_to_read_everything_useful": round(useful) * READ,
        "best_books": " / ".join(b["real_title"][:70] for b in good[:3]), "needs_first": ", ".join(t["first_needs"])})
with open(ATLAS / "cost-map.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, out[0])
    writer.writeheader()
    writer.writerows(out)

(ATLAS / "branches").mkdir(exist_ok=True)
for branch in dict.fromkeys(branch_of.values()):
    mine = [r for r in out if r["branch"] == branch]
    text = [f"# {branch}: where the knowledge is\n", f"{len(mine)} topics. Works found and likely useful come from counts and small random samples, so read them as sizes, not exact numbers. "
            "Cover says how many practical handbooks we have mapped: rich is 6 or more, fair is 2 to 5, thin is 0 or 1.\n"]
    for r in mine:
        text.append(f"## {r['topic']} {r['name']}\n\n{r['question']}\n\n- **Handbook cover:** {r['handbook_cover']} ({r['handbooks_mapped']} mapped). Works found: {short(r['works_found'])}, likely useful: {short(r['useful_low'])} to {short(r['useful_high'])}."
                    + (f"\n- **Needs first:** {r['needs_first']}" if r["needs_first"] else ""))
        text += [f"- [{b['real_title'].replace('[', '(').replace(']', ')')}]({b['link']}), {b['year'] or 'no year'}" + (". Leans on its drawings" if b["pictures"] == "essential" else "") + (f". Careful: {b['warning']}" if b["warning"] else "") for b in sorted(books[r["topic"]], key=lambda b: -int(b["practical"]))[:6]]
        if booklets[r["topic"]]:
            text.append("- **Known by title only, nobody has opened these yet:** " + "; ".join(f"[{b['title'].replace('[', '(').replace(']', ')')[:80]}]({b['link']})" for b in booklets[r["topic"]][:6]))
        if r["topic"] in pages:
            text.append(f"- **Page built:** [{r['name']}](../../{pages[r['topic']].relative_to(HERE.parent)})")
        text.append("")
    (ATLAS / "branches" / (re.sub(r"\W+", "-", branch.lower()) + ".md")).write_text("\n".join(text))
    print(f"{branch:24}{len(mine):4} topics  rich {sum(r['handbook_cover'] == 'rich' for r in mine):3} fair {sum(r['handbook_cover'] == 'fair' for r in mine):3} thin {sum(r['handbook_cover'] == 'thin' for r in mine):3}  useful {short(sum(r['likely_useful'] for r in mine))} of {short(sum(r['works_found'] for r in mine))}")

# A contents list for the pages made only of extracts.
listing = ["# Pages made only of extracts\n", "Every passage was copied from its source by a script. An AI chose the passages and wrote only the headings. No human expert has checked the choice.\n"]
for branch in dict.fromkeys(branch_of.values()):
    listing += [f"\n## {branch}\n"] + [f"- [{t['name']}]({pages[t['id']].relative_to(HERE.parent / 'pages')})" for t in topics if t["branch"] == branch and t["id"] in pages]
(HERE.parent / "pages" / "README.md").write_text("\n".join(listing) + "\n")
