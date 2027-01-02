# 7b2y3d2 (747): 744's read744.py put to this step's arms and tables, with the pairs of men, the steal by third taken, and the guard (the chances' sum at the error draws).   python3 -I -W ignore read747.py > out/read747.txt   (after play747.sh hit; packs o741-ARM.pkl for rows747b.py)
import os; H1=os.path.dirname(os.path.abspath(__file__)); f=H1+'/../r24-07b2y3d/read744.py'; t=open(f).read()
def put(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:80]); t=t.replace(a,b)
put("sys.path.insert(0,H0); sys","sys.path.insert(0,H0); sys"); t=t.replace('/root/w/r744/','/root/w/r747/').replace("y6","y7"); put("arms/y7.json","../r24-07b2y3d2/arms/y7.json")
put("; W['feed']=json.load(was('/root/w/feed744.json'))",""); i=t.index("    w=W[k]; q=np.zeros(5)"); j=t.index("CA={}")
t=t[:i]+"""    return sum(p*np.array([b>1,(r1 or 0)>=3,(r2 or 0)>=3,r2==4,r3==4],float) for p,b,r1,r2,r3 in W[k][int(out==2)][occ])
"""+t[j:]
put("for k in KIND:\n    m=rowsof","for k in [x for x in KIND if x!='feed']:\n    m=rowsof"); put("100*S0['p']","100*S0['p'][0]")
put("print('\\nIII. THE STEAL.","""print('\\nMen on first and second (third or not), the man on second home, of 100, the five kinds; and the man from first two or more')
for n,d in [('MLB',M)]+[(a,O[a]) for a in A]: q=d[d.K.isin(['fumble','wild','catch','dropOut','dropIn'])&((d.occ.astype(int)&3)==3)]; x=(q.r2==4).mean(); y=(q.r1.astype(float)>=3).mean(); print('   %-8s %.1f (%.1f) | %.1f, n %d'%(n,100*x,100*(x*(1-x)/len(q))**.5,100*y,len(q)))
print('\\nIII. THE STEAL.""")
put("    print('       second, nobody on third:","""    q=b[b.th==1]; w=[((q.b==2)&(q.on3==0),(e.b==2)&(e.on3==0)),((q.b==2)&(q.on3==1),(e.b==2)&(e.on3==1)),(q.b==3,e.b==3)]; print('       errors of 100 throws, second with third empty, with third taken, third: '+', '.join('%.2f (%.2f) %d of %d'%(100*y.sum()/x.sum(),100*(y.sum())**.5/x.sum(),y.sum(),x.sum()) for x,y in w)+'; the run from third on it %.0f a season'%sea((e.on3==1).sum(),g))
    print('       second, nobody on third:""")
t+="""
print('\\nV. THE GUARD: at every error draw in regular games, a season: the chances summed | drawn, by kind')
SI=['fumble','wild','catch','feed','dropOut','dropIn']; GD={a:np.array([[json.load(was('/root/w/r747/%s-%d.gd'%(a,s))).get(k,[0,0,0]) for k in SI] for s in S],float)*2430/(len(G[a])/4) for a in A}
for a in A: v=GD[a].mean(0); print('  %-8s whole %.1f [%s] | %.0f ;  '%(a,v[:,1].sum(),' '.join('%.0f'%x for x in GD[a][:,:,1].sum(1)),v[:,2].sum())+'  '.join('%s %.1f|%.0f'%(k,x[1],x[2]) for k,x in zip(SI,v)))
"""
__file__=f; exec(compile(t,f,'exec'))
