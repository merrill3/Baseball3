# 612, 1: what Savant's time in the air ends at on a catch, the glove or the ground (plan-c.md). A: catches less drops with exit speed, launch, distance, direction, climb, the pitch and the park held. B: the same, catches told by how far he had to go. Five made worlds as the control.   python3 -W ignore clock612.py   (after range606.py join)
from lib6 import *; from sklearn.ensemble import HistGradientBoostingRegressor as G,HistGradientBoostingClassifier as K
m=pd.read_pickle(TMP+'/time.pkl'); m=m[(m.wall==0)&(m.home_team!='COL')&m.launch_angle.between(10,60)&m.launch_speed.between(64,114)&m.t.notna()&m.d.notna()].reset_index(drop=True); f=np.degrees(np.arctan2(m.hc_x-126,205-m.hc_y)); R=m.stand=='R'
d=pd.DataFrame(dict(ev0=m.launch_speed,la0=m.launch_angle.astype(float),p=(f*np.where(R,-1,1)).clip(-45,45),L=(~R)*1.,aa=m.attack_angle.where(m.attack_angle.between(-30,50)).fillna(4+.3*m.launch_angle),elev=m.home_team.map(ELEV).astype(float),f=f,dist=m.hit_distance_sc,y=m.y,out=m.out.astype(int),d=m.d,t=m.t-53./(m.release_speed*1.4667*.955),pt=53./(m.release_speed*1.4667*.955),back=m.back,sx=m.sx,sy=m.sy,pos=m.pos)); n=len(d); st=np.c_[d.sx,d.sy].astype(float)
def togo(r,f_): a=np.radians(f_); return np.hypot(r*np.sin(a)-st[:,0],r*np.cos(a)-st[:,1]),(r>np.hypot(st[:,0],st[:,1]))*1.
print('chances',n,'caught',round(d.out.mean(),3),'| his start is his own on the play? different starts a man and season, median',m.groupby(['y','id']).apply(lambda q:len(q[['sx','sy']].drop_duplicates())).median(),'| Savant\'s feet to go less start to landing',T((d.d-togo(d.dist,d.f)[0]).quantile([.1,.5,.9]),'%+5.1f'))
fo=np.random.default_rng(3).integers(0,4,n); BN=((10,16),(17,21),(22,27),(28,35),(36,45),(46,60),(10,27),(28,60),(10,60))
def cf(M,X,y,prob=False):
    o=np.zeros(n)
    for q in range(4): k=fo!=q; z=M().fit(X[k],y[k]); o[~k]=z.predict_proba(X[~k])[:,1] if prob else z.predict(X[~k])
    return o
def run(t,r,c,w,sel=None):   # t: the time read; r: the distance; c: caught; w: weights (kept on the list)
    g,b=togo(r,d.f); X=np.c_[d.ev0,d.la0,r,d.p,d.L,d.aa,d.elev]; S=np.c_[X,g,b]; mt=lambda:G(max_iter=300,learning_rate=.06,min_samples_leaf=60); mk=lambda:K(max_iter=200,learning_rate=.06,min_samples_leaf=80)
    et=cf(mt,X,t); ec=cf(mk,X,c,True); z=cf(mk,S,c,True); Y,C,Z=np.clip(t-et,-.5,.5),c-ec,z-cf(mt,X,z); O=[]
    for u,v in BN:
        k=(d.la0.between(u,v)).values&(w>0)&(True if sel is None else sel); a=(C[k]@Y[k])/(C[k]@C[k]); b_=(Z[k]@Y[k])/(Z[k]@C[k]); O.append((a,np.sqrt(((C[k]*(Y[k]-a*C[k]))**2).sum())/(C[k]@C[k]),b_,np.sqrt(((Z[k]*(Y[k]-b_*C[k]))**2).sum())/abs(Z[k]@C[k])))
    return np.array(O)
# MLB's chance of a catch by feet, direction back, and seconds; the seconds of a like ball (from the hits' and the catches' own mean, so an offset for all catches can't enter): time our flight says for the ball that lands there, plus its own
F0=fly(draws(d,400),'cl',parks=1); g,b=togo(d.dist,d.f); own=lambda t,r:np.c_[np.ones(n),r/100,(r/100)**2,d.la0/10,(d.la0/10)**2,(d.la0/10)**3,d.ev0/10,(d.ev0/10)**2,d.la0*d.ev0/1000,r*d.la0/3000,r*d.ev0/30000]
T0=F0.t.fillna(F0.t.mean()).values; r0=F0.r.fillna(300).values; be=np.linalg.lstsq(own(0,r0),T0,rcond=None)[0]; tf=own(0,d.dist.values)@be   # our flight's own ground time at that distance
mc=K(max_iter=250,learning_rate=.05,min_samples_leaf=80,monotonic_cst=[-1,0,1]).fit(np.c_[g,b,tf],d.out)
def world(s):
    o=fly(draws(d,410+s),'cl',parks=1); r,t=o.r.fillna(200).values,o.t.fillna(3).values; g,b=togo(r,d.f); c=(np.random.default_rng(s).random(n)<mc.predict_proba(np.c_[g,b,t])[:,1])*1; return o,r,t,c
rd=lambda t:np.round(t+d.pt,1)-d.pt   # tenths, on the whole clock
if __name__=='__main__':
    W={'made, at the ground':[],'... 2.5 ft':[],'... 5 ft':[],'... ground, .10 s cut':[]}; TR=[]
    for s in range(5):
        o,r,t,c=world(s); t2,t5=o.t2.fillna(3).values,o.t5.fillna(3).values; one=np.ones(n); TR.append([(t5-t)[(c==1)&d.la0.between(*u)].mean() for u in BN])
        for k,x in zip(W,(t,np.where(c==1,t2,t),np.where(c==1,t5,t),t-.1*c)): W[k].append(run(rd(x),r,c,one)[:,[0,2]])
    print('launch                  ',' '.join('%6s'%('%d-%d'%u) for u in BN)); print('true, 5 ft up           ',T(np.mean(TR,0),'%+6.3f')); q={k:np.array(v) for k,v in W.items()}
    M=run(d.t.values,d.dist.values.astype(float),d.out.values,np.ones(n))
    for j,l in ((0,'A'),(1,'B')):
        print(l,'seconds, catches less drops')
        for k,v in q.items(): print('  %-22s'%k,T(v[:,:,j].mean(0),'%+6.3f')); print('  %-22s'%'   error of the mean',T(v[:,:,j].std(0,ddof=1)/5**.5,'%6.3f'))
        print('  %-22s'%'MLB',T(M[:,2*j],'%+6.3f')); print('  %-22s'%'   error',T(M[:,2*j+1],'%6.3f')); g0,g5=q['made, at the ground'][:,:,j].mean(0),q['... 5 ft'][:,:,j].mean(0); h=lambda v:5*(v-g0)/(g5-g0)
        print('  height read, ft: the 2.5 ft world',T(h(q['... 2.5 ft'][:,:,j].mean(0)),'%5.1f'),'| MLB',T(h(M[:,2*j]),'%5.1f'),'| error',T(abs(5*M[:,2*j+1]/(g5-g0)),'%5.1f'))
        for y in (2024,2025,2026): v=run(d.t.values,d.dist.values.astype(float),d.out.values,np.ones(n),(d.y==y).values); print('     MLB %d, ft'%y,T(h(v[:,2*j]),'%5.1f'))
