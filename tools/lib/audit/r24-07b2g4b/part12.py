# 7b2g4b (731), parts 1, 2, 5: the shape by 10 mph and by launch; MLB's swings through the engine's rule; its terms turned one at a time; balls 25 up.   python3 -I -W ignore part12.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib731 import *
m,o=mlb(),ours(); m=m[~m.high&m.la.notna()&m.ev.notna()&m.p.notna()].reset_index(drop=True); o=o[~o.high].reset_index(drop=True); F=['ad','aa','bs','ins','lost']
L=m[m.la<10].reset_index(drop=True); O=o[o.la<10].reset_index(drop=True); tp,t=tracked(L); hb=L[F].notna().all(axis=1).values
print('low balls: MLB %d, ours %d; infielders\' %.2f, on their own tracked place %.2f, no cell %.3f; with bat tracking %.3f (under 75 %.3f, 75 to 95 %.3f, 95 up %.3f)'%((len(L),len(O))+t+(hb.mean(),)+tuple(hb[((L.ev>=a)&(L.ev<b)).values].mean() for a,b,_ in B3)))
B10=[(-99,55,'under 55')]+[(a,a+10,'%d to %d'%(a,a+10)) for a in range(55,105,10)]+[(105,199,'105 up')]; cut=lambda d,a,b,R,x=-99,y=10:((d.ev>=a)&(d.ev<b)&(d.R==R)&(d.la>=x)&(d.la<y)).values
print('\n1. launch under 10: 10 25 50 75 90, degrees to pull, tracked places (error) | ours less MLB (error) | MLB\'s middle by written mark')
def line(nm,i,k):
    a,e=marks(tp[:,i],L.y.values[i]); b,f=marks(O.p.values[k],O.y.values[k]); print('  %-22s n %6d %6d MLB %s (%s) | %s (%s) | %5.1f'%(nm,i.sum(),k.sum(),T(a),T(e,'%.1f'),T(b-a,'%+5.1f'),T(np.hypot(e,f),'%.1f'),np.median(L.p[i])))
for R,s in S2:
    for a,b,n in B10+list(B3): line(s+' '+n,cut(L,a,b,R),cut(O,a,b,R))
for R,s in S2:
    for x,y,l in ((-99,-20,'under -20'),(-20,-10,'-20 to -10'),(-10,0,'-10 to 0'),(0,10,'0 to 10')):
        for a,b,n in B3: line(s[0]+' '+l+', '+n,cut(L,a,b,R,x,y),cut(O,a,b,R,x,y))
# 2. the bench
D=L[hb].reset_index(drop=True); tr=tp[:,hb]; S=json.load(open(H+'/../r24-07b2pt1/arms/joined.json'))['SWING.steer']; ad,u,ls=D.ad.mean(),D.u.mean(),D.lost.mean(); sf=lambda x:3*np.log1p(np.exp(x/3)); g=(D.u/40)**2; g=g/(1+g); tt=np.clip(-D.u,0,40)/20
third=np.percentile(D.tl.dropna(),[33.3,66.7]); tlt=np.where(D.tl<third[0],.458,np.where(D.tl<third[1],.579,.759))/.597; tlt[D.tl.isna()]=1
A=S['A']; st=S['stray']; lg=lambda x:1/(1+np.exp(-x)); pm=lg(st['at']+st['turned']*tt+st['lost']*D.lost).mean(); lo,hi=-9.,3.
for _ in range(60): mid=(lo+hi)/2; lo,hi=(mid,hi) if lg(mid+st['turned']*tt).mean()<pm else (lo,mid)
slope=lambda f:dict(bat=S['bat']*f,A=A+S['bat']*(1-f)*ad); un=S['under']-S['topped']
arms=[('ours',{}),('slope, all balls (1.24)',dict(set=slope(1.243/1.457))),('slope, low balls (1.03)',dict(set=slope(1.034/1.260))),('topped off',dict(set=dict(topped=0,under=un,A=A-S['topped']*u))),('topped by tilt',None),('scatter off',dict(wild=0)),('scatter, growth with lost off',dict(set=dict(lost=0,sd=S['sd']+S['lost']*ls))),('scatter, growth with turn off',dict(set=dict(turned=0,sd=S['sd']+S['turned']*g.mean()))),
 ('stray off',dict(set=dict(stray=dict(st,at=-99)))),('stray, growth with lost off',dict(set=dict(stray=dict(st,at=mid,lost=0)))),('ground map off',dict(set=dict(ground=S['field']))),('bat speed +.271 a mph',dict(bs=1))]
