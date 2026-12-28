# 7b2r5b: the same fits with each toss counted by how near our outfielder had it to where MLB's had it (the chart's mark). Does the seen part shrink?   python3 -W ignore mark.py > out/mark.txt
from frames import *
def near(d,sg):
    if not sg: return d
    a=np.radians(d.p.values); far=d.far.values if 'far' in d else None; e=np.hypot(d.x-far*np.sin(a),d.yy-far*np.cos(a)); d=d.copy(); d['e']=e; mn=d.groupby('id').e.transform('min'); d['w']=d.w*np.exp(-(d.e**2-mn**2)/(2*sg*sg)); d['w']/=d.groupby('id').w.transform('sum'); return d
own=pd.read_pickle('/root/w9/own84.pkl')[['id','far']]; N=N.drop(columns=['far'],errors='ignore').merge(own,on='id')
G=[('s13 u2 ground',lambda d:(d.kind=='s13')&d.un2&(d.la<10)),('s13 u2 air',lambda d:(d.kind=='s13')&d.un2&(d.la>=10)),('s13 two out',lambda d:(d.kind=='s13')&~d.un2),('s2h u2 ground',lambda d:(d.kind=='s2h')&d.un2&(d.la<10)),('s2h u2 air',lambda d:(d.kind=='s2h')&d.un2&(d.la>=10)),('s2h two out',lambda d:(d.kind=='s2h')&~d.un2),('d1h u2',lambda d:(d.kind=='d1h')&d.un2),('d1h two out',lambda d:(d.kind=='d1h')&~d.un2)]
if __name__=='__main__':
    X0=dict(ours=N,**{'24-25':M[M.y<2026],'2026':M[M.y==2026]}); J=[];K=[]; S0=dict(d=0.,S=.5,U=.3,E=.3,a=0.); keep={}
    for w,d in X0.items():
        for sg in (0,25,12):
            z=near(d,sg)
            if sg==12: b=z.groupby('id').e.min(); keep[w]=b; print('%s: nearest toss to the mark, feet, 50 75 90 of 100: %s; ours less the mark in depth, middle %.1f'%(w,' '.join('%.0f'%v for v in np.percentile(b,(50,75,90))),((np.hypot(z.x,z.yy)-z.far)*z.w).groupby(z.id).sum().median()))
            if sg==12: near_ok=b[b<15].index; z15=z[z.id.isin(near_ok)]
            for g,c in G:
                J.append((D2(z[c(z)]),{},.2,None,S0)); K.append((g,w,str(sg)))
                if sg==12: J.append((D2(z15[c(z15)]),{},.2,None,S0)); K.append((g,w,'12, within 15 ft'))
    with Pool(4) as p: R=dict(zip(K,p.map(boot,J,1)))
    for g,_ in G:
        for w in X0: print('  %-14s %-5s '%(g,w)+' | '.join('%s: d %+.2f seen %.2f unseen %.2f error %.2f asks %+.2f'%('all alike' if s=='0' else 'within ~'+s+' ft' if len(s)<3 else s,*[R[(g,w,s)][0][k] for k in 'dSUEa']) for s in ('0','25','12','12, within 15 ft')))
