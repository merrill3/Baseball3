# 7b2y3c (736): MLB's drops by how hard, fair balls only, beside 729's rows (foul catches in), and the test of plan.md: does the engine's own chance of the catch hold MLB's shares?   python3 -I -W ignore shares736.py > out/shares736.txt   (ours: joined2 on the scratch copy of the game as it stood, D=/root/w/r736)
import sys,os,glob,json,re; H=os.path.dirname(os.path.abspath(__file__)); A='/root/w/m/tools/lib/audit'; sys.path.insert(0,A+'/r24-07b2y3a')
from lib729 import *
from join645 import K
from multiprocessing import Pool
AIR=['line','fly','pop']; BD=((0,.5),(.5,.8),(.8,.95),(.95,.99),(.99,1.01)); SIDE=(('outfield',[7,8,9]),('infield',[1,2,3,4,5,6]))
def one(f): return pd.DataFrame([{K[k]:x.get(k) for k in K} for x in json.load(open(f))])
def foulmark(ev): return any(m=='FL' or re.fullmatch(r'[PFLG]?\d+[A-Z]*F',m) for m in re.sub(r'[!?#+-]','',ev.partition('.')[0]).split('/')[1:])
def side(M):
    M=M[~M.bunt].copy(); M['foul']=M.ev.map(foulmark); c=M[M.ball.isin(AIR)&M.pos.notna()&~M.hit&(M.what.eq('drop')|M.made.gt(0))].copy(); c['D']=c.what.eq('drop')&c.by.eq(c.pos); return M,c
def tracked(M):
    with Pool(4) as p: t=pd.concat(p.map(one,sorted(glob.glob('/root/w/oaa/*.json')),chunksize=4),ignore_index=True)
    for k in t.columns.difference(['stand','way']): t[k]=pd.to_numeric(t[k],errors='coerce')
    M['mo']=M.game_date.str[5:7].astype(int); M['ev0']=M.launch_speed; M['mph']=np.floor(M.ev0+.5); M['home']=(M.h==0)*1; M['hit']=M.hit*1; q=M[M.pos.between(3,9)&M.mph.notna()&M.events.ne('home_run')].copy()
    for p in range(3,10): m=q.pos.eq(p); q.loc[m,'fid']=q.loc[m,'fielder_%d'%p]
    key='y mo fid pos stand hit mph home'.split(); u=lambda d:d[~d.duplicated(key,keep=False)]; j=u(q).merge(u(t),on=key,how='inner'); j=j[j.ball.isin(AIR)&j.hit.eq(0)&(j.what.eq('drop')|j.made.gt(0))].copy(); j['D']=j.what.eq('drop')&j.by.eq(j.pos); return j
def W(c,j,ps): d=c[c.pos.isin(ps)]; x=j[j.pos.isin(ps)]; return (d.D.sum()/x.D.sum())/((~d.D).sum()/(~x.D).sum())
def jr(x,r):
    k=x.D.sum()*r; n=(~x.D).sum()+k; yy=[1000*z.D.sum()*r/max(1,(~z.D).sum()+z.D.sum()*r) for _,z in x.groupby('y')]; return 1000*k/max(n,1),max(1000*np.sqrt(max(x.D.sum(),1))*r/max(n,1),np.std(yy,ddof=1)/np.sqrt(len(yy))),yy,int(x.D.sum()),len(x)
def s5(q): return '%.2f (%.2f) [%s] drops %d of %d'%(q[0],q[1],' '.join('%.1f'%v for v in q[2]),q[3],q[4])
def oair(f,seeds=S):
    R=[]; n=0
    for s in seeds:
        for l in open(f%s):
            x=json.loads(l)
            if x.get('k')=='game': n+=1
            if 'bt' in x or 'code' in x: R.append((s,x.get('k'),x.get('pos'),x.get('cp'),x.get('fair'),x['foul'],x['la'],x.get('p'),x.get('st'),x.get('code'),x['c'])) 
    o=pd.DataFrame(R,columns='y k P cp fair foul la p st code c'.split()); return o,n
if __name__=='__main__':
    M=mlb(); M,c=side(M); o,n=oair('/root/w/r736/joined2-%d.ev'); print('proof, balls in play a game: MLB %.2f; joined2 %.2f'%(len(mlb())/M.game_pk.nunique(),(o.foul==0).sum()/n))
    print('\nA. MLB, of 1,000 caught or dropped: all (729) | fair only | foul share of catches')
    for nm,q,bb in [(t+' '+b,q,[b]) for t,q in SIDE for b in AIR]+[(t,q,AIR) for t,q in SIDE]+[(PN[p],[p],AIR) for p in range(1,10)]:
        d=c[c.pos.isin(q)&c.ball.isin(bb)]; f=d[~d.foul]; print('  %-14s %s | %.2f %s | %.3f'%(nm,rate(d,d.D),1000*f.D.mean(),rate(f,f.D),d.foul.mean()))
    j=tracked(M); z=o[o.k.eq('a')&(o.foul==0)&(ball(o.la)!='ground')].copy(); z['pos']=z.P.map(NP); q=np.array(z.p.tolist(),float); s=np.array(z.st.tolist(),float); z['ft']=np.hypot(*(q-s).T); f=z[z.fair==1]; cf=c[~c.foul]; jf=j[~j.foul]
    print('\nB. tracked, fair only (drops marked foul: %d); MLB rate | share of chances, MLB, ours | ours over MLB'%c[c.foul].D.sum())
    for nm,ps in SIDE:
        r=W(cf,jf,ps); x=jf[jf.pos.isin(ps)]; y=f[f.pos.isin(ps)]; w=np.where(x.D,r,1.); print(nm,'weight %.2f; ours %d'%(r,len(y))); big=True
        for a,b in BD: m=x.esr.ge(a)&x.esr.lt(b); u=100*w[m].sum()/w[x.esr.notna()].sum(); v=100*(y.cp.ge(a)&y.cp.lt(b)).mean(); big&=not(u>=5 and not .5<=v/u<=2); print('  chance %g to %g: %s | %.1f %.1f | %.2f'%(a,b,s5(jr(x[m],r)),u,v,v/u))
        m=x.esr.lt(.95); u=w[m].sum()/w[x.esr.notna()].sum(); v=(y.cp<.95).mean(); print('  under .95: MLB %.3f ours %.3f, over MLB %.2f; the test (a) %s (b) %s'%(u,v,v/u,2/3<=v/u<=1.5,big))
        for a,b in ((0,20),(20,40),(40,60),(60,80),(0,80),(80,200)): m=x.ft.ge(a)&x.ft.lt(b); print('  ran %d to %d: %s | %.1f %.1f'%(a,b,s5(jr(x[m],r)),100*w[m].sum()/w[x.ft.notna()].sum(),100*(y.ft.ge(a)&y.ft.lt(b)).mean()))
