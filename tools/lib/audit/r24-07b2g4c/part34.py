# 7b2g4c (734), parts 3, 4, 5: which swings make a hard grounder; everything together on paper; what is at risk.   python3 -I -B -W ignore part34.py (after part12.py)
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib734 import *
d=touched(); o=ourtouched(); FIT=json.load(open(W+'/fit734.json'))['B']
K3=(('all touched',lambda q:q.la>-99),('touched, hard (95 up)',lambda q:q.ev>=95),('all low',lambda q:q.la<10),('hard low',lambda q:(q.la<10)&(q.ev>=95)),('hard air 25 up',lambda q:(q.la>=25)&(q.ev>=95)),('soft low',lambda q:(q.la<10)&(q.ev<75)))
print('3. swings, fair and foul: MLB 10 50 90 | ours less MLB (error at the middle)')
for h,s in S2:
    for n,f in K3:
        i,k=(f(d)&(d.R==h)).values,(f(o)&(o.R==h)).values; r=[]
        for c,nm in (('dep','depth'),('ad','dir'),('off','att-la'),('bs','bat'),('ins','in')):
            a,e=marks(d[c].values[i],d.y.values[i],M3); b,g=marks(o[c].values[k],o.y.values[k],M3); fm_='%.2f' if c=='ins' else '%.1f'; r.append('%s %s %s (%s)'%(nm,T(a,fm_),T(b-a,fm_.replace('%','%+')),fm_%np.hypot(e[1],g[1])))
        print('  %-5s %-21s'%(s,n),' | '.join(r))
P5=lambda q:np.percentile(d.dep[d.R==q],[10,30,50,70,90])
print('price, launch under 10, fair and foul, by depth (MLB\'s 10 30 50 70 90 all touched): MLB, ours: share of low balls 95 up | mean lost | mean exit speed | bat | of all touched there, low')
for h,s in S2:
    c=P5(h)
    for j in range(6):
        v=[]
        for q in (d,o): z=q[(q.R==h)&(np.digitize(q.dep,c)==j)]; l=z[z.la<10]; v.append((100*(l.ev>=95).mean(),l.lost.mean(),l.ev.mean(),l.bs.mean(),100*(z.la<10).mean()))
        print('  %-5s %5.1f to %5.1f %5.1f %5.1f | %.3f %.3f | %5.1f %5.1f | %5.1f %5.1f | %5.1f %5.1f'%((s,([-99]+list(c))[j],(list(c)+[99])[j])+tuple(x for t in zip(*v) for x in t)))
