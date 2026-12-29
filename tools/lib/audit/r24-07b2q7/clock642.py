# 7b2q7 part 3, a check written after paper642.py was read: with the ball's direction, his speed and his own habit in it, does MLB's man still go by the clock (641's seconds the ball beats him to third by)?   python3 -I -W ignore clock642.py > out/clock.txt
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from habit642 import *
d=plays(); m=pd.read_pickle('/root/w/m641.pkl')[['game_pk','at_bat_number','f']]; q=d[d.v.notna()].merge(m,on=['game_pk','at_bat_number']); q=q[q.f.notna()].reset_index(drop=True); hd=habit(q); q['w']=q.pos.map({1:0,2:0,3:1,4:2,5:3,6:4}); print('plays',len(q))
def sl(k,n): 
    k=k.reset_index(drop=True); x=(k.f-k.f.mean()).values; t,e,_=run(k,x); print('  %-30s %+.2f (%.2f) log-odds a second the ball beats him by | sd of the seconds %.2f, plays %d'%(n,t[-2],e[-2],x.std(),len(k)))
sl(q,'all'); [sl(q[q.y==y],str(y)) for y in (2024,2025,2026)]
def simple(k,n):   # one fielder: slices of direction as they are, the clock beside them
    k=k[k.groupby('sl').go.transform('mean').between(.02,.98)&(k.groupby('sl').go.transform('size')>=20)].reset_index(drop=True); X=np.c_[(k.sl.values[:,None]==np.unique(k.sl))*1.,k.v-27.5,k.f-k.f.mean()]; t,e,_=fit(X,k.go.values,np.unique(k.who2,return_inverse=True)[1]); print('  %-30s %+.2f (%.2f), plays %d'%(n,t[-2],e[-2],len(k)))
for w,n in enumerate(('pitcher, catcher','first','second','third','short')): 
    if n not in ('first','second'): simple(q[q.w==w],n)
# the same on paper over our plays (paper642.py's), the clock in his going at MLB's size, one size for all and short's own
import json; from look642 import *; from habit642 import hat
H=pd.read_pickle('/root/w/H641.pkl'); X=H[(H.occ==2)&(H.arm=='hbfw')].copy(); h=json.load(open('/root/w/habit642.json')); Q=pd.read_pickle('/root/w/look642s.pkl'); K=30/28/4; r=np.random.default_rng(2); xc=q.f.mean(); k=X[X.f.notna()].reset_index(drop=True)
allx=run(q,(q.f-xc).values)[0]; nI,nP=len(KI),len(KP); P=k.pos.isin((1,2)).values; dr=k.sp.values; g=np.where(k.pos.values==6,np.where(np.degrees(np.arctan2(k.px,k.py))<-15,4,5),k.pos.map(GR0).values).astype(int); F=k.F.values
def G(t,c): z=np.where(P,hat(dr,KP)@t[nI:nI+nP],hat(dr,KI)@t[:nI])+t[nI+nP]*(k.v.values-27.5)+c*(k.f.values-xc); return np.mean([1/(1+np.exp(-(z+abs(t[-1])*r.normal(0,1,len(z))))) for _ in range(200)],0)
base=run(q)[0]; print('\nPAPER, ours of 631 to 634, second alone, a league-season: goes | outs (MLB 49) | failed throws scored a choice, no error (MLB 3.4) | short, of 100 who go, in the hole, nearer (18.2, 4.2)')
for n,w in (('direction only',G(base,0.)),('direction and the clock',G(allx,allx[-2]))):
    for l in ('.12, no spread','.12, spread read'):
        t=Q[l]; look=1-t[11:17][g]; c=0; sg=np.zeros(len(k))
        for _ in range(200): a=t[0]+t[1]*r.normal(0,1,len(k)); th=(F>a)*look*w; pr=1/(1+np.exp(-np.clip(F/.07,-40,40))); sg+=th*pr/200; c+=(th*(1-pr)*(k.m1.values>0)).sum()/200
        print('  %-24s ask %-18s %.1f | %.0f | %.1f | %.1f %.1f'%(n,l,100*w.mean(),sg.sum()*K,c*K,*(100*sg[g==j].sum()/w[g==j].sum() for j in (4,5))))
