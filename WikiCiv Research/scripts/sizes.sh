# Why this file exists: a quick look at how big some of the big online libraries are.
# It only prints the answers to the screen. No other file depends on it.
q(){ echo "== $1"; curl -sL -m 25 "$2" | head -c ${3:-300}; echo; }
q openalex "https://api.openalex.org/works?per-page=1"  120
q crossref "https://api.crossref.org/works?rows=0" 200
q datacite "https://api.datacite.org/dois?page%5Bsize%5D=0" 200
q ntrs "https://ntrs.nasa.gov/api/citations/search?page.size=1" 120
q cgspace "https://cgspace.cgiar.org/server/api/discover/search/objects?size=1" 0
curl -s -m 25 "https://cgspace.cgiar.org/server/api/discover/search/objects?size=1&dsoType=item" | grep -o '"totalElements" *: *[0-9]*' | head -1
q cyberleninka "https://cyberleninka.ru/" 0
q scielo "https://articlemeta.scielo.org/api/v1/article/identifiers/?limit=1" 200
q doaj "https://doaj.org/api/search/articles/*?pageSize=1" 100
q kci "https://www.kci.go.kr/" 0
q core "https://api.core.ac.uk/v3/search/works?limit=1&q=*" 150
q zenodo "https://zenodo.org/api/records?size=1&type=dataset" 100
q ia "https://archive.org/advancedsearch.php?q=mediatype%3Atexts&rows=0&output=json" 300
q agris "https://agris.fao.org/agris_ods/" 800
