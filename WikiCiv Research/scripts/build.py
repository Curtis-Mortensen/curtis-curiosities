# Why this file exists: it turns the collected numbers into the report.
# It reads the files in ../data, draws the charts, and writes the web page, the PDF
# and the source list into ../report. The other scripts here make the data it reads.
# To run: in this folder, "npm install @fontsource/barlow-condensed @fontsource/source-sans-3",
# then "pip install playwright pypdfium2" and "playwright install chromium", then "python3 build.py".
import base64, csv, html, json, math
E = html.escape
import os
HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, '../data/')
os.chdir(os.path.join(HERE, '../report'))
geo = json.load(open(D+'geo.json'))
pools = json.load(open(D+'pools.json'))

# ---------- index of indexes ----------
rows = []  # name, country, domain, type, records, basis, access, language, url, note
for r in csv.DictReader(open(D+'world.csv')):
    basis = 'not stated'
    if r['records']:
        basis = 'source claim'
    note = r['why_it_matters']
    rows.append([r['name'], r['country'], r['domain'].replace('_', ' ').replace(';', ', '), r['type'], r['records'], basis,
                 r['access'].replace('_', ' '), r['language'].replace(';', ', '), r['url'], note, r['license_note'], r['opened']])
def g(name, country, domain, typ, rec, basis, access, url, note, lic, lang='en', opened='yes'):
    rows.append([name, country, domain, typ, rec, basis, access, lang, url, note, lic, opened])
