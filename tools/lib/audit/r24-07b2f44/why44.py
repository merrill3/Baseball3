# 7b2f44 (713), AFTER the fit's rows were seen: why the start back comes out under 0. Paper only, nothing chosen from it.   python3 -I -W ignore why44.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import lib44; from lib44 import *
m=mlb44(); o=ours44('t14'); X=json.load(open(W+'split44.json')); L=lambda d:d[d.who.isin(INF)&(d.la<25)].copy(); ml,ol=L(m),L(o); base=dict(split=X,race=True,brake=20,look=.6)
ml['hc']=2.495671*np.hypot(ml.hc_x-125.42,198.27-ml.hc_y); print('MLB middle feet by man, where Savant says the ball went / where the fielder is marked: '+', '.join('%s %.0f/%.0f'%(nm[p],*ml[ml.who==p][['hit_distance_sc','hc']].median()) for p in INF))
I=[[float(r.ev),float(r.la),float(np.degrees(np.arctan2(r.hc_x-125.42,198.27-r.hc_y))) if r.hc_x==r.hc_x else 0.,float(r.hc) if r.hc==r.hc else None] for r in ml.itertuples()]; json.dump(I,open(W+'fin44b.json','w')); subprocess.run(['node',H_+'/../r24-07b2x/flight644.js',W+'c44',W+'fin44b.json',W+'fout44b.json'],check=True,env=dict(os.environ,LEVERS=open(W+'arms/t14.json').read())); ml['t2']=pd.to_numeric(pd.Series(json.load(open(W+'fout44b.json')),index=ml.index),errors='coerce')
print('middle seconds by man, MLB by the first / by the mark / ours: '+', '.join('%s %.2f/%.2f/%.2f'%(nm[p],ml.tc[ml.who==p].median(),ml.t2[ml.who==p].median(),ol.tc[ol.who==p].median()) for p in INF))
bi=[((ol.tc>=a)&(ol.tc<b)).values for _,a,b in BANDS]
def pins(c): r=[sh(ml[(ml[c]>=a)&(ml[c]<b)]) for _,a,b in BANDS]; print('pins by %s: '%c+' | '.join('%.1f (%s) %.1f, %.0f of 100'%(s[0],' '.join('%.0f'%v for v in s[2]),s[1],100*((ml[c]>=a)&(ml[c]<b)).sum()/ml[c].notna().sum()) for s,(_,a,b) in zip(r,BANDS))); return r
def fit(T,n,**k):
    def f(g,u): q=some(chances(ol,dict(base,after=g,sure=u))); r=[100*q[b].mean() for b in bi]; return sum((x-t[0])**2/(t[1]**2+x*(100-x)/b.sum()) for x,t,b in zip(r,T,bi)),g,u,r
    z=min((f(g,u) for g in np.arange(-.4,.61,.04) for u in (.9,1,1.1,1.2,1.3,99)),key=lambda z:z[0]); print('%-46s after %+.2f sure %s: %s, misfit %.1f'%(n,z[1],z[2],' '.join('%.1f'%v for v in z[3]),z[0]))
T=pins('tc'); fit(T,'as fitted'); lib44.TAG=0.; fit(T,'no tag seconds (the ball only has to touch)'); lib44.TAG=.12
T2=pins('t2'); fit(T2,'seconds to where the fielder is marked')
b0=lib44.back; lib44.back=lambda F,s,v0,v:b0(F,s,0*v0,v); fit(T,'his walk already stopped when he starts back'); lib44.back=lambda F,s,v0,v:b0(F,s,v0,v)-.2; fit(T,'way back .2 s quicker (a dive)'); lib44.back=b0
F=dict(base,after=-.08,sure=1.1); P=chances(ol,F); q=some(P); c=lambda a,b,x:100*x.mean() if len(x) else 0
for n,a,b in LA[:2]:
    u=((ol.la>=a)&(ol.la<b)).values; mm=ml[(ml.la>=a)&(ml.la<b)]; s=sh(mm); print('PAPER %s: %.1f for %.1f (%s) %.1f | by base '%(n,100*q[u].mean(),s[0],' '.join('%.0f'%v for v in s[2]),s[1])+', '.join('%d: %.1f for %.1f (%.1f)'%(i,100*P[i-1][u&ol['on%d'%i].values].mean(),*sh(mm[mm['on%d'%i]],'db%d'%i)[:2]) for i in (1,2,3))+' | by man '+', '.join('%s %.1f for %.1f (%.1f)'%(nm[p],100*q[u&(ol.who==p).values].mean(),*sh(mm[mm.who==p])[:2]) for p in (3,4,6,5,1)))
oi=o[o.who.isin(INF)&(o.la>=25)]; of=o[o.who.isin((7,8,9))]; mi,mf=sh(m[m.who.isin(INF)&(m.la>=25)]),sh(m[m.who.isin((7,8,9))]); print('the look, infield at 25 up (MLB %.2f, %.2f) / outfielders (MLB %.2f, %.2f): '%(mi[0],mi[1],mf[0],mf[1])+', '.join('%.1f s %.2f/%.2f'%(g,*[100*some(chances(d,dict(base,look=g,after=-.08,sure=1.1))).mean() for d in (oi,of)]) for g in (.3,.8,1.2,1.6,2,2.5,3,4)))
g=lambda d:100*((d.g1==1)|(d.g2==1)|(d.g3==1)).mean(); print('of 100 such catches with anyone going: infield %.1f, outfield %.1f'%(g(oi),g(of)))
print('BY BASE, one number alone on all catches under 25 with a man there (a pointer, not a fit to use):')
for i in (1,2,3):
    x=ol[ol['on%d'%i]&(ol['g%d'%i]!=1)]; M=sh(ml[ml['on%d'%i]],'db%d'%i); G=np.round(np.arange(-.8,1.21,.05),2); r=[100*chances(x,dict(base,after=a))[i-1].mean() for a in G]; b=np.minimum(x['thr%d'%i],x['own%d'%i])-x.tc; w=back(base,x['s0%d'%i].values,x['v0%d'%i].values,x['v%d'%i].values)
    print('  %d: MLB %.1f (%.1f); after %.2f s; the ball at the bag after the catch, 10th/middle/90th %.2f %.2f %.2f; own foot first on %.0f of 100; the way back %.2f'%(i,M[0],M[1],np.interp(M[0],r,G),*b.quantile([.1,.5,.9]),100*(x['own%d'%i]<x['thr%d'%i]).mean(),np.median(w)))
