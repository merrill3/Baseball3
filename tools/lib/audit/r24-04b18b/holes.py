# Where hard and slow grounders get through: MLB's (mlbg.py) beside arms or tossed cells. In 1,000 grounders: through to the outfield / infield hits / errors (state.md 508).
#   SCR=.. python3 holes.py ARM:901-904,cell:NAME,..  [LOW HIGH]     tables: speed by degrees from the nearest infielder's average spot; launch by the same at 95+ mph; launch by speed
import sys,os,json,numpy as np,pandas as pd; H=__file__.rsplit('/',2)[0]; S=os.environ['SCR']
def mlb(): d=pd.read_pickle(S+'/m/mlbg.pkl'); d=d[~d.bunt]; return pd.DataFrame(dict(ev=d.ev,la=d.la,pull=d.pull,off=d.off.abs(),hit=d.k.between(1,3),of=d['loc']>=7,err=d.err,who=d['loc'],L=d.stand=='L',run=d.run,r=d.r,k=d.k)),d.games.iloc[0]*2
s=pd.read_csv(H+'/r24arch/data/mlb-spots.csv'); s=s[s.pos.isin(['1B','2B','3B','SS'])]; s=s.assign(w=s.n*s.degrees).groupby(['bat_side','runners','pos'])[['n','w']].sum(); s=s.w/s.n; SP=json.load(open(H+'/r24-04b18m/spots.json'))
def ours(q,byrun=False):   # q: ball.js's recorder rows
    c=q[:,5].astype(int); L=q[:,4]>0; a=q[:,2]; on=q[:,9].astype(int); run=np.where(on==0,0,np.where(on==1,1,27)); off=np.full(len(q),99.)
    for l,b in((0,'R'),(1,'L')):
        for p in('1B','2B','3B','SS'):
            for r in(0,1,27): w=(L==l)&(run==r); off[w]=np.minimum(off[w],abs(a[w]-(s[b,r,p] if byrun else SP[b][p][1])))
    return pd.DataFrame(dict(ev=q[:,0],la=q[:,1],pull=np.where(L,a,-a),off=off,hit=(c>=8)&(c<11),of=q[:,6]>5,err=c==ERR,who=q[:,6]+1,L=L,run=run,k=np.where(c>=8,c-7,0)))
import re; C=json.loads(re.search(r"CODE = (\[[^\]]*\])",open(S+'/c2/js/core/ball.js').read())[1].replace("'",'"')); ERR=C.index('E')
def load(a):
    n,_,r=a.partition(':'); byrun=n.startswith('+'); n=n.lstrip('+')
    if n=='cell': x=np.fromfile(f'{S}/toss/{r}.bip','<f4').reshape(-1,23); x=x[x[:,0]==0]; q=ours(x[:,1:],True); q['r']=x[:,18]; q['t']=x[:,19]; q['dive']=x[:,21]==2; return r,q,None
    f,t=map(int,r.split('-')); return n,ours(np.concatenate([np.fromfile(f'{S}/pit/{n}-{k}.bip','<f4').reshape(-1,17) for k in range(f,t+1)]),byrun),(t-f+1)*4860
def cut(d): d['e']=pd.cut(d.ev,[0,60,75,85,95,100,105,130],right=False); d['l']=pd.cut(d.la,[-91,-20,-5,0,5,10],right=False); d['o']=pd.cut(d.off,[0,2,4,6,8,10,100],right=False); return d[d.la<10]
if __name__=='__main__':
    m,G=mlb(); D=[('MLB',m,G)]+[load(a) for a in sys.argv[1].split(',')]; lo,hi=(float(x) for x in(sys.argv[2:4] or (95,200))); f=lambda x:'%3d/%3d/%2d'%tuple(1000*v.mean() for v in(x.hit&x.of,x.hit&~x.of,x.err))
    T=[(n,cut(d),d,g) for n,d,g in D]
    for t,w,a,b in(('speed by degrees from the nearest spot',lambda x:x.ev>=0,'e','o'),('%d to %d mph: launch by degrees'%(lo,hi),lambda x:(x.ev>=lo)&(x.ev<hi),'l','o'),('speed by launch',lambda x:x.ev>=0,'e','l')):
        print(t); [print(n+'\n'+x[w(x)].groupby([a,b],observed=False).apply(f).unstack().to_string()) for n,x,_,_ in T]
    for n,x,d,g in T: ih=(d.hit&~d.of).sum(); print('%-6s'%n,'infield hits a team-game %.3f'%(ih/g) if g else 'infield hits in 1,000 balls %.1f'%(1000*ih/len(d)),' hits on grounders %.4f'%x.hit.mean(),'by speed',' '.join('%.3f'%v for v in x.groupby('e',observed=False).hit.mean()),' errors in 1,000 grounders %.1f'%(1000*x.err.mean()))