G = 'Global'; ALL = 'all five'
g('OpenAlex', G, ALL, 'meta-index', '301,000,000', 'measured', 'api', 'https://api.openalex.org', 'Main discovery and citation index; count is the default set', 'CC0', 'multi')
g('Crossref', G, ALL, 'meta-index', '190,300,000', 'measured', 'api', 'https://api.crossref.org', 'DOI records and reference lists', 'facts reusable; some abstracts restricted', 'multi')
g('DataCite', G, ALL, 'data', '144,977,000', 'measured', 'api', 'https://api.datacite.org', 'DOIs for datasets and reports', 'CC0 annual file', 'multi')
g('DOAJ', G, ALL, 'literature', '14,244,000', 'measured', 'api', 'https://doaj.org', 'Open-access journal articles', 'open', 'multi')
g('Semantic Scholar', G, ALL, 'meta-index', '214,000,000', 'source claim', 'api', 'https://www.semanticscholar.org/product/api', 'Citation graph', 'bulk data CC BY-NC or ODC-BY', 'multi')
g('CORE', G, ALL, 'literature', '', 'not stated', 'api', 'https://core.ac.uk/services/api', 'Full text from open repositories', 'check per record', 'multi')
g('OpenCitations', G, ALL, 'meta-index', '2,500,000,000', 'source claim', 'bulk', 'https://download.opencitations.net', 'Citation links (count is links)', 'CC0 (unverified)', 'multi')
g('re3data', G, ALL, 'meta-index', '3,553', 'measured', 'api', 'https://www.re3data.org', 'Directory of data repositories', 'CC0')
g('Internet Archive (texts)', G, ALL, 'manuals', '53,924,000', 'measured', 'api', 'https://archive.org', 'Old handbooks and manuals', 'varies per item', 'multi')
g('HathiTrust metadata files', 'USA', ALL, 'literature', '18,000,000', 'memory', 'bulk', 'https://www.hathitrust.org/hathifiles', 'Old engineering and farm-station volumes', 'reuse policy not read', 'multi')
g('FAO AGRIS', G, 'farming', 'literature', '16,170,000', 'source claim', 'bulk', 'https://www.fao.org/agris/download', 'Best single farming backbone, much gray literature', 'CC BY 3.0 IGO', 'multi')
g('Genesys gene banks', G, 'farming', 'data', '4,650,000', 'source claim', 'api', 'https://www.genesys-pgr.org', 'Seed accessions and traits', 'terms not read')
g('CGSpace (CGIAR)', G, 'farming', 'literature', '160,457', 'measured', 'api', 'https://cgspace.cgiar.org', 'International farm research reports', 'per item')
g('ISRIC WoSIS soil profiles', G, 'farming', 'data', '228,000', 'source claim', 'bulk', 'https://docs.isric.org/globaldata/wosis/', 'Measured soil points', 'varies by provider')
g('FAO EcoCrop', G, 'farming', 'data', '2,568', 'source claim', 'web', 'https://www.fao.org/land-water/resources/tools/databases/ecocrop/en', 'Species tolerance ranges; discontinued about 2015', 'none stated')
g('IAEA MODARIA II transfer factors', G, 'farming', 'data', '7,000', 'source claim', 'bulk', 'https://data.iaea.org/dataset/modaria', 'Radionuclide uptake, tropical crops', 'IAEA attribution terms')
g('NASA NTRS', 'USA', 'materials, machines power, electronics', 'literature', '689,654', 'measured', 'api', 'https://ntrs.nasa.gov', 'Materials and engineering reports', 'mostly US government; check items')
g('OSTI', 'USA', 'materials, machines power', 'literature', '3,000,000', 'source claim', 'api', 'https://www.osti.gov', 'Energy and materials reports', 'no metadata license stated')
g('DTIC public reports', 'USA', 'materials, medicine, electronics', 'literature', '', 'not stated', 'web', 'https://discover.dtic.mil', 'Military engineering reports', 'varies', opened='no')
g('NIST data (alloys, WebBook)', 'USA', 'materials', 'data', '', 'not stated', 'api', 'https://www.nist.gov/mml/acmd/trc/nist-alloy-data', 'Measured property data', 'some reference data restricted', opened='no')
g('EPO DOCDB patents', 'Europe', 'materials, machines power, electronics', 'patents', '', 'not stated', 'bulk', 'https://www.epo.org/en/searching-for-patents/data/bulk-data-sets/docdb', 'Process knowledge in bibliography and abstracts', 'EPO terms')
g('ISO open data', G, 'materials, electronics', 'standards', '', 'not stated', 'bulk', 'https://www.iso.org/open-data.html', 'Standard titles only, not text', 'ODC-BY 1.0')
g('PubMed and PMC', 'USA', 'medicine', 'literature', '38,000,000', 'memory', 'bulk', 'https://pubmed.ncbi.nlm.nih.gov', 'Medical literature', 'open subset only', opened='no')
g('WHO IRIS', G, 'medicine', 'manuals', '400,000', 'memory', 'api', 'https://iris.who.int', 'Public health guidance', 'mostly CC BY-NC-SA (memory)', 'six UN', 'no')
g('MSF medical guidelines', G, 'medicine', 'manuals', '7', 'source claim', 'web', 'https://medicalguidelines.msf.org/en/home-page', 'Field medicine', 'copyright; link only', 'en, fr')
g('WikiCiv', G, ALL, 'manuals', '943', 'source claim', 'api', 'https://wikiciv.org', 'Closest neighbor project', 'CC BY-SA 4.0')
g('Appropedia', G, 'farming, machines power', 'manuals', '25,239', 'source claim', 'api', 'https://www.appropedia.org', 'Appropriate-technology how-tos', 'CC BY-SA 4.0')
g('Energypedia', G, 'machines power', 'manuals', '12,220', 'source claim', 'web', 'https://energypedia.info', 'Small-scale energy', 'license blank')
g('Village Earth AT Library', 'USA', 'farming, machines power', 'manuals', '1,050', 'source claim', 'paywall', 'https://villageearth.org/appropriate-technology-library/', 'Curated appropriate-technology books', 'copyrighted; link only')
g('US military technical manuals', 'USA', 'materials, machines power, medicine', 'manuals', '', 'not stated', 'web', 'https://www.ibiblio.org/hyperwar/USA/ref/TM/index.html', 'Field procedures and tables', 'public domain unless restricted', opened='no')
g('ASM materials databases', 'USA', 'materials', 'data', '', 'not stated', 'paywall', 'https://matdata.asminternational.org', 'Alloy handbooks', 'subscription', opened='no')
g('MatWeb', 'USA', 'materials', 'data', '180,000', 'memory', 'web', 'https://www.matweb.com', 'Datasheets; scraping barred', 'restrictive', opened='no')

with open('index-of-indexes.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['name','country','domain','type','records','records_basis','access','language','url','why_it_matters','license_note','page_opened'])
    w.writerows(rows)

# ---------- chart helpers ----------
C = ['#2a78d6', '#eb6834', '#1baf7a', '#eda100', '#e87ba4']
INK = '#16232e'; MUTED = '#5b6872'; GRID = '#dde3e8'
def fmt(n):
    if n >= 1e6: return f'{n/1e6:.0f}M' if n >= 1e7 else f'{n/1e6:.1f}M'
    if n >= 1e3: return f'{n/1e3:.0f}k'
    return str(n)
def svg(w, h, body, label):
    return f'<div class="chart{" small-chart" if w < 300 else ""}"><svg viewBox="0 0 {w} {h}" role="img" aria-label="{E(label)}">{body}</svg></div>'
def t(x, y, s, size=13, fill=INK, anchor='start', weight=400):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}">{E(s)}</text>'
def bar(x, y, w, h, fill):
    r = min(4, w/2)
    return f'<path d="M{x},{y}h{w-r}q{r},0 {r},{r}v{h-2*r}q0,{r} -{r},{r}h-{w-r}z" fill="{fill}"/>'
