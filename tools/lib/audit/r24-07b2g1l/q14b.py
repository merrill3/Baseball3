# 7b2g1l, question 14: does the scatter make the 10ths? Ours' 10th with MLB's scatter, with MLB's middles by place, with MLB's places; and the line pooled, inside a hitter, and between hitters.   python3 -W ignore q14b.py [2026]
src=open('q14.py').read().split("RM=np.full")[0]; exec(src)
CE=((3,1),(4,3),(4,1),(4,0),(3,0),(3,3)); PB=[0,20,23,26,29,32,35,38,41,44,48,60]
print('##',Y,'(a) the direction\'s 10 50 90, ours less MLB: as m9 has it | with MLB\'s middle at each place | with MLB\'s scatter about the middle at each place | both | MLB\'s places too')
for k,p in CE:
    g=((d.k==k)&(d.pr==p)).values; f=lambda x:(lambda y:(y.ad.values,np.digitize(y.front.values,PB)-1))(x[g&(x.c>0).values&x.ad.notna().values&x.front.between(0,60).values]); a,ia=f(d); Qa=np.quantile(a,[.1,.5,.9]); o=[]
    for e in E:
        b,ib=f(e); n=len(PB)-1; ma,mb=[np.array([np.median(u[i==j]) for j in range(n)]) for u,i in ((a,ia),(b,ib))]; sa,sb_=[np.array([u[i==j].std() for j in range(n)]) for u,i in ((a,ia),(b,ib))]; w=(np.bincount(ia,minlength=n)/len(ia)/(np.bincount(ib,minlength=n)/len(ib)))[ib]; r=b-mb[ib]
        def wq(v,w): s=np.argsort(v); c=np.cumsum(w[s])/w.sum(); return v[s][np.searchsorted(c,[.1,.5,.9])]
        one=np.ones(len(b)); o.append([wq(v,u)-Qa for v,u in ((b,one),(b-mb[ib]+ma[ib],one),(mb[ib]+r*(sa/sb_)[ib],one),(ma[ib]+r*(sa/sb_)[ib],one),(ma[ib]+r*(sa/sb_)[ib],w))])
    o=np.mean(o,0); print('  %s %-7s %s'%(PR[p],KD[k],' | '.join(T(x,'%+.1f') for x in o)))
print('(b) degrees an inch of place, side and height held: all balls pooled (the pair\'s middle alone held) | inside one hitter | between hitters (hitters of 100 touched up, 50 in 2026; each hitter\'s mean direction on mean place): MLB, ours')
for n,ks in (('four-seam',(0,)),('slider',(3,)),('curve',(4,)),('changeup',(5,))):
    o=[]
    for x,h in [(d,d.batter.values)]+[(e,e.hid.astype(int).values) for e in E]:
        m=(d.k.isin(ks)&(x.c>0)&x.ad.notna()&x.front.between(0,60)).values; D=d[m]; C=[D.cell.values]; hh=pd.factorize(h[m])[0]; X=np.column_stack([x.front.values[m],D.ins,D.z,x.ad.values[m]]).astype(float); r=[]
        for G in (C,C+[hh]): A=dm(X,G); r.append(np.linalg.lstsq(A[:,:3],A[:,3],rcond=None)[0][0])
        A=dm(X,C); b=np.linalg.lstsq(A[:,1:3],A[:,[0,3]],rcond=None)[0]; Z_=A[:,[0,3]]-A[:,1:3]@b; t=pd.DataFrame(dict(h=hh,f=Z_[:,0],a=Z_[:,1])).groupby('h').agg(['mean','size']); t=t[t['f']['size']>=(100 if Y[0]==2024 else 50)]; r+=[np.polyfit(t['f']['mean'],t['a']['mean'],1)[0],t['f']['mean'].std(),t['a']['mean'].std(),len(t)]; o.append(r)
    u=np.mean(o[1:],0); print('  %-10s pooled %.3f, %.3f | inside %.3f, %.3f | between %.2f, %.2f (hitters\' own spread of place %.1f, %.1f in; of direction %.1f, %.1f degrees; %d, %d hitters)'%(n,o[0][0],u[0],o[0][1],u[1],o[0][2],u[2],o[0][3],u[3],o[0][4],u[4],o[0][5],u[5]))
