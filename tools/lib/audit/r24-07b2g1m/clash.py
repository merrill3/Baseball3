# 593, outside answer 14's claim: do the hitter's stance and lean work against each other in ours, and does our spread between hitters shrink on slow pitches where MLB's doesn't?   python3 -W ignore clash.py [2026]   (r24-07b2g1b's env, r24-07b2g1l/out/meas-m9.json; run from this folder)
import os,sys; ME=os.path.dirname(os.path.abspath(__file__)); os.chdir(ME+'/../r24-07b2g1l'); sys.path[:0]=['.','../r24-07b2g1b']; s=open('q14.py').read(); src0=s.split("RM=np.full")[0]; exec(src0)
DUMP_=json.load(open(os.environ['DUMP']))['hit']; ln=np.array([h['bat'].get('timingLean') or 0 for h in DUMP_]); nn=np.array([h['n'] for h in DUMP_]); lsd=np.sqrt((nn*ln**2).sum()/nn.sum())
u=np.array(json.loads(subprocess.run(['node','-e',"const B=require('./tools/lib/load.js').loadCore();const o=[];for(let i=0;i<%d;i++)o.push(B.rng.create('stand'+i).normal(0,1));console.log(JSON.stringify(o))"%len(ln)],cwd=ME+'/../../../..',capture_output=True,text=True).stdout)); st=-.49*ln/lsd+.87*u
def betw(x,h,k,low=100):   # each hitter's own middle about the kind's line (pair's middle held), its true spread; and the middles
    r=left(x,k); m=~np.isnan(r); t=pd.DataFrame(dict(h=h[m],r=r[m])).groupby('h').r.agg(['mean','size','var']); t=t[t['size']>=low]; return t
tv=lambda t:np.sqrt(max(0,t['mean'].var()-(t['var']/t['size']).mean())); KK=[(0,'four-seam'),(1,'sinker'),(3,'slider'),(4,'curve'),(5,'change')]; low=60 if Y[0]==2026 else 100
def var(x,stand,lean):   # the same swings with stance ('as is', 'untied', none) and lean on or off, by hand after the fact: neither touches the ball
    h=x.hid.astype(int).values; o=x.copy(); base=x.front.values-3.1*st[h]; o['front']=base+3.1*{'as is':st,'untied':u*0+np.random.default_rng(5).normal(0,1,len(u)),'none':u*0}[stand][h]; o['ad']=x.ad.values+(0 if lean else 1.2*ln[h]); return o
print('##',Y,'our lean: sd %.2f ms, x 1.2 = %.2f degrees; stance 3.1 in; tie made by hand -.49 of the lean'%(lsd,1.2*lsd))
def res(x,h): return {k:betw(x,h,k,low) for k,_ in KK}
A=res(d,d.batter.values); print('%-34s'%'true spread of hitters\' own middles',' '.join('%10s'%n for _,n in KK),'   (hitters: %s)'%[len(A[k]) for k,_ in KK]); show=lambda n,T_:print('%-34s'%n,' '.join('%10.2f'%np.mean([tv(t[k]) for t in T_]) for k,_ in KK)); show('MLB',[A])
V={}
for n,a,b in (('ours, as built','as is',1),('stance untied from the lean','untied',1),('no stance','none',1),('no lean (stance still tied)','as is',0),('neither','none',0)): V[n]=[res(var(e,a,b),e.hid.astype(int).values) for e in E]; show(n,V[n])
print('sum: stance alone and lean alone, and what the two together ask for between them (r)')
for k,n in KK:
    al,s0,l0,no=[np.mean([tv(t[k])**2 for t in V[z]]) for z in ('ours, as built','no lean (stance still tied)','no stance','neither')]; S2,L2=s0-no,l0-no; print('  %-10s stance %.2f, lean %.2f, together %.2f; r %+.2f; if untied %.2f'%(n,S2**.5,L2**.5,al**.5,(al-no-S2-L2)/2/(S2*L2)**.5,(no+S2+L2)**.5))
def boot(T_,ks,B=400):   # slow less fast, on the hitters read on both
    r=np.random.default_rng(1); o=[]
    for t in T_:
        a,b=[t[k] for k in ks]; ix=a.index.intersection(b.index); a,b=a.loc[ix],b.loc[ix]; f=lambda j:tv(b.iloc[j])-tv(a.iloc[j]); o.append((f(np.arange(len(ix))),np.std([f(r.integers(0,len(ix),len(ix))) for _ in range(B)]),len(ix)))
    return tuple(np.mean(o,0))
print('spread on slow pitches less on four-seamers, the same hitters (error by hitters; n)')
for k,n in KK[2:]: print('  %-8s'%n,'MLB %+.2f (%.2f; %d)'%boot([A],(0,k)),'| ours as built %+.2f (%.2f; %d)'%boot(V['ours, as built'],(0,k)),'| no stance %+.2f (%.2f; %d)'%boot(V['no stance'],(0,k)),'| no lean %+.2f (%.2f; %d)'%boot(V['no lean (stance still tied)'],(0,k)))
def sl(x,k): m=((d.k==k)&(x.c>0)&x.ad.between(-60,60)&x.front.between(0,60)&d.ins.between(-1.5,1.5)).values; D=d[m]; f=x.front.values[m]-28.8; Z=dm(np.column_stack([X_(D,f),x.ad.values[m]]),[D.pr.values]); return np.linalg.lstsq(Z[:,:-1],Z[:,-1],rcond=None)[0][0],np.std(x.front.values[m])
print('the line\'s slope, degrees an inch (spread of the place, in): MLB | ours | ours with no stance'); [print('  %-10s %.2f (%.1f) | %.2f (%.1f) | %.2f (%.1f)'%(n,*sl(d,k),*sl(E[0],k),*sl(var(E[0],'none',1),k))) for k,n in KK]
j=lambda t,ks:np.corrcoef(*[t[k]['mean'].loc[t[ks[0]].index.intersection(t[ks[1]].index)] for k in ks])[0,1]; print('middles, four-seam v slider: r MLB %.2f, ours %.2f'%(j(A,(0,3)),np.mean([j(t,(0,3)) for t in V['ours, as built']])))
g=lambda x,h:pd.DataFrame(dict(h=h,f=x.front.values,a=x.ad.values,k=d.k.values,p=d.pr.values))[((x.c>0)&x.ad.notna()&x.front.notna()).values]
def tie(x,h): z=g(x,h); c=z.groupby(['k','p'])[['f','a']].transform('mean'); z['f']-=c.f; z['a']-=c.a; t=z.groupby('h').agg(f=('f','mean'),a=('a','mean'),n=('f','size')); t=t[t.n>=300]; return np.corrcoef(t.f,t.a)[0,1],t.f.std(),t.a.std(),len(t)
print('hitters\' mean place with mean direction (kind and pair held): r, spreads: MLB %.2f, %.1f in, %.1f deg (%d) | ours as built %.2f, %.1f, %.1f (%d) | untied %.2f, %.1f, %.1f (%d)'%(*tie(d,d.batter.values),*tie(E[0],E[0].hid.values),*tie(var(E[0],'untied',1),E[0].hid.values)))
