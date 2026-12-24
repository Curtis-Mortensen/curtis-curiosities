# Why this file exists: it counts how many papers there are in each of our five subject
# areas, using one broad search per area. It borrows the helper in oa.py and saves
# data/pools.json, which build.py reads. Run it from the "WikiCiv Research" folder.
import json,sys; sys.path.insert(0,'scripts')
exec(open('scripts/oa.py').read().split('D={')[0])
Q={
"farming":'("crop" OR "soil" OR "seed") AND ("tolerance" OR "variety trial" OR "soil test" OR "low input" OR "yield response")',
"materials":'("steel" OR "aluminium" OR "aluminum" OR "cast iron" OR "copper alloy") AND ("recycling" OR "scrap" OR "heat treatment" OR "alloy identification" OR "foundry")',
"medicine":'("low-resource" OR "austere" OR "improvised" OR "resource-limited") AND ("treatment" OR "diagnosis" OR "drug preparation" OR "surgery")',
"power":'("steam engine" OR "water wheel" OR "micro-hydro" OR "small wind turbine" OR "boiler") AND ("design" OR "efficiency" OR "safety")',
"electronics":'("electronic waste" OR "salvage" OR "component reuse" OR "crystal radio" OR "vacuum tube") AND ("repair" OR "reuse" OR "recovery" OR "test")'}
out={}
for k,q in Q.items():
    f="title_and_abstract.search:"+q
    d=get({"filter":f,"per-page":1}); n=d.get("meta",{}).get("count")
    d2=get({"filter":f+",cited_by_count:>50","per-page":1}); c=d2.get("meta",{}).get("count")
    d3=get({"filter":f+",is_oa:true","per-page":1}); o=d3.get("meta",{}).get("count")
    out[k]={"query":q,"all":n,"cited_over_50":c,"open_access":o}; print(k,n,c,o,d.get("error",""))
json.dump(out,open('data/pools.json','w'),indent=1)