pr=json.dumps(dict(ad=round(ad,2),u=round(u,2),lost=round(ls,3),stray=round(pm,3),tilt=[round(x,1) for x in third])); print('\n2. the bench. n %d. MLB means the changes turn about: %s'%(len(D),pr)); E0=bench(D,[{}]+[a[1] for a in arms[1:4]]+[a[1] for a in arms[5:11]],8)[0]
tl,_=bench(D,[dict(tilt=1,set=dict(A=A+S['topped']*((tlt-1)*D.u).mean()))],8,tlt=tlt); bsd,_=bench(D,[{}],8,path=.271*(D.bs-D.bs.mean())); E=dict(zip([a[0] for a in arms[:4]]+[a[0] for a in arms[5:11]],E0)); E['topped by tilt']=tl[0]; E['bat speed +.271 a mph']=bsd[0]
K=O.copy(); ob=bench(K,[{}],4)[0][0]; r=np.random.default_rng(4); K['ad']+=r.normal(0,3.8,len(K)); K['u']-=r.normal(0,3.6,len(K)); oc=bench(K,[{}],4)[0][0]
print('bands: real (error) | bench less real | ours less real | ours less bench (the swings) | reading error drawn on ours moves it'); P={}
for R,s in S2:
    for a,b,n in B10+list(B3):
        i,k=cut(D,a,b,R),cut(O,a,b,R); x,e=marks(tr[:,i],D.y.values[i]); z,f=marks(E['ours'][:,i],D.y.values[i]); w,h=marks(O.p.values[k],O.y.values[k]); c=marks(oc[:,k],O.y.values[k])[0]-marks(ob[:,k],O.y.values[k])[0]; P[R,n]=x
        print('  %-5s %-9s n %5d %s (%s) | %s | %s | %s | %s'%(s,n,i.sum(),T(x),T(np.hypot(e,f),'%.1f'),T(z-x,'%+5.1f'),T(w-x,'%+5.1f'),T(w-z,'%+5.1f'),T(c,'%+.1f')))
print('shares of 1,000: middle 20 | past 30 | pulled past 20 (real, bench, ours; error of the real)')
fs=(lambda p:np.abs(p)<10,lambda p:np.abs(p)>30,lambda p:p>20)
for R,s in S2:
    for a,b,n in B3: i,k=cut(D,a,b,R),cut(O,a,b,R); print('  %-5s %-9s'%(s,n),' | '.join('%.0f %.0f %.0f (%.0f)'%(sh(f(tr[:,i]),D.y.values[i])[0],sh(f(E['ours'][:,i]),D.y.values[i])[0],sh(f(O.p.values[k]),O.y.values[k])[0],sh(f(tr[:,i]),D.y.values[i])[1]) for f in fs))
i0=~hb; print('balls without bat tracking, middle ball (tracked place), beside those with:',' | '.join('%s %s %.1f %.1f'%(s[0],n,np.median(tp[:,i0&cut(L,a,b,R)]),P[R,n][2]) for R,s in S2 for a,b,n in B3))
print('terms turned: what each moves (bench with it less bench): middle ball by 6 bands (right under 75, 75 to 95, 95 up; left the same) | 10th | 90th | middle 20 of 1,000 | rms miss of the 5 marks over the 6 bands')
def six(p): return np.array([marks(p[:,cut(D,a,b,R)],D.y.values[cut(D,a,b,R)])[0] for R,_ in S2 for a,b,_ in B3]),np.array([(np.abs(p[:,cut(D,a,b,R)])<10).mean()*1000 for R,_ in S2 for a,b,_ in B3])
z,zm=six(E['ours']); X,_=six(tr)
for n in [a[0] for a in arms]: v,vm=six(E[n]); q=v if n=='ours' else v-z; d=(v-X)**2; print('  %-30s %s | %s | %s | %s | %.1f: %s'%(n,T(q[:,2],'%+5.1f'),T(q[:,0],'%+5.1f'),T(q[:,4],'%+5.1f'),T(vm if n=='ours' else vm-zm,'%+4.0f'),d.mean()**.5,T(np.sqrt(d.mean(1)),'%.1f')))
print('where the rule misses: MLB real less bench, 10 50 90 (n), both sides')
lb=((0,.1),(.1,.2),(.2,.3),(.3,.45),(.45,1)); ub=((-99,-40),(-40,-25),(-25,-10),(-10,99))
for a,b,n in B3:
    for nm,c,bb in (('lost',D.lost,lb),('u',D.u,ub),('ad',D.ad,((-99,-10),(-10,0),(0,10),(10,99)))):
        row=[]
        for x,y in bb:
            i=((D.ev>=a)&(D.ev<b)&(c>=x)&(c<y)).values
            if i.sum()>400: q=np.percentile(tr[:,i],[10,50,90])-np.percentile(E['ours'][:,i],[10,50,90]); row.append('%g to %g: %s (%d)'%(x,y,T(q,'%+.1f'),i.sum()))
        print('  %-9s %-4s'%(n,nm),' | '.join(row))
pd.to_pickle(dict(tr=tr,be=E['ours'],hb=hb),W+'/p12.pkl')
print('\n5. launch 25 up, written marks: real | bench less real (error) | ours less real'); M=m[(m.la>=25)&m[F].notna().all(axis=1)].reset_index(drop=True); G=o[o.la>=25].reset_index(drop=True); q=bench(M,[{}],4)[0][0]; c5=bench(G,[{}],4,True,G.path,G.wild)[0][0]
for R,s in S2: i,k=(M.R==R).values,(G.R==R).values; x,e=marks(M.p.values[i],M.y.values[i]); z,f=marks(q[:,i],M.y.values[i]); w,h=marks(G.p.values[k],G.y.values[k]); print('  %-5s n %d %s | %s (%s) | %s'%(s,i.sum(),T(x),T(z-x,'%+5.1f'),T(np.hypot(e,f),'%.1f'),T(w-x,'%+5.1f'))+' | bench on ours less ours %s (what the bench leaves out)'%T(marks(c5[:,k],G.y.values[k])[0]-w,'%+5.1f'))
