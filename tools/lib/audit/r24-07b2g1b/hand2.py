# 7b2g1c point 1b: is it the release point (or the angle it makes across the plate) and not the hand? Shares and leftovers with each in place of break; then the same steps INSIDE one hand and one hitter.   python3 -W ignore hand2.py [2026]
from hand import *
Y=(2026,) if '2026' in sys.argv else (2024,2025); d=load(Y); d=d[d.groupby('id').v.transform('size')>=100].reset_index(drop=True); s=d.gap.values>4; print('##',Y,len(d))
for l,x in (('rise',['rise']),('rise, break',['rise','break_']),('rise, release side',['rise','side']),('rise, angle across',['rise','across']),('rise, angle across, break',['rise','across','break_']),('rise, side, break',['rise','side','break_'])):
    print('%-28s'%l,' || '.join('%s %s | %s (%s) left %.3f'%(n,T(b[:2],'%+5.2f'),T(b[2:],'%+5.2f'),T(e,'%.2f'),r) for n,(b,e,r) in zip(('place','direction','climb'),effect(d,x))))
A=[-20,-4,-3,-2,-1,0,1,2,3,4,20]; S=[-9,-3,-2.5,-2,-1.5,-1,-.5,.5,1,1.5,2,2.5,3,9]
def shape(var,b,extra,hand=True):   # leftover middle by step of var, inside hitter by hand of the pitcher
    for sl,q in (('near',~s),('slow',s)):
        for R in (True,False):
            for sm in (True,False):
                D=d[q&(d.R==R)&(d.same==sm)].reset_index(drop=True); D=D[D.groupby('id').v.transform('size')>=40].reset_index(drop=True); X=within(D,ctl(D,extra)); y=within(D,D[['front','ad']].values.astype(float)); st=np.column_stack(steps(D[var].values,b)) ; i=np.clip(np.digitize(D[var].values,b)-1,0,len(b)-2)
                Z=within(D,np.column_stack([(i==j)*1. for j in range(len(b)-1)])); n=np.bincount(i,minlength=len(b)-1); keep=n>=700; M=np.column_stack([Z[:,keep],X]); c=np.linalg.pinv(M.T@M)@(M.T@y); o=np.full((len(b)-1,2),np.nan); o[keep]=c[:keep.sum()]; w=n*keep/n[keep].sum(); o-=np.nansum(o*w[:,None],0)
                xs=(D[var].values-D.groupby('id')[var].transform('mean').values); Mx=np.column_stack([xs,X]); cx=np.linalg.pinv(Mx.T@Mx)@(Mx.T@y); e=y-Mx@cx; g=np.unique(D.id.values,return_inverse=True)[1]; Q=np.linalg.pinv(Mx.T@Mx); se=[np.sqrt((Q@(lambda U:U.T@U)(np.array([np.bincount(g,Mx[:,k]*e[:,m]) for k in range(Mx.shape[1])]).T)@Q)[0,0]) for m in (0,1)]
                print('  %-4s %s v %s n %6d | place %s | slope %+.2f (%.2f) || direction %s | slope %+.2f (%.2f)'%(sl,'RL'[not R],'RL'[(not R)^(not sm)],len(D),T(o[:,0],'%+5.1f'),cx[0,0],se[0],T(o[:,1],'%+5.1f'),cx[0,1],se[1]))
print('## inside one hitter and one hand, rise and break held: by the release point toward the hitter\'s side, ft',S); shape('rs',S,['rise','break_'])
print('## the same, by the angle across the plate (degrees; + crosses toward his side... see sign), rise held',A); shape('ha',A,['rise'])
print('## the same, by the break toward him, rise and release side held'); shape('tow',[-30,-15,-12,-9,-6,-3,0,3,6,9,12,15,18,30],['rise','side'])
print(d.groupby(['R','same',pd.Series(s,name='slow')])[['ha','rs','tow','rise']].median().round(2).to_string())
