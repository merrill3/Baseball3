# 7b2q7 part 3: how often MLB's fielder looks at the man on second, short's ball in two parts, the ask held at the game's .12 (and at 641's .04): 641's mended reader (lib641.fit5) with a sixth group. After r24-07b2q6/ctl641.py and curve641.py (H641.pkl, m641.pkl).   python3 -I -W ignore look642.py > out/look.txt
import sys,os; H0=os.path.dirname(os.path.abspath(__file__)); L6=H0+'/../r24-07b2q6'; sys.path[:0]=[L6,H0+'/../r24-07b2q4']
s=open(L6+'/lib641.py').read().replace('__file__',repr(L6+'/lib641.py'))
def sub(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
sub("def grp(q): return q.pos.map(GR0).values.astype(int)","def grp(q):\n    g=q.pos.map(GR0).values.astype(int); return np.where((g==4)&(q.deg.values>=-15),5,g)")
sub("N5='ask sd width top d0 d1 d2 d3 d4 j n0 n1 n2 n3 n4'","N5='ask sd width top d0 d1 d2 d3 d4 d5 j n0 n1 n2 n3 n4 n5'"); sub("+[-3]*5+[.02]+[0.]*5)","+[-3]*6+[.02]+[0.]*6)"); sub("+[3.]*6+[1.]*5)","+[3.]*7+[1.]*6)"); sub("+[.01]*6+[.005]*5)","+[.01]*7+[.005]*6)")
sub("t[4:9][g])/t[9]","t[4:10][g])/t[10]"); sub("t[10:15][g]","t[11:17][g]"); sub("fr=[k for k in range(15) if","fr=[k for k in range(17) if"); sub("0,0,0,0,0,.8,.8,.9,.9,.8,.6]","0,0,0,0,0,0,.8,.8,.9,.9,.8,.5,.85]"); sub("e=np.full(15,np.nan)","e=np.full(17,np.nan)")
g={'__name__':'lib642x','__file__':L6+'/lib641.py'}; exec(compile(s,'lib642x','exec'),g); globals().update({k:v for k,v in g.items() if not k.startswith('__')})
from multiprocessing import Pool
deg=lambda x,y:np.degrees(np.arctan2(x,y)); W=['pitcher','first','second','third','short, hole','short, nearer']
def job(a): l,m,o,fix,ed=a; return l,fit5(m,o,0.,fix,ed=ed)
if __name__=='__main__':
    H=pd.read_pickle('/root/w/H641.pkl'); X=H[H.occ==2].copy(); X['deg']=deg(X.wx,X.wy); m=pd.read_pickle('/root/w/m641.pkl'); m=m[(m.occ==2)&m.f.notna()].copy(); m['deg']=deg(m.wx,m.wy); R=X[X.arm=='nearR']; key=lambda q:pd.MultiIndex.from_frame(q[['y','F','ev']]); O=X[~key(X).isin(key(R))]; print('MLB',len(m),'short past -15:',int(((m.pos==6)&(m.deg<-15)).sum()),'nearer:',int(((m.pos==6)&(m.deg>=-15)).sum()))
    with Pool(4) as p:
        q0=fit5(m,X,0.,{'ask':.12}); run=list(q0['t'][4:11]) if False else None
        d641=[-1.68,-3.0,-2.81,1.51,-.24,-.24,1.58]; pl=[.88,.98,.98,.75,.5,.85]; r=np.random.default_rng(4); J=[]
        for k in range(10): z=R.sample(5450,random_state=k).copy(); z['k']=draw5(z,[.12,.4,.07,.95]+d641+pl,r); J.append((k,z,O,{'ask':.12},None))
        Q=dict(p.map(job,J,1)); T=np.array([Q[k]['t'][11:17] for k in range(10)]); print('CONTROL: looked at, of 100, planted and read (mean, spread of ten)'); 
        for i,w in enumerate(W): print('  %-14s %4.0f | %5.1f (%.1f)'%(w,100*(1-pl[i]),100*(1-T[:,i]).mean(),100*T[:,i].std(ddof=1)))
        a,b=1-T[:,4],1-T[:,5]; ok=abs(a.mean()-.5)<=.07 and abs(b.mean()-.15)<=.07 and (a>b).sum()>=9; print('  in the right order %d of 10; the spread of the ask read %.2f (.40 planted): %s'%((a>b).sum(),np.mean([Q[k]['t'][1] for k in Q]),'PASSES' if ok else 'FAILS'))
        if ok:
            Y=(2024,2025,2026); J=[((ak,'all'),m,X,{'ask':ak},None) for ak in (.12,.04)]+[((.12,y),m[m.y==y],X,{'ask':.12},edges(m[m.y==y].f,10)) for y in Y]+[(('free','all'),m,X,{},None)]; Q=dict(p.map(job,J,1)); print('\nMLB: looked at, of 100')
            for l,q in Q.items(): print('  ask %-5s %-5s | %s | spread of the ask %.2f | misfit %.0f of %d%s'%(l[0],l[1],', '.join('%s %.1f (%s)'%(w,100*(1-q['t'][11+i]),'%.1f'%(100*q['e'][11+i]) if q['e'][11+i]==q['e'][11+i] else '-') for i,w in enumerate(W)),q['t'][1],q['mis'],q['df'],'' if l[0]!='free' else ' | ask read %.2f (%.2f)'%(q['t'][0],q['e'][0])))
            pd.to_pickle({k:v['t'] for k,v in Q.items()},'/root/w/look642.pkl')
