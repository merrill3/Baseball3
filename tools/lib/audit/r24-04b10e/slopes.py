# What goes with a pitcher's scatter, luck out: spreads by axis, the place out from the middle by axis, the tails, and balls, by type family; MLB beside ours.   python3 -I slopes.py NAME=DIR,.. | NAME=FILE.f32,..
import sys,os; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),"/root/pylib"]; from lib10e import *; from scipy.stats import norm
V=['size','sx','sz','ox','oz','far','b','bn','bm','bs']
def go(n,D,ball,lo=1500,hi=99999):
    t=D.groupby('u').x.size(); D=D[D.u.isin(t.index[(t>=lo)&(t<hi)])]; D=D.assign(k=grp(D.c),f=D.t.map({'FF':'fast','SI':'fast','FC':'fast','SL':'break','ST':'break','CU':'break','CH':'slow','FS':'slow'}),xx=D.x*D.x,zz=D.z*D.z); K=['t','same','k']
    a=D.groupby(['u','g']+K+['f']).agg(n=('x','size'),mx=('x','mean'),mz=('z','mean'),sx=('x','std'),sz=('z','std'),b=('v','mean')).reset_index(); a=a[a.n>=12]; w=lambda v:(a[v]*a.n).groupby([a[k] for k in K]).transform('sum')/a.n.groupby([a[k] for k in K]).transform('sum'); lx,lz,lsx,lsz=w('mx'),w('mz'),w('sx'),w('sz')
    a['ox']=(a.mx-lx)*np.sign(lx); a['oz']=(a.mz-lz)*np.sign(lz-2.5); a['size']=np.hypot(a.sx,a.sz); a['far']=np.hypot(a.mx,a.mz-2.5)
    # balls a bell of his middle and spreads would bring (a soft zone), then with only his middle or only his spreads
    out=lambda mx,mz,sx,sz:100*(1-(norm.cdf((.88-mx)/sx)-norm.cdf((-.88-mx)/sx))*(norm.cdf((3.42-mz)/sz)-norm.cdf((1.6-mz)/sz))); a['bn']=out(a.mx,a.mz,a.sx,a.sz); a['bm']=out(a.mx,a.mz,lsx,lsz); a['bs']=out(lx,lz,a.sx,a.sz)
    for v in V: a[v]-=w(v)
    f=lambda e:pd.Series({v:np.average(e[v],weights=e.n) for v in V})
    for l,e in [('all',a)]+list(a.groupby('f')):
        q=e.groupby(['u','g'])[V+['n']].apply(f).unstack().dropna(); C=lambda i,j:(np.cov(q[i][0],q[j][1])[0,1]+np.cov(q[i][1],q[j][0])[0,1])/2; vs=C('size','size'); print('%-5s %-5s (%d) size sd %.3f | across %.2f up %.2f | out across %+.2f, out up %+.2f, far %+.2f | balls %+.2f, a bell brings %+.2f: his middle %+.2f, his spreads %+.2f | sd of balls %.2f, a bell %.2f, middle %.2f, spreads %.2f'%(n,l,len(q),vs**.5,*[C(v,'size')/vs for v in ('sx','sz','ox','oz','far')],*[.1*C(v,'size')/vs for v in ('b','bn','bm','bs')],*[max(0,C(v,v))**.5 for v in ('b','bn','bm','bs')]))
if __name__=='__main__':
    M=mlb(); b=balls(M); go('MLB',val(M,b),b); go('300+',val(M,b),b,300,1500)
    for a in sys.argv[1:]: n,x=a.split('='); d=val(again(x) if x.endswith('.f32') else played(x),b); go(n,d,b); go('300+',d,b,300,1500)
