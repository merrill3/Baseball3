# 7b2q7 part 3: the fielder's shares with the game's ask as it is (.12, no spread) beside the ways with a spread; and the rule on paper, over our recorded plays of 631 to 634 (spent), before a season of it is played.   python3 -I -W ignore paper642.py > out/paper.txt      Writes /root/w/look642s.pkl.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from look642 import *; import json; from habit642 import hat; from lib642 import frame,E,N10
if __name__=='__main__':
    H=pd.read_pickle('/root/w/H641.pkl'); X=H[H.occ==2].copy(); X['deg']=deg(X.wx,X.wy); m=pd.read_pickle('/root/w/m641.pkl'); m=m[(m.occ==2)&m.f.notna()].copy(); m['deg']=deg(m.wx,m.wy); Y=(2024,2025,2026)
    J=[(l,m,X,f,None) for l,f in (('.12, no spread',{'ask':.12,'sd':.02}),('.12, spread read',{'ask':.12}),('.04, spread read',{'ask':.04}))]+[(y,m[m.y==y],X,{'ask':.12,'sd':.02},edges(m[m.y==y].f,10)) for y in Y]
    with Pool(4) as p: Q=dict(p.map(job,J,1))
    print('MLB: looked at, of 100')
    for l,q in Q.items(): print('  %-18s %s | spread %.2f | misfit %.0f of %d'%(l,', '.join('%s %.1f (%.1f)'%(w,100*(1-q['t'][11+i]),100*q['e'][11+i]) for i,w in enumerate(W)),q['t'][1],q['mis'],q['df']))
    pd.to_pickle({k:v['t'] for k,v in Q.items()},'/root/w/look642s.pkl'); h=json.load(open('/root/w/habit642.json')); d=X[X.arm=='hbfw'].copy(); r=np.random.default_rng(2); dr=d.sp.values; P=d.pos.isin((1,2)).values; z=np.where(P,hat(dr,h['KP'])@h['P'],hat(dr,h['KI'])@h['I'])+h['v']*(d.v.values-27.5); 
    s2=h['own']; G=np.mean([1/(1+np.exp(-(z+s2*r.normal(0,1,len(z))))) for _ in range(200)],0); g=np.where(d.pos.values==6,np.where(np.degrees(np.arctan2(d.px,d.py))<-15,4,5),d.pos.map(GR0).values).astype(int); F=d.F.values; K=30/28/4
    print('\nPAPER, second alone, hbfw\'s plays of 631 to 634 (%d): goes %.1f (MLB 70.8); by slice %s'%(len(d),100*G.mean(),' '.join('%.0f'%(100*G[(dr>=a)&(dr<b)].mean()) for a,b in zip(E[:-1],E[1:]))))
    print('  a league-season, second alone: outs (MLB 49); failed throws, no error (all; the batter out at first, as scored a choice: MLB 3.4); short, of 100 who go out in the hole, nearer (MLB 18.2, 4.2)')
    for l in list(Q)[:3]:
        t=Q[l]['t']; look=1-t[11:17][g]; o=c=f=0; sg=np.zeros(len(d))
        for _ in range(200): a=t[0]+t[1]*r.normal(0,1,len(d)); th=(F>a)*look*G; pr=1/(1+np.exp(-np.clip(F/.07,-40,40))); sg+=th*pr/200; f+=(th*(1-pr)).sum()/200; c+=(th*(1-pr)*(d.m1.values>0)).sum()/200
        print('  %-18s outs %.0f | failed %.1f, scored a choice %.1f | short %.1f %.1f | by who %s'%(l,sg.sum()*K,f*K,c*K,*(100*sg[g==k].sum()/G[g==k].sum() for k in (4,5)),' '.join('%.1f'%(100*sg[g==k].sum()/G[g==k].sum()) for k in range(4))))
