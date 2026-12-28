# 7b2g1 part 1.5: how far out front each pitch type is met, for a pitcher of the batter's own hand and of the other (near's shares), and the two levels; the rest from fit46.py. A few rounds of the replay, each solved outright.   python3 -W ignore fit2.py Q.json OWN SD OUT.json
from sim46 import *
KT=dict(FF=0,FA=0,SI=1,FC=2,SL=3,ST=4,SV=4,CU=5,KC=5,CS=5,CH=6,SC=6,FS=7,FO=7); d=prep(ours('r2','104 105')); m=real(); m['t']=m.pitch_type.map(KT); q=dict(json.load(open(sys.argv[1])),own=float(sys.argv[2]),sd=float(sys.argv[3])); B=np.array([q['by'],q['by']],float); q['by']=None; W=d.attrs['W']; LV=float(os.environ.get('LEFT',0)); LT=np.zeros(8); SL=np.zeros((3,8)); KI=[0,1,2,3,3,4,5,5]
def slopes(e,c='front'):
    o=[]
    for k in range(6): x=e[e.k==k]; v=x[c]; o.append(np.linalg.lstsq(np.c_[np.ones(len(x)),np.clip(88-x.release_speed,-15,15),np.clip(x.z-2.4,-1.2,1.2),np.clip(x.ins,-1.2,1.2),x.R*1.,x.same*1.],v.clip(v.quantile(.002),v.quantile(.998)),rcond=None)[0][1:4])
    return np.array(o).T
SM=slopes(m); MP=float(os.environ.get('MPH',1)); S0=np.array([[.27,.24,.09,.16,-.09,.02],[0]*6,[0]*6])
cell=lambda x:[((x.same==s)&(x.R==R)&(x.t==t)).values for s in (True,False) for R in (True,False) for t in range(8)]
cm=cell(m); M=np.array([[m[c][i].mean()[c_] if 0 else m[c].iloc[i].mean() for c in ('ad','front','aa')] for i in cm]) if 0 else np.array([[m[c].values[i].mean() for c in ('ad','front','aa')] for i in cm]); N=np.array([i.sum() for i in cm],float)
for r in range(9):
    x=replay(d,dict(q,by2=B.tolist(),left=LT.tolist(),mph=SL[0].tolist(),high=SL[1].tolist(),inch=SL[2].tolist())); f=x.fair.values; SA=slopes(x[x.fair]); SL=np.clip(SL+(1.1*(SA+(SM-SA)*np.array([MP,1,1])[:,None]-SA)[:,KI] if r<8 and MP==1 else 0)+(1.1*(np.array([[MP],[1],[1]])*SM+np.array([[1-MP],[0],[0]])*S0-SA)[:,KI] if r<8 and MP<1 else 0),-4,4); c=[i&f for i in cell(x)]; A=np.array([[x[k].values[i].mean() for k in ('ad','front','aa')] for i in c]); n=np.array([i.sum() for i in c],float); w=np.minimum(n,3000)
    D=M-A; print('round',r,'direction less MLB, right same, left same, right other, left other:',' | '.join(T(-D[8*j:8*j+8,0],'%+4.1f') for j in range(4)))
    # unknowns: by same 8, by other 8, left 8 (shrunk), mean, cat
    P=[];Y=[]
    for i,k in enumerate(c):
        s,R=(i//8<2),(i//8)%2==0; h=W[k].mean(0); z=np.sqrt(w[i]); a=np.zeros(26); a[0 if s else 8:][:8]=h; 
        if not R: a[16:24]=h
        u=a*q['per']; u[24]=1; P.append(u*z*1.); Y.append(D[i,0]*z); P.append(a*z*.7); Y.append(D[i,1]*z*.7); u=a*q['cper']; u[25]=1; P.append(u*z*.6); Y.append(D[i,2]*z*.6)
    cur=np.r_[B.ravel(),LT,0,0]
    for i in range(24): a=np.zeros(26); a[i]=4 if i<16 else 25; P.append(a); Y.append(-cur[i]*a[i])
    v=np.linalg.lstsq(np.array(P),np.array(Y),rcond=None)[0]; B+=v[:16].reshape(2,8); LT+=v[16:24]; q['mean']+=v[24]; q['cat']+=v[25]
q.pop('by',None); q.update(by2=[[round(float(z),2) for z in b] for b in B],left=[round(float(z),2) for z in LT],mph=[round(float(z),3) for z in SL[0]],high=[round(float(z),2) for z in SL[1]],inch=[round(float(z),2) for z in SL[2]],mean=round(float(q['mean']),3),cat=round(float(q['cat']),3)); print(json.dumps(q)); json.dump(q,open(sys.argv[4],'w'))
x=replay(d,q); f=x[x.fair]
for n,k in (('ad','ad'),('front','front'),('aa','aa')):
    print(n,' || '.join('MLB %s told %s'%(T([S(m,R)[S(m,R).k==j][k].mean() for j in range(6)],'%5.1f'),T([S(f,R)[S(f,R).k==j][k].mean() for j in range(6)],'%5.1f')) for R in (True,False)))
for z in (.1,.5,.9): print('direction, %d of 100'%(100*z),' || '.join('MLB %s less %s'%(T([S(m,R)[S(m,R).k==j].ad.quantile(z) for j in range(6)],'%5.1f'),T([S(f,R)[S(f,R).k==j].ad.quantile(z)-S(m,R)[S(m,R).k==j].ad.quantile(z) for j in range(6)],'%+5.1f')) for R in (True,False)))

for c in ('front','ad','aa'): a,b=slopes(m,c),slopes(f,c); print('slopes of',c,'a mph slower, a foot up, a foot inside:',' || '.join('MLB %s told %s'%(T(a[i],'%5.2f'),T(b[i],'%5.2f')) for i in range(3)))
g=lambda e,k:(lambda w:np.sqrt(((w.front-w.groupby(['batter','y']).front.transform('mean'))**2).mean()))(e[(e.k==k)]); print('front, swings: MLB',T([g(m,k) for k in range(6)]),'told',T([g(f,k) for k in range(6)]))
