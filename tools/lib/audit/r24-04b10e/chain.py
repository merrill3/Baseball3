# Walks each pitcher's places alone would bring: S2's hitters and umpires by place and count, summed over the counts (as ksum.py); the true spread of it by batters faced, and percentiles.   python3 -I chain.py HABITS_DIR,.. NAME=FILE.f32,.. | NAME=DIR,.. | MLB=MLB
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib10e import *
def habits(P):
    d=P.description.fillna(''); m=P.whiff.eq(1)|d.isin(['missed_bunt','bunt_foul_tip']); sw=P.swing.eq(1)|d.eq('missed_bunt'); X=d.str.startswith('hit_into_play'); H=pd.DataFrame({'S':(sw&m)|d.eq('called_strike'),'F':sw&~m&~X,'X':X|d.eq('hit_by_pitch'),'B':d.isin(['ball','blocked_ball'])})*1.
    n=H.groupby([P.c,P.cell]).agg(['sum','size']); s=H.groupby([P.c%3,P.cell]).mean(); r=pd.DataFrame({k:(n[k]['sum']+30*s[k].reindex(pd.MultiIndex.from_arrays([n.index.get_level_values(0)%3,n.index.get_level_values(1)])).values)/(n[k]['size']+30) for k in 'SFXB'}); return r.div(r.sum(axis=1),axis=0)
def walk(A):
    "A: pitchers x 12 counts x (S F X B)"
    v=np.zeros((len(A),12)); v[:,0]=1; W_=np.zeros(len(A)); K_=np.zeros(len(A))
    for i in range(4):
        for j in range(3):
            c=3*i+j; S,F,X,B=A[:,c].T; x=v[:,c]/(1-F) if j==2 else v[:,c]
            if j<2: v[:,c+1]+=x*(S+F)
            else: K_+=x*S
            if i<3: v[:,c+3]+=x*B
            else: W_+=x*B
    return 100*W_,100*K_
def go(n,D,h,rep=1):
    k=h.reindex(pd.MultiIndex.from_arrays([D.c,D.cell])).values; D=pd.DataFrame({'u':D.u.values,'g':D.g.values,'c':D.c.values,**{q:k[:,i] for i,q in enumerate('SFXB')}}).dropna(); L=D.groupby('c')[list('SFXB')].mean().values
    a=D.groupby(['u','g','c'])[list('SFXB')].agg('sum').unstack('c'); m=D.groupby(['u','g','c']).size().unstack('c').reindex(columns=range(12)).fillna(0).values; Z=a.fillna(0).values.reshape(len(a),4,12).transpose(0,2,1); Z=(Z+4*L)/(m+4)[:,:,None]; w,kk=walk(Z); q=pd.DataFrame({'w':w,'k':kk},index=a.index).unstack().dropna(); bf=D.groupby('u').size().reindex(q.index)/3.9/rep; o=[]
    for lo,hi in ((30,100),(100,200),(200,350),(350,500),(500,9999)): e=q[(bf>=lo)&(bf<hi)].w; o.append('%d+ %.2f'%(lo,max(0,np.cov(e[0],e[1])[0,1])**.5))
    e=q[bf>=350].w; s=max(0,np.cov(e[0],e[1])[0,1])**.5; m=e.mean(axis=1); m=m.mean()+(m-m.mean())*s/m.std(); print('%-6s walks by place %.2f, 350 up: mean %.2f true sd %.2f, 5/25/50/75/95th %s | true sd by batters: %s'%(n,walk(L[None])[0][0],m.mean(),s,' '.join('%.1f'%x for x in m.quantile([.05,.25,.5,.75,.95])),' '.join(o)))
if __name__=='__main__':
    P=played(sys.argv[1]); h=habits(P)
    for a in sys.argv[2:]: n,x=a.split('='); go(n,mlb() if x=='MLB' else P if x=='same' else again(x),h)
