# 7b2u13 part 3: 674's reader (the new rows, the 22 judged, the guards) for this folder's arms, then the handed starts and who goes, ours beside MLB's.   python3 -W ignore new676.py ARM[,ARM] SEED ..
import sys; from emu676 import *; import runpy; ARMS=sys.argv[1].split(','); S=[int(x) for x in sys.argv[2:]]; OM=json.load(open(H5+'/out/mlb676.json')); MT=lists()
for arm in ARMS:
    f=lev5(arm)['feet'] if arm!='who' else .435; rows671.ours.__defaults__=(f,)+rows671.ours.__defaults__[1:]
    sys.argv=['new674.py',DD,arm]+[str(s) for s in S]; runpy.run_path(H5+'/../r24-07b2u12/new674.py',run_name='__main__')
def se(num,den,y): return max(1000*max(num,1)**.5/den,float(np.std(y,ddof=1))/len(y)**.5)
X={}
for arm in ARMS:
    pw,nc,a=played_who(arm,S); b=band(a.v); by=np.array([[1000*a.t[(b==i)&(a.y==s)].sum()/a.n_init[(b==i)&(a.y==s)].sum() for i in range(5)] for s in S]); q=a[a.n_init>=162]; cy=np.array([curve(q.t[q.y==s],q.n_init[q.y==s]) for s in S]); k=len(S)**.5
    X[arm]=dict(band=[(pw['band %d'%i],by[:,i].std(ddof=1)/k) for i in range(5)],cur=[(pw['runner '+c],cy[:,i].std(ddof=1)/k) for i,c in enumerate(CUR)])
    O=oursT(arm,S); Z=[season((DD,arm,s)) for s in S]; ch=pd.concat([z['c'] for z in Z]); n={h:(ch.left==h).sum() for h in (0,1)}; O['k']=kind(O.T2,OM['mean'])
    X[arm]['hand']={(h,i):(1000*((O.left==h)&(O.k==i)).sum()/n[h],1000*max(((O.left==h)&(O.k==i)).sum(),1)**.5/n[h]) for h in (0,1) for i in range(3)}; X[arm]['bk']={(b,i):0 for b in range(5) for i in range(3)}
    vb=band(O.v); X[arm]['bk']={(b,i):((q:=((vb==b)&(O.k==i)).sum()),1000*q/nc[b],1000*max(q,1)**.5/nc[b]) for b in range(5) for i in range(3)}; X[arm]['O']=O
def line(nm,m,o): print('  %-26s MLB %6.2f (%.2f) | '%(nm,*m)+' | '.join('%s %6.2f (%.2f) %+5.1f'%(a,*x,(x[0]-m[0])/np.hypot(m[1],x[1])) for a,x in o.items()))
print('\nTRIES OF 1,000 CHANCES BY SPEED BAND (MLB delayed out)'); [line(BANDS[i],OM['bands']['all tries'][i],{a:x['band'][i] for a,x in X.items()}) for i in range(5)]
g={a:sum(x['band'][i][0]*OM['w'][i] for i in range(5))/sum(OM['bands']['all tries'][i][0]*OM['w'][i] for i in range(5)) for a,x in X.items()}; print('  the same, ours scaled to MLB\'s total (%s)'%' '.join('%s x%.3f'%(a,1/v) for a,v in g.items())); [line(BANDS[i],OM['bands']['all tries'][i],{a:(x['band'][i][0]/g[a],x['band'][i][1]/g[a]) for a,x in X.items()}) for i in range(5)]
print('TRIES OF 100 CHANCES BY RUNNER (162 chances or more)'); [line(c,OM['curve'][i],{a:x['cur'][i] for a,x in X.items()}) for i,c in enumerate(CUR)]
print("BY KIND AND THE PITCHER'S HAND, of 1,000 chances (ours: chances of second with first alone or first and third)"); [line(kn+', '+('right','left')[h],OM[kn][h],{a:x['hand'][h,i] for a,x in X.items()}) for i,kn in enumerate(KINDS) for h in (0,1)]
print('BY KIND AND SPEED'); [line(kn+', '+BANDS[b],OM['bands'][kn][b],{a:x['bk'][b,i][1:] for a,x in X.items()}) for i,kn in enumerate(KINDS) for b in range(5)]
print("THE FOOT BESIDE THE EARLY BREAKS' SHARE (tries 10, 8, 6 ft or more ahead at the catch left out)"); G=dict(MLB=MT,**{a:x['O'] for a,x in X.items()}); rg=lambda k:k.assign(g=pd.factorize(k.g)[0])
for a,k in G.items():
    e=k.T2-OM['mean']>=12; big=(k.T2-OM['mean']>=6)&~e; x=k.d-k.d.mean(); print('  %-4s early breaks %.2f of 100 tries, big jumps %.2f (caught %.1f) | foot between tries: all %s'%(a,100*e.mean(),100*big.mean(),100*k.out[big].mean(),'; '.join('%s %.2f (%.2f)'%(n,*within(rg(k[m]))) for n,m in (('all',e|~e),('early out',~e),('10',x>-10),('8',x>-8),('6',x>-6)))))
    print('       feet to go 5 10 25 50 75 90 95: %s; 90th less 10th %.2f; at release sd %.2f, 5 to 95: %s; under 6 ft: sd %.2f'%(pcs(k.d,Q,'%.1f'),np.subtract(*np.percentile(k.d,[90,10])),k.T2.std(),pcs(k.T2,Q,'%.1f'),k.T2[k.T2-OM['mean']<6].std()))
    if a!='MLB': y=[within(rg(k[k.y==s]))[0] for s in S]; print('       foot between tries by season %s'%' '.join('%.1f'%v for v in y))