def hbars(items, label, lw=230, color=C[0], w=680, rh=34):
    mx = max(v for _, v, _ in items); b = ''
    for i, (name, v, lab) in enumerate(items):
        y = i*rh + 4; bw = max(3, (w-lw-110)*v/mx)
        b += t(lw-10, y+15, name, anchor='end') + bar(lw, y+2, bw, 18, color) + t(lw+bw+8, y+15, lab, weight=600)
    return svg(w, len(items)*rh+8, b, label)

# screening cost
c_screen = hbars([('Small agent batch (40 records)', 2122, '2,100  measured'),
                  ('Large agent batch (200 records)', 698, '700  measured'),
                  ('Lean scripted call', 250, 'about 250  estimate')], 'Tokens per screened record by method')

# pool bars
names = {'farming':'Farming','materials':'Materials and manufacturing','medicine':'Low-resource medicine','power':'Machines and power','electronics':'Electronics and salvage'}
keys = list(names)
TOTAL = sum(pools[k]['all'] for k in keys)
CITED = sum(pools[k]['cited_over_50'] for k in keys)
c_pool = hbars([(names[k], pools[k]['all'], f"{pools[k]['all']:,}") for k in keys], 'Candidate works per domain in OpenAlex')

# heatmap
countries = ['China','United States','India','Japan','Russia','Germany','Brazil','Australia','Nigeria','South Korea','Ukraine','Iran']
cols = [('farming','Farming'),('materials','Materials'),('medicine','Medicine'),('power','Power'),('electronics','Electronics'),('radioecology','Radiation uptake')]
RAMP = ['#f1f6fc','#cde2fb','#9ec5f4','#6da7ec','#3987e5','#1c5cab','#0d366b']
def step(p):
    for i, th in enumerate([1, 2.5, 5, 9, 14, 20]):
        if p < th: return i
    return 6
b = ''
for j, (_, lab) in enumerate(cols): b += t(130+j*90+44, 14, lab, 12, MUTED, 'middle', 600)
for i, c in enumerate(countries):
    y = 24+i*28
    b += t(120, y+18, c, anchor='end')
    for j, (k, _) in enumerate(cols):
        v = geo[k]['by'].get(c, 0); p = 100*v/geo[k]['total']; s = step(p)
        b += f'<rect x="{131+j*90}" y="{y+1}" width="86" height="24" rx="3" fill="{RAMP[s]}"/>' + t(130+j*90+44, y+18, f'{p:.0f}%' if p >= 1 else '<1%', 12, '#fff' if s >= 4 else INK, 'middle')
c_heat = svg(672, 24+12*28+4, b, 'Share of works by institution country and domain')

# budget allocation (millions)
parts = ['Source catalog','Harvest scripts','Screening','Answer cards','Checks and coordination']
tiers = {'1M':[.20,.15,.20,.25,.20], '5M':[.35,.50,1.40,2.00,.75], '10M':[.50,.80,2.80,4.40,1.50], '20M':[.70,1.20,7.00,8.00,3.10]}
def stacked():
    b = ''; W = 680
    for i, (k, v) in enumerate(tiers.items()):
        y = 8+i*40; x = 60; tot = sum(v)
        b += t(48, y+17, k, 15, INK, 'end', 700)
        for j, val in enumerate(v):
            seg = (W-80)*val/20
            b += f'<rect x="{x}" y="{y}" width="{max(seg-2,1)}" height="24" fill="{C[j]}"/>'
            x += seg
    for j, p in enumerate(parts):
        x = [60, 200, 340, 450, 560][j]; yy = 182
        if j == 4: x, yy = 60, 204
        b += f'<rect x="{x}" y="{yy-10}" width="12" height="12" rx="2" fill="{C[j]}"/>' + t(x+18, yy, p, 12, MUTED)
    return svg(W, 212, b, 'How each budget would be spent')
c_alloc = stacked()

def mini(title, vals, labs):
    b = t(0, 14, title, 14, INK, 'start', 700); mx = max(vals)
    for i, (v, lab, k) in enumerate(zip(vals, labs, tiers)):
        x = 10+i*52; h = max(3, 96*v/mx)
        b += f'<path d="M{x},{140}v-{h-4}q0,-4 4,-4h28q4,0 4,4v{h-4}z" fill="{C[0]}"/>'
        b += t(x+18, 134-h, lab, 13, INK, 'middle', 600) + t(x+18, 156, k, 12, MUTED, 'middle')
    b += f'<line x1="4" y1="140" x2="212" y2="140" stroke="{GRID}"/>'
    return svg(218, 162, b, title)
