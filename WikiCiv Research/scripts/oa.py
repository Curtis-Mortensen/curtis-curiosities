# Why this file exists: it asks OpenAlex (a free catalog of research papers) how many
# papers match a topic, and which countries and languages they come from.
# pools.py and geo.py borrow its "get" helper. Run it from the "WikiCiv Research" folder.
# It also saves a small set of papers to data/ for the screening test.
import json,urllib.parse,urllib.request,time,collections,sys
B="https://api.openalex.org/works?"
def get(p):
    u=B+urllib.parse.urlencode(p)
    for i in range(5):
        try: return json.load(urllib.request.urlopen(u,timeout=60))
        except Exception as e: err=e; time.sleep(2*(i+1))
    return {"error":str(err)}
D={"farming":"crop yield soil field trial","materials":"steel alloy heat treatment properties","medicine":"essential medicines low-resource settings","power":"steam engine boiler efficiency","electronics":"electronic components repair recycling salvage","radioecology":"soil-to-plant transfer factor radionuclides","salinity":"crop salinity tolerance threshold","lowlight":"crop shade low light tolerance yield"}
out={}
for k,q in D.items():
    f="title_and_abstract.search:"+q
    r={}
    for g in ["authorships.institutions.country_code","language"]:
        d=get({"filter":f,"group_by":g,"per-page":200})
        r["count"]=d.get("meta",{}).get("count")
        r[g]=[(x["key_display_name"],x["count"]) for x in d.get("group_by",[])][:10]
        if "error" in d: r["error"]=d["error"]
    out[k]=r; print(k,r["count"],"\n  C",r["authorships.institutions.country_code"][:8],"\n  L",r["language"][:6],r.get("error",""))
json.dump(out,open("data/openalex_breakdown.json","w"))
# screening sample
recs=[];seen=set()
for q in ["crop salinity tolerance threshold","crop shade low light tolerance yield","cold tolerant crop variety trial","soil-to-plant transfer factor crops"]:
    d=get({"filter":"title_and_abstract.search:"+q,"per-page":75,"select":"id,title,abstract_inverted_index,publication_year,language,cited_by_count"})
    for w in d.get("results",[]):
        if w["id"] in seen: continue
        seen.add(w["id"])
        inv=w.get("abstract_inverted_index") or {}
        pos=sorted((i,t) for t,l in inv.items() for i in l)
        recs.append({"n":len(recs)+1,"t":w["title"],"a":" ".join(t for _,t in pos)[:900]})
import random; random.seed(1); random.shuffle(recs)
for i,r in enumerate(recs,1): r["n"]=i
def dump(name,rs): open("data/"+name,"w").write("\n".join(f"#{r['n']} {r['t']}\n{r['a']}" for r in rs))
dump("batch_small.txt",recs[:40]); dump("batch_large.txt",recs[40:240]); json.dump(recs,open("data/sample.json","w"))
import os; print(len(recs),os.path.getsize("data/batch_small.txt"),os.path.getsize("data/batch_large.txt"))
