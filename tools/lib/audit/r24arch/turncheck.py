# The architect's own check of 544's cause 1: does the batter beat Savant's estimate more, the farther the fielder's run points from second, with the estimate, the pick-up's distance, the line and the launch all held?
import pandas as pd,numpy as np
J=pd.read_pickle('/root/w/sv.pkl'); J=J[J.q_ang.notna()&J.pp.notna()].copy(); J['y']=(J.res!='Hold')*1.; J['made']=(J.res=='Safe')*1.
pc=J.pp.clip(.005,.995); J['lg']=np.log(pc/(1-pc)); J['line']=(J.p.abs()>=38)*1.; J['low']=(J.la<14)*1.; J['ang']=(J.q_ang-90)/60; J['d2']=(J.q_d2-200)/50; J['left']=(J.p<0)*1.
print('plays',len(J),'| columns',[c for c in J.columns if c.startswith('q_')])
def fit(d,cols,y='y'):
    X=np.c_[np.ones(len(d)),d[cols].values.astype(float)]; yy=d[y].values; w=(d.w/d.w.mean()).values; b=np.zeros(X.shape[1])
    for _ in range(40):
        p=1/(1+np.exp(-X@b)); H=(X*(w*p*(1-p))[:,None]).T@X; b=b+np.linalg.solve(H,X.T@(w*(yy-p)))
    se=np.sqrt(np.diag(np.linalg.inv(H))); return ' '.join('%s %+.2f (%.2f)'%(c,b[i+1],se[i+1]) for i,c in enumerate(cols))
M=J[J.pp.between(.1,.9)]; J['lg2']=J.lg**2; M=J[J.pp.between(.1,.9)]
print('estimate 10 to 90, n',len(M)); 
for cols in (['lg','ang'],['lg','lg2','ang'],['lg','lg2','ang','d2'],['lg','lg2','ang','d2','line','low','left'],['lg','lg2','d2','line','low','left']): print('  tried:',fit(M,cols))
print('  made second:',fit(M,['lg','lg2','ang','d2','line','low','left'],'made'))
for n,m in (('lines',M.line==1),('inside 32',M.p.abs()<32),('low',M.low==1),('14 up',M.low==0),('2024',M.game_date.astype(str).str[:4]=='2024'),('2025',M.game_date.astype(str).str[:4]=='2025'),('2026',M.game_date.astype(str).str[:4]=='2026'),('batters under 27',M.v<27),('28 up',M.v>=28)):
    d=M[m]; print('  %-16s n %5d |'%(n,len(d)),fit(d,['lg','lg2','ang','d2']))
print('all plays (any estimate):',fit(J,['lg','lg2','ang','d2','line','low','left']))
# plain table: tried less estimate, by angle, within the estimate's thirds
for lo,hi in ((.1,.35),(.35,.65),(.65,.9)):
    d=J[J.pp.between(lo,hi)]; print('estimate %.2f to %.2f:'%(lo,hi),' '.join('%s %+.0f (%d)'%(k,100*np.average(g.y-g.pp,weights=g.w),len(g)) for k,g in d.groupby(pd.cut(d.q_ang,[0,60,80,100,120,181]),observed=True)))
