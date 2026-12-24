# Why this file exists: it finds which countries write the most on each subject.
# It reads data/pools.json (made by pools.py) and saves data/geo.json for the
# country chart in build.py. Run it from the "WikiCiv Research" folder.
import json,sys; sys.path.insert(0,'scripts')
exec(open('scripts/oa.py').read().split('D={')[0])
P=json.load(open('data/pools.json'))
P["radioecology"]={"query":'("transfer factor" OR "soil-to-plant") AND ("radionuclide" OR "radiocaesium" OR "strontium")'}
out={}
for k,v in P.items():
    d=get({"filter":"title_and_abstract.search:"+v["query"],"group_by":"authorships.institutions.country_code","per-page":200})
    g={x["key_display_name"]:x["count"] for x in d.get("group_by",[])}
    out[k]={"total":d.get("meta",{}).get("count"),"by":g}
    print(k,out[k]["total"],list(g.items())[:12])
json.dump(out,open('data/geo.json','w'))
