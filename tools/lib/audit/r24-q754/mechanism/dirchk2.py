import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v754/mechanism'); from sim import *
i=heart&touched&(np.abs(dd)<=6); y=100.*(r[i]>=6); x=dd[i]
def fe(x,y,c):
    c=pd.factorize(c)[0]; n=np.bincount(c); dm=x-(np.bincount(c,x)/n)[c]; ym=y-(np.bincount(c,y)/n)[c]; return (dm*ym).sum()/(dm*dm).sum()
sp=np.digitize(d['mph'][i],[93,96]); dp=np.floor(d['dep'][i]/3); adb=np.floor(d['ad'][i]/5); aab=np.floor(d['aa'][i]/4)
print('ours heart fastballs touched',i.sum())
print('fair of 100 touched, slope per mph: raw %+.2f | same speed class and depth %+.2f | + bat direction %+.2f | + climb %+.2f'%(fe(x,y,np.zeros(len(x))),fe(x,y,sp*1e3+dp),fe(x,y,sp*1e6+dp*1e3+adb),fe(x,y,sp*1e9+dp*1e6+adb*1e3+aab)))
for nm,c in (('depth, inches',d['dep'][i]),('bat direction, degrees',d['ad'][i]),('climb, degrees',d['aa'][i])): print('   %s a mph of bat speed: %+.2f'%(nm,np.polyfit(x,c,1)[0]))
# fair of touched by depth (3-inch steps) ours
print('   sd of depth among touched: %.1f in ; corr(d, depth) %.2f'%(d['dep'][i].std(),np.corrcoef(x,d['dep'][i])[0,1]))
