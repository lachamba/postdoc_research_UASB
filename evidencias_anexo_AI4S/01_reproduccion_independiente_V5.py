"""V-5: recalcula los índices del panel sin pandas, numpy ni el programa original.
Uso: python3 01_reproduccion_independiente_V5.py <carpeta panel_sintetico_OE3>"""
import json,glob,os,random,sys
from fractions import Fraction as F
D=sys.argv[1]; I=[a+str(n) for a in 'PCSI' for n in range(1,5)]
def leer(p): return {os.path.basename(f)[:4]:[int(json.load(open(f,encoding='utf-8'))['items'][k]['puntuacion']) for k in I] for f in sorted(glob.glob(os.path.join(D,p)))}
X=leer('juicios/*.json'); C=leer('control_negativo/*-control.json'); R=list(X.values()); m,n=len(R),len(I)
icvi=[F(sum(r[j]>=4 for r in R),m) for j in range(n)]
def rangos(r): return [F(2*sum(v<x for v in r)+sum(v==x for v in r)+1,2) for x in r]
def W(M):
    k=[rangos(r) for r in M]; s=[sum(c) for c in zip(*k)]; mu=F(sum(s),n)
    T=sum(sum(r.count(v)**3-r.count(v) for v in set(r)) for r in M)
    return F(12*sum((x-mu)**2 for x in s),m*m*(n**3-n)-m*T)
w=W(R); random.seed(1); k=[[float(x) for x in rangos(r)] for r in R]; mu=m*(n+1)/2
S=lambda k:sum((sum(c)-mu)**2 for c in zip(*k)); s0=S(k); N=20000
sup=sum(S([random.sample(r,n) for r in k])>=s0-1e-9 for _ in range(N))
man=[I.index(x) for x in('P4','C1','C2','S2','S3')]; no=[j for j in range(n) if j not in man]
med=lambda M,c:round(sum(M[q][j] for q in C for j in c)/(len(C)*len(c)),3)
print(json.dumps({'jueces':m,'items >=0,80':sum(x>=F(4,5) for x in icvi),'S-CVI/Ave':round(float(sum(icvi)/n),4),'S-CVI/UA':round(sum(x==1 for x in icvi)/n,4),
 'media':round(sum(map(sum,R))/(m*n),3),'W':round(float(w),4),'p permutacion':round((sup+1)/(N+1),6),'permutaciones':N,
 'control manipulados':[med(X,man),med(C,man)],'control intactos':[med(X,no),med(C,no)],
 'bajan manipulados':sum(C[q][j]<X[q][j] for q in C for j in man),'bajan intactos':sum(C[q][j]<X[q][j] for q in C for j in no)},ensure_ascii=False,indent=1))
