# 7b2h7, 4 and 5: seasons 108 to 111 (r24-07b2r2/play50.sh): g8, the candidate flight with today's fences (c0) and with the moved ones (c1). A team-game or of 100; Montreal out. No MLB column: its file here holds only balls with a distance and a bat angle, another crowd.   python3 -W ignore seasons7.py
import sys,glob,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../r24-07b2r'); import numpy as np,pandas as pd; from multiprocessing import Pool
SE,AR=(108,109,110,111),('g8','c0','c1'); BD=((-90,10),(10,14),(14,20),(20,28),(28,35),(35,50),(50,91)); WT=((14,28),(28,50),(25,30),(30,35),(35,40),(40,50))
def rows(d,g):   # d: balls in play with la, ev, e (event); homers in
    n=lambda *x:d.e.isin(x).sum()/g; hit=d.e.isin(['single','double','triple']); hr=d.e=='home_run'; o={}
    o.update({'homers':n('home_run'),'doubles':n('double'),'triples':n('triple'),'singles':n('single'),'hits of 100 in play':100*hit[~hr].mean()})
    for a,b in BD: k=(d.la>=a)&(d.la<b)&~hr; o['hits of 100, launch %d to %d'%(a,b)]=100*hit[k].mean()
    for a,b in WT: k=(d.la>=a)&(d.la<b)&~hr; o['caught of 100, launch %d to %d'%(a,b)]=100*(~hit[k]&~d.err[k]).mean()
    k=(d.la>=10)&(d.la<20)&~hr; o['liners caught, 10 to 20']=100*(~hit[k]).mean(); return o
def one(j):
    a,s=j; d=pd.concat([pd.read_csv(p,sep='\t',low_memory=False,usecols=['game_pk','inning_topbot','at_bat_number','pitch_number','events','home_team','post_bat_score','launch_speed','launch_angle','type']) for p in glob.glob('/root/w/r70/%s-%s/pitches-*'%(a,s))]); d=d[d.home_team!='MTL'].sort_values(['game_pk','at_bat_number','pitch_number']); g=2*d.game_pk.nunique(); b=d[(d.type=='X')&d.launch_angle.notna()]; q=pd.DataFrame(dict(la=b.launch_angle.round(),ev=b.launch_speed,e=b.events.fillna(''))); q['err']=q.e=='field_error'
    o={'runs':d.groupby(['game_pk','inning_topbot']).post_bat_score.max().mean()}; o.update(rows(q,g)); return a,s,o
if __name__=='__main__':
    with Pool(4) as P: R=P.map(one,[(a,s) for a in AR for s in SE],chunksize=1)
    V={a:pd.DataFrame([r[2] for r in R if r[0]==a]) for a in AR}
    try:
        from both import ours
        for a in AR:
            t=ours(a,SE,'/root/w/r70')
            for k,n in (('f3h','tag-ups home'),('f2t','tag-ups to third')): z=t[t.kind==k]; V[a][n+': tried of 100']=[100*z[z.seed==s].tried.mean() for s in SE]; V[a][n+': out of 100 tries']=[100*z[(z.seed==s)&(z.tried==1)].out.mean() for s in SE]
    except Exception as e: print('no tag-ups:',repr(e))
    print('%-34s '%''+' '.join('%8s'%a for a in AR)+' | less g8 (error, seed to seed)')
    for n in V['g8']:
        f='%8.3f' if V['g8'][n].mean()<9 and 'of 100' not in n else '%8.2f'; print('%-34s'%n,*[f%V[a][n].mean() for a in AR],'|',' | '.join((f.replace('8','+')%(V[a][n]-V['g8'][n]).mean())+' (%.3f)'%((V[a][n]-V['g8'][n]).std(ddof=1)/2) for a in AR[1:]))
