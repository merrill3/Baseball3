from g2 import *; E=pd.read_pickle('/root/w/g2-bench2024.pkl'); S=played('m9')
for t in range(8):
    for n,D in (('bench',E),('seas',S)):
        x=D[D.t==t]; print(NT8[t],n,'miss %.2f'%x.miss.mean(),'tm 10 50 90',T(x.tm.quantile([.1,.5,.9]),'%.1f'),'| off mean %.3f sd %.3f, 10 50 90 %s'%(x.off.mean(),x.off.std(),T(x.off.quantile([.1,.5,.9]),'%.2f')))
x=S[S.t==0]; print(x[['em','esd','own','tsd','csd','bat','mv']].describe().round(3))
