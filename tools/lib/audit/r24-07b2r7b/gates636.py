# 7b2r7b part 3: every A and B gate, and the choice's (628a), arms beside hbf; the change in errors of the pair.   python3 -W ignore gates636.py hbs hbr > out/gates.txt      SEEDS=.. DIR=.. for others
import sys,os,glob; H=os.path.dirname(os.path.abspath(__file__)); D=os.environ.get('DIR','/root/w/r636'); S=[int(x) for x in os.environ.get('SEEDS','623,624,625,626').split(',')]; A=['hbf']+sys.argv[1:]; sys.argv=sys.argv[:1]
sys.path[:0]=[H+'/../r24-07b2q',H+'/../r24-07b2r7']
import importlib.util as iu, numpy as np,pandas as pd; from multiprocessing import Pool
def load(n,f): m=iu.spec_from_file_location(n,f); x=iu.module_from_spec(m); sys.modules[n]=x; m.loader.exec_module(x); return x
G=load('g7',H+'/../r24-07b2r7/gates.py'); os.environ['DIR']=D; B=load('b7',H+'/../r24-07b2r7/gb.py'); both=G.both; sea75=G.sea75; sea75.D=D if hasattr(sea75,'D') else None
import inspect
src=inspect.getsource(B.our).replace("'/root/w/r635'",repr(D)); exec(src,B.__dict__)
def bq(j): a,s,g,T,d=B.our(j); r=B.read(d,2*d.game_pk.nunique()); r['infield']=T['infield']; return j,r
def sq(j): q=sea75.our(j).reset_index(drop=True); q=q[~q.home_team.isin(('MTL','MON'))].assign(sp=q.spray.abs()); return j,sea75.tab(q,1)[:,0]
if __name__=='__main__':
    J=[(a,s) for a in A for s in S]; k=len(S)**.5
    with Pool(4) as p: b1=p.map_async(bq,J,1); s1=p.map_async(sq,J,1); BQ=dict(b1.get()); SQ=dict(s1.get())
    M=both.mlb(); X={a:both.ours(a,S,D) for a in A}; V={}
    M=M.copy(); fly=M.kind.isin(['f3h','f2t'])&(M.out==1)&(M.ob<M.to); M=M[~fly]   # 632's count: a runner doubled off is no try
    for n,kd,f,m,w,o in G.R:
        for a in A: V[a,n]=np.array([G.t(X[a][X[a].seed==s],kd,f,o)[0] for s in S])
    L=[(r[0],r[3],r[4]) for r in G.R]
    for n,(i,j),m,w in (('B7 gaps',(1,1),19.,5),('B7 center',(1,2),15.,5),('B8 gaps',(0,1),3.,3),('B8 center',(0,2),2.,3)):
        for a in A: V[a,n]=np.array([SQ[a,s][4*i+j] for s in S])
        L.append((n,m,w))
    for o in (0,1):
        n='- third, outs of tries (632), %s out'%('none','one')[o]; f=lambda d,o=o:d.outs==o; L.append((n,None,0)); G.R.append((n,'f2t',f,None,0,1))
        for a in A: V[a,n]=np.array([G.t(X[a][X[a].seed==s],'f2t',f,1)[0] for s in S])
    print('row (MLB, within) | '+' | '.join(A)+' | then for each arm: change (error of the pair), changes in errors; room in errors')
    for n,m,w in L:
        t=''
        if m is None: r=[x for x in G.R if x[0]==n][0]; m=G.t(M,r[1],r[2],r[5])[0]
        for a in A[1:]:
            z=V[a,n]-V['hbf',n]; e=max(z.std(ddof=1)/k,1e-6); q=V[a,n]; t+=' | %+5.1f (%.1f) %+4.1f; room %s'%(z.mean(),e,z.mean()/e,'%.1f%s'%((w-abs(q.mean()-m))/(q.std(ddof=1)/k),'' if w-abs(q.mean()-m)>0 else ' OUT') if w else '-')
        print('  %-34s %5.1f %s | '%(n,m,w or ' ')+' | '.join('%5.1f'%V[a,n].mean() for a in A)+t)
    from lib623 import ours,row
    F={(a,s):ours(a,[s],D) for a,s in J}
    print("THE CHOICE'S GATES (628a), "+' | '.join(A)+': four-season means, change (error)')
    def pr(n,m,w,g): v={a:np.array([g(a,s) for s in S]) for a in A}; print('  %-46s MLB %5.1f within %s | '%(n,m,w)+' | '.join('%5.1f'%v[a].mean() for a in A)+''.join(' | %+.2f (%.2f)%s'%((v[a]-v['hbf']).mean(),(v[a]-v['hbf']).std(ddof=1)/k,'' if not isinstance(w,int) or abs(v[a].mean()-m)<=w else ' OUT') for a in A[1:]))
    at=lambda w,i:lambda a,s:row(F[a,s][F[a,s].who==w])[i]
    pr('first out at third, first and second',6.2,6,at('12',1)); pr('first out at third, full',3.6,6,at('123',1)); pr('first out at home, full',22.3,6,at('123',0))
    q=lambda n:lambda a,s:BQ[a,s][n]
    pr('double plays, first and second',32.3,5,q('on 12: double plays')); pr('double plays, full',27.2,5,q('on 123: double plays')); pr('double plays, first alone',32.6,3,q('on 1: double plays')); pr('a runner only, all',23.7,5,q('all: runner only')); pr('hits, full (against the base)',29.8,'-',q('on 123: hits')); pr('infield hits of 1,000 low balls',69.0,3,q('infield'))
    pr('throws home, full, .12 s or less to spare',0,'none',lambda a,s:float(((F[a,s].who=='123')&(F[a,s].choice==4)&(F[a,s].m4<=.12)).sum()) if 'm4' in F[a,s] else np.nan)
    print('A TEAM-GAME: change (error)'); T={}
    for a,s in J:
        d=pd.concat([pd.read_csv(f,sep='\t',usecols=['game_pk','events','bat_score','post_bat_score'],low_memory=False) for f in glob.glob('%s/%s-%d/pitches*'%(D,a,s))]); n=2*d.game_pk.nunique(); T[a,s]={'runs':(d.post_bat_score-d.bat_score).sum()/n,**{c:(d.events==c).sum()/n for c in ('single','double','triple','field_error','sac_fly')}}
    for c in T[J[0]]: v={a:np.array([T[a,s][c] for s in S]) for a in A}; print('  %-12s '%c+' | '.join('%.4f'%v[a].mean() for a in A)+''.join(' | %+.4f (%.4f)'%((v[a]-v['hbf']).mean(),(v[a]-v['hbf']).std(ddof=1)/k) for a in A[1:]))
