# 4c part 1: contact against the opposite hand less the same hand, hitters held, at the same type and place: what differs in the swing and in the ball.   python3 -I contact.py NAME=DIR,DIR[@years] ..
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib4c import *
def adj(q,w,v,key):
    "opposite less same of v at the same key (type x place), cells weighed by n0 n1/(n0+n1); with its error"
    m=np.isfinite(v)&(w>0); k=key[m]; x=v[m]; y=w[m]; o=~q.same.values[m]; n=k.max()+1; B=lambda i,z:np.bincount(k[i],z,n)
    n1,n0=B(o,y[o]),B(~o,y[~o]); ok=(n1>0)&(n0>0); a,b=B(o,(x*y)[o])[ok]/n1[ok],B(~o,(x*y)[~o])[ok]/n0[ok]; h=n1[ok]*n0[ok]/(n1[ok]+n0[ok]); d=((a-b)*h).sum()/h.sum(); f=np.sqrt(x.var()*(1/o.sum()+1/(~o).sum())); return d,f*1.1
def feats(q):
    p=q.v.values*.915; mx=1.23*q.bs.values+.2116*p; f=q.fev.values
    r={'ev':q.ev,'95+':(q.ev>=95).where(q.ev.notna())*100.,'la':q.la,'sweet':q.la.between(8,32).where(q.la.notna())*100.,'pull':q.pull,'miss%':(q.miss*100.).where(q.sw),'bat':q.bs,'fast bat (own 75%+)':(q.bs>q.groupby('u').bs.transform(lambda x:x.quantile(.75))).where(q.bs.notna())*100.,'slow bat (own -8)':(q.bs<q.groupby('u').bs.transform('median')-8).where(q.bs.notna())*100.,'angle':q.aa,'dir':q.ad,'depth':q.iy,'along':q.ix,'length':q.sl,'tilt':q.tilt,'offcentre':q.md.where(q.X),'|offcentre|':q.md.abs().where(q.X),'squared':(pd.Series(q.ev.values/mx,q.index)*100.).where(q.ev.notna()),'time ms':q.tm,'dir sd':None,'speed':q.v,'arm':q.arm,'rise':q.rise,'relx':q.relx}
    r['dir sd']=(q.ad-q.groupby('t').ad.transform('mean')).abs(); return r
def go(n,D,by='t'):
    D=D[(D.t>=0)&~D.switch&D.z.notna()&D.in_.notna()]
    for L in (True,False):
        q=D[D.L==L]; w,_=hold(q); q=q[(w>0)]; w=w[w>0]; m=q.sw.values; q=q[m]; w=w[m]; F=feats(q); pl=cell(q)*3+q.s.values; print('==',n,'left' if L else 'right','hitters, %d swings; opposite less same, same place and strikes'%len(q)); names=[k for k in F if F[k].notna().mean()>.02]; print('%-14s'%''+' '.join('%11s'%k[:11] for k in names))
        for t in [-1]+list(range(8)):
            i=np.ones(len(q),bool) if t<0 else q.t.values==t; key=(pl+q.t.values*147)[i]; r=[adj(q[i],w[i],F[k].values[i].astype(float),key) for k in names]; print('%-14s'%('all' if t<0 else '%s %d/%d'%(T[t],(~q.same.values[i]).sum()//100,q.same.values[i].sum()//100))+' '.join('%+6.2f±%.2f'%x for x in r))
if __name__=='__main__':
    for a in sys.argv[1:]:
        n,x=a.split('='); x,_,y=x.partition('@'); go(n,load(x,[int(k) for k in y.split(',')] if y else None))
