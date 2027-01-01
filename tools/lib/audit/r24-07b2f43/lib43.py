# 7b2f43 (712): shared. MLB's low balls and t14's in the plan's bands, ours weighted to MLB's launch and speed. Counts only.
import os,sys,glob,numpy as np,pandas as pd; H_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H_+'/../r24-07b2f19'); from lib19 import mlb
SE=[631,632,633,634]; MEN=['P','C','1B','2B','3B','SS','through']; LB=['under -35','-35 to -10','-10 to 9.5']; EB=['under 60','60 to 85','85 up']; SB=['<-27','-27:-9','-9:9','9:27','27+']
lb=lambda l:np.digitize(l,[-35.5,-10.5]); eb=lambda e:np.digitize(e,[60,85]); sb=lambda d:np.digitize(d,[-27,-9,9,27]); fine=lambda e,l:np.clip(e//5,4,22).astype(int)*100+np.clip((np.round(l)+90)//5,2,19).astype(int)
def M():
    m=mlb(); m=m[m.man>0].copy(); m['who']=np.minimum(m.man-1,6); m['dir']=np.degrees(np.arctan2(m.x,m.yy)); m['ft']=np.hypot(m.x,m.yy); m['w']=1.; return bands(m)
def bands(d): d['l']=lb(d.la.values); d['e']=eb(d.ev.values); d['s']=sb(d.dir.values); d['f']=fine(d.ev.values,d.la.values); return d
def O(m,arm='t14'):
    L=[pd.DataFrame(np.fromfile('/root/w/s43/%s-%d.a'%(arm,s),'f4').reshape(-1,11).astype(float),columns='ev la code man dir sx sy met t mar re'.split()).assign(y=s) for s in SE]; o=pd.concat(L,ignore_index=True)
    o['who']=np.minimum(o.man,6).astype(int); o['ft']=np.hypot(o.sx,o.sy); o['hit']=(o.code>=8)&(o.code<=10); bands(o)
    o['w']=o.f.map(m.f.value_counts()/len(m)).fillna(0)/o.f.map(o.f.value_counts()/len(o)); k=['l','e','s']; a=m.groupby(k).size()/m.groupby(k[:2]).size(); b=o.groupby(k).w.sum()/o.groupby(k[:2]).w.sum()
    o['wd']=o.w*pd.MultiIndex.from_frame(o[k]).map(a/b).values.astype(float); return o
def sh(d,q,w='w'):   # share of 100, its error, by year or season
    W=d[w].values; q=np.asarray(q)*1.; p=(W*q).sum()/W.sum(); y=d.y.values; v=[(W*q)[y==z].sum()/W[y==z].sum() for z in np.unique(y)]; n=W.sum()**2/(W**2).sum()
    return 100*p,100*max(np.sqrt(max(p*(1-p),1e-5)/n),np.std(v,ddof=1)/np.sqrt(len(v))),[100*x for x in v]
def qt(x,w,P=(10,50,90)): i=np.argsort(x); x=np.asarray(x)[i]; c=np.cumsum(np.asarray(w)[i]); return np.interp(np.array(P)/100*c[-1],c,x)
def proof():
    g=b=0
    for f in sorted(glob.glob('/root/w/bip/bip-*.csv')): d=pd.read_csv(f,encoding='utf-8-sig',usecols=['game_pk','at_bat_number']).drop_duplicates(); g+=d.game_pk.nunique(); b+=len(d)
    N=np.array([[int(x) for x in open('/root/w/s43/t14-%d.n'%s).read().split()] for s in SE]).sum(0); print('balls in play a game, no fouls: MLB %.1f (%d games), t14 %.1f (%d games)'%(b/g,g,N[1]/N[0],N[0]))
