# 7b2u8: Hold's own rows, ours beside MLB's (663, or Savant's pitchers' tables read here with the same code). rows() is called by read670.py; alone: python3 -W ignore hold670.py DIR ARM SEED ..
from emu670 import *; from lib661 import pc,wcorr
def mlb():
    p=tab('pit','2B'); L=tab('pit','2B','All-L')[['id','y']].assign(left=1.); p=p.merge(L,on=['id','y'],how='left').fillna({'left':0}); p['t']=p.n_sb+p.n_cs; r={}
    _,s,_,se=bn(p.t,p.n_init,np.column_stack([np.ones(len(p)),p.left])); r['spread']=(s,se[-1]); z={h:p[p.left==h] for h in (0,1)}
    for h,n in ((0,'right'),(1,'left')): q=z[h]; m=q.n_cs.sum()/q.t.sum(); r['caught '+n]=(100*m,cnt(100*m,q.t.sum())); e=q[(q.t>0)&q.TG.notna()]; g=np.average(e.TG,weights=e.t); r['gain '+n]=(g,3.9/e.t.sum()**.5)
    x=[z[h].t.sum()/z[h].n_init.sum() for h in (1,0)]; r['ratio']=(x[0]/x[1],x[0]/x[1]*(1/z[0].t.sum()+1/z[1].t.sum())**.5*2**.5); return r      # the error doubled in variance for pitchers' own spread
def rows(D,arm,S,t,say):
    c=load(D,arm,S)[0]; c=c[c.base==1]; k=t[t.base==1].reset_index(drop=True); M=mlb(); k['pn']=pitnum(k); print("-- Hold's rows"); q=c.groupby(['y','p']).agg(n=('v','size'),left=('left','first'),hz=('hz','first')).join(k.groupby(['y','p']).agg(t=('out','size'),o=('out','sum'),TG=('gain','mean'))).fillna(dict(t=0,o=0)).reset_index(); big=q[q.n>=162]
    V=lambda d,*x:np.column_stack([np.ones(len(d)),d.left,*x]); b,_,_,se=bn(q.t,q.n,V(q,-q.hz)); D9=np.subtract(*np.percentile(big.hz,[90,10])); f=np.exp(b[2]*D9)
    if q.hz.std()>0: say('90th pitcher (by Hold) run on against the 10th, x',(2.26,.11),(f,f*se[2]*D9))
    e=q[q.n>=162]; x=1e2*e.t/e.n; print('   tries against of 100 pitches a man could go on, pitchers of 162 such or more, 10 50 90: '+pc(x,'%.2f'))
    _,s,_,se=bn(q.t,q.n,V(q)); say('tries against, spread between pitchers, log odds, hand held',M['spread'],(s,se[-1]))
    one=np.ones(len(k)); g=k.gain.values; B=[]; rng=np.random.default_rng(6700); ks=[np.flatnonzero(k.pn.values==i) for i in range(k.pn.max()+1)]
    say('gain allowed on tries, lasting sd, ft',(.95,.09),(lasting(k.pn.values,g,one),.05)); z=k.groupby('pn').agg(n=('out','size'),g=('gain','mean')); z=z[z.n>=5]; print('   gain allowed, 5 tries or more, 10 50 90 (MLB 8.96 10.78 12.66 right, 9.11 10.78 12.75 left): '+pc(z.g,'%.2f')+' [%d]'%len(z))
    H=[]
    for _ in range(20):         # halves at random: one half's mean reads the other's
        h=rng.integers(0,2,len(k)); a=k.assign(h=h).groupby(['pn','h']).agg(n=('out','size'),o=('out','mean'),T2=('T2','mean'),g=('gain','mean'),left=('left','first')).reset_index(); u=a.merge(a.assign(h=1-a.h),on=['pn','h'],suffixes=('','x')); u=u[(u.n>=3)&(u.nx>=3)]; w=u.n.values*1.; A=V(u); sw=w**.5; R=lambda y:y-A@np.linalg.lstsq(A*sw[:,None],y*sw,rcond=None)[0]; zz=R(u.T2x.values); H.append(((w*zz*100*u.o).sum()/(w*zz*u.T2).sum(),wcorr(u.g.values,u.gx.values,(1/(1/u.n+1/u.nx)).values),u.n.mean()*2,(100*100*.22*.78*(w*zz*zz).sum())**.5/abs((w*zz*u.T2).sum())))
    H=np.array(H).mean(0); say('a pitcher\'s lasting foot off the base, men caught of 100',(-4.0,.9),(H[0],H[3])); rr=2*H[1]/(1+H[1]); say('gain allowed on tries, whole season against another (MLB: the next year)',(.38,.06),(rr,.03)); print('     half against half r %.2f, at %.0f tries a season'%(H[1],H[2]))
    for h,n in ((0,'right'),(1,'left')):
        d=k[k.left==h]; m=100*d.out.mean(); say('gain on tries, '+n+'-handers',M['gain '+n],(d.gain.mean(),d.gain.std()/len(d)**.5)); say('caught, '+n+'-handers',M['caught '+n],(m,cnt(m,len(d))))
    x=[q.t[q.left==h].sum()/q.n[q.left==h].sum() for h in (1,0)]; say('tries against, left over right (the go table is fitted by hand)',M['ratio'],(x[0]/x[1],x[0]/x[1]*(1/q.t[q.left==0].sum()+1/q.t[q.left==1].sum())**.5*2**.5))
    o=k.pout if 'pout' in k else k.out; print('   the race itself by hand, coin out: caught right %.1f, left %.1f; flight %.3f, %.3f s; runners\' speed %.2f, %.2f'%(*[100*o[k.left==h].mean() for h in (0,1)],*[k.fl[k.left==h].mean() for h in (0,1)],*[k.v[k.left==h].mean() for h in (0,1)]))
if __name__=='__main__':
    import read668 as R; D,arm=sys.argv[1:3]; S=[int(x) for x in sys.argv[3:]]; rows(D,arm,S,tries(D,arm,S,None if arm=='who' else lev(arm)),lambda k,m,o:print(R.line(k,m,o)))
