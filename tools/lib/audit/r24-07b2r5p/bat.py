# 7b2r5p step 2: the batter's own rule at second, nobody on: goes if m2 + .75 z + noise > b0 (noise bs). MLB, and ours (hb10).   python3 -W ignore bat.py > out/bat.txt
from reader import *
def fitb(x,nmx=6000):
    ids=x.id.unique(); x=x[x.id.isin(np.random.default_rng(3).choice(ids,min(nmx,len(ids)),False))]; u,inv=np.unique(x.id.values,return_inverse=True); w=(1-x.pc).values; w=w/np.bincount(inv,w)[inv]; t=x.groupby('id').tried.first().loc[u].values; m=x.m2.values
    def f(q):
        if q[1]<.03: return 1e9
        s=np.hypot(.75,q[1]); p=np.clip(np.bincount(inv,w*F((m-q[0])/s)),1e-4,1-1e-4); return -(t*np.log(p)+(1-t)*np.log(1-p)).sum()
    q,l=nm(f,np.array([.2,.35]),200,.1,.02); return q,len(u),100*t.mean()
if __name__=='__main__':
    q=pd.read_pickle('/root/w9/q-g4x.pkl'); q=q[q.kind=='b2'].copy(); q['m2']=m2_(q)
    d=both.ours('hb10',[104,105,106,107],'/root/w/r88'); print('ours, kinds:',d.kind.value_counts().to_dict()); d=d[d.kind=='b2'] if (d.kind=='b2').any() else d[:0]
    out={}
    for n,f in (('all',lambda x:x.la>-99),('10 up',lambda x:x.la>=10),('under 10',lambda x:x.la<10)):
        for w,x in (('MLB 24-25',q[q.y<2026]),('MLB 2026',q[q.y==2026])): r_=fitb(x[f(x)]); out[w,n]=r_[0]; print('  %-9s %-9s b0 %+.3f bs %.3f [%d] tried %.1f'%(w,n,*r_[0],r_[1],r_[2]))
    if len(d):
        d=d.sample(min(9000,len(d)),random_state=1).copy(); d['ab']=d.seed*1000000+d.play; d['id']=np.arange(len(d)); b=d.drop_duplicates('ab'); far=np.hypot(b.px,b.py); p=np.degrees(np.arctan2(b.px,b.py))
        b.assign(o=b.occ.astype(float),z=27.,far=far,p=p)[['ev','la','p','L','o','far','z']].values.astype('f4').tofile('/root/w9/bat-hb10.f32'); subprocess.run(['sh',HH+'/../r24-07b2r4/toss61.sh','bat-hb10',HH+'/../r24-07b2h4/arms/g4.json','12','/root/w9/bat-hb10.f32'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,stdin=subprocess.DEVNULL)
        T=tosses(b.ab.values,'bat-hb10'); x=d[['ab','id','L','v','vb','arm','tried','la','outs','occ']].merge(T,on='ab'); x=x[x.pc<.98].copy(); x['fly']=0; x['full']=0; x['two']=(x.outs==2)*1; x['m2']=m2_(x)
        for n,f in (('all',lambda x:x.la>-99),('10 up',lambda x:x.la>=10),('under 10',lambda x:x.la<10)): r_=fitb(x[f(x)]); out['ours',n]=r_[0]; print('  %-9s %-9s b0 %+.3f bs %.3f [%d] tried %.1f'%('ours',n,*r_[0],r_[1],r_[2]))
    pickle.dump(out,open('/root/w9/bat.pkl','wb'))
