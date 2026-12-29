# 7b2q10: one season (build seed 651) of the built js/, read as 646 read its arms: rows() of lib643.py and the fit of read646.py's first section, with his Daring and the build's own chance from the log. MLB's plays aren't needed (their figures: 646).   python3 -I -W ignore read656.py ARM=FILE.nf ..
import sys,os,types,numpy as np,pandas as pd; H=os.path.dirname(os.path.abspath(__file__))
m=types.ModuleType('lib639'); m.np=np; m.pd=pd; m.OUTP=(); sys.modules['lib639']=m   # lib639.py opens MLB's pages when loaded; nothing here uses them
sys.path[:0]=[H+'/../r24-07b2q8',H+'/../r24-07b2q7']; import lib643; from lib643 import *; import habit642 as hb
N=json.load(open(H+'/../r24-07b2q9/arms/second3-js.json'))['BALL.second']; OUT=json.loads(os.popen('node %s/../r24-07b2f2-turn/parks.js %s/../../../..'%(H,H)).read()); print('parks left out',OUT)
def load(f): q=pd.DataFrame(np.fromfile(f,'f4').reshape(-1,42).astype('f8'),columns=C+['u','p3']); q=q[(q.i==1)&(q.la<9.5)&~q.park.isin(OUT)&(q.outs<2)].reset_index(drop=True); q['y']=651; q['who2']=q.id; q['P']=q.pos.isin((1,2)); q['short']=q.pos==6; return q
T={}
for a,f in (x.split('=') for x in sys.argv[1:]):
    q=load(f); print('\n%s: plays %d'%(a,len(q))); k=q[(q.occ==2)&(q.code!=4)&q.short].copy(); k['sl']=np.clip(np.digitize(k.sp,E)-1,0,9); g=k.groupby('sl').go; k=k[g.transform('mean').between(.02,.98)&(g.transform('size')>=20)].reset_index(drop=True)
    X=np.c_[(k.sl.values[:,None]==np.unique(k.sl))*1.,k.v-27.5,k.F-k.F.mean()]; t,e,_=hb.fit(X,k.go.values,np.unique(k.who2,return_inverse=True)[1]); print('  short\'s slope by the clock %+.2f (%.2f), plays %d'%(t[-2],e[-2],len(k)))
    w=np.ones(len(q)); T[a]=rows(q,w)
    if q.p3.notna().any():
        z=base(q,N)+np.where(q.short,N['clock']*q.F.values+hat(q.sdir.values,N['KI'])@np.array(N['turn']),0); p=sg(z+N['own']*q.u.values); print('  the build\'s chance against the sheet\'s formula worked here: most apart %.1e'%np.abs(p-q.p3).max())
        d=q.drop_duplicates('id'); print('  Daring over the %d runners seen: mean %+.2f sd %.2f, none 0: %s'%(len(d),d.u.mean(),d.u.std(),(d.u!=0).all())); o=(q.open==1).values; go=(q.go==1).values; th=pth(q,N); b=o&go&(q.choice!=4).values&(q.occ==2).values
        print('  way not open: %d plays, went %d'%((~o).sum(),go[~o].sum())); print('  who has it: plays, went of 100, its own chance (error), errors apart | thrown at him, expected')
        for n,s in [('all',o|~o)]+[(n,q.pos.isin(ps).values) for n,ps in WHO]: x=s&o; e1=(p*(1-p))[x].sum()**.5; print('    %-17s %5d %5.1f %5.1f (%.1f) %+.1f | %3d %.1f'%(n,x.sum(),100*go[x].mean(),100*p[x].mean(),100*e1/x.sum(),(go[x].sum()-p[x].sum())/e1,(q.choice==3).values[s&b].sum(),th[s&b].sum()))
        R=np.random.default_rng(656); S=[]
        for _ in range(400): q2=q.assign(go=np.where(o,(R.random(len(q))<p)*1.,q.go)); S.append(rows(q2,w)['between runners'])
        print('  between runners, the same balls and runners with the going drawn again 400 times: mean %.1f sd %.1f'%(np.mean(S),np.std(S)))
print('\nrows of 642 and 646 (one season; counts carry the root of the count as error)\n  %-38s %s'%('',' '.join('%10s'%a for a in T)))
for k in T[list(T)[0]]: print('  %-38s %s'%(k,' '.join('%10.1f'%T[a][k] for a in T)))
