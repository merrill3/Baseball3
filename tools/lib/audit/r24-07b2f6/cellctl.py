# 7b2f6i (598): the 66 cells' controls: cells past 8 of 66, on Savant's own distance and side (put), and exactly. "Listed" is one draw of ours put for MLB; the other a second draw.   python3 -W ignore cellctl.py [YEARS=2026]
import sys; Y=[a for a in sys.argv[1:] if '=' in a]; sys.argv=['x','P0-F']+Y
from sec import *; import ruler
def world(a,near,dr,j):
    o=toss(a,YR); o=o[o['_']==dr]; g=oursown(a,near=near,o=o); d=ruler.our(g,j); return d[d.way!='Back']
def lost(d,far=True):
    r=np.random.default_rng(7); v=d.true.abs().values+r.normal(0,4,len(d)) if far else r.random(len(d)); k=np.ones(len(d),bool)
    for p in (4,5,6):
        for l,h,s in ((88,95,.03),(95,102,.08),(102,140,.10)): z=(d.thru&(d.pos==p)&(d.ev>=l)&(d.ev<h)).values; k&=~(z&(v>np.quantile(v[z],1-s)))
    return d[k]
cnt=lambda A,B,c:sum(int((np.abs(z)>8).sum()) for z in past(cellsof(A,c),cellsof(B,c)))
if __name__=='__main__':
    ml=mlb(1); print(YR,'MLB\'s rows 90 up',int((ml.ev>=90).sum()))
    for near in (False,True):
        R=[]
        for j in range(1,5):
            A=world('P0-F',near,0,j); A2=world('P0-F',near,0,j+50); B=world('P0-F',near,1,j+20); T=world('v0-F',near,1,j+20); N=int((ml.ev>=90).sum()); hv=A[A.ev>=90]; A_=hv.sample(min(N,len(hv)),random_state=j); L=lost(hv); L_=L.sample(min(N,len(L)),random_state=j)
            R.append([cnt(A_,B,'own'),cnt(A_,B,'true'),cnt(A_,T,'own'),cnt(A_,T,'true'),cnt(L_,B,'own'),cnt(lost(hv),hv,'own'),cnt(L_,T,'own')])
        print('  charged',('by Savant\'s shares','to the nearest')[near],'rows',len(hv),': '+' | '.join('%s %.1f (%d-%d)'%(n,np.mean(v),min(v),max(v)) for n,v in zip(('zero','zero, exact','P0 as MLB, today\'s against it','the same exact','P0 with loss, P0 against it','loss alone','P0 with loss, today\'s against it'),zip(*R))))
