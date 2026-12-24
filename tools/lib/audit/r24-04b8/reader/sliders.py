# Where our sliders are swung at and missed, beside MLB 2024-25 (no model).   python3 sliders.py MINE.npz PIT_DIR SEEDS
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/..'); from lib8 import *
z=np.load(sys.argv[1]); m=np.isin(z['y'],(2024,2025))&z['ok']&(z['t']==3)&np.isfinite(z['px']+z['z']+z['top']); M={k:z[k][m] for k in z.files}; b,t=M['bot']-1.45/12,M['top']+1.45/12; M['z']=1.6+1.9*(M['z']-b)/(t-b); M['u']=np.where(M['sl'],M['px'],-M['px'])
E=rec(sys.argv[2],'point',[int(s) for s in sys.argv[3].split(',')]); E={k:E[k][E['t']==3] for k in ('px','z','u','sl','tl','sw','wh','c')}
def reg(d): a=abs(d['px'])-.83; v=np.maximum(1.6-d['z'],d['z']-3.5); e=np.maximum(a,v); low=1.6-d['z']; return np.where(e<-.4,0,np.where(e<=0,1,np.where((e<=.8)&(low==e),2,np.where(e<=.8,3,np.where(low==e,4,5)))))
print('sliders: thrown / swung / whiff a swing; share of all swings, ours | MLB 24-25')
for k,n in enumerate(('heart','in the zone','low, to 0.8','side or high, to 0.8','low, past 0.8','else, past 0.8')):
    o=[]
    for d in (E,M): r=reg(d)==k; o.append('%5.1f / %5.1f / %5.1f ; %5.1f'%(100*r.mean(),100*d['sw'][r].mean(),100*d['wh'][r].sum()/d['sw'][r].sum(),100*d['sw'][r].sum()/d['sw'].sum()))
    print('  %-22s'%n,' | '.join(o))
for n,d in (('ours',E),('MLB',M)): print(n,'whiffs a swing %.2f'%(100*d['wh'].sum()/d['sw'].sum()), 'by strikes',' '.join('%.1f'%(100*d['wh'][d['c']%3==s].sum()/d['sw'][d['c']%3==s].sum()) for s in range(3)))
