import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v749/ours'); from lib import *
d=load(); P=physics(d); r=d['route']; keep=d['high']==0; y=d['y']
b=np.digitize(d['dep'],CUT); side=np.digitize(d['ins'],SC); spot=d['spot']; ins=d['ins']
print('out0-dep: min %.4f max %.4f ; out1-dep min %.4f max %.4f'%((d['out0']-d['dep']).min(),(d['out0']-d['dep']).max(),(d['out1']-d['dep']).min(),(d['out1']-d['dep']).max()))
zA=(spot-A['at']-A['per']*(d['out0']-30)+A['foot']*ins+A['up']*(d['z']-2.4))/A['sd']
print('draw z (all rows): mean %.4f sd %.4f ; skew %.3f ; by band mean'%(zA.mean(),zA.std(),((zA-zA.mean())**3).mean()/zA.std()**3),[ '%.3f'%zA[keep&(b==j)].mean() for j in range(6)],'sd',[ '%.3f'%zA[keep&(b==j)].std() for j in range(6)])
tip=100*P['tip']; hand=100*P['hand']; lar=np.round(d['la']); fairlow=keep&(r>=6)&(lar<10)
def e(m,f): return np.std([f(m&(y==s)) for s in (631,632,633,634)],ddof=1)/2
def split(m):
    x=ins[m]; s=spot[m]; v=s.var()
    c=np.polyfit(x,s,1); res1=(s-np.polyval(c,x)).var()            # side regressed out (line)
    X=np.column_stack([np.ones(m.sum()),x,x**2,x**3]); res3=(s-X@np.linalg.lstsq(X,s,rcond=None)[0]).var()   # side as a cubic
    X=np.column_stack([np.ones(m.sum()),x,d['out0'][m],d['z'][m]]); co=np.linalg.lstsq(X,s,rcond=None)[0]; resa=(s-X@co).var()
    return v,100*(1-res1/v),100*(1-res3/v),100*resa/v,co[1],co[2]
for nm,base in (('FAIR, LAUNCH UNDER 10',fairlow),('ALL TOUCHED',keep)):
    print('\n==',nm,': band: n | mean (err) sd (err) | 10/50/90 | past 43, 46 | tip mean 50 90 | hands mean 50 90 | direct split: total var, side line %, side cubic %, left after side+depth+height % (draw), fitted inches a foot inside, per inch of depth')
    for j in range(6):
        m=base&(b==j); s=spot[m]; v=split(m)
        print('  %d n %6d | %.1f (%.2f) %.2f (%.2f) | %s | %.1f %.1f | %.1f %.1f %.1f | %.1f %.1f %.1f | var %.1f side %.0f / %.0f draw %.0f ; foot %.2f per %.3f'%(j+1,m.sum(),s.mean(),e(m,lambda q:spot[q].mean()),s.std(),e(m,lambda q:spot[q].std()),np.percentile(s,[10,50,90]).round(1),100*(s>43).mean(),100*(s>46).mean(),tip[m].mean(),*np.percentile(tip[m],[50,90]),hand[m].mean(),*np.percentile(hand[m],[50,90]),*v))
print('\nBY SIDE, all touched: band: place mean, sd, tip, hands, past 46, draw share of var (35.12/var)')
for s_,nm in ((2,'inside'),(0,'outside'),(1,'middle')):
    for j in range(6):
        m=keep&(b==j)&(side==s_); print('  %-7s %d n %6d place %.1f sd %.2f tip %.1f (%.2f) hands %.1f (%.2f) past46 %.1f (%.1f) draw %.0f | sd of feet inside within cell %.3f'%(nm,j+1,m.sum(),spot[m].mean(),spot[m].std(),tip[m].mean(),e(m,lambda q:tip[q].mean()),hand[m].mean(),e(m,lambda q:hand[q].mean()),100*(spot[m]>46).mean(),e(m,lambda q:100*(spot[q]>46).mean()),100*A['sd']**2/spot[m].var(),ins[m].std()))
# what the engine actually pays: lossBar on balls that pay it (on-field) vs notional on glanced
on=keep&(r>=3); gl=keep&(r<3)
print('\nshare of touched that never pay the bat loss in the engine (glanced/backward): %.3f'%(gl.sum()/keep.sum()))
print('tip mean by band, balls that pay it:',[ '%.1f'%tip[on&(b==j)].mean() for j in range(6)],' glanced (notional):',[ '%.1f'%tip[gl&(b==j)].mean() for j in range(6)])
print('hands mean by band, paying:',[ '%.1f'%hand[on&(b==j)].mean() for j in range(6)],' glanced:',[ '%.1f'%hand[gl&(b==j)].mean() for j in range(6)])
# sq: loss with sq vs without
print('sq mean %.3f; mean tip without sq in band 4,5 fair low: %.1f %.1f'%(P['sq'].mean(),(100*A['lose']*d['end'])[fairlow&(b==3)].mean(),(100*A['lose']*d['end'])[fairlow&(b==4)].mean()))
# loss in exit speed terms actually paid: 1 - (1-lossBar) alone vs realized share of ev lost due to bar: same multiplicative. mph cost on fair low band 4,5
for j in (3,4): m=fairlow&(b==j); print(' band',j+1,'fair low: mean mph the bar loss takes (ev/(1-lossBar)*lossBar): %.1f ; tip part %.1f'%((d['ev'][m]/(1-P['lossBar'][m])*P['lossBar'][m]).mean(),(d['ev'][m]/(1-P['lossBar'][m])*P['tip'][m]).mean()))
