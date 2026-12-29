# 7b2q4 part 4: our grounders to an infielder with a runner who isn't forced, from rec637.js's .ev files, as mlb639.py's rows. Writes /root/w/o639-ARM.pkl.   python3 -I -W ignore ours639.py ARM /root/w/r639/ARM-631.ev ..
import json,sys,numpy as np,pandas as pd,collections
from concurrent.futures import ProcessPoolExecutor as Pool
INF={'P':1,'C':2,'1B':3,'2B':4,'3B':5,'SS':6}
def season(f):
    rows=[]; n=collections.Counter(); s=int(f[-6:-3])
    def game(g,X):
        n['games']+=1; X=[x for x in X if not x['foul']]; j=0; sc=[0,0]
        for e in g['log']:
            pre=list(sc); 
            if e.get('sc'): sc[e['h']]+=len(e['sc'])
            if e['e']!='pa' or 'bb' not in e: continue
            x=X[j]; j+=1
            if x['bat']!=e['b']: n['tie']+=1
            on=[a is not None for a in x['on']]; occ=on[0]+2*on[1]+4*on[2]
            if occ not in (2,4,5,6) or x['fd'] not in INF or x['c'] or x['la']>=9.5: continue
            E=x['ex']; th=[q[2] for q in E if q[0]=='throw']; o=[(q[3],q[2]) for q in E if q[0]=='out']; at={k:next((b for i,b in o if i==x['on'][k-1]),None) for k in (1,2,3) if on[k-1]}
            rows.append(dict(y=s,occ=occ,outs=x['o'],pos=INF[x['fd']],dir=x['sp'],ft=np.hypot(*x['at']) if x['at'] else np.nan,ev=x['ev'],la=x['la'],inning=x['i'],diff=pre[1-x['h']]-pre[x['h']],park=g['park'],code=x['code'],eB=x['bt'],going=len(x['going']),
              throw1=th[0] if th else 0,nthrow=len(th),err=x['code']=='E' or bool(x['err']),**{'e%d'%k:x['rn'][k-1] for k in (1,2,3)},**{'a%d'%k:at.get(k) for k in (1,2,3)}))
        if j!=len(X): n['left']+=1
    g=None;X=[]
    for l in open(f):
        d=json.loads(l)
        if d['k']=='g':
            if g: game(g,X)
            g,X=d,[]
        else: X.append(d)
    game(g,X); return rows,n
if __name__=='__main__':
    with Pool(4) as p: q=list(p.map(season,sys.argv[2:]))
    d=pd.DataFrame([r for a in q for r in a[0]]); print([dict(a[1]) for a in q],len(d)); print(d.park.nunique(),sorted(d.park.unique(),key=str)[:40]); print(d.code.value_counts().to_dict()); d.to_pickle('/root/w/o639-%s.pkl'%sys.argv[1])
