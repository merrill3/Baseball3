# 7b2r4c (570g, 7): 570's clock with no offset against Savant's own estimate (7b2f2b's reading: /root/w9/pp.pkl), third to home on a fly and two-out singles; second to third on a fly isn't in Savant's table.   python3 -W ignore gauge70.py
import seen70; from seen70 import *
p=pd.read_pickle('/root/w9/pp.pkl').drop_duplicates(['ab','kind','run']); BOTH=A+B
def get(k,ys,outs):
    x=QF[(QF.kind==k)&QF.y.isin(ys)&QF.outs.isin(outs)&((QF.la<=50) if k[0]=='f' else (QF.full==0))].merge(p[['ab','kind','run','pr','pf']],on=['ab','kind','run'],how='left').sort_values('id'); x['m']=np.asarray(spare(x,dict(PJ,ramp=(30.,120.,.35))))+(.35 if k[0]!='f' else 0); x['pr']=x.pr.clip(0,1); x['mm']=(x.m*x.w).groupby(x.id).transform('sum'); return x
C=(('home, a fly, none out','f3h',(0,)),('home, a fly, one out','f3h',(1,)),('home, a single, two out','s2h',(2,)),('third, a single, two out','s13',(2,)))
def ask(k,o): e=.17 if TO[k]==4 else .33; be=BEF[4][o] if k=='f3h' else .42 if k=='s2h' else .9; return e,np.hypot(e,.12)*zz(be)
S=lambda k:.5 if k[0]=='f' else .68
print('what the estimate is: its value, plays, went, made it, made it of those who tried')
for n,k in (('home, a fly','f3h'),('home, a single, two out','s2h'),('third, a single, two out','s13')):
    x=get(k,BOTH,(0,1) if k=='f3h' else (2,)); g=x.groupby('id')[['tried','out','pr']].first(); h=g[g.pr.notna()]; print(' ',n,'with an estimate %d of %d; went with %.0f, without %.0f | '%(len(h),len(g),100*h.tried.mean(),100*g.tried[g.pr.isna()].mean())+' | '.join('%.0f: %d, %.0f, %.0f, %.0f'%(100*a,len(z),100*z.tried.mean(),100*(z.tried-z.out).mean(),100*(1-z.out.sum()/max(1,z.tried.sum()))) for a,z in h.groupby(pd.cut(h.pr,[-.01,.1,.3,.5,.7,.9,1.01],labels=[.05,.2,.4,.6,.8,.95]))))
print('\nseconds our clock would need at the base (none added; he asks the run table\'s price; + .35 on hits is the pick-up), by Savant\'s estimate and by what they did')
for n,k,o in C:
    e,a=ask(k,o[0])
    for y,ys in Y:
        x=get(k,ys,o); x=x[x.pr.notna()]; d=Data(x); u=x.groupby('id')[['pr','tried','out']].first(); m0=x.m.values; r=[]; V=np.arange(-1.5,1.51,.02)
        c=curves(0,S(k),e,a,0,.01); f=[]
        for v in V: d.k=np.clip(((np.clip(m0+v,-5.9,5.9)+6)/.01).astype(int),0,1200); f.append(np.bincount(d.inv,d.w*c[1][d.k],d.n))
        f=np.array(f); mn=f.mean(1); at=lambda t:float(np.interp(t,mn,V)); t1,t2=u.pr.mean(),(u.tried-u.out).mean(); sl=np.gradient(mn,V)[np.abs(V-at(t1)).argmin()]; se=(u.pr.values-f[np.abs(V-at(t1)).argmin()]).std()/np.sqrt(d.n)/sl
        print('  %-26s %-6s %5d: made it %.0f, Savant %.0f, our clock with nothing %.0f | needs by Savant %+.2f (%.2f), by what they did %+.2f'%(n,y,d.n,100*t2,100*t1,100*mn[np.abs(V).argmin()],at(t1),se,at(t2)))
print('\nby seconds to spare on our clock (nothing added): plays, went, made it | Savant | ours with nothing | ours + .42 at home, + .10 at third; all years')
for n,k,o in C:
    x=get(k,BOTH,o); x=x[x.pr.notna()]; e,a=ask(k,o[0]); c=curves(0,S(k),e,a,0,.01)[1]; T=lambda v:pd.Series(x.w.values*c[np.clip(((np.clip(x.m.values+v,-5.9,5.9)+6)/.01).astype(int),0,1200)],index=x.id.values).groupby(level=0).sum(); g=x.groupby('id')[['tried','out','pr','mm']].first(); g['o0'],g['o1']=T(0),T(.42 if TO[k]==4 else .10); print(' ',n)
    for u,v in ((-3,-.8),(-.8,-.6),(-.6,-.4),(-.4,-.2),(-.2,0),(0,.2),(.2,.4),(.4,.8),(.8,4)):
        z=g[g.mm.between(u,v,inclusive='left')]
        if len(z)>=20: print('    %+.1f to %+.1f: %4d, %3.0f, %3.0f | %3.0f | %3.0f | %3.0f'%(u,v,len(z),100*z.tried.mean(),100*(z.tried-z.out).mean(),100*z.pr.mean(),100*z.o0.mean(),100*z.o1.mean()))
print('\ndoes what Savant tracks eat the offset? true seconds = clock + d + b x (Savant\'s log-odds less what our seconds foretell) + luck; goes and outs, his error held; b 0 or free')
def one3(a):
    n,k,o,y,ys=a; x=get(k,ys,o); x=x[x.pr.notna()].copy(); l=np.log(x.pr.clip(.005,.995)/(1-x.pr.clip(.005,.995))).values; mm=x.mm.clip(-1.5,2.5).values; x['z']=l-np.polyval(np.polyfit(mm,l,3),mm); e=ask(k,o[0])[0]; d=Data(x); out=[]
    for free in (0,1):
        def f(q):
            v,ls,t=q[:3]; b=q[3] if free else 0; s=np.exp(ls)
            if not(.03<s<1.6 and abs(v)<2 and abs(t)<2 and abs(b)<1): return 1e9
            d.k=np.clip(((np.clip(x.m.values+v+b*x.z.values,-5.9,5.9)+6)/.01).astype(int),0,1200); return -d.ll(curves(0,s,e,t,0,.01))
        best=min((nm(f,nm(f,np.array([v0,-.8,.1]+[.1]*free),300,.15,.02)[0],300,.06,.005) for v0 in (.1,.45)),key=lambda r:r[1]); out.append(best)
    (q0,l0),(q1,l1)=out; return '  %-26s %-6s b 0: d %+.2f, luck %.2f, asks %+.2f | b free: d %+.2f, luck %.2f, asks %+.2f, b %.2f s a log-odd, %+.1f points'%(n,y,q0[0],np.exp(q0[1]),q0[2],q1[0],np.exp(q1[1]),q1[2],q1[3],l0-l1)
for r in pool(one3,[(n,k,o,y,ys) for n,k,o in C+(('home, a fly, both','f3h',(0,1)),) for y,ys in Y]): print(r)
