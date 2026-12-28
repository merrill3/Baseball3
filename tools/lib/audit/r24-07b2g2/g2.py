# 7b2g2's shared parts: MLB's swings, ours from the seasons of the read (567 to 572) and m9 on the bench of MLB's pitches, with the same names.   from g2 import *
import os,sys; ME=os.path.dirname(os.path.abspath(__file__)); AR=list(sys.argv); os.chdir(ME+'/../r24-07b2g1b'); sys.path[:0]=['.',ME]; sys.argv=['x']; os.environ.setdefault('SWEEP','1'); os.environ.setdefault('BENCH','/root/w/b90')
from door import *; NT8='FF SI FC SL ST CU CH FS'.split(); PR=['RvR','RvL','LvL','LvR']; YY=(2026,) if '2026' in AR else (2024,2025); SEEDS=[567,568,569,570,571,572]; NRE=6.4
B1=json.load(open(ME+'/../r24-07b2p2/arms/r1.json')); M9A=json.load(open(ME+'/../r24-07b2g1m/arms/m9.json'))
def pairs(x): return ((~x.R.astype(bool))*2+(~x.same.astype(bool))*1).values
def real(y=YY):
    d=swings(None,y); d['t']=d.pitch_type.map(TM); d['vz']=d.pfx_z*12; d['tow']=np.where(d.R,-1,1)*d.pfx_x*12; d['ext']=d.release_extension.where(d.release_extension>4).fillna(6.4); d['seen']=(d.n_thruorder_pitcher.fillna(1)-1).clip(0,4); d['bat']=d.bat_speed; d['ev']=d.launch_speed; d['la']=d.launch_angle; d['land']=d.p; d['miss']=(d.c==0)*100.; d['R']=d.R.astype(bool); d['same']=d.same.astype(bool); d['pr']=pairs(d); d['strikes']=d.strikes.clip(0,2); d['balls']=d.balls.clip(0,3); d['yr']=d.yr; return d
def played(arm='m9',seeds=SEEDS):
    o=[]
    for s in seeds:
        x=pd.DataFrame(np.fromfile('/root/w/ours/%s-%d.f32'%(arm,s),'f4').reshape(-1,47).astype('f8'),columns=OC+['aim','usual','lands']); pk=json.load(open('/root/w/ours/%s-%d.parks'%(arm,s))); x['parkname']=np.array([str(p) for p in pk])[x.park.astype(int)]; x=x[~x.parkname.str.contains('Vieux-Port')].copy(); x['yr']=s
        x['k']=np.array(TK)[x.t.astype(int)]; x['c']=np.array([0,1,1,2])[x.r.astype(int)]; x['R']=x.R==1; x['same']=x.R==(x.tR==1); x['pr']=pairs(x); f=x[x.k<2].groupby('pitcher').v.mean(); x['fm']=x.pitcher.map(f); x['gap']=x.fm-x.v; o.append(x)
    x=pd.concat(o,ignore_index=True); r=np.random.default_rng(5); new=arm.startswith('m9'); x['ad']=x.aim+(r.normal(0,3.8,len(x)) if new else 0); x['adt']=x.aim; x['aat']=x.aa; x['aa']=x.aa+(r.normal(0,3.6,len(x)) if new else 0); x['land']=x.lands; x['t']=x.t.astype(int); x['tow']=np.where(x.R,-1,1)*x.hx; x['ext']=60.5-(60.5-NRE)/x.perc; x['seen']=x.seen.clip(0,4); x['miss']=(x.c==0)*100.; return x[x.gap.notna()].reset_index(drop=True)
def benchm9(d,seed=2000,lev=None):   # m9 on MLB's own pitches, r1's hitters (DUMP must be r1's)
    MEAS.clear(); MEAS.update(json.load(open(ME+'/../r24-07b2g1l/out/meas-m9.json'))); q=setup(json.load(open('out/door-m8.json'))); q={**q,'levers':{**B1,**q['levers'],**(lev or {})}}; write(d); e=told(d,run({**q,'seed':seed},'g2')); 
    for c in ('t','vz','tow','ext','seen','pr','yr','pitcher','batter'): e[c]=d[c].values
    e['miss']=(e.c==0)*100.; return e
