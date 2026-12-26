# The edge of facing the opposite hand (4c): all plate appearances, and within the same hitters (so that who gets to face whom drops out). MLB and ours.   python3 -I platoon.py HE.pkl NAME=DIR,DIR
import pandas as pd,numpy as np,glob,sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from multiprocessing import Pool; import homeedge as H
def go(n,D):
    R=D[D.pa].copy(); R['bb']=R.ev.eq('walk')*1.; R['hr']=R.ev.eq('home_run')*1.; R['kk']=R.k*1.; R['bip']=np.where(R.ev.str.startswith(('strikeout','walk','hit_by')),np.nan,R.w); R['o']=R.stand!=R.p_throws; R['u']=R.batter.astype(str)+'|'+R.y.astype(str)
    side=R.groupby('u').stand.nunique(); R=R[R.u.isin(side.index[side==1])]   # switch hitters out
    print(n,len(R))
    for s in 'LR':
        q=R[R.stand==s]; a,b=q[q.o],q[~q.o]; z=lambda c,k:'%+.1f+-%.1f'%(k*(a[c].mean()-b[c].mean()),k*(a[c].var()/a[c].count()+b[c].var()/b[c].count())**.5)
        g=q.groupby(['u','o'])[['w','kk','bb','hr','bip']].mean().unstack(); m=q.groupby(['u','o']).size().unstack().fillna(0); W=(m[True]*m[False]/(m[True]+m[False]).clip(lower=1)); ok=(m[True]>=30)&(m[False]>=30); y=lambda c,k:(lambda d,w:'%+.1f+-%.1f'%(k*(d*w).sum()/w.sum(),k*np.sqrt((w**2*(d-(d*w).sum()/w.sum())**2).sum())/w.sum()))((g[c][True]-g[c][False])[ok],W[ok])
        print('  %s hitters, share of PA against the same hand %.0f%% | opposite less same, all: wOBA %s K %s BB %s HR %s contact %s | same hitters (%d): wOBA %s K %s BB %s HR %s contact %s'%(s,100*len(b)/len(q),z('w',1e3),z('kk',100),z('bb',100),z('hr',100),z('bip',1e3),ok.sum(),y('w',1e3),y('kk',100),y('bb',100),y('hr',100),y('bip',1e3)))
        d=(g.w[True]-g.w[False])[ok&(W>60)]; v=(q.w.var()/m[True]+q.w.var()/m[False])[d.index]; print('     true sd of the edge between hitters %.0f points (%d)'%(1e3*max(0,d.var()-v.mean())**.5,len(d)))
    R2=D.copy(); R2['o']=R2.stand!=R2.p_throws
    for s in 'LR':
        q=R2[(R2.stand==s)]; t=q.pitch_type.replace({'KC':'CU','SV':'CU'}); r=[]
        for k in ('FF','SI','FC','SL','ST','CU','CH','FS'):
            e=q[t==k]; f=lambda x:(100*len(x)/max(1,(q.o==x.o.iloc[0]).sum()),100*x.whiff[x.swing==1].mean(),x.launch_speed.astype(float).mean()) if len(x) else (0,0,0); a,b=f(e[e.o]),f(e[~e.o]); r.append('%s %.0f/%.0f miss %.0f/%.0f ev %.1f/%.1f'%(k,a[0],b[0],a[1],b[1],a[2],b[2]))
        print('   ',s,'hitters, opposite/same: '+' | '.join(r))
if __name__=='__main__':
    go('MLB',pd.read_pickle(sys.argv[1]))
    for a in sys.argv[2:]:
        n,x=a.split('=')
        with Pool(3) as P: go(n,pd.concat(P.map(H.one,[p for d in x.split(',') for p in sorted(glob.glob(d+'/pitches-*'))])))
