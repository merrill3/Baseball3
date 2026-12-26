# What a season should show, from paper: our own choice and call on an arm's places (paper10c.js), what a swing brings by place, type and strikes from arm A's seasons, walked through the counts.   python3 told.py SEASONS NAME=PAPER ..
from eyes import *
d=load(sys.argv[1]); LW={'single':.88,'double':1.25,'triple':1.58,'home_run':2.03}; D=pd.concat([pd.read_csv(f,sep='\t',usecols=['description']) for p in sys.argv[1].split(',') for f in sorted(glob.glob(p+'/pitches-*.gz'))]); 
def bx(x,z,st): i=np.where(st=='R',-x,x); return np.clip(np.floor((i+2.4)/.2),0,23).astype(int)*28+np.clip(np.floor((z+.4)/.2),0,27).astype(int)
def run(b,s,B,C,S,F,X,H,w,hr):
    "rates by count into strikeouts, walks, hit batters, homers a team-game, wOBA"
    v={0:1.}; K=W=P=O=h=0; N=0
    for i in range(4):
        for j in range(3):
            c=i*3+j; a=v.get(c,0); q=[u[c] for u in (B,C,S,F,X,H,w,hr)]; x=a/(1-q[3]) if j==2 else a; N+=x; k=q[1]+q[2]+(q[3] if j<2 else 0); P+=x*q[5]; O+=x*q[6]; h+=x*q[7]
            if j<2: v[c+1]=v.get(c+1,0)+x*k
            else: K+=x*(q[1]+q[2])
            if i<3: v[c+3]=v.get(c+3,0)+x*q[0]
            else: W+=x*q[0]
    return 100*K,100*W,100*P,37.9*h,O+.69*W+.72*P,N
f=G[d.t.values]; b=bx(d.x.values,d.z.values,d.stand.values); g=(b*3+f)*3+d.s.values; sw=d.sw.values>0; ev=d.events.fillna('').str.strip(); X=sw&ev.isin(list(LW)+['field_out','force_out','grounded_into_double_play','double_play','field_error','fielders_choice','fielders_choice_out','sac_fly','sac_bunt','triple_play','sac_fly_double_play']).values; miss=d.miss.values; foul=sw&~miss&~X; hbp=(ev=='hit_by_pitch').values; w=np.where(X,ev.map(LW).fillna(0),0.); hr=X&(ev=='home_run').values
m=len(LW); n=np.bincount(g[sw],minlength=6048); A=[np.bincount(g[sw],y[sw].astype(float),6048) for y in (miss,foul,X,w,hr)]; z=(g//9); n2=np.bincount(z[sw],minlength=672); A2=[np.bincount(z[sw],y[sw].astype(float),672) for y in (miss,foul,X,w,hr)]; al=[y[sw].mean() for y in (miss,foul,X,w,hr)]; P2=[(a+20*l)/(n2+20) for a,l in zip(A2,al)]; Q=[(a+20*np.repeat(p,9))/(n+20) for a,p in zip(A,P2)]; hn=np.bincount(z[~sw],minlength=672); HB=np.bincount(z[~sw],hbp[~sw].astype(float),672)/np.maximum(hn,1)
c=d.b.values*3+d.s.values; cn=np.bincount(c,minlength=12); mean=lambda y,k=c,q=cn:np.bincount(k,y,12)/q; real=[mean(y.astype(float)) for y in (~sw&~hbp&(d.cs.values==0),d.cs.values>0,miss,foul,X,hbp,w,hr)]; base=None; s0=run(0,0,*real); show=lambda n,r:print('%-10s strikeouts %.2f walks %.2f hit batters %.2f homers %.3f runs %+.2f pitches %.3f'%(n,*r[:4],(r[4]-s0[4])/1.2*37.9,r[5]),flush=True)
pa=ev[(ev!='')&(ev!='truncated_pa')]; print('A played: strikeouts %.2f walks %.2f'%(100*pa.str.startswith('strikeout').mean(),100*(pa=='walk').mean())); show('A, summed',s0)
for a in sys.argv[2:]:
    nm,x=a.split('='); q=pd.read_csv(x,sep='\t'); t=G[q.pitch_type.map({t:i for i,t in enumerate(T)}).values]; b=bx(q.plate_x.values,q.plate_z.values,q.stand.values); g=(b*3+t)*3+q.strikes.values; s=(q.description=='foul').values.astype(float); k=q.balls.values*3+q.strikes.values; N=np.bincount(k,minlength=12); M=lambda y:np.bincount(k,y,12)/N; hb=(1-s)*HB[b]; show(nm,run(0,0,M((1-s)*(1-q.called)-hb),M((1-s)*q.called),*[M(s*p[g]) for p in Q[:3]],M(hb),M(s*Q[3][g]),M(s*Q[4][g])))
