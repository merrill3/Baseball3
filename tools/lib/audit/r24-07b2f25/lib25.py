# 7b2f25 (694): shared. 693's lib24 (MLB's low balls with places; ours on the lists' squares), ours joined row for row to rec15's legs, the cells, and the like-for-like sums. Counts only.
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../r24-07b2f24')); from lib24 import *
G=dict(d1=8.5,tc=2.09); EV=[60,70,80,90,100]; LA=[-30,-10,0]; FT=[75,90,105,120,135]
LEG={9:'how',15:'race',16:'had',17:'up',18:'ran',19:'xfer',21:'tft',22:'tsec',23:'cov',24:'tb',25:'t1',26:'carry',27:'base',28:'mar',29:'arm',30:'feet'}
def legs(arm='t5'):   # ours() keeps rec666's rows in order; rec15's rows are the same balls (launch under 9.5): joined by order inside a season, checked on exit speed
    o=ours(arm); o=o[o.la<9.5].reset_index(drop=True); L=[]
    for s in SE: a=np.fromfile(W+'s15/%s-%d.f32'%(arm,s),'f4').reshape(-1,31).astype(float); x=np.fromfile(W+'s15/%s-%d.f32.x'%(arm,s),'f4').reshape(-1,3).astype(float); L.append(np.c_[a,x,np.full(len(a),s)])
    a=np.concatenate(L); assert len(a)==len(o) and (np.abs(a[:,0]-o.ev)<1e-4).all() and (a[:,34]==o.y).all(),'rows differ'
    for i,n in LEG.items(): o[n]=a[:,i]
    o['h2f']=a[:,31]; o['lost']=a[:,32]; o['r']=np.hypot(o.x,o.z); return o
def blur(o,share=.7,seed=9):   # p3b.py's way: the 15 ft squares, and an untracked play borrows a like one's place
    q=o.reset_index(drop=True); r=np.random.default_rng(seed); n=len(q); F=lambda v,a:np.round((v-a)/15)*15+a+r.uniform(-7.5,7.5,n); trk=r.random(n)<share; X,Z=F(q.x.values,7),F(q.z.values,-6.5); q['px'],q['pz']=X,Z
    for _,g in q.groupby([q.man,q.hit,q.err,q.L,np.digitize(q.ev,[75,90])]):
        a,b=g.index[trk[g.index]],g.index[~trk[g.index]]
        if len(a) and len(b): c=r.choice(a,len(b)); q.loc[b,'px'],q.loc[b,'pz']=X[c],Z[c]
    q['r']=np.hypot(q.px,q.pz); return q
def men(): 
    m=placed(mlb()); n=len(m); m=m[m.man.between(3,6)&~m.of].reset_index(drop=True); m['r']=np.hypot(m.px,m.pz); return m,n
cell=lambda d:np.digitize(d.ev,EV)*1000+np.digitize(d.la,LA)*100+np.digitize(d.r,FT)*10+d.man
def like(m,o,keep,n,w='hit',least=20,add=None):   # ours less MLB in each kept cell, on MLB's balls: of 1,000 of MLB's low balls; error from the seasons; and both rates on the same mix
    a,b=cell(m),cell(o); A=m.groupby(a)[w].agg(['mean','size']); B=o.groupby(b)[w].agg(['mean','size']); k=[c for c in A.index if c in B.index and (keep is None or c in keep) and A['size'][c]>=least and B['size'][c]>=least]; k=np.array(k); N=A['size'][k]
    p=lambda d,c:d.groupby(c)[w].mean().reindex(k); out={}
    for man in (3,4,5,6):
        i=k[k%10==man]; nn=N[i].values; T=nn.sum(); f=lambda d,c:np.nansum((d.groupby(c)[w].mean().reindex(i).fillna(A['mean'][i] if d is m else B['mean'][i]).values)*nn)/max(T,1)
        ma=np.array([np.nansum(m[m.y==y].groupby(a[m.y==y])[w].mean().reindex(i).fillna(A['mean'][i]).values*nn)/max(T,1) for y in Y]); oa=np.array([np.nansum(o[o.y==s].groupby(b[o.y==s])[w].mean().reindex(i).fillna(B['mean'][i]).values*nn)/max(T,1) for s in SE])
        M,O=(A['mean'][i].values*nn).sum()/max(T,1),(B['mean'][i].values*nn).sum()/max(T,1); vm=max(ma.var(ddof=1)/3,(A['mean'][i]*(1-A['mean'][i])*nn).sum()/max(T,1)**2); vo=max(oa.var(ddof=1)/4,(B['mean'][i]*(1-B['mean'][i])*nn**2/B['size'][i]).sum()/max(T,1)**2)
        out[man]=dict(M=100*M,O=100*O,yrs=100*ma,se=100*np.sqrt(vm),s1000=1000*(O-M)*T/n,e1000=1000*np.sqrt(vm+vo)*T/n,T=T)
    return out,k
