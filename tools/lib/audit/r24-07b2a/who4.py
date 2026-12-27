# 7b2a: whose balls the low hits we still lack are: launch 2 to 6, 80+ mph, nobody on, by the nearest infielder's spot; balls there, outs per 100, and each one's share of the gap in outs.   python3 who4.py [LO HI] NAME=GLOB ..
from reach7 import *; import outs7
if __name__=='__main__':
    a=sys.argv[1:]; lo,hi=(float(a.pop(0)),float(a.pop(0))) if '=' not in a[0] else (2,6); outs7.lo,outs7.hi=lo,hi; A=[('MLB','/root/b3-audit/ruled/pitches-202[456]-*')]+[tuple(x.split('=')) for x in a]; N=['b1','b2','ss','b3']; W=None
    with Pool(4) as P:
        for n,v in A:
            d=pd.concat(P.map(one,[q for w in v.split(',') for q in sorted(glob.glob(w))])); D=np.vstack([np.where(d.stand=='R',np.abs(S['R'][k][0]*np.sin(np.radians(d.p-S['R'][k][1]))),np.abs(S['L'][k][0]*np.sin(np.radians(d.p-S['L'][k][1])))) for k in N]); d['who']=np.array(N)[D.argmin(0)]; d['ft']=pd.cut(D.min(0),[-1,8,16,80],labels=False); d['e']=pd.cut(d.launch_speed,[80,90,98,130],labels=False); W=d.groupby('e').size()/len(d) if W is None else W
            h=(d.groupby(['who','ft','e']).out.mean()*W).groupby(level=[0,1]).sum()*100; s=d.groupby(['who','ft']).size()/len(d); s0,h0=(s,h) if n=='MLB' else (s0,h0)
            print('%-4s '%n+' | '.join('%s: '%k+' '.join('%4.1f'%h.get((k,i),np.nan) for i in range(3))+' (gap %+.1f)'%sum(s0.get((k,i),0)*(h.get((k,i),0)-h0.get((k,i),0)) for i in range(3)) for k in N)+' | outs at 0-8, 8-16, 16+ ft; all %+.1f'%((h-h0)*s0).sum())
