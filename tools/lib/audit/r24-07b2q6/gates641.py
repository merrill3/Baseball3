# 7b2q6 part 4: every gate of 628a and every A and B gate, hbfw beside `second`: r24-07b2q4/gates639.py on other seasons (seeds as arguments; none: the build's).   python3 -W ignore gates641.py [SEEDS] > out/gates.txt
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); D='/root/w/r641'; os.environ['DIR']=D; S=[int(x) for x in sys.argv[1:]] or [635,636,637,638]; sys.argv=sys.argv[:1]
sys.path[:0]=[H+'/../r24-07b2q2',H+'/../r24-07b2r',H+'/../r24-07b2r5',H+'/../r24-07b2q']
import re,numpy as np,pandas as pd,glob; from multiprocessing import Pool
import sea75,both,lib623,gb
exec(re.search(r'(?ms)^u=lambda.*?(?=^def t\()',open(H+'/../r24-07b2q2/gates.py').read()).group(0)); exec(re.search(r'(?m)^def t\(.*$',open(H+'/../r24-07b2q2/gates.py').read()).group(0))
A=('hbfw','second'); src=open(gb.__file__).read().replace('/root/w/r628',D); g={}; exec(src.split("if __name__")[0],g); our=g['our']; read=g['read']
def one(j): a,s,n,T,d=our(j); e=pd.concat([pd.read_csv(f,sep='\t',usecols=lambda c:c in('events','bat_score','post_bat_score','game_pk'),low_memory=False) for f in glob.glob('%s/%s-%d/*.gz'%(D,a,s))]); T['error']=(e.events=='field_error').sum()/n; T['runs']=(e.post_bat_score-e.bat_score).sum()/n if 'post_bat_score' in e else np.nan; return a,s,T,read(d,2*d.game_pk.nunique())
if __name__=='__main__':
    with Pool(4) as p: W=p.map(one,[(a,s) for a in A for s in S],1); Q=dict(zip([(a,s) for a in A for s in S],p.map(sea75.our,[(a,s) for a in A for s in S])))
    r={(a,s):{**T,**d} for a,s,T,d in W}; F={a:lib623.ours(a,S,D) for a in A}
    for a in A:
        for s in S:
            x=F[a][F[a].seed==s]
            for w,b in (('12',3),('123',3),('123',4),('13',4)): y=x[x.who==w]; r[a,s]['first out at %s, on %s'%({3:'third',4:'home'}[b],w)]=100*(y['first']==b).mean()
    X={a:both.ours(a,S,D) for a in A}
    for a in A:
        for s in S:
            d=X[a][X[a].seed==s]
            for n,k,f,m,w,out in R:
                if m is not None: r[a,s][n]=t(d,k,f,out)[0]
            q=Q[a,s].reset_index(drop=True); q=q[~q.home_team.isin(('MTL','MON'))].assign(sp=q.spray.abs()); T=sea75.tab(q,1)[:,0]
            for n,(i,j) in (('B7 gaps',(1,1)),('B7 center',(1,2)),('B8 gaps',(0,1)),('B8 center',(0,2))): r[a,s][n]=T[4*i+j]
    G=[('first out at third, on 12',6.2,6),('first out at third, on 123',3.6,6),('first out at home, on 123',22.3,6),('first out at home, on 13',9.8,None),('on 12: double plays',32.3,5),('on 123: double plays',27.2,5),('on 1: double plays',32.6,3),('on 13: double plays',26.6,None),('all: runner only',23.7,5),('infield',69.0,3),('on 123: hits',29.8,None),('all: double plays',31.7,None)]+[(n,m,w) for n,k,f,m,w,o in R if m is not None]+[('B7 gaps',19.,5),('B7 center',15.,5),('B8 gaps',3.,3),('B8 center',2.,3)]
    v=lambda a,n:np.array([r[a,s][n] for s in S]); print('row (MLB, within; - not gated) | '+' | '.join(A)+' | second less hbfw (error of the pair) | gate, second')
    for n,m,w in G: z=v('second',n)-v('hbfw',n); ok=lambda a:'-' if w is None else 'pass' if abs(v(a,n).mean()-m)<=w else 'MISS'; print('%-30s %5.1f %s | %s | %+5.1f (%.1f) | %s%s'%(n,m,w if w else '-',' | '.join('%5.1f'%v(a,n).mean() for a in A),z.mean(),z.std(ddof=1)/2,ok('second'),'' if ok('second')==ok('hbfw') else '   <-- hbfw '+ok('hbfw')))
    print('\na team-game'); 
    for n in ('runs','error','dp','single','double plays a team-game, low balls'): print('  %-38s '%n+' | '.join('%.4f'%v(a,n).mean() for a in A)+' | '+' | '.join('%s %+.4f (%.4f)'%(a,(v(a,n)-v('hbfw',n)).mean(),(v(a,n)-v('hbfw',n)).std(ddof=1)/2) for a in A[1:]))