print('4. ours through the bench, all touched (fouls drawn): hard low within 10 of center, x MLB\'s; past 30, of 1,000')
# the two hard-side moves: price = low balls weighted so exit speed (5 mph) at each depth (2 inches), side, fair or foul alike, is MLB's; draw = our depth and bat moved to MLB's marks for all touched balls of that side
rng=np.random.default_rng(3); q=d[(d.la<25)|(rng.random(len(d))<.5)].reset_index(drop=True); ol=o[o.la<25].reset_index(drop=True); dl=d[d.la<25].reset_index(drop=True); tr=places(dl)
def key(x): return (x.R*1).values*100000+(x.la>=10).values*50000+np.clip((x.dep.values+10)//3,0,24).astype(int)*100+np.clip((x.ev.values-20)//5,0,20).astype(int)
ka,kb=key(ol),key(dl); na,nb=np.bincount(ka,minlength=160000).astype(float),np.bincount(kb,minlength=160000).astype(float); g=np.arange(160000)//100; ta,tb=np.bincount(g,na),np.bincount(g,nb); w=np.where((na>0)&(ta[g]>0)&(tb[g]>0),(nb/np.maximum(tb[g],1))/(np.maximum(na,1)/np.maximum(ta[g],1)),1.)[ka].clip(0,5)
mv=ol.copy(); pq=np.arange(1,100)
for h,_ in S2:
    i,k=(d.R==h).values,(o.R==h).values; t=(mv.R==h).values; x,z=np.percentile(o.ad[k],pq),np.percentile(d.ad[i],pq); mv.loc[t,'ad']+=np.interp(ol.ad[t],x,z-x)
oz,mz=two(ol,4,True),two(mv,4,True); A=dict(today=(mix(ol,oz,TODAY),None),strays=(mix(ol,oz,FIT),None),price=(mix(ol,oz,FIT),w),draw=(mix(mv,mz,FIT),None))
def wq(a,i,wt,y,qs=Q):
    r=[]
    for t in np.unique(y):
        k=i&(y==t); x=a[:,k].ravel(); v=np.tile(np.ones(k.sum()) if wt is None else wt[k],len(a)); f=np.abs(x)<=45; x,v=x[f],v[f]; s=np.argsort(x); r.append(np.interp(np.array(qs)/100,(np.cumsum(v[s])-v[s]/2)/v.sum(),x[s]))
    return np.mean(r,0)
def shr(a,i,wt,fn): x=a[:,i].ravel(); v=np.tile(np.ones(i.sum()) if wt is None else wt[i],len(a)); f=np.abs(x)<=45; return 1000*(v[f]*fn(x[f])).sum()/v[f].sum()
fr=dl.fair.values; yo=ol.y.values
for h,s in S2:
    for p,q_ in ((95,105),(105,199),(95,199)):
        i=(fr&(dl.R==h)&(dl.la<10)&(dl.ev>=p)&(dl.ev<q_)).values; k=((ol.R==h)&(ol.la<10)&(ol.ev>=p)&(ol.ev<q_)).values; c,e=sh(np.abs(tr[:,i])<10,dl.y.values[i]); m30,e3=sh(np.abs(tr[:,i])>30,dl.y.values[i])
        print('  %-5s %d to %d MLB %.0f (%.0f) x %s | MLB %.0f (%.0f): %s'%(s,p,q_,c,e,' '.join('%s %.2f'%(n,shr(a,k,v,lambda x:np.abs(x)<10)/c) for n,(a,v) in A.items()),m30,e3,' '.join('%s %.0f'%(n,shr(a,k,v,lambda x:np.abs(x)>30)) for n,(a,v) in A.items())))
print('shape, fair: MLB 10 25 50 75 90 (error) | less MLB: '+' | '.join(A))
for h,s in S2:
    for p,q_,n in B7+[(0,0,'liners 10-25')]:
        if n[:2]=='li': i,k=(fr&(dl.R==h)&(dl.la>=10)).values,((ol.R==h)&(ol.la>=10)).values
        else: i=(fr&(dl.R==h)&(dl.la<10)&(dl.ev>=p)&(dl.ev<q_)).values; k=((ol.R==h)&(ol.la<10)&(ol.ev>=p)&(ol.ev<q_)).values
        x,e=marks(tr[:,i],dl.y.values[i]); print('  %-5s %-12s %s (%s) | %s'%(s,n,T(x),T(e,'%.1f'),' | '.join(T(wq(a,k,v,yo)-x,'%+5.1f') for a,v in A.values())))
u=o[o.la>=25].reset_index(drop=True); uz=two(u,2,True); u0,u1=mix(u,uz,TODAY),mix(u,uz,FIT)
for h,s in S2: k=(u.R==h).values; print('  %-5s air 25 up, what the strays move: %s'%(s,T(fm(u1[:,k],u.y.values[k])-fm(u0[:,k],u.y.values[k]),'%+.1f')))
print('5. under 65 mph, low, fair: share of 100 by who has it, MLB\'s own shares by place (5 degrees), side, 10 mph: P C 1B 2B 3B SS outfield')
def pk(x,R,ev): return (np.clip((x+45)//5,0,17)+18*(R*1)+36*np.digitize(ev,[45,55])).astype(int)
i=(fr&(dl.la<10)&(dl.ev<65)).values; Z=dl[i]; mp=np.zeros((108,10))
for r in tr: np.add.at(mp,(pk(np.clip(r[i],-44.9,44.9),Z.R.values,Z.ev.values),Z.man.values),1)
mp/=np.maximum(mp.sum(1,keepdims=True),1); g7=lambda v:np.append(v[1:7],v[0]+v[7:].sum())*100
k=((ol.la<10)&(ol.ev<65)).values; G=ol.fair.groupby(ol.y).size().index; gm=ol.groupby('y').game.nunique().sum(); print('  MLB      %s'%T(g7(np.bincount(Z.man.values,minlength=10)/len(Z))))
for n in ('today','strays'):
    a=A[n][0]; x=a[:,k]; f=np.abs(x)<=45; v=mp[pk(x[f],np.tile(ol.R.values[k],(4,1))[f],np.tile(ol.ev.values[k],(4,1))[f])].mean(0); un=u0 if n=='today' else u1; print('  %-8s %s | share fair %.1f | weak low fair balls a game %.2f | fouls aimed a game, all launches %.2f'%(n,T(g7(v/v.sum())),100*f.mean(),f.sum()/4/gm,((np.abs(a)>45).sum()/4+(np.abs(un)>45).sum()/2)/gm))