c_minis = ('<div class="three">' + mini('Sources cataloged', [100,150,200,250], ['100','150','200','250']) +
           mini('Questions answered', [1,10,22,40], ['1','10','22','40']) +
           mini('Records screened', [300,2000,4000,10000], ['300','2k','4k','10k']) + '</div>')

# pipeline diagram
steps = [('Harvest','Python calls APIs and bulk files','no model tokens'),('Filter','Dedupe, keyword and citation rank','no model tokens'),
         ('Screen','Haiku labels title and abstract','low cost'),('Extract','Sonnet reads chosen documents','main cost'),
         ('Check','Second agent tests links and values','about 15-20%'),('Publish','GitHub: catalog, cards, scripts','no model tokens')]
b = ''
for i, (a, d, c) in enumerate(steps):
    x = 4+(i % 3)*228; y = 4+(i//3)*112; fill = '#eef4fc' if 'no model' in c else '#fdf0e9'
    b += f'<rect x="{x}" y="{y}" width="206" height="92" rx="8" fill="{fill}" stroke="{GRID}"/>'
    b += t(x+12, y+26, f'{i+1}. {a}', 18, INK, 'start', 700) + t(x+12, y+50, d, 11.5, INK) + t(x+12, y+76, c, 12, MUTED, 'start', 600)
    if i % 3 < 2: b += t(x+217, y+52, '→', 16, MUTED, 'middle')
c_pipe = svg(684, 212, b, 'Six-step research pipeline')

def table(head, body, cls=''):
    return (f'<div class="scroll"><table class="{cls}"><thead><tr>' + ''.join(f'<th>{h}</th>' for h in head) + '</tr></thead><tbody>' +
            ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in body) + '</tbody></table></div>')
def a(u, s): return f'<a href="{E(u)}">{E(s)}</a>'

# screening the whole pool
pool_tbl = table(['Domain','Candidates','Cited over 50','Open access','Screen all: agent batches','Screen all: lean calls','Share of 20M screening'],
  [[names[k], f"{pools[k]['all']:,}", f"{pools[k]['cited_over_50']:,}", f"{100*pools[k]['open_access']/pools[k]['all']:.0f}%",
    fmt(pools[k]['all']*700), fmt(pools[k]['all']*250), s] for k, s in zip(keys, ['35%','30%','20%','10%','5%'])] +
  [['<b>All five</b>', f'<b>{TOTAL:,}</b>', f'<b>{CITED:,}</b>', '', f'<b>{fmt(TOTAL*700)}</b>', f'<b>{fmt(TOTAL*250)}</b>', '100%']], 'num')

# priorities
prio = table(['Rank','What to collect','Does a model or handbook already cover it?','Call'],
 [['1','Hazards in salvaged material: depleted uranium, thorium, beryllium, cadmium, magnesium fire','No model substitutes. A mistake injures people.','Collect first'],
  ['2','Radionuclide uptake by soil and crop, soil potassium (only matters after contamination)','No. One study shows a radiocaesium model high by up to 100 times.','Collect first'],
  ['3','Cold and low-light crop tolerance (nuclear or volcanic winter)','Barely. A narrow search found only 68 works.','Collect first'],
  ['4','Local yields by variety and region','Unevenly. Global crop models reach r = 0.89 for maize and 0.67 for wheat at best.','High'],
  ['5','Primitive soil tests and water-holding','Partly. SoilGrids explains 31-74% of variation, depending on the property.','High'],
  ['6','Preparing and testing essential medicines','Handbooks and pharmacopoeias; current ones are paywalled.','High'],
  ['7','Testing reclaimed metal (coupons, spark, density)','Weakly for mixed scrap. No accuracy figure found.','High'],
  ['8','Steel, heat treatment, boiler design','Largely yes. Physics and old handbooks transfer.','Medium'],
  ['9','Water, wind and steam machines','Largely yes.','Medium'],
  ['10','Electronics repair and rebuilding','Public manuals already exist (Navy NEETS, Bitsavers).','Later'],
  ['11','Broad climate-zone crop suitability','Covered, though poorly in places. Low value to re-collect.','Last']])

