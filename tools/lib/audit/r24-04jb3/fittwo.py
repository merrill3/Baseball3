# BALL.two fitted on half of MLB's own double-play grounders, checked on the other half: the share tried at second and, of those, both out, by exit speed, batter's speed and who fielded it.   SCR=.. python3 fittwo.py COPY ARM.json CELL.json BALLS
import sys,os,json,subprocess,numpy as np,pandas as pd; C,A,X,B=sys.argv[1:5]; S=os.environ['SCR']; from scipy.optimize import minimize
b=pd.read_pickle(B+'.pkl').reset_index(drop=True); X=json.load(open(X)) if os.path.exists(X) else json.loads(X); e=b.events.fillna(''); k=np.select([e.eq('grounded_into_double_play'),e.isin(['force_out','fielders_choice','fielders_choice_out','double_play']),e.isin(['single','double','triple'])|e.str.contains('error')],[2,1,-1],0); w=b.hit_location.fillna(9).values; ev,vb=b.launch_speed.values,b.vb.values
CUT=[(0,[0,60,70,80,90,95,100,105,130]),(1,[20,25.5,26.5,27.3,28,29,32])]
def tab(k,w,half):
    o=[]
    for V,E in [((ev,vb)[c],E) for c,E in CUT]+[(w,[1,3,4,5,6,7])]:
        for u,v in zip(E,E[1:]): m=half&(V>=u)&(V<v)&(w<7); n=(m&(k>=0)).sum(); t=(m&(k>0)).sum(); o+=[(t/max(n,1),n),((m&(k==2)).sum()/max(t,1),t)]
    return np.array(o)
H=np.arange(len(b))%2==0; M={h:tab(k,w,H==h) for h in(True,False)}
def play(z,h=None):
    c=dict(X,**{'BALL.two':dict(feed=z[0],run=z[1],pivot=z[2],wide=z[3],sd=z[4],hurry=0)}); f=S+'/fit2.f32'; subprocess.run(['sh','tools/lib/audit/r24-04jb3/tossdp.sh',C,A,json.dumps(c),B+'.f32',f],check=True)
    t=np.fromfile(f,'<f4').reshape(-1,22); q=np.full((len(b),2),-1.); q[t[:,0].astype(int)]=np.c_[np.select([t[:,2]==5,t[:,2]==6,np.isin(t[:,2],[7,8,9,10])|(t[:,1]==1)],[2,1,-1],0),t[:,3]+1]; return q[:,0],q[:,1]
def loss(z,h=True):
    if min(z)<0 or z[0]>.4 or z[4]>.6: return 9
    a=tab(*play(z),H==h); m=M[h]; r=100*(np.sum((a[:,0]-m[:,0])**2*m[:,1])/m[:,1].sum())**.5; print('%.2f'%r,np.round(z,4),flush=True) if h else 0; return r
o=minimize(loss,[.27,.6,.78,.004,.15],method='Nelder-Mead',options=dict(maxfev=28,initial_simplex=[[.27,.6,.78,.004,.15],[.32,.6,.78,.004,.15],[.27,.9,.78,.004,.15],[.27,.6,.86,.004,.15],[.27,.6,.78,.007,.15],[.27,.6,.78,.004,.28]])); z=o.x; print('fit',np.round(z,4),'miss, points: this half %.2f, the other half %.2f'%(o.fun,loss(z,False)))
