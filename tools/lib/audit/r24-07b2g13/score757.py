# 757 part 4, run only after parts 1 to 3 are pushed: today's game (joined3, seasons 631 to 634) by the ruler, as recorded and with 1.0 mph of tracker noise added to the bat's speed.   python3 -I -B -W ignore score757.py
import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib757 import *; import sim757 as Z, misses757 as MI
SD=L5.SEEDS; CUT,HO=pd.read_pickle(W+'/hold757.pkl'); N=100
def ours():
    d=pd.concat([pd.DataFrame(np.fromfile(W+'/s749/joined3-%d.sw.f32'%s,'f4').reshape(-1,46).astype(float),columns=L5.SW).assign(y=s) for s in SD],ignore_index=True); d=d[d.high!=1].reset_index(drop=True); t=d.type.round().astype(int)
    d['gm']=pd.factorize(d.y*1e6+d.game)[0]; d['res']=np.where(d.route==0,0,np.where(d.route>=6,2,1)); d['kind']=np.where(t<=2,0,np.where(t>=6,2,1)); d['who']=pd.factorize(d.y*1e5+d.who.astype(int))[0]; d['unit']=d.who*2+(d.R==1); d['la']=np.round(d.la); d['ev']=np.round(d.ev,1); d['odd']=0; return d
def one(a): i=a; r=np.random.default_rng([757,9,i]); return [S.rows(np.bincount(r.choice(g,len(g)),minlength=S.ng)) for g in GA]
if __name__=='__main__':
    K0,K=json.load(open(W+'/k757.json')); ER={}; o=ours(); print('ours: swings',len(o),'games a season',*(o[o.y==s].gm.nunique() for s in SD),'| unread fouls',int(np.isnan(o.la[o.res==1]).sum())); R={}
    for t,nz in (('as recorded',0),('tracker 1.0 added',1.)):
        q=setup(own(o,noise=nz),CUT); S=Side(q,HO).groups(); GA=[np.flatnonzero(S.gy==s) for s in SD]; Y=np.stack([S.rows((S.gy==s).astype(float)) for s in SD]); v=S.rows(np.ones(S.ng))
        with Pool(4) as P: b=np.array(P.map(one,range(N)))
        ER[t]=type('E',(),dict(__matmul__=lambda s,T,b=b,Y=Y:(b@T,Y@T)))(); e=np.maximum(np.sqrt((b.std(0,ddof=1)**2).sum(0))/4,Y.std(0,ddof=1)/2); h=np.hypot(e,Z.eJ); d1,d2=(v-p for p in (Z.p['judged'],Z.p2['judged'])); z=np.where(d1*d2<=0,0,np.where(np.abs(d1)<np.abs(d2),d1,d2))/h; z=np.where(np.abs(d1-d2)<1e-9,d1/h,z); c,f=Z.cnt(z); c1=Z.cnt(d1/h)[0]; R[t]=(v,e,z)
        print('\nTODAY\'S GAME,',t); [print('  %s: past two %d of %d (way 1 alone %d), past four %d, largest %.1f | k by plan.md %d (raised twice %d; C and D have none): %s'%(g,c[i],Z.SIZE[i],c1[i],(np.abs(z[G==g])>4).sum(),np.abs(z[G==g]).max(),K0[i],K[i],'PASSES' if c[i]<=K[i] and not f[i] else 'FAILS')) for i,g in enumerate(GS)]
    with open(os.path.dirname(os.path.abspath(__file__))+'/out/ours.txt','w') as F:
        print('group | row | MLB JUDGED, way 2 | ours as recorded, its error, miss in errors | with 1.0 mph added',file=F)
        for j,(g,t,u) in enumerate(NM): print(g,'| %-26s'%(t+', '+u),'| %8.3f %8.3f'%(Z.p['judged'][j],Z.p2['judged'][j]),*('| %8.3f %.3f %+6.1f'%tuple(x[j] for x in R[k]) for k in R),file=F)
    print('\nmisses of 100 swings a mph, ours (misses: where the bat would have met it)'); q=setup(own(o),CUT); q['dep']=q['dep'].where(q.res>0,q['dep']); print('  missed swings with a depth: %.1f of 100'%(100*q.dep[q.res==0].notna().mean())); MI.table(q,SD)
    KA=json.load(open(W+'/kafter757.json')); Z.__dict__.update({}); print('\nby the forms chosen after (rows past two, largest):')
    import after757 as AF
    for lv,nm in ((False,'cap 6'),(True,'level, cap 6')):
        for t,(v,e,z) in R.items():
            if lv: AF.level(True); v2=AF.LT@v; es=ER[t]@AF.LT.T; e2=np.maximum(np.sqrt((es[0].std(0,ddof=1)**2).sum(0))/4,es[1].std(0,ddof=1)/2); d1,d2=v2-Z.p['judged'],v2-Z.p2['judged']; z=np.where((d1*d2<=0)&(np.abs(d1-d2)>1e-9),0,np.where(np.abs(d1)<np.abs(d2),d1,d2))/np.hypot(e2,Z.eJ)
            c,m=AF.count(z); print('  ',nm,t,'k',dict(zip(GS,KA[nm])),' '.join('%s %d, %.0f %s;'%(GS[i],c[i],m[i],'passes' if c[i]<=KA[nm][i] and m[i]<=6 else 'FAILS') for i in range(6)))
