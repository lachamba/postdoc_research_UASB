"""V-1: consulta cada DOI de la lista de referencias en CrossRef o DataCite y compara título y año."""
import re,sys,json,csv,time,unicodedata,urllib.request,urllib.parse,difflib
from concurrent.futures import ThreadPoolExecutor
L=[l.strip() for l in open(sys.argv[1],encoding='utf-8') if l.strip()]
nz=lambda s:re.sub(r'[^a-z0-9]+',' ',unicodedata.normalize('NFKD',re.sub('<[^>]+>','',s)).encode('ascii','ignore').decode().lower()).strip()
def get(u):
    for i in range(5):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'reference-check/1.0'}),timeout=25))
        except urllib.error.HTTPError as e:
            if e.code==404: return None
            time.sleep(2+3*i)
        except Exception: time.sleep(2)
    return 'error'
def f(l):
    m=re.search(r'doi:(\S+?)\.?$',l); 
    if not m: return [l[:70],'','sin DOI','','']
    d=m[1]; q=urllib.parse.quote(d); ag='CrossRef'; j=get('https://api.crossref.org/works/'+q)
    if j and j!='error':
        j=j['message']; t=' '.join(j.get('title') or [''])+' '+' '.join(j.get('subtitle') or []); ys={str(j[k]['date-parts'][0][0]) for k in('published','published-print','published-online','issued') if k in j and j[k]['date-parts'][0][0]}
    else:
        ag='DataCite'; j=get('https://api.datacite.org/dois/'+q)
        if not j:
            h=get('https://doi.org/api/handles/'+q)
            return [l[:70],d,'localizado en doi.org' if h and h!='error' and h.get('responseCode')==1 else 'no localizado','','']
        if j=='error': return [l[:70],d,'error de consulta','','']
        j=j['data']['attributes']; t=j['titles'][0]['title']; ys={str(j['publicationYear'])}
    a=nz(t); b=nz(l); w=a.split(); ov=sum(x in b.split() for x in w)/max(1,len(w)); y=re.search(r'\b((?:19|20)\d\d)[a-z]?\.',l)[1]
    return [l[:70],d,'localizado en '+ag,f'{ov:.2f}','sí' if y in ys else 'no: '+'/'.join(sorted(ys))]
with ThreadPoolExecutor(3) as p: R=list(p.map(f,L))
with open(sys.argv[2],'w',newline='',encoding='utf-8-sig') as o:
    w=csv.writer(o); w.writerow(['Referencia (inicio)','DOI','Estado','Coincidencia de título (0-1)','Año coincide']); w.writerows(R)
from collections import Counter; print(len(R),Counter(r[2] for r in R)); [print(r) for r in R if r[1] and (not r[2].startswith('loc') or float(r[3] or 1)<.85 or r[4]!='sí')]
