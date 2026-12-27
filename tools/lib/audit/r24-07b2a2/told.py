# 7b2a2: what the new ground map does beyond the map, told on our own balls (arm g's, 104 to 107) before a season: liners and the air, fouls, exit speed among fair balls, hits by launch, outs by fielder, doubles.   python3 told.py > out/told.txt
from fit72 import *
j=json.load(open('/root/w/fit.json')); X0,X=j['old'],j['new']; r=[]
for s in (104,105,106,107):
    f='/root/w/r2/g-%d'%s; d=pd.DataFrame(np.fromfile(f+'.f32','f4').reshape(-1,34)[:,[0,2,3,5,9,8,14,15,30,7,16]].astype('f8'),columns='R ad ins aa release_speed bat_speed r p la ev h'.split()); e=np.fromfile(f+'.dir','f4').reshape(-1,10).astype('f8'); d['lean'],d['wild'],d['meant']=e[:,0],e[:,1],e[:,6]; w=np.fromfile(f+'.who','f4').reshape(-1,8); d['pos']=0.; d.loc[d.r>0,'pos']=w[:,0]+1; r.append(d)
o=pd.concat(r,ignore_index=True); o['R']=o.R==1; n=len(o); k=o[o.meant>-900].reset_index(drop=True); fp=k[(k.r==2)]; print('touched %d, not glanced %d, fair %d'%(n,len(k),len(fp)))
P={t:draw(x,k,rep=4,front=False,lean=k.lean.values,wild=k.wild.values)[0] for t,x in (('g',X0),('i',X))}; la,ev,L=k.la.values,k.ev.values,~k.R.values; m=pd.read_pickle('/root/w/m.pkl'); m=m[m.fair&m.p.notna()&m.la.notna()&m.y.isin((2024,2025))]
B=np.array([-48,-30,-15,0,15,30,48.]); h=lambda v:np.histogram(np.clip(v,-47.9,47.9),B)[0]*1.
print('fouls of touched, told: '+' '.join('%s %.2f'%(t,100*(1-(np.abs(p)<45).mean()*len(k)/n)) for t,p in P.items()),'| played %.2f'%(100*(1-len(fp)/n)))
for a,b in ((-91,10),(10,14),(14,25),(10,25),(25,50),(10,91)): i=(la>=a)&(la<b); q=h(m.p[(m.la>=a)&(m.la<b)]); print('launch %d to %d: wrong place, six steps: '%(a,b)+' '.join('%s %.2f'%(t,tv(h(p[:,i][np.abs(p[:,i])<45]),q)) for t,p in P.items()),'| g against i %.2f'%tv(*[h(p[:,i][np.abs(p[:,i])<45]) for p in P.values()]))
E_=np.arange(40,121,4.); he=lambda v:np.histogram(np.clip(v,40.1,119.9),E_)[0]*1.; q=he(m.ev[m.ev.notna()]); evs=np.tile(ev,(4,1)); print('exit speed of fair balls, wrong place: '+' '.join('%s %.2f'%(t,tv(he(evs[np.abs(p)<45]),q)) for t,p in P.items()))
# what a low ball becomes, by our own field: side, direction (3 degrees), speed, launch
lo=fp[fp.la<10]; key=lambda p,R,e,l:(np.clip((p+48)//3,0,31).astype(int),R.astype(int),np.digitize(e,[80,90,98]),np.digitize(l,[-10,-3,0,2,4,6,8])); K=key(lo.p.values,lo.R.values,lo.ev.values,lo.la.values)
def tab(v): A=np.zeros((32,2,4,8)); N=A.copy(); np.add.at(A,K,v); np.add.at(N,K,1.); g=(A.sum(3,keepdims=True)/np.maximum(N.sum(3,keepdims=True),1)); return (A+6*g)/(N+6)
i=la<10; T_=[('hits of 100',(lo.h>0)*100.),('doubles, triples of 1,000',(lo.h.isin([2,3]))*1000.)]+[('%s has it, of 1,000'%z,(lo.pos==c)*1000.) for c,z in zip(range(1,7),'P C 1B 2B 3B SS'.split())]
for z,v in T_:
    t=tab(v.values.astype(float)); r=[]
    for p in P.values(): q=p[:,i]; f=np.abs(q)<45; kk=key(q[f],np.tile(k.R.values[i],(4,1))[f],np.tile(ev[i],(4,1))[f],np.tile(la[i],(4,1))[f]); w=t[kk]; r.append(np.r_[w.mean(),[w[kk[3]==c].mean() for c in range(8)]])
    print('%-28s all, then launch from -91 -10 -3 0 2 4 6 8: g %s | i less g %s'%(z,T(r[0],'%5.1f'),T(r[1]-r[0],'%+5.1f')))
