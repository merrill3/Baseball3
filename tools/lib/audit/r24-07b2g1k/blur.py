# 7b2g1k job 2: is the corner's extra price a real one, or a blur in the tracked place along the bat?  A blur flattens the price read ball by ball, but not the price read across averages.   python3 -W ignore blur.py
from jamlib import *
def ols(y,X): return np.linalg.lstsq(np.column_stack([np.ones(len(y))]+X),y,rcond=None)[0]
for Y in ((2024,2025),(2026,)):
    d=get(Y); d['h']=np.arange(len(d))%2; E=[ours(d,{**M8,'seed':s},'jx') for s in (1,2)]; J=[ours(d,{'levers':{},'seed':1},'jy',True)]
    d['i6']=np.digitize(d.ins,[-.5,0,.25,.5,.75]); d['z5']=np.digitize(d.z,[1.75,2.25,2.75,3.25]); d['cell']=d.pt*30+d.i6*5+d.z5
    print('##',Y); T3={}
    for n,L in (('MLB',[d]),('m8',E),('js',J)):
        x=pd.concat([e.assign(cell=d.cell.values,corner=d.corner.values,ins=d.ins.values,batter=d.batter.values,h=d.h.values) for e in L]); x=x[(x.c==2)&x.sq.notna()&x.al.notna()]; T3[n]=x
        g=x.groupby('cell').agg(al=('al','mean'),sq=('sq','mean'),n=('sq','size'),up=('sq',lambda v:100*(v>=.8).mean())); g=g[g.n>=150]; T3[n+'g']=g
        print('  %s, cell averages (side x height x pitch), place against the share of the most kept:'%n); B=[0,23,25,27,29,31,33,35,37,39,41,44,60]
        print('    ',' ; '.join('%d-%d in %.3f, sq up %.0f (%d cells)'%(a,b,np.average(w.sq,weights=w.n),np.average(w.up,weights=w.n),len(w)) for a,b in zip(B,B[1:]) for w in [g[(g.al>=a)&(g.al<b)]] if len(w)))
        q=g[g.al<34]; s=np.polyfit(q.al,100*q.sq,1,w=np.sqrt(q.n)); lo=x[(x.al<34)]; inn=x[(x.ins>.25)&(x.al<36)]; dm=lambda v,c:v-v.groupby(c).transform('mean'); inner=x[x.ins>.25]; sb=np.polyfit(dm(inner.al,inner.cell),100*dm(inner.sq,inner.cell),1)
        res=np.std(100*q.sq-np.polyval(s,q.al)); c=[k for k in q.index if (k%30)//5>=3 and k%5>=3]; print('     points kept an inch, short of 34 in: across cells %.2f (left %.1f); ball by ball inside one cell, over .25 ft inside %.2f; corner cells off the line of the cells %+.1f'%(s[0],res,sb[0],np.average(100*q.sq[c]-np.polyval(s,q.al[c]),weights=q.n[c]) if len(c) else np.nan))
    # hitters: one half's average place told by the other half's
    x=T3['MLB']; x=x[x.ins>.25].copy(); x['a']=x.al-x.groupby('cell').al.transform('mean'); x['s']=100*(x.sq-x.groupby('cell').sq.transform('mean')); out=T3['MLB']; out=out[out.ins<=.25]; o=(100*(out.sq-out.groupby('cell').sq.transform('mean'))).groupby(out.batter).mean(); x['own']=x.batter.map(o)
    p=x.groupby(['batter','h']).agg(a=('a','mean'),s=('s','mean'),own=('own','first'),n=('a','size')).reset_index(); p=p[p.n>=40]; w=p[p.h==0].merge(p[p.h==1],on='batter'); w=w[w.own_x.notna()]
    def iv(w): 
        r=[]
        for u,v in (('x','y'),('y','x')): W_=np.sqrt(w['n_'+u].values); D=lambda c:(c-np.average(c,weights=W_**2))*W_; zz=D(w['a_'+v].values); oo=D(w['own_'+u].values); P=lambda c:c-oo*(c@oo)/(oo@oo); zz=P(zz); r.append((P(D(w['s_'+u].values))@zz)/(P(D(w['a_'+u].values))@zz))
        return np.mean(r)
    bs=[iv(w.iloc[rng.integers(0,len(w),len(w))]) for _ in range(200)]; print('  hitters (%d), balls over .25 ft inside: points kept an inch, one half told by the other: %.2f (%.2f); place of the two halves r %.2f'%(len(w),iv(w),np.std(bs),np.corrcoef(w.a_x,w.a_y)[0,1]))
    m=x; print('  the same balls, spread of the place inside a cell: MLB %.1f in, m8 %.1f, js %.1f'%(m.a.std(),*[(lambda t:(t.al-t.groupby('cell').al.transform('mean')).std())(T3[n][T3[n].ins>.25]) for n in ('m8','js')]))