# a miss (or any 0/1) as a smooth curve of the pitch, type by type: logistic, hinges in speed, gap, place, movement, extension, a grid of the place, the count, the hand, the time through
KN={}
def X8(D,t):
    c=[np.ones(len(D))]
    for n in ('v','gap','ins','z','vz','tow','ext'):
        x=D[n].values.astype(float); kn=KN[t,n]; x=np.clip(x,kn[0],kn[-1]); c.append((x-kn[2])/(kn[-1]-kn[0])); c+=[np.maximum(0,x-k)/(kn[-1]-kn[0]) for k in kn[1:-1]]
    h=lambda x,ks:[np.interp(x,ks,np.eye(len(ks))[i]) for i in range(len(ks))]
    a=h(D.ins.values,[-1.5,-.9,-.3,.3,.9,1.5]); b=h(D.z.values,[.6,1.4,2.1,2.8,3.5,4.2]); c+=[p*q for p in a for q in b][1:]
    c+=[((D.balls==i)&(D.strikes==j)).values*1. for i in range(4) for j in range(3) if i+j]; c+=[D.same.values*1.,D.R.values*1.,(D.same&D.R).values*1.,(D.seen==1).values*1.,(D.seen>=2).values*1.,D.same.values*(D.ins.values),D.same.values*(D.z.values-2.4)]; return np.column_stack(c)
def logit(D,y,t,l2=2.):
    for n in ('v','gap','ins','z','vz','tow','ext'): KN[t,n]=np.quantile(D[n],[.002,.1,.35,.65,.9,.998])
    X=X8(D,t); b=np.zeros(X.shape[1])
    for _ in range(25):
        p=1/(1+np.exp(-np.clip(X@b,-30,30))); w=p*(1-p)+1e-6; H=(X*w[:,None]).T@X+l2*np.eye(len(b)); s=np.linalg.solve(H,X.T@(y-p)-l2*b); b+=s
        if abs(s).max()<1e-4: break
    return b
def says(D,b,t): return 1/(1+np.exp(-np.clip(X8(D,t)@b,-30,30)))
def cols(d,mv=False):   # bench2.js's columns
    write(d); a=np.concatenate([np.fromfile('%s/in%d.f32'%(W,i),'f4').reshape(-1,16) for i in range(4)]); return np.column_stack([a,d[['move','shape','dvaa','read']].values.astype('f4')]) if mv else a
def run2(a,q,name='b2'):
    P=[]; mv=a.shape[1]>16
    for i,x in enumerate(np.array_split(a.astype('f4'),4)): x.tofile('%s/%si%d.f32'%(W,name,i)); s='%s/%s%d.json'%(W,name,i); json.dump({**q,'levers':{**R2,**q['levers']},'seed':q.get('seed',7)*10+i},open(s,'w')); P.append(subprocess.Popen(['node',ME+'/bench2.js','%s/%si%d.f32'%(W,name,i),'%s/%s%d.f32'%(W,name,i),s],stderr=subprocess.PIPE,text=True,cwd=ME+'/../../../..',env={**os.environ,**({'OWNQ':'1'} if mv else {})}))
    for p in P: e=p.communicate()[1]; assert p.returncode==0,e[-1500:]
    return pd.DataFrame(np.concatenate([np.fromfile('%s/%s%d.f32'%(W,name,i),'f4').reshape(-1,11) for i in range(4)]).astype('f8'),columns='r front ad aa la ev tm land bat off hid'.split())
def m9q(): MEAS.clear(); MEAS.update(json.load(open(ME+'/../r24-07b2g1l/out/meas-m9.json'))); q=setup(json.load(open('out/door-m8.json'))); return {**q,'levers':{**B1,**q['levers']}}
