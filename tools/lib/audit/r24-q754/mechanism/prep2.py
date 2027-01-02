import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v754/mechanism'); from prep import *
d=build(); unit=d['unit']; i=d['i']; Lt=d['Lt']
r=(d['dvT']-d['dv'])/Lt; ok=(Lt>1.0)&(d['dv']>0)  # linear part (dv>0 means E*(up+y)>0 so y>-up>-tip)
print('ratio (dvT-dv)/Lt where Lt>1 and dv>0: p1 %.3f p5 %.3f p50 %.3f p95 %.3f p99 %.3f, n %d'%(*np.percentile(r[ok],[1,5,50,95,99]),ok.sum()))
# within-unit spread of ratio
g=pd.DataFrame(dict(u=unit[ok],r=r[ok])).groupby('u').r; print('within-unit sd of ratio (median over units) %.4f ; between-unit sd of unit medians %.4f'%(g.std().median(),g.median().std()))
# fastballs vs slow
for k in (0,1): print(' kind',k,'ratio p50 %.4f'%np.median(r[ok&(i==k)]))
# rc check: (dv - push) when push<top and dv>0 should be -E*(rc+two)
r2=(d['push']-d['dv'])/(d['lost']-Lt); ok2=((d['lost']-Lt)>.5)&(d['push']<U['top']-1e-3)&(d['dv']>0)
print('ratio (push-dv)/(reach+two cost): p5 %.3f p50 %.3f p95 %.3f n %d'%(*np.percentile(r2[ok2],[5,50,95]),ok2.sum()))
