# Pitchers' results beside MLB's: true spread (luck out) of walks, strikeouts and wOBA allowed by batters faced, and the walk rates' percentiles at 350 up (true).   python3 -I walks.py NAME=DIR,.. ..
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib10e import *
def go(n,D):
    R=D[D.pa]; U=R.assign(ww=R.ev.eq('walk')*1.,kk=R.k*1.).groupby('u').agg(n=('ww','size'),w=('ww','mean'),k=('kk','mean'),v=('w','mean')); t=lambda e,c:100*max(0,e[c].var()-(e[c]*(1-e[c])/e.n).mean())**.5; o=[]
    N=R[~R.ev.eq('walk')]; U=U.join(N.groupby('u').agg(m=('w','size'),r=('w','mean'))); rt=lambda e:max(0,e.r.var()-(N.w.std()**2/e.m).mean())**.5   # wOBA allowed with the walks left out
    vt=lambda e:max(0,e.v.var()-(R.w.std()**2/e.n).mean())**.5
    for a,b in ((30,100),(100,200),(200,350),(350,500),(500,9999),(350,9999)): e=U[(U.n>=a)&(U.n<b)]; o.append('%d%s: %d | walks %.2f +- %.2f | strikeouts %.2f | wOBA %.4f, without walks %.4f'%(a,'-%d'%b if b<9999 else ' up',len(e),t(e,'w'),e.w.std()*100*(e.w.std()*100)/max(t(e,'w'),1)/(2*len(e))**.5,t(e,'k'),vt(e),rt(e)))
    m=100*e.w; m=m.mean()+(m-m.mean())*t(e,'w')/m.std(); print('%-5s walks %.2f strikeouts %.2f | 350 up, walk %% true 5/25/50/75/95th: %s\n     '%(n,100*R.ev.eq('walk').mean(),100*R.k.mean(),' '.join('%.1f'%x for x in m.quantile([.05,.25,.5,.75,.95])))+'\n      '.join(o))
if __name__=='__main__':
    go('MLB',mlb())
    for a in sys.argv[1:]: n,x=a.split('='); go(n,played(x))
