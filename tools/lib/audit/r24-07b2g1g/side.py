# 7b2g1g part 1: the pitch's side in every kind and hand pair, MLB beside a point: place and direction, 10 50 90, in five steps of side, height in three; and the slope a foot of side (weighted line through ten equal steps' middles), errors with pitchers redrawn and with hitters redrawn.   python3 -W ignore side.py POINT [2026] [tab]
import os; os.chdir('../r24-07b2g1b'); import sys; sys.path.insert(0,'.'); from door import *
nm=sys.argv[1]; Y=(2026,) if '2026' in sys.argv else (2024,2025); d=swings(None,Y); d['same']=d.same.astype(bool); d=d[(d.bat_speed>=50)].reset_index(drop=True); write(d); e=told(d,run({**setup(json.load(open('out/door-%s.json'%nm))),'seed':1},'sd%s'%Y[0])); PR=['RvR','RvL','LvL','LvR']; Q=[.1,.5,.9]; pr=((~d.R)*2+(~d.same)*1).values; K=d.k.values; I=d.ins.values
def cells(l,edges,c):
    print('##',l,nm,Y,'| MLB\'s, then ours less it; 10 50 90; place ; direction')
    for k in range(6):
        for a,b in zip(edges,edges[1:]):
            o=[]
            for p in range(4):
                w=(K==k)&(pr==p)&(c>=a)&(c<b); v=w&(d.c>0).values&d.ad.notna().values; u=w&(e.c>0).values
                if min(v.sum(),u.sum())<250: o.append('%-40s'%'too few'); continue
                A,B=d.front[v].quantile(Q).values,d.ad[v].quantile(Q).values; o.append('%s %s ; %s %s'%(T(A,'%2.0f'),T(e.front[u].quantile(Q).values-A,'%+4.1f'),T(B,'%+3.0f'),T(e.ad[u].quantile(Q).values-B,'%+4.1f')))
            print('  %-10s %4.1f to %4.1f  %s'%(KD[k],a,b,' | '.join(o)))
if 'tab' in sys.argv: cells('side, ft in',[-3,-.6,-.2,.2,.6,3],I); cells('height, ft',[0,2,3,6],d.z.values)
def sl(x,y,g=8):   # slope of the 10th, middle, 90th by side, within -1 to 1 ft
    m=np.abs(x)<=1; x,y=x[m],y[m]
    if len(x)<g*30: return np.full(3,np.nan)
    o=np.argsort(x); X=np.array_split(x[o],g); Z=np.array_split(y[o],g); xm=[t.mean() for t in X]; return np.array([np.polyfit(xm,[np.quantile(t,q) for t in Z],1)[0] for q in Q])
rng=np.random.default_rng(5); out={}; B=60
print('## slope a foot of side,',nm,Y,': MLB 10 50 90 | ours less MLB 10 50 90 (error: pitchers redrawn; hitters redrawn)')
for n,f,F_ in (('place, in','front',None),('direction, deg','ad',None)):
    print(' ',n)
    for k in range(6):
        for p in range(4):
            w=(K==k)&(pr==p); v,u=w&(d.c>0).values&d.ad.notna().values,w&(e.c>0).values
            if v.sum()<1500: continue
            s=lambda V,U:(sl(I[V],d[f].values[V]),sl(I[U],e[f].values[U])); M,O=s(np.flatnonzero(v),np.flatnonzero(u)); E=[]
            for key in ('pitcher','batter'):
                c=pd.factorize(d[key].values[w])[0]; idx=np.flatnonzero(w); od=np.argsort(c,kind='stable'); G=np.split(idx[od],np.cumsum(np.bincount(c))[:-1]); r=[]
                for _ in range(B): j=np.concatenate([G[t] for t in rng.integers(0,len(G),len(G))]); a,b=s(j[v[j]],j[u[j]]); r.append(b-a)
                E.append(np.nanstd(r,axis=0))
            out['%s %s %s'%(f,KD[k],PR[p])]=dict(M=M.tolist(),D=(O-M).tolist(),ep=E[0].tolist(),eh=E[1].tolist(),n=int(v.sum()))
            print('    %-10s %s %s | %s (%s; %s)'%(KD[k],PR[p],T(M,'%5.1f'),T(O-M,'%+5.1f'),T(E[0],'%.1f'),T(E[1],'%.1f')))
json.dump(out,open('../r24-07b2g1g/out/slopes-%s%s.json'%(nm,'26' if Y[0]==2026 else ''),'w'))
