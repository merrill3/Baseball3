# 7b2u3 part 3: pitchers and catchers. Savant's pitcher running-game and catcher throwing tables, 2024 to 2026. No names.   python3 -I -W ignore part3.py > out/part3.txt
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib661 import *; import pickle; rng=np.random.default_rng(6613)
I=pd.read_pickle('/root/w/ids.pkl')
def nxt(j,c,least,n):  # shared with the next year: correlation of the raw rows and the part of true variance that is shared (tries, log odds, by a joint moment)
    k=j[j[n]>=least]; k=k.merge(k.assign(y=k.y-1),on=['id','y'],suffixes=('','x')); r=np.corrcoef(k[c],k[c+'x'])[0,1]; se=np.std([np.corrcoef(k[c].values[q],k[c+'x'].values[q])[0,1] for q in (rng.integers(0,len(k),len(k)) for _ in range(200))]); return 'next year r %.2f (%.2f) [%d]'%(r,se,len(k))
for b in ('2B','3B'):
    p=tab('pit',b); L=tab('pit',b,'All-L')[['id','y']].assign(left=1); p=p.merge(L,on=['id','y'],how='left').fillna({'left':0}); p['t']=p.n_sb+p.n_cs; h=tab('pit',b,'Hold')[['id','y','n_init','L1','L2','G']].rename(columns=dict(n_init='nh',L1='H1',L2='H2',G='HG')); p=p.merge(h,on=['id','y'],how='left'); p['r']=100*p.t/p.n_init; p['one']=1.
    Q=p[p.n_init>=162]; print('\n==== TARGET %s: PITCHERS, pitcher-seasons %d (left %d), of 162 opportunities or more %d; tries %d'%(b,len(p),p.left.sum(),len(Q),p.t.sum()))
    print('  tries of 100 opportunities, 10 50 90: %s'%pc(Q.r,'%.2f')); lv=p.groupby('left')[['n_init','t','n_cs','n_pk','n_bk']].sum()
    for i,n in ((0,'right'),(1,'left')): d=p[p.left==i]; w=d.n_init; print('  %-5s: opportunities %d, tries of 100 %.2f, out of 100 tries %.1f (%.1f), picked off %.2f and balks %.2f of 1,000 opportunities; Hold: first lead %.2f, gain %.2f; tries: lead %.2f, gain %.2f'%(n,w.sum(),100*d.t.sum()/w.sum(),100*d.n_cs.sum()/d.t.sum(),100*(d.n_cs.sum()/d.t.sum()*(1-d.n_cs.sum()/d.t.sum())/d.t.sum())**.5,1000*d.n_pk.sum()/w.sum(),1000*d.n_bk.sum()/w.sum(),*[np.average(d[c][d[c].notna()],weights=d[k][d[c].notna()]) for c,k in (('H1','nh'),('HG','nh'),('T1','t'),('TG','t'))]))
    H=np.column_stack([np.ones(len(p)),p.left]); c,s,f,se=bn(p.t,p.n_init,H); print('  tries against: habit by pitcher-season in log odds, hand held, %.2f (%.2f); left less right %+.2f (%.2f); %s'%(s,se[-1],c[1],se[1],nxt(Q,'r',162,'n_init')))
    for x,n in ((0,'right'),(1,'left')): d=p[p.left==x]; c,s,f,se=bn(d.t,d.n_init,np.ones((len(d),1))); print('     %s-handers alone %.2f (%.2f)'%(n,s,se[-1]))
    for nm,cl,k,q,a in (('first lead allowed, Hold','H1','nh',Q,p),('gain allowed, Hold','HG','nh',Q,p),('lead on tries','T1','t',p[p.t>=5],p[p.t>0]),('gain on tries','TG','t',p[p.t>=5],p[p.t>0])):
        for x,n in ((0,'right'),(1,'left')):
            d=q[(q.left==x)&q[cl].notna()]; e=a[(a.left==x)&a[cl].notna()&(a[k]>0)]
            if len(d)<30: continue
            B,W=noise(e[cl],e[k]); print('  %-26s %-5s [%4d] 10 50 90: %s | true sd %.2f (one pitch %.2f) | %s'%(nm,n,len(d),pc(d[cl]),B,W,nxt(d,cl,1,k)))
    q=Q[Q.H1.notna()&Q.HG.notna()]; X=np.column_stack([np.ones(len(q)),q.left,q.H1-q.H1.mean(),q.HG-q.HG.mean()]); c0,s0,_,_=bn(q.t,q.n_init,X[:,:2]); c,s,_,se=bn(q.t,q.n_init,X); print('  tries against by what he allows on Hold: lead %+.2f (%.2f), gain %+.2f (%.2f) a ft; habit %.2f to %.2f'%(c[2],se[2],c[3],se[3],s0,s))
    e=p[(p.t>0)&p.TG.notna()]; X=np.column_stack([np.ones(len(e)),e.left,e.TG-np.average(e.TG,weights=e.t),e.T1-np.average(e.T1,weights=e.t)]); c0,s0,_,se0=bn(e.n_cs,e.t,X[:,:2],.2); c,s,_,se=bn(e.n_cs,e.t,X,.2); print('  men caught against: habit %.2f (%.2f) log odds, %.1f points sd; by the gain he allows on tries %+.3f (%.3f), lead %+.3f (%.3f) a ft, left %.2f'%(s0,se0[-1],100*s0*(m0:=e.n_cs.sum()/e.t.sum())*(1-m0),c[2],se[2],c[3],se[3],s))
    e['cr']=100*e.n_cs/e.t; print('     '+nxt(e,'cr',10 if b=='2B' else 4,'t'))
    k=tab('cat',b,''); k=k.rename(columns=dict(sb_attempts='t')); k=k[k.t>0]; c,s,f,se=bn(k.n_cs,k.t,np.ones((len(k),1)),.2); k['cr']=100*k.n_cs/k.t; m=10 if b=='2B' else 4; d=k[k.t>=3*m]
    print('  CATCHERS: catcher-seasons %d, tries %d, out of 100 %.1f; men caught: habit %.2f (%.2f) log odds, %.1f points sd; %d tries or more [%d] 10 50 90: %s; %s'%(len(k),k.t.sum(),100*k.n_cs.sum()/k.t.sum(),s,se[-1],100*s*(m1:=k.n_cs.sum()/k.t.sum())*(1-m1),3*m,len(d),pc(d.cr),nxt(k,'cr',3*m,'t')))
    print('     pop time 10 50 90: %s, %s; runner\'s distance left at the plate, true sd %.2f ft; speed of runners %s'%(pc(d.pop_time,'%.2f'),nxt(k[k.pop_time.notna()],'pop_time',3*m,'t'),noise(k.runner_distance_from_second.dropna(),k.t[k.runner_distance_from_second.notna()])[0],pc(d.seasonal_runner_speed)))
