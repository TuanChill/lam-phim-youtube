"""Tìm bài nghiên cứu trên Europe PMC: epmc.py <số bài> <câu tìm> …"""
import sys,json,re,html,urllib.request,urllib.parse
n=int(sys.argv[1])
for q in sys.argv[2:]:
    u='https://www.ebi.ac.uk/europepmc/webservices/rest/search?format=json&resultType=core&pageSize=%d&query=%s'%(n,urllib.parse.quote(q))
    try:
        d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=40))
        for r in d['resultList']['result']:
            a=html.unescape(re.sub('<[^>]+>','',r.get('abstractText') or ''))
            print('##',r.get('title'),'|',r.get('authorString','')[:80],r.get('pubYear'),r.get('journalInfo',{}).get('journal',{}).get('title'),r.get('pmcid'),r.get('doi'));print('  ',a[:1500])
    except Exception as e:print(q,e)
