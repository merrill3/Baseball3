# 7b2u4: STEAL.luck by least squares on the three thirds of gain (MLB 24.8 20.6 15.5, their errors), on seasons already played (emu662.py's way, 12 draws a luck, one a process): what each luck gives, and the best.   python3 -W ignore luck662.py DIR ROUND FEET SEED ..
import sys; from emu662 import *
def one(a):
    d,opp,l,feet,luck,k=a; u=np.log(d.j1/.12)/np.log(.8); m=d.m+(feet-l['feet'])*(u/27.5-(d.j1-.12)); s2=Sd(luck); seen=1/(1+np.exp(-(m+d.e)/s2)); tr=1/(1+np.exp(-m/s2)); rng=np.random.default_rng(k)
    go=np.where(seen<MIN,0,RATE*np.minimum(1,(seen-MIN)/(FULL-MIN)))*d.tab*np.exp(l['green']*(d.v1-27.5)+l['habit']*d.z); G=np.clip(go*2894*4/142931*139120/go.sum(),0,.9); t=rng.random(len(d))<G; o=t&(rng.random(len(d))<1-tr)
    x=d.assign(t=t*1,o=o*1).groupby(['r1','y']).agg(t=('t','sum'),n_cs=('o','sum')).reset_index().rename(columns={'r1':'id'}); g=opp.merge(x,on=['id','y'],how='left').fillna(dict(t=0,n_cs=0)); uu=np.log(g.j/.12)/np.log(.8); g['T1']=12+feet*uu; g['TG']=3+run(1.05-(.12+feet*(g.j-.12)),g.v); c=caught(g); return luck,[c['gain third %d'%i] for i in (1,2,3)]+[c['all out'],c['foot'],c['spread']]
if __name__=='__main__':
    D=sys.argv[1]; r=int(sys.argv[2]); feet=float(sys.argv[3]); S=[int(x) for x in sys.argv[4:]]; l=lev(r); d=load(D,r,S); Z=zmap(D,[r],S); sd=Sd(l['luck']); q=lambda x:np.log((c:=np.clip(x,.0005,.9995))/(1-c))*sd; d['m']=q(d.true); d['e']=q(d.saw)-d.m; d['z']=[Z.get(k,0.) for k in zip(d.y,d.r1)]; w=l['when']; st=L.state(d.copy()); d['tab']=np.array(w['outs'][0])[st.outs]*np.array(w['score'])[st.late,st.sc]*np.array(w['hand'][0])[st.left]; d=d[d.occ==1][['y','r1','v1','j1','m','e','z','tab']].reset_index(drop=True)
    opp=pd.concat([L._one('%s/r%d-%d.st'%(D,r,s),s)[0][['y','occ','r1','v1','j1']] for s in S]); opp=opp[opp.occ==1].groupby(['r1','y']).agg(n_init=('occ','size'),v=('v1','mean'),j=('j1','mean')).reset_index().rename(columns={'r1':'id'})
    LK=(.06,.08,.1,.12,.14,.16,.2); 
    with Pool(4) as p: z=list(p.map(one,[(d,opp,l,feet,a,k) for a in LK for k in range(12)],chunksize=3))
    M=np.array([24.8,20.6,15.5]); E=np.array([.9,.8,.7]); X=[]; print('from round %d, feet %.3f: luck | men caught by thirds of gain | in all, a foot, spread | squares over MLB\'s error'%(r,feet))
    for a in LK: v=np.mean([y for x,y in z if x==a],0); c=(((v[:3]-M)/E)**2).sum(); X.append(c); print('  %.2f | %.1f %.1f %.1f | %.1f %+.2f %.1f | %.1f'%(a,*v,c))
    p=np.polyfit(LK,X,3); g=np.linspace(.06,.2,281); print('  least at %.3f'%g[np.argmin(np.polyval(p,g))])
