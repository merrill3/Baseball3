# Q4: with who has it, outs and depth held, does exit speed (or the score) still move the choice of home? My reader. Counts and shares only.
import numpy as np,pandas as pd
q=pd.read_pickle('/root/w/v756in/L_mine.pkl')
q['who']=np.where(q.pos<3,'PC',np.where(q.pos.isin((4,6)),'mid',np.where(q.pos==3,'first','third')))
q['dc']=np.where(q.who=='PC','any',np.where(q.who=='mid',q.atp,np.where(q.d.isna(),None,np.where(q.who=='first',np.where(q.dp<97,'in','back'),np.where(q.dp<105,'in','back')))))
k=q[q.dc.notna()&(q.dc!='nan')].copy(); k['cell']=k.who+'/'+k.dc+'/'+k.outs.astype(str)
k['exp']=k.groupby('cell').hm.transform('mean'); print('plays with who, outs and depth known (pitcher and catcher have no depth):',len(k),'| home first',k.hm.sum())
EV=[(0,85,'under 85'),(85,95,'85 to 95'),(95,130,'95 and up')]
def line(n,x):
    if len(x)==0: print('    %-22s    0'%n); return
    o=x.hm.mean(); e=x.exp.mean(); v=(x.exp*(1-x.exp)).sum()**.5/len(x)
    print('    %-22s %4d plays | home first %5.1f of 100 | the cells\' own rate says %5.1f | gap %+5.1f (error %.1f)%s'%(n,len(x),100*o,100*e,100*(o-e),100*v,'  << under 30' if len(x)<30 else ''))
print('\nA. HOME FIRST by exit speed INSIDE each depth class (both outs together; "the cells\' own rate" is what who, outs and depth alone give for those plays)')
for w,dcs in (('mid',('in','half','back')),('first',('in','back')),('third',('in','back')),('PC',('any',))):
    for dc in dcs:
        x=k[(k.who==w)&(k.dc==dc)]; print('  %s, %s: %d plays, home first %.1f'%({'mid':'short or second','first':'first','third':'third','PC':'pitcher or catcher'}[w],dc,len(x),100*x.hm.mean()))
        for a,b,n in EV: line(n,x[(x.ev>=a)&(x.ev<b)])
print('\nB. ALL WHO AND DEPTHS TOGETHER, by outs and exit speed: MLB against what who, outs and depth alone give')
for u in (0,1):
    print('  %d out'%u)
    for a,b,n in [(0,75,'under 75'),(75,85,'75 to 85'),(85,95,'85 to 95'),(95,105,'95 to 105'),(105,130,'105 and up')]+EV: line(n,k[(k.outs==u)&(k.ev>=a)&(k.ev<b)])
print('  both outs'); [line(n,k[(k.ev>=a)&(k.ev<b)]) for a,b,n in EV]
print('  those who are IN (short, second, first, third), both outs'); x=k[k.dc=='in']; [line(n,x[(x.ev>=a)&(x.ev<b)]) for a,b,n in EV]
print('  those who are IN, by outs')
for u in (0,1): x=k[(k.dc=='in')&(k.outs==u)]; print('   %d out'%u); [line(n,x[(x.ev>=a)&(x.ev<b)]) for a,b,n in EV]
print('  half way or corners back (where the rate is between), both outs'); x=k[(k.dc=='half')|((k.dc=='back')&(k.who!='mid'))]; [line(n,x[(x.ev>=a)&(x.ev<b)]) for a,b,n in EV]
print('  pitcher or catcher'); x=k[k.who=='PC']; [line(n,x[(x.ev>=a)&(x.ev<b)]) for a,b,n in EV]
# a slope: logit(home) = a cell's own level + b * (exit speed - 90)/10, cells with both answers only
def fit(x,col,label):
    x=x[x.groupby('cell').hm.transform(lambda v:0<v.mean()<1)].copy(); c=sorted(x.cell.unique()); X=np.column_stack([[1.*(v==cc) for v in x.cell] for cc in c]+[col(x)]); y=x.hm.values*1.; b=np.zeros(X.shape[1])
    for _ in range(80):
        p=1/(1+np.exp(-X@b)); H=X.T@(X*(p*(1-p))[:,None])+1e-6*np.eye(len(b)); b+=np.linalg.solve(H,X.T@(y-p))
    se=np.linalg.inv(H).diagonal()**.5; print('  %s: %d plays in %d cells | slope %.3f (error %.3f), z %.1f | odds times %.2f per step'%(label,len(x),len(c),b[-1],se[-1],b[-1]/se[-1],np.exp(b[-1]))); return b[-1],se[-1]
print('\nC. SLOPE on exit speed, who, outs and depth held (a level for each cell)')
ok=k[k.ev.notna()]
fit(ok,lambda x:(x.ev.values-90)/10,'all cells, per 10 mph'); fit(ok[ok.who!='PC'],lambda x:(x.ev.values-90)/10,'infielders only (depth known), per 10 mph'); fit(ok[ok.dc=='in'],lambda x:(x.ev.values-90)/10,'those who are in, per 10 mph'); fit(ok[ok.who=='PC'],lambda x:(x.ev.values-90)/10,'pitcher or catcher, per 10 mph')
for u in (0,1): fit(ok[(ok.outs==u)],lambda x:(x.ev.values-90)/10,'%d out, all cells, per 10 mph'%u)
# the score, depth held
print('\nD. THE SCORE AND INNING, who, outs and depth held')
k['sc']=np.where(k['diff']>=3,'ahead 3+',np.where((k.inning>=7)&(k['diff']==0),'level, 7th on',np.where((k.inning>=7)&k['diff'].between(-2,-1),'behind 1-2, 7th on',np.where((k.inning>=7)&k['diff'].between(1,2),'ahead 1-2, 7th on',np.where(k['diff']<=-3,'behind 3+','innings 1-6, within 2')))))
for s in ('ahead 3+','ahead 1-2, 7th on','level, 7th on','behind 1-2, 7th on','behind 3+','innings 1-6, within 2'): line(s,k[k.sc==s])
print('  those who are in'); x=k[k.dc=='in']
for s in ('ahead 3+','ahead 1-2, 7th on','level, 7th on','behind 1-2, 7th on','behind 3+','innings 1-6, within 2'): line(s,x[x.sc==s])
print('  pitcher or catcher'); x=k[k.who=='PC']
for s in ('ahead 3+','ahead 1-2, 7th on','level, 7th on','behind 1-2, 7th on','behind 3+','innings 1-6, within 2'): line(s,x[x.sc==s])
print('  half way, and corners back'); x=k[(k.dc=='half')|((k.dc=='back')&(k.who!='mid'))]
for s in ('ahead 3+','ahead 1-2, 7th on','level, 7th on','behind 1-2, 7th on','behind 3+','innings 1-6, within 2'): line(s,x[x.sc==s])
# exit speed is tied to depth? mean exit speed of fielded balls by depth class
print('\nE. Exit speed of the balls each depth class fields (mean; share 95 mph up)')
for w in ('mid','first','third','PC'):
    for dc in ('in','half','back','any'):
        x=k[(k.who==w)&(k.dc==dc)]
        if len(x): print('   %-6s %-5s %4d | %5.1f mph | %4.1f of 100 at 95 up'%(w,dc,len(x),x.ev.mean(),100*(x.ev>=95).mean()))
