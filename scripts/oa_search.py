import json, sys, time, urllib.request, urllib.parse
known=set(l.strip() for l in open(sys.argv[1]) if l.strip())
queries=[l.strip() for l in open(sys.argv[2]) if l.strip()]
seen=set()
for q in queries:
    url="https://api.openalex.org/works?"+urllib.parse.urlencode({"search":q,"per-page":"15","select":"doi,title,publication_year,cited_by_count,open_access,primary_location"})
    try:
        d=json.load(urllib.request.urlopen(urllib.request.Request(url,headers={"User-Agent":"piezOpen-lit/0.1"}),timeout=30))
    except Exception as e:
        print("ERR",q,e); continue
    print("\n##",q)
    for w in d["results"]:
        doi=(w.get("doi") or "").replace("https://doi.org/","").lower()
        if not doi or doi in known or doi in seen: continue
        seen.add(doi)
        oa=w["open_access"]; src=((w.get("primary_location") or {}).get("source") or {}).get("display_name","")
        print(f'{w["publication_year"]}\t{w["cited_by_count"]}\t{"OA" if oa["is_oa"] else "--"}\t{doi}\t{(w["title"] or "")[:110]}\t{src[:40]}')
    time.sleep(1)