# tries against a catcher need his opportunities: Retrosheet's catcher behind the plate, a pitch at a time, over who pitched
print('\n==== TRIES AGAINST: PITCHERS AND CATCHERS ON THE SAME PLATE APPEARANCES (Retrosheet; chances of second and third by plate appearance, states and speed held as in 658)')
src=open(os.path.dirname(os.path.abspath(__file__))+'/../r24-07b2u/runner.py').read().split('B={}')[0]; pc0=pc; exec(src); pc=pc0
import glob
def catchers():
    o={}
    for y in Y:
        for f in sorted(glob.glob('/home/user/chadwickbureau/retrosheet/seasons/%d/*.EV?'%y)):
            cur=[None,None]
            for l in open(f,encoding='latin-1'):
                c=l.rstrip('\r\n').split(',')
                if c[0]=='id': g=c[1]; n=0; L=o.setdefault(g,[])
                elif c[0] in('start','sub') and c[-1].strip()=='2': cur[int(c[-3])]=c[1]
                elif c[0]=='play' and ','.join(c[6:])!='NP': L.append((int(c[1]),int(c[2]),c[3],cur[1-int(c[2])]))
    return o
K=catchers(); key={}
for g,l in K.items():
    for i,h_,bt,ct in l: key.setdefault((g,i,h_,bt),ct)
W=pd.read_pickle('/root/w/who.pkl'); W['pa']=((W.gid!=W.gid.shift())|(W.inn!=W.inn.shift())|(W.h!=W.h.shift())|(W.bat!=W.bat.shift())|(W.bend.shift()!=-1)).cumsum(); w=W.drop_duplicates('pa'); cat={a:key.get((g,i,h_,bt)) for a,g,i,h_,bt in zip(w.pa,w.gid,w.inn,w.h,w.bat)}
for base in (1,2):
    d=M['C'][(M['C'].base==base)&M['C'].v.notna()].reset_index(drop=True); d['c']=d.pa.map(cat); y=d.tr.values.astype(float); d['e1']=sg(X(d,d.v,1)@fit(X(d,d.v,1),y)); eta=np.log(d.e1/(1-d.e1)).values
    for k,l in (('p','pitcher'),('c','catcher'),('who','runner'),('opp','their club')):
        gr=(d[k].astype(str)+'/'+d.y.astype(str)).values; s=ml(eta,y,gr)[1]; g=mom(d,[k,'y'],'e1'); j=pairs(g,k); v=var(g); bt=[]
        big=g[g.n>=(60 if base==1 else 40)]; print('  base %d against %-10s habit by season, log odds %.2f; sd of its size %.2f; shared with the next year %.2f; tries over expected, 10 50 90 [%d]: %s'%(base,l,s,max(v,0)**.5,cov(j)/v,len(big),pc(big.O/big.E,'%.2f')))
    # catcher with the pitcher held: chance times the pitcher's own lean over the season without this catcher's plate appearances
    d['gp']=d.p.astype(str)+'/'+d.y.astype(str); d['gc']=d.c.astype(str)+'/'+d.y.astype(str); a=d.groupby('gp')[['tr','e1']].transform('sum'); o=d.groupby(['gp','gc'])[['tr','e1']].transform('sum'); kk=4.; lean=(a.tr-o.tr+kk)/(a.e1-o.e1+kk); s=ml(eta+np.log(lean).values,y,d.gc.values)[1]; a=d.groupby('gc')[['tr','e1']].transform('sum'); lean=(a.tr-o.tr+kk)/(a.e1-o.e1+kk); s2=ml(eta+np.log(lean).values,y,d.gp.values)[1]; print('  base %d catcher with his pitchers held (their lean without him) %.2f; pitcher with his catchers held %.2f'%(base,s,s2))
