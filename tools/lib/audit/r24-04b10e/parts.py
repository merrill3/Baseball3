# Pitchers' own places in parts, by level of use, luck out (even games against odd): what two cells of one pitcher share when they agree or differ in type, batter's side and count group.   python3 -I parts.py NAME=DIR,.. | NAME=FILE.f32,..   (MLB first)
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib10e import *
SG=lambda v:np.sign(v)*abs(v)**.5
def cells(D,L=None):
    "each pitcher's mean place by type, side, count group and half, off the league's own mean of the cell's counts"
    D=D.assign(k=grp(D.c)); m=D.groupby(['t','same','c'])[['x','z']].transform('mean'); D=D.assign(dx=D.x-m.x,dz=D.z-m.z); return D.groupby(['u','g','t','same','k']).agg(n=('dx','size'),dx=('dx','mean'),dz=('dz','mean')).reset_index()
def pairs(a,lo=8):
    a=a[a.n>=lo]; h=a[a.g==0].merge(a[a.g==1],on='u',suffixes=('','2')); h['w']=np.sqrt(h.n*h.n2); return h
def cov(h,q,v): e=h[q]; return (e.w*e['d'+v]*e['d'+v+'2']).sum()/e.w.sum() if len(e)>50 else np.nan
def show(n,D):
    a=cells(D); t=a.groupby('u').n.sum(); r={}
    for lo,hi in USE+((300,99999),):
        h=pairs(a[a.u.isin(t.index[(t>=lo)&(t<hi)])]); T_,S_,K_=h.t==h.t2,h.same==h.same2,h.k==h.k2; o='%-6s %5d-%-5s'%(n,lo,hi if hi<9e4 else 'up')
        for v in 'xz':
            c=[cov(h,q,v) for q in (~T_&~S_&~K_,~T_&S_&~K_,~T_&~S_&K_,~T_&S_&K_,T_&~S_&~K_,T_&S_&~K_,T_&~S_&K_,T_&S_&K_)]; r[lo,hi,v]=c
            # shared by all; + batter's side for all types; + count group for all types; + type; + type and side; + type and count group; whole
            o+=' | %s all %+.3f +side %+.3f +count %+.3f +type %+.3f +type-side %+.3f +type-count %+.3f whole %.3f'%(v,SG(c[0]),SG(c[1]-c[0]),SG(c[2]-c[0]),SG(c[4]-c[0]),SG(c[5]-c[4]-c[1]+c[0]),SG(c[6]-c[4]-c[2]+c[0]),SG(c[7]))
        print(o)
        if hi>9e4:
            for v in 'xz':
                for l,q in (('other types',~T_),('same type',T_)): C=np.array([[cov(h,q&(((h.k==i)&(h.k2==j))|((h.k==j)&(h.k2==i))),v) for j in range(5)] for i in range(5)]); d=np.sqrt(np.maximum(np.diag(C),1e-9)); print('    ',lo,v,l,'sd by count group',' '.join('%.3f'%x for x in d),'| ties',' '.join('%d%d %.2f'%(i,j,C[i,j]/d[i]/d[j]) for i in range(5) for j in range(i+1,5)))
    return r
if __name__=='__main__':
    show('MLB',mlb())
    for a in sys.argv[1:]: n,x=a.split('='); show(n,again(x) if x.endswith('.f32') else played(x))
