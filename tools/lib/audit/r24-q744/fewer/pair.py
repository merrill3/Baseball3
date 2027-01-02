# per-game pairs between two arms of the same season: got less expected, its difference and the difference's own error (games share their random stream and, until something differs, their plays)
import json,os,sys,math
H=os.path.dirname(os.path.abspath(__file__))
def pg(a,s):
    f=H+'/out/%s-%d.json'%(a,s)
    if not os.path.exists(f): return None
    return json.load(open(f)).get('pg')
def pair(x,y,S=(631,632,633,634)):
    tot=dict(n=0,dg=0.,de=0.,dd=0.,sxy=0.,sxx=0.,syy=0.,same=0,gx=0,gy=0,ex=0.,ey=0.,ss=[]); 
    for s in S:
        a,b=pg(x,s),pg(y,s)
        if not a or not b: continue
        m=min(len(a),len(b)); a,b=a[:m],b[:m]
        tot['ss'].append(s)
        for p,q in zip(a,b):
            lx=p[0]-p[1]/1e4; ly=q[0]-q[1]/1e4; d=lx-ly; tot['n']+=1; tot['dg']+=p[0]-q[0]; tot['de']+=(p[1]-q[1])/1e4; tot['dd']+=d*d; tot['sxy']+=lx*ly; tot['sxx']+=lx*lx; tot['syy']+=ly*ly; tot['same']+=(p==q); tot['gx']+=p[0]; tot['gy']+=q[0]; tot['ex']+=p[1]/1e4; tot['ey']+=q[1]/1e4
    t=tot; n=len(t['ss'])
    if not n: print(x,y,'no seasons'); return
    luck=t['dg']-t['de']; se=math.sqrt(t['dd'])
    print('%s less %s, seasons %s: got %+.1f a season (%.1f, %.1f) = chances %+.1f + luck %+.1f ; luck\'s own error by games %.1f a season (independent counts would give %.1f) ; luck %+.1f errors ; games played alike to the end %d of %d ; the two arms\' luck by game goes together %.3f'%(x,y,t['ss'],t['dg']/n,t['gx']/n,t['gy']/n,t['de']/n,luck/n,se/n,math.sqrt(t['ex']+t['ey'])/n,luck/se,t['same'],t['n'],t['sxy']/math.sqrt(t['sxx']*t['syy'])))
for x,y in (('y6','joined3'),('y6n','joined3n'),('joined3','joined3n'),('y6','y6n'),('y6f','joined3'),('y6f','y6'),('y6n','joined3'),('y6','joined3n'),('y6f','joined3n'),('y6f','y6n')): pair(x,y)
