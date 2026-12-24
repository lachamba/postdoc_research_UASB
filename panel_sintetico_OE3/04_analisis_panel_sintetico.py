"""Analiza el panel sintético con las funciones del script E3.6 (sin modificarlas)."""
import json,glob,os,sys
import pandas as pd, numpy as np
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D)
import analisis_validez_concordancia_E3_6 as A
def leer(pat):
    f={}
    for p in sorted(glob.glob(os.path.join(D,pat))):
        j=json.load(open(p,encoding='utf-8')); f[os.path.basename(p).replace('.json','').replace('-control','')]={k:int(j['items'][k]['puntuacion']) for k in A.ITEMS}
    X=pd.DataFrame(f).T[A.ITEMS]; assert X.isin([1,2,3,4,5]).all().all(); return X
X=leer('juicios/*.json'); C=leer('control_negativo/*-control.json')
out=X.copy(); out.insert(0,'Correlativo de respuesta',out.index); out.to_csv(D+'/05_respuestas_panel.csv',index=False)
C.to_csv(D+'/05b_respuestas_control.csv')
it,esc,dim=A.ivc(X); it.to_csv(D+'/06_ivc_por_item.csv',index=False); dim.to_csv(D+'/06_ivc_por_dimension.csv',index=False)
g=A.permutacion(X); r={'global':{**esc,**g}}
for nom,k in (('modelo',lambda s:s[-1]),('perfil',lambda s:s[:2])):
    for v in sorted({k(i) for i in X.index}):
        Y=X[[k(i)==v for i in X.index]]; p=A.permutacion(Y,n_perm=20000)
        r[f'{nom}:{v}']={'n':len(Y),'media':round(Y.values.mean(),3),'% pertinente':round(float(np.isin(Y.values,(4,5)).mean()),3),'W':p['W de Kendall'],'p':p['Valor p de permutación']}
S=X.loc[C.index]; d=(C-S); man=['P4','C1','C2','S2','S3']; no=[i for i in A.ITEMS if i not in man]
r['control']={'media manipulados auténtico':round(S[man].values.mean(),3),'media manipulados control':round(C[man].values.mean(),3),
 'media no manipulados auténtico':round(S[no].values.mean(),3),'media no manipulados control':round(C[no].values.mean(),3),
 'dif por ítem':d.mean().round(2).to_dict(),'juicios manipulados que bajan':int((d[man]<0).values.sum()),'de':int(d[man].size),'pertinentes en control':int(np.isin(C[man].values,(4,5)).sum()),'pertinentes en auténtico':int(np.isin(S[man].values,(4,5)).sum()),
 'no manipulados que bajan':int((d[no]<0).values.sum()),'de_no':int(d[no].size)}
json.dump(r,open(D+'/07_resumen.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(X.to_string()); print(it[['Ítem','Jueces que lo consideran pertinente','I-CVI','Kappa modificado','Media','Mediana','Desviación típica','Mínimo','Máximo']].to_string()); print(dim.to_string()); print(json.dumps(r,ensure_ascii=False,indent=1))
