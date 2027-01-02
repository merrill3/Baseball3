# 7b2y3d3 (751): the guard's sums by season with their spread, the draws, and the chance a draw (fumble, wild, catch, feed, outfield drop, infield drop). Added after the sums were seen.   python3 -I guard751.py
import json,numpy as np
K=['fumble','wild','catch','feedUp','dropOut','dropIn']; S=(631,632,633,634)
for a in ('y8','y7','joined3','y8n','joined3n','y8f'):
    Z=np.array([[json.load(open('/root/w/r751/%s-%d.gd'%(a,s))).get(k,[0,0,0])[:2] for k in K] for s in S],float)
    w=Z[:,:,1].sum(1); print(a,'season sums mean %.0f se %.1f'%(w.mean(),w.std(ddof=1)/2),'| draws a season (fumble, wild)',Z[:,0,0].mean().round(),Z[:,1,0].mean().round(),'| chance a draw x1000',(1000*Z[:,:,1].sum(0)/Z[:,:,0].sum(0)).round(2))
