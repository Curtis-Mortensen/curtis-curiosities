# Why this file exists: step 3. Research catalogs miss a lot of practical material, such as
# FAO manuals and IAEA tables. Here Haiku searches the web for those, but only on sites this
# environment is allowed to open, because a page we cannot download cannot be checked.
# Haiku only suggests addresses. fetch_text.py downloads the real pages.
# Saves cache/pages/<question>.json.
from concurrent.futures import ThreadPoolExecutor
from haiku import ask
from paths import CACHE, save

SITES = ["fao.org", "openknowledge.fao.org", "www-pub.iaea.org", "iris.who.int", "who.int", "cdc.gov",
         "pmc.ncbi.nlm.nih.gov", "osti.gov", "ntrs.nasa.gov", "far.org.nz", "nora.nerc.ac.uk"]
SCHEMA = {"type": "object", "required": ["pages"], "properties": {"pages": {"type": "array", "items": {
    "type": "object", "required": ["title", "url"], "properties": {"title": {"type": "string"}, "url": {"type": "string"}}}}}}

def find(question):
    done = CACHE / "pages" / f"{question['id']}.json"
    if done.exists():
        return
    answer = ask("find pages", question["id"], f"""Find up to 8 pages or PDFs that best answer this question for people with very few resources:
{question['question']}
Topics to cover: {', '.join(question['terms'])}.
Use web search at most 3 times, in standard mode, and always pass allowed_domains with some of: {', '.join(SITES)}.
Prefer manuals, handbooks and tables with real numbers or step-by-step methods. Avoid news and landing pages.
Return only addresses that appeared in your search results, copied exactly.""", SCHEMA, search=True)
    save(done, answer["pages"])

def run(questions):
    with ThreadPoolExecutor(4) as pool:
        list(pool.map(find, questions))
