# 7b2a: who makes the outs on low balls, by where on the field they are taken (third-base side -): outs per 100 balls there (the files don't say who).   python3 outs7.py [LO HI] NAME=DIR,DIR ..
import pandas as pd,numpy as np,sys,glob; from multiprocessing import Pool
C='events stand launch_speed launch_angle hc_x hc_y spray inplay bunt on_1b on_2b on_3b'.split(); a=sys.argv[1:]; lo,hi=(float(a.pop(0)),float(a.pop(0))) if '=' not in a[0] else (-10,10 if 'reach7' in sys.argv[0] else 6); D=np.arange(-48,49,6.); HIT=['single','double','triple','home_run']
def one(p):
    d=pd.read_csv(p,sep='\t',usecols=lambda c:c in C,low_memory=False)
    for c in C:
        if c not in('events','stand'): d[c]=pd.to_numeric(d[c],errors='coerce').astype(float) if c in d else np.nan
    d=d[(d.inplay==1)&(d.bunt!=1)&d.launch_angle.between(lo,hi)&(d.launch_speed>=80)&d.on_1b.isna()&d.on_2b.isna()&d.on_3b.isna()].copy(); d['p']=np.where(d.spray.notna(),d.spray,np.degrees(np.arctan2(d.hc_x-126,205-d.hc_y))); d['out']=~d.events.isin(HIT)&d.events.ne('field_error'); return d
if __name__=='__main__':
    R={}
    with Pool(4) as P:
        for x in a: n,v=x.split('='); R[n]=pd.concat(P.map(one,[q for w in v.split(',') for q in sorted(glob.glob(w))]))
    # every arm read at MLB's own speeds, so a softer mix can't pass for a fielder
    for s in 'RL':
        print('\n%s-handed batters, launch %g to %g, 80+ mph, bases empty; direction from '%(s,lo,hi)+' '.join('%4d'%x for x in D[:-1]))
        W=None
        for n,d in R.items():
            d=d[d.stand==s].copy(); d['c']=pd.cut(d.p,D,labels=False); d['e']=pd.cut(d.launch_speed,[80,90,98,130],labels=False); W=d.groupby('e').size()/len(d) if W is None else W; g=d.groupby(['c','e']); t=lambda m:((m.groupby([d.c,d.e]).mean()*W).groupby(level=0).sum()*100).reindex(range(16)); f=lambda v:' '.join('%4.0f'%x for x in v)
            print('%-4s all   '%n+f(t(d.out.astype(float)))+'  balls %d'%len(d))