qs = ['What alloy is this scrap, and is it safe to handle?','Which salvaged items must never be cut or melted?','Which crops still yield in a cold, dim summer?',
 'Which crops take up the least radioactive caesium and strontium?','How do I test soil pH, salt and potassium by hand?','What grows in salty or waterlogged ground?',
 'Which seed banks hold cold-tolerant local varieties?','How is safe drinking water made and checked?','Which essential medicines can be made or preserved locally?',
 'How do I check New Zealand-style local yields against a model?','How hot is this metal, judged by eye and simple tests?','How do I make and use charcoal for a furnace?',
 'How do I heat-treat salvaged steel into tools?','How thick must a low-pressure boiler wall be?','How do I test a bar of unknown metal for strength?',
 'What are the dosing and sterility rules for improvised care?','How do I rotate crops to hold soil nitrogen?','How do I size a water wheel or small turbine?',
 'How does a condensing or uniflow engine save fuel?','How is lime, and then cement, made and tested?','How do I rewind a motor or generator?','Which salvaged electronics are worth keeping?']
qhtml = '<ol class="cols">' + ''.join(f'<li>{E(q)}</li>' for q in qs) + '</ol>'

tier_tbl = table(['','1M','5M','10M','20M'],
 [['Sources cataloged and checked','100','150','200','250'],['Bulk sources with harvest scripts','3','8','12','18'],
  ['Records screened (agent batches)','about 300','about 2,000','about 4,000','about 10,000'],
  ['Answer cards, fully sourced','1','10','22','40'],
  ['Model-versus-field test (NZ)','no','yes, one crop','three crops','several regions'],
  ['Non-English coverage','catalog only','Chinese and Japanese trial queries','+ Russian, Portuguese','+ Korean, German, Persian'],
  ['Citation map','no','top works per domain','full five domains','plus gap hunting'],
  ['What you still lack','almost all answers','breadth; rank 8-11 topics','depth per question','paywalled, unpublished and craft knowledge']])

def fonts():
    out = ''
    for fam, d in [('BC','barlow-condensed'),('SS','source-sans-3')]:
        for wt in (400, 600, 700):
            p = f'{HERE}/node_modules/@fontsource/{d}/files/{d}-latin-{wt}-normal.woff2'
            out += f"@font-face{{font-family:'{fam}';font-weight:{wt};src:url(data:font/woff2;base64,{base64.b64encode(open(p,'rb').read()).decode()}) format('woff2')}}"
    return out

idx_rows = []
order = ['Global','China','Russia','Ukraine','Japan','South Korea','India','Germany','France','Netherlands','Israel','Iran','Brazil','Australia','New Zealand','USA','Europe']
def key(r):
    for i, o in enumerate(order):
        if r[1].startswith(o): return (i, r[0])
    return (len(order), r[0])
for r in sorted(rows, key=key):
    rec = r[4]
    if rec and r[5] == 'memory': rec += '*'
    idx_rows.append([a(r[8], r[0]) + ('' if r[11] == 'yes' else ' †'), E(r[1]), E(r[2].replace('farming, materials, medicine, machines power, electronics', 'all five')), E(r[3]), rec or '–', E(r[6])])
idx_tbl = table(['Source','Country','Domains','Type','Records','Access'], idx_rows, 'idx')

page = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Restart knowledge: cost and benefit</title>
<meta name="claude:search" content="A report on what AI research with Claude Code could gather for a civilization-restart knowledge base at different token budgets. It includes charts, a priority list and a table of source indexes by country.">
<style>{fonts()}
:root{{--ink:{INK};--muted:{MUTED};--line:{GRID};--bg:#fbfcfd;--blue:#2a78d6;--warn:#b4541f;color-scheme:light}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 'SS',system-ui,sans-serif}}
main{{max-width:760px;margin:0 auto;padding:24px 18px}}section{{margin:0 0 48px}}
h1,h2,h3{{font-family:'BC','SS',sans-serif;line-height:1.1;text-wrap:balance;margin:0 0 12px}}h1{{font-size:46px}}h2{{font-size:30px;border-top:3px solid var(--ink);padding-top:10px}}h3{{font-size:20px;margin-top:22px}}
p{{margin:0 0 12px}}a{{color:#1c5cab}}svg{{display:block;width:100%;height:auto;margin:8px 0 14px;font-family:'SS',sans-serif}}
.tiles{{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin:18px 0}}.tile{{border:1px solid var(--line);border-top:4px solid var(--blue);padding:10px}}
.tile b{{font:700 30px 'BC',sans-serif;display:block}}.tile span{{font-size:13.5px;line-height:1.35;display:block}}
.chart{{overflow-x:auto}}@media screen and (max-width:560px){{.chart:not(.small-chart) svg{{min-width:540px}}}}
.three{{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}}
.note{{border-left:4px solid var(--warn);padding:6px 12px;background:#fdf3ec}}.small{{font-size:13px;color:var(--muted)}}
.scroll{{overflow-x:auto;margin:8px 0 14px}}table{{border-collapse:collapse;width:100%;font-size:13.5px;line-height:1.35}}
th,td{{text-align:left;vertical-align:top;padding:6px 7px;border-bottom:1px solid var(--line)}}th{{border-bottom:2px solid var(--ink)}}
table.num td{{font-variant-numeric:tabular-nums}}table.idx{{font-size:11.5px}}table.idx td{{padding:3px 6px}}
.cols{{columns:2;column-gap:28px;padding-left:22px}}.cols li{{break-inside:avoid;margin-bottom:4px}}
@media(max-width:560px){{.tiles{{grid-template-columns:1fr 1fr}}.three{{grid-template-columns:1fr}}.cols{{columns:1}}h1{{font-size:36px}}}}
@media print{{body{{background:#fff;font-size:10pt}}h1{{font-size:34px}}h2{{font-size:24px}}h3{{margin-top:12px}}.chart svg{{width:86%;margin:4px auto 8px}}.small-chart svg{{width:100%}}table{{font-size:8.8pt}}th,td{{padding:3.5px 6px}}table.idx{{font-size:7.6pt}}table.idx td{{padding:1.5px 5px}}main{{padding:0;max-width:none}}section{{margin:0 0 26px}}.new{{break-before:page}}h2,h3{{break-after:avoid}}svg,tr,.tiles,.three,.note{{break-inside:avoid}}.scroll{{overflow:visible}}}}
</style></head><body><main>

<section>
<p class="small">Research report · 24 December 2026</p>
<h1>What can AI research buy a civilization-restart index?</h1>
<p><b>A small budget can map the sources. Answering questions from them is what costs.</b> With scripts doing the fetching, about 1M tokens gets a checked catalog of 100 sources and one proven answer card. About 5M gets ten answers and a first test of models against field data. I recommend spending 1M, measuring, then deciding on 5M.</p>
<div class="tiles">
<div class="tile"><b>1M</b><span>A map of where knowledge lives, plus one worked question</span></div>
<div class="tile"><b>5M</b><span>The ten most urgent questions and a New Zealand model test</span></div>
<div class="tile"><b>10M</b><span>22 questions, five-domain citation map, more languages</span></div>
<div class="tile"><b>20M</b><span>40 questions. Still not the whole literature</span></div>
</div>
{c_minis}
<p class="small">Tier contents are planning estimates built on the measurements on the next page. Tokens are totals across all agents; how your plan weighs each model is not something I could see.</p>
<p class="note"><b>Until 3 January 2027</b>, Anthropic's {a('https://support.claude.com/en/articles/19096155-holiday-2026-usage-promotion','holiday promotion')} makes included usage go twice as far on paid plans. A one-time limit reset for eligible accounts must be used by 11:59pm Pacific on 24 December.</p>
</section>

<section class="new">
<h2>What the sample runs showed</h2>
<p>Two subagent runs screened real OpenAlex records for usefulness. The same model did far better per record with bigger batches, because every agent carries a fixed overhead.</p>
<h3>Tokens per screened record</h3>
{c_screen}
<p>Haiku screened 240 records. A second model, Sonnet, re-screened 80 of them. They gave the same label 75% of the time. Of 40 records Sonnet marked useful, Haiku also marked 39 useful and discarded none. It was generous: 11 of the 50 it marked useful, Sonnet did not. Haiku is a good first filter and a poor final judge. Sonnet is a comparison here, not ground truth.</p>
<h3>One question, end to end</h3>
<p>“What alloy is this airplane scrap, and can it be reused?” cost 85k tokens and 18 web calls, and came back <b>incomplete</b>. Only three of seven alloy families had any opened source for their properties, and only one of those had both density and melting range. That is why a fully sourced card is budgeted at about 200k.</p>
{table(['Finding','Status'],[
 ['7075A aluminum: zinc 5.6-6.1%, magnesium 2.1-2.5%, copper 1.2-1.6%, density 2.81 g/cm³', a('https://en.wikipedia.org/wiki/7075_aluminum','opened, tertiary source')],
 ['AZ91D magnesium: density 1.81, solidus 470 °C, liquidus 595 °C', a('https://www.tekogehause.de/uploads/manuali/materiali/AZ91D.pdf','supplier datasheet')],
 ['Thorium and depleted uranium can be present in some aircraft parts; thorium cannot be sensed without instruments', a('https://www.bazl.admin.ch/dam/en/sd-web/RrXU12Sey1H7/ICAO%20Doc%2010205%20Manual%20on%20Hazards%20at%20Aircraft%20Accident%20Sites.pdf','ICAO manual')],
 ['Spot tests for aluminum series need a battery and reagents, one a toxic mercury salt', a('https://www.911metallurgist.com/chemical-spot-tests-aluminum-alloys','opened')],
 ['Magnet and spark results, cadmium fumes, magnesium fire response','not sourced yet; do not rely on this pilot']])}
<p class="small">Pages were read through automated summaries. Check any value against the source before using it.</p>
</section>

<section>
<h2>How Claude Code would run it</h2>
{c_pipe}
<p><b>The default is that scripts do anything a script can do.</b> Bulk records never pass through a model.</p>
{table(['Feature','Use here'],[
 ['Python scripts in a GitHub repo','Fetch, dedupe, rank, extract text from PDFs, check links'],
 [a('https://code.claude.com/docs/en/sub-agents','Subagents'),'Haiku for screening; Sonnet for reading; limit turns and tools'],
 [a('https://code.claude.com/docs/en/workflows','Workflows'),'Scripted fan-out that can resume; start with a small slice'],
 [a('https://claude.com/marketplace/plugins/openalex','OpenAlex plugin') + ' (third party)','Interactive lookups; use plain scripts for bulk'],
 ['Skills','One for “screen a batch”, one for “write an answer card”'],
 [a('https://code.claude.com/docs/en/claude-code-on-the-web','Cloud sessions'),'Runs with the laptop closed; allow the research domains'],
 ['<code>/usage</code>','Read it before and after the 1M run to learn what 1M costs your plan'],
 ['Avoid','Agent teams (much higher token use) and long sessions that re-read everything']])}
<h3>A much cheaper route for screening, billed separately</h3>
<p>Haiku 5.5 lists at $0.10 per million input tokens and $0.50 output for short prompts ({a('https://platform.claude.com/docs/en/about-claude/pricing','API pricing')}). At about 220 input and 10 output tokens a record, screening all {TOTAL:,} candidates would be roughly <b>$10-15</b>, or about half that with batch processing. This is arithmetic, not a test. It needs an API key and bills your card, not your plan. Keep that key out of the Claude Code environment unless you want all of Claude Code billed to it.</p>
</section>

<section>
<h2>How big is the field?</h2>
<p>These are works OpenAlex returns for one broad title-and-abstract query per domain. They are candidate pools with plenty of noise, and a different query would give a different number.</p>
{c_pool}
<h3>What screening them would cost</h3>
{pool_tbl}
<p><b>Screening everything through agents is out of reach: about {fmt(TOTAL*700)} tokens.</b> So the plan screens the best-ranked slice, or moves screening to the API. My earlier 12-40M figure assumed 350 tokens a record; measured agent batches ran at 700, so the tiers here use the higher figure.</p>
<p>Narrowing to works cited more than 50 times leaves {CITED:,}. That is cheap to screen but drops field manuals, bulletins and station reports, which are rarely cited.</p>
</section>

<section>
<h2>Who holds the knowledge</h2>
<p>Share of each domain's candidate works with an author at an institution in that country. Darker is larger. A work with authors in several countries counts in each.</p>
{c_heat}
<p><b>China leads farming, materials and power. The United States leads medicine and electronics.</b> Radiation uptake is spread across the UK, Japan, Nigeria, France and Russia. English queries undercount Chinese, Russian and Japanese work, so treat those shares as floors at best.</p>
<h3>Where to look, by language</h3>
{table(['Country','Strength','Reachability'],[
 ['China','Materials, farming, patents',a('https://www.scidb.cn','Science Data Bank')+' looks easiest to script; CNKI, Wanfang and VIP are subscription'],
 ['Japan','Materials property data, patents','J-STAGE has an API; NIMS bars mass download'],
 ['Russia and Ukraine','Metallurgy, welding, cold-climate crops','Several sites blocked automated checks; left alone'],
 ['India, Brazil, Africa','Tropical and low-input farming','Mixed; Embrapa is straightforward'],
 ['Netherlands, Israel','Soils and agronomy; dryland farming','Web access, per-item terms'],
 ['Germany, France','Historic patents and manuals','Patent sites limit automation'],
 ['Iran','Salinity and arid farming','Not reachable in this pass'],
 ['New Zealand, Australia','Local soil, climate and trials','S-map bars sharing derivatives; LRIS is downloadable']])}
</section>

<section>
<h2>What to collect first</h2>
<p>Priority rises with the harm of being wrong and the weakness of prediction. Where a model or handbook does well, local data can wait. The ranking is my judgment.</p>
{prio}
<h3>Should New Zealand crop data wait?</h3>
<p><b>Not yet. Nothing I found shows that modelling is 90% accurate there.</b></p>
<ul>
<li>{a('https://gmd.copernicus.org/articles/10/1403/2017/','Global crop models')} track yearly yield swings well at best for some crops, and poorly for rice.</li>
<li>In Uganda, {a('https://repec.maynoothuniversity.ie/mayecw-files/N320-24.pdf','GAEZ potential yields')} were mostly unrelated or negatively related to surveyed yields. Survey error may explain part of it.</li>
<li>Two New Zealand soil maps {a('https://massey.ac.nz/%7Eflrc/workshops/20/Manuscripts/Paper_Lilburne_2020.pdf','disagree on drainage class')} across 40% of their shared area.</li>
<li>A {a('https://massey.ac.nz/~flrc/workshops/15/Manuscripts/Paper_Khaembah_2015.pdf','one-site APSIM test')} covered soil water and nitrogen, not yield.</li>
</ul>
<p>The test, in the 5M tier: run a crop model from global inputs, compare it with published New Zealand trials (FAR), and measure the error. A small error moves local data down the list.</p>
</section>

<section>
<h2>Cost and benefit by budget</h2>
{c_alloc}
{tier_tbl}
<h3>What each step adds</h3>
<p><b>0 to 1M: proof.</b> You learn the real price of an answer card and what 1M does to your weekly limit. The catalog is useful on its own.</p>
<p><b>1M to 5M: the biggest gain.</b> The ten most urgent questions get answered, and the model test can re-order everything after it.</p>
<p><b>5M to 10M: breadth.</b> Twelve more answers in the next priority band, and a citation map across all five domains.</p>
<p><b>10M to 20M: diminishing value.</b> Eighteen more answers on lower-ranked topics. Paywalls, unpublished trials and craft skill are not solved by more tokens.</p>
<h3>Starter questions, in rough order</h3>
<p class="small">1M answers the first; 5M the first ten; 10M all 22 listed. 20M adds 18 to be chosen from what the earlier tiers reveal.</p>
{qhtml}
<p>If screening moves to the API, the screening share of each tier is freed for more cards: roughly 1, 7, 14 and 35 extra at 200k each.</p>
</section>

<section>
<h2>Where this could be wrong</h2>
<ul>
<li><b>One card and two screening runs are a thin base.</b> Card cost could easily be double or half.</li>
<li><b>Harvester, catalog and checking costs are estimates.</b> So is the 250-token lean screening rate.</li>
<li><b>Citations measure academic attention, not usefulness.</b></li>
<li><b>A source found is not a method proven.</b> No tier tests a primitive procedure in the real world.</li>
<li><b>Links die with the internet.</b> Mirror the openly licensed files offline, with checksums.</li>
<li><b>Licences limit republishing.</b> iFixit bars AI training use; S-map bars derivatives; publish links where unsure.</li>
<li><b>Check for overlap with WikiCiv.</b> A bot wrote 485 of its latest 500 edits and new pages as of 17 December.</li>
</ul>
<h3>Measured usage behind this report</h3>
<p>Ten subagents over two rounds reported about 1.07M tokens in total, including the three from the first scoping pass. My own main-session usage is not included because I cannot measure it.</p>
</section>

<section class="new">
<h2>Index of indexes</h2>
<p class="small">{len(rows)} sources. † page not opened or blocked; access shown for these is from search results or background knowledge. * record count from background knowledge. A dash means no count was obtained. Other counts were measured by query or are the source's own claim; the CSV says which. Access labels are a first pass and need checking before any bulk use.</p>
{idx_tbl}
</section>
</main></body></html>'''
open('index.html', 'w').write(page)
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as p:
    br = p.chromium.launch(); pg = br.new_page()
    pg.goto('file://' + os.path.abspath('index.html')); pg.evaluate('document.fonts.ready')
    pg.pdf(path='Restart knowledge cost and benefit.pdf', format='Letter', print_background=True,
           margin={'top':'0.6in','bottom':'0.6in','left':'0.65in','right':'0.65in'},
           display_header_footer=True, header_template='<span></span>',
           footer_template='<div style="font-size:8px;width:100%;text-align:center;color:#777"><span class="pageNumber"></span></div>')
    br.close()
import pypdfium2 as pdfium
d = pdfium.PdfDocument('Restart knowledge cost and benefit.pdf'); print('pages', len(d), 'sources', len(rows), 'total', TOTAL, CITED)
