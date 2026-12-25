# Catches on MLB's own balls, MLB beside a toss (tossof.js), by where the flight says a ball like it comes down and how long it hangs; and who makes them.   SCR=.. python3 cells.py BALLS NAME=TOSS.f32 ..
import sys,os; from front import *
B=sys.argv[1]; b=pd.read_pickle(B+'.pkl').reset_index(drop=True); h=np.fromfile(B+'.hang','<f4').reshape(-1,6); b['r'],b['h']=h[:,0],h[:,1]; out=~b.events.isin(['single','double','triple','home_run','field_error']); b['c']=out&b.la.ge(8) if 'la' in b else out; b['of']=b.hit_location>=7; b['k']=b.events.map({'single':1,'double':2,'triple':3,'home_run':4}).fillna(0)
# a grounder's out isn't a catch: Savant's bb_type
gb=b.bb_type.eq('ground_ball'); b['cof']=b.c&b.of&~gb; b['cin']=b.c&~b.of&~gb
Z=[('MLB',b)]
for a in sys.argv[2:]:
    n,f=a.split('='); t=toss(f).drop_duplicates('i').set_index('i').reindex(range(len(b))); q=b[['r','h','pull','launch_angle','launch_speed']].copy(); ok=t.out.notna(); q['cof']=t.out==1; q['cin']=(t.outany==1)&(t.who<6); q['k']=np.where(t.code>=8,t.code-7,0); q['ok']=ok; Z.append((n,q[ok]))
def tab(col,E,rows=None):
    for n,d in Z:
        g=pd.cut(d[col],E,right=False); x=d.groupby(g,observed=False); print('%-5s'%n,'%-6s'%col,' '.join('%5.0f-%-4.0f'%(u,v) for u,v in zip(E,E[1:])) if n=='MLB' else ''); 
        for l,c in(('outfield','cof'),('infield','cin')): print('   %-10s'%l,' '.join('%9.1f '%v for v in 100*x[c].mean()))
        print('   %-10s'%'singles',' '.join('%9.1f '%v for v in 100*x.k.apply(lambda v:(v==1).mean()))); print('   %-10s'%'balls',' '.join('%9d '%v for v in x.size()))
if __name__=='__main__':
    for n,d in Z: print(n,'all: caught by the outfield %.2f, the infield %.2f; singles %.2f doubles %.2f homers %.2f'%(100*d.cof.mean(),100*d.cin.mean(),*(100*(d.k==j).mean() for j in(1,2,4))))
    tab('r',[0,100,140,180,200,220,240,260,280,300,330,360,500]); tab('h',[0,1,1.5,2,2.5,3,3.5,4,4.5,5,5.5,6,7]); tab('launch_angle',[8,12,16,20,25,30,35,40,50,60,90])
    print("\ncaught for 100 balls by feet out (rows) and seconds (columns): MLB / ours, balls"); H=[1,2,2.5,3,3.5,4,4.5,5,5.5,6.5]; R=[120,160,190,220,250,280,310,350]
    print('         '+' '.join('%14.1f-%-3.1f'%(u,v) for u,v in zip(H,H[1:])))
    for u,v in zip(R,R[1:]):
        o=[]
        for p,q in zip(H,H[1:]): g=[d[(d.r>=u)&(d.r<v)&(d.h>=p)&(d.h<q)] for _,d in Z]; o.append('%5.0f/%-3.0f (%4d) '%(*(100*(x.cof|x.cin).mean() for x in g[:2]),len(g[0])) if len(g[0])>=40 else ' '*17)
        print('%3d-%3d   '%(u,v),' '.join(o))
