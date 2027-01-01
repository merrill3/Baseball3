# 7b2f52 (720), part 3 and the hits: balls had within 5 degrees of where the man stands (his mean spot by side and state): feet from stand to ball along the line home, + he came in; hits charged to the man nearest the line.   python3 -I -W ignore part3.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib52 import *
m=prep(M(),1); D={a:prep(O(a),0) for a in ('off','t16f')}; W1={a:rew1(m,D[a])[0] for a in D}; F=open(OUT+'part3.txt','w'); G=open(OUT+'named3.txt','w')
def both(*a): print(*a); print(*a,file=G)
def sp(d,w):   # mean standing spot by man, side, state: from the starts on balls he had
    k=(d.man.between(3,6)&d.trk).values&(w>0); x=d[k].assign(w_=w[k]); u=x.groupby(['man','L','st']).apply(lambda z:pd.Series(dict(sx=np.average(z.sx,weights=z.w_),sy=np.average(z.sy,weights=z.w_)))); return u
SETS=[('MLB',m,m.w.values)]+[x for a in D for x in ((a,D[a],np.ones(len(D[a]))),(a+' bat',D[a],W1[a]))]; R={}
for nm,d,w in SETS:
    u=sp(d,w); i=pd.MultiIndex.from_arrays([d.man.clip(3,6),d.L,d.st]); v=u.reindex(i); R[nm]=dict(md=np.hypot(v.sx,v.sy).values,mb=dg(v.sx,v.sy).values,sr=np.hypot(d.sx,d.sy).values,sb=dg(d.sx,d.sy).values)
for st in (0,1,'all'):
    for p,n in MEN[:4]:
        for s,a,b in SPD:
            both_=both if s=='all' or (p==5 and st==0) else (lambda *z:print(*z,file=F)); both_('== %s, %s, %s: came in, feet, 10 25 50 75 90 (50th by year) | from his own start that play | stood (mean, 50th) | ball 50th'%(n,'all' if st=='all' else STN[st],s))
            for nm,d,w in SETS:
                if nm=='off bat': continue
                r=R[nm]; k=((d.man==p)&d.trk&(d.ev>=a)&(d.ev<b)&((d.st==st) if st!='all' else True)).values&(w>0); k1=k&(np.abs(d.b.values-r['mb'])<5); k2=k&(np.abs(d.b.values-r['sb'])<5); c1,c2=(r['md']-d.r.values),(r['sr']-d.r.values); y=d.y.values
                both_('   %-9s n%6d %s (%s) | %s (%s) | %.0f %.0f | %.0f'%(nm,k1.sum(),' '.join('%.0f'%x for x in wq(c1[k1],w[k1],(10,25,50,75,90))),' '.join('%.0f'%wq(c1[k1&(y==t)],w[k1&(y==t)],(50,))[0] for t in sorted(set(y))),' '.join('%.0f'%x for x in wq(c2[k2],w[k2],(10,25,50,75,90))),' '.join('%.0f'%wq(c2[k2&(y==t)],w[k2&(y==t)],(50,))[0] for t in sorted(set(y))),np.average(r['md'][k1],weights=w[k1]),wq(r['sr'][k2],w[k2],(50,))[0],wq(d.r.values[k1],w[k1],(50,))[0]))
# hits charged to the man nearest the line
h_=(held(m.bases)); both('== hits of 1,000 low balls charged to the man nearest the line (caught balls out), all states')
S_=[x for x in SETS]; A_={}
for nm,d,w in S_:
    u=sp(d,w); V=np.zeros((len(d),4)); 
    for i,p in enumerate((3,4,5,6)): v=u.reindex(pd.MultiIndex.from_arrays([np.full(len(d),p),d.L,d.st])); V[:,i]=np.hypot(v.sx,v.sy).values*np.sin(np.radians(np.clip(d.g.values-dg(v.sx,v.sy).values,-85,85)))
    j=np.abs(V).argmin(1); A_[nm]=(j+3,np.abs(V).min(1))
al=lambda d:np.ones(len(d),bool)
for p,n in MEN[:4]+[(0,'all')]:
    r=[share(d,w,d.hit.values&((A_[nm][0]==p) if p else True),al(d)) for nm,d,w in S_]; both('  %-7s MLB %s | %s'%(n,fr([x/1 if not isinstance(x,list) else x for x in r[0]]),' | '.join('%s %s%s'%(S_[i][0],fr(r[i]),star(r[i],r[0])) for i in range(1,5))))
both('== balls nearest his line of 100 low balls; hits of 100 by feet aside of his mean spot: 0-8 8-16 16-24 24-32 32+')
for p,n in MEN[:4]:
    for nm,d,w in S_:
        j,f=A_[nm]; q=j==p; both('  %-7s %-9s share %.1f | %s'%(n,nm,share(d,w,q,al(d))[0],'  '.join('%.1f e%.1f (%.0f)'%(*share(d,w,d.hit.values,q&(f>=a)&(f<b))[:2],share(d,w,(f>=a)&(f<b),q)[0]) for a,b in ((0,8),(8,16),(16,24),(24,32),(32,999)))))
both('== through the middle: of 1,000 low balls, direction within 5 degrees of centre: balls | hits')
for nm,d,w in S_: k=(d.g.abs()<5).values; both('  %-9s %s | %s'%(nm,fr(share(d,w,k,al(d))),fr(share(d,w,k&d.hit.values,al(d)))))
