# 7b2g1c point 4: the door's test: every gate of 07b2g1-bat-at-contact.md for a paper point, on six separate draws of 100,000 MLB swings; each cell's middle over the draws, how far it moves from one draw to the next, and by how many of its errors it passes or fails.   python3 -W ignore gates.py POINT [2026] [all]
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import sys; AV=list(sys.argv); sys.argv=['told.py','none']; src=open('told.py').read().split("print('## swings'")[0].replace("Y=(2026,) if '2026' in sys.argv else (2024,2025)","Y=YY").replace('swings(160000,Y,seed=11)','swings(1000,Y,seed=11)'); YY=(2026,) if '2026' in AV else (2024,2025); exec(src)
F=swings(None,Y).sample(frac=1,random_state=77).reset_index(drop=True); ND=6 if len(F)>=600000 else len(F)//100000
def read(e,d):
    i=(d.bat_speed>=50).values; o={}; t=lambda D,ok:D[i&ok]; ty=np.array(d.pitch_type.map(TM))
    for j,n in enumerate(NT): o['misses '+n]=100*((e.c.values[ty==j]==0).mean()-(d.c.values[ty==j]==0).mean())
    a,b=t(e,e.c>0),t(d,(d.c>0)&d.ad.notna())
    for R,s in ((True,'right'),(False,'left')):
        for k in range(6):
            x,y=a[(a.R==R)&(a.k==k)].ad.quantile([.1,.5,.9]).values,b[(b.R==R)&(b.k==k)].ad.quantile([.1,.5,.9]).values
            for q,u,v in zip(('10','50','90'),x,y): o['direction %s %s %s'%(q,s,KD[k])]=u-v
    x,y=e[i&(e.c==2)].dropna(subset=['aa','ad']),d[i&(d.c==2)&d.aa.notna()&d.ad.notna()&d.launch_angle.notna()&d.p.notna()]
    for u,w in LB3: A1,A2=x[x.la.between(u,w)].aa,y[y.launch_angle.between(u,w)].aa; o['climb span %d'%((u+w)/2)]=np.subtract(*A1.quantile([.9,.1]))-np.subtract(*A2.quantile([.9,.1])); o['climb middle %d'%((u+w)/2)]=A1.median()-A2.median()
    for R,s in ((True,'right'),(False,'left')): p1,p2=x[x.R==R],y[y.R==R]; b1,b2=np.polyfit(p1.ad,p1.aa,1),np.polyfit(p2.ad,p2.aa,1); o['tie slope %s, share'%s]=b1[0]/b2[0]-1; o['tie scatter %s, share'%s]=(p1.aa-np.polyval(b1,p1.ad)).std()/(p2.aa-np.polyval(b2,p2.ad)).std()-1
    x,y=e[(e.c==2)&(e.land.abs()<=45)],d[(d.c==2)&d.p.notna()&d.launch_angle.notna()&(d.p.abs()<=45)]; D6=np.arange(-45,46,15); LL=lambda D,c:D[D[c]>30].aa.median()-D[D[c]<-30].aa.median(); o['climb line to line']=LL(x,'land')-LL(y,'p')
    for R,s in ((True,'right'),(False,'left')): o['low balls wrong %s'%s]=wrong(x[(x.la<10)&(x.R==R)].land,y[(y.launch_angle<10)&(y.R==R)].p,D6)
    o['above 10 wrong']=wrong(x[x.la>=10].land,y[y.launch_angle>=10].p,D6); o['hard flies the other way']=100*(x[(x.ev>=95)&(x.la>25)].land<-30).mean()
    E1,E2=e[e.c==2],d[(d.c==2)&d.launch_speed.notna()&d.launch_angle.notna()]; o['exit wrong']=wrong(E1.ev,E2.launch_speed,EB); o['launch wrong']=wrong(E1.la,E2.launch_angle,LB); o['fouls']=100*(e[e.c>0].c==1).mean(); o['past a line']=100*(e[e.c>0].r==2).mean(); o['strikeouts'],o['walks']=chain(e); return o
P=[]; B0=[]; nm=AV[1]
for q in range(ND): d=F.iloc[q*100000:(q+1)*100000].reset_index(drop=True); write(d); B0.append(read(told(d,run({'seed':q+1},'gb')),d)); P.append(read(told(d,run({**(setup(json.load(open('out/door-%s.json'%nm))) if nm!='base' else {}),'seed':q+1},'gp')),d))
P,B0=pd.DataFrame(P),pd.DataFrame(B0); dl=P-B0; SB=json.loads(os.environ.get('SB','{"fouls":51.3,"strikeouts":22.7,"walks":8.4,"exit wrong":1.0,"launch wrong":2.6}'))   # the base's own seasons (546, judged): the point's change on paper is added
G={}
for c in P:
    m,s=P[c],P[c].std(ddof=1); b=B0[c]
    if c.startswith('misses'): G[c]=(m.mean(),s,abs(m.mean())-abs(b.mean()),0.,b.mean(),'no worse than the base, by its error')
    elif c in ('low balls wrong right','low balls wrong left','above 10 wrong','hard flies the other way'): G[c]=(m.mean(),dl[c].std(ddof=1),m.mean()-b.mean(),0.,b.mean(),'no worse than the base')
    elif c in SB: v=SB[c]+dl[c].mean(); lo,hi={'fouls':(50,51.5),'strikeouts':(21.8,22.9),'walks':(7.9,8.6),'exit wrong':(0,1.8),'launch wrong':(0,3.)}[c]; G[c]=(v,dl[c].std(ddof=1),max(v-hi,lo-v),0.,SB[c],'%g to %g, told for seasons'%(lo,hi))
    elif c=='past a line': continue
    else: g=1. if ' 50 ' in c else 2. if c.startswith('direction') else 1.5 if 'span' in c or 'line to line' in c else .7 if 'middle' in c else .2; G[c]=(m.mean(),s,abs(m.mean())-g,g,b.mean(),'within %g'%g)
print('## %s, %d draws of 100,000 swings of %s'%(nm,ND,Y)); bad=0
for c,(v,s,o,g,b,l) in G.items():
    se=s/np.sqrt(ND); f='FAILS by %.2f, %.1f of its errors'%(o,o/s) if o>(se*2 if g==0 and 'told' not in l else 0) else 'passes'; bad+=f[0]=='F'
    if f[0]=='F' or 'all' in AV: print('  %-30s %+6.2f (moves %.2f a draw; base %+.2f) %s | %s'%(c,v,s,b,l,f))
print('  gates failed: %d of %d; past a line %.1f (base %.1f)'%(bad,len(G),P['past a line'].mean(),B0['past a line'].mean()))
