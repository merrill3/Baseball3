# 7b2f6f (583), 4: starts ball by ball for tossp.js, by MLB's rule (men.py, hp.py: sized on starts alone): /root/w/st-NAME.f32. S: MLB's middles and true spreads, no batter. F: the same with the batter's pull (other games), the pitcher's hand and two strikes. T: F, but the man Savant charges stands on his own Savant cell (joined balls only: the ceiling).   python3 -W ignore place.py
import sys; sys.argv=['x','YEARS=2024,2025,2026']; from men import *
import json,subprocess
SP=json.loads(subprocess.run(['node','-e','console.log(JSON.stringify(require("/root/w/c69/tools/lib/load.js").loadCore().tune.BALL.spots))'],capture_output=True,text=True).stdout); g4=json.load(open('arms/v0.json')); [SP[k.split('.')[2]][k.split('.')[3]].update({k.split('.')[4]:v}) for k,v in g4.items() if k.startswith('BALL.spots.')]
q=pd.read_pickle('/root/w/q.pkl'); n=len(q); X=np.fromfile('/root/w/q.f32','f4').reshape(-1,7); assert len(X)==n; c=pd.read_pickle('/root/w/ctx.pkl').set_index('ab'); R=q.R.values.astype(bool); bs=X[:,5].astype(int); st=np.where(bs>=2,2,np.where(bs==1,1,0)); ST3=('empty','first','other')
pu,nb=pull(q.ab,q.batter.fillna(0),q.y,q.R,q.game_pk,spray((2024,2025,2026))); tp=np.where(R,-1,1)*np.nan_to_num(np.asarray(pu,float)); ph=(q.ab.map(c.p_throws)=='R').values*1.; k2=(q.ab.map(c.strikes)==2).values*1.
B_={('3B',1):.14,('3B',0):.22,('SS',1):.26,('SS',0):.22,('2B',1):.28,('2B',0):.23}; H_={('3B',1):.5,('3B',0):.7,('SS',1):.4,('SS',0):.6,('2B',1):.2,('2B',0):1.}; K_={('3B',1):(-.3,3.7),('3B',0):(1.9,16.6)}; SDa={('3B',1):1.8,('3B',0):4.5,('SS',1):2.4,('SS',0):2.4,('2B',1):2.6,('2B',0):2.5}; SDd={('3B',1):10.1,('3B',0):17.9,('SS',1):5.,('SS',0):4.,('2B',1):4.,('2B',0):5.}
def make(kind):
    o=np.zeros((n,16),'f4')
    for m,p in enumerate(('1B','2B','3B','SS')):
        for r in (1,0):
            for s in range(3):
                k=(R==bool(r))&(st==s); d,a=SP[ST3[s]]['R' if r else 'L'][p]; sa,sd=(SDa[p,r],SDd[p,r]) if p!='1B' else (None,None); A=np.full(k.sum(),float(a)); D_=np.full(k.sum(),float(d))
                if p=='1B': o[k,0],o[k,1],o[k,2],o[k,3]=A,D_,7.5,7.5; continue
                va=sa**2
                if kind!='S':
                    e=B_[p,r]*tp[k]+H_[p,r]*(ph[k]-ph[R==bool(r)].mean()); 
                    if (p,r) in K_: e=e+K_[p,r][0]*(k2[k]-k2[R==bool(r)].mean()); f=K_[p,r][1]*(k2[k]-k2[R==bool(r)].mean()); D_=D_+f; sd=(sd**2-f.var())**.5
                    va=max(va-e.var(),.5); A=A+e
                o[k,4*m],o[k,4*m+1],o[k,4*m+2],o[k,4*m+3]=A,D_,sd,np.radians(va**.5)*d
    return o
for z in 'SF': make(z).tofile('/root/w/st-%s.f32'%z)
j=pd.read_pickle('/root/w/j.pkl'); j['ab']=j.game_pk*1000+j.at_bat_number; j=j[j.pos.between(3,6)].drop_duplicates('ab',keep=False).set_index('ab'); o=make('F'); i=q.ab.isin(j.index).values; g=j.loc[q.ab.values[i]]; r=np.random.default_rng(2); x,y=g.sx.values+7+r.uniform(-7.5,7.5,len(g)),g.sy.values-6.5+r.uniform(-7.5,7.5,len(g)); m=g.pos.values-3; w=np.where(i)[0]; o[w,4*m],o[w,4*m+1],o[w,4*m+2],o[w,4*m+3]=np.degrees(np.arctan2(x,y)),np.hypot(x,y),0,0; o.tofile('/root/w/st-T.f32'); print('balls',n,'joined',i.sum(),'| sd of the batter\'s expected pull, degrees %.1f'%np.std(tp))
