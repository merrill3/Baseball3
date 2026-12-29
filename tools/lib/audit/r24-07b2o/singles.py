# 637b: runners put out on singles: from 637's set to 632's, one condition at a time; outs a season, tries, outs of 100 tries. MLB each year, ours on 623 to 626.
# Told first in plan-b.md. python3 -I -W ignore singles.py > out/singles.txt    (after extract.py, ours.py)
import pandas as pd,numpy as np
OF=['LF','CF','RF']; PK={7:'LF',8:'CF',9:'RF'}
x=pd.read_pickle('/root/w/x.pkl'); R=pd.read_pickle('/root/w/o.pkl'); GO=(R.e=='end').sum(); GY=x.groupby('y').game_pk.nunique()
s=x[x.events=='single']
def M(b):
    k=s[(s.occ.astype(int)//(1<<(b-1)))%2==1]; e=k['e%d'%b]; w=k.t.str.extract(r'\{%d\} out at (?:b[123]|home) on the throw, <(\w+)>'%b)[0]
    return pd.DataFrame({'y':k.y,'occ':k.occ.astype(int),'outs':k.outs_when_up.astype(int),'f':pd.to_numeric(k.hit_location,errors='coerce').map(PK),'thr':w,'e':e,'at':k['a%d'%b],
      'word':k.bb_type.isin(['line_drive','fly_ball','popup']),'la':k.launch_angle,'park':k.home_team.ne('COL'),'clean':~k.t.str.contains('error')&~k.des.str.contains(r'\bbunt')&k.launch_speed.notna(),'t':k.t,'des':k.des})
q=R[R.x.notna()&(R.code=='1B')&R.fd.isin(OF)]
def O(b):
    k=q[[o[b-1] is not None for o in q.on]]; e=[r[b-1] for r in k.rn]
    at=[next((z[2] for z in ex if z[0]=='out' and z[3]==on[b-1]),None) for ex,on in zip(k.ex,k.on)]
    return pd.DataFrame({'y':k.s,'occ':k.occ.astype(int),'outs':k.outs.astype(int),'f':k.fd,'thr':k.fd,'e':e,'at':at,'word':k.bb.isin(['line','fly','popup']),'la':[z['la'] for z in k.x],'park':~k.park.isin(TH),'clean':k.err.isna()})
import subprocess,json
TH=json.loads(subprocess.run(['node','-e',"const B=require('/root/w/copyL/tools/lib/load.js').loadCore();console.log(JSON.stringify([14,29].map(i=>B.teams.list[i].id)))"],capture_output=True,text=True).stdout); print('ours, parks left out by 632:',TH)
er=lambda o,t:100*np.sqrt(max(o,.5)/max(t,1)*(1-min(.99,o/max(t,1)))/max(t,1))
def line(n,m,o,b,g):   # g(d)-> rows; to: the base the try is for
    to=b+2; r=[]
    for d,G in [(m[m.y==y],GY[y]) for y in (2024,2025,2026)]+[(m,GY.sum()),(o,GO)]:
        k=d[g(d)]; out=(k.e==0); home=out&(k['at']==4)&(b==1); T=(k.e>=to)|out
        r.append((len(k)*2430/G,T.sum()*2430/G,out.sum()*2430/G,(out&~home).sum(),T.sum(),out.sum(),home.sum()))
    a,u=r[3],r[4]; oy=' '.join('%3d'%z[3] for z in r[:3]); h=lambda z:100*z[3]/max(1,z[4]); d=(h(a)-h(u))/np.hypot(er(a[3],a[4]),er(u[3],u[4]))
    print('%-46s | plays %5.0f %5.0f | tries of 100 %4.1f %4.1f | outs a season %4.1f %4.1f, of them at home %4.1f %4.1f | outs but home, by year %s | of 100 tries %s ; %4.1f (%.1f) %4.1f (%.1f) ; %+.1f errors'%(n,a[0],u[0],100*a[1]/max(a[0],1e-9),100*u[1]/max(u[0],1e-9),a[2],u[2],a[6]*2430/GY.sum(),u[6]*2430/GO,oy,' '.join('%4.1f'%h(z) for z in r[:3]),h(a),er(a[3],a[4]),h(u),er(u[3],u[4]),d))
all_=lambda d:d.e.notna()|True
print('each cell: MLB then ours; "outs but home": put out short of home, 632\'s out')
for b in (1,2):
    m,o=M(b),O(b); c2=(lambda d:d.occ&2==0) if b==1 else (lambda d:d.occ>0)
    print('\n=== THE MAN ON %s, a single'%('FIRST (try: third)' if b==1 else 'SECOND (try: home)')); print('no outfielder in Savant\'s field: %d of %d; his outs there %d'%(m.f.isna().sum(),len(m),(m.f.isna()&(m.e==0)).sum()))
    for f in OF:
        S=[('637: in the air by the word',lambda d:d.word),('+ no error, no bunt, speed read',lambda d:d.word&d.clean),('+ parks',lambda d:d.word&d.clean&d.park),('+ by the angle, 9.5 up',lambda d:(d.la>=9.5)&d.clean&d.park)]
        if b==1: S+=[('+ second base empty',lambda d:(d.la>=9.5)&d.clean&d.park&(d.occ&2==0)),('+ under two out: 632',lambda d:(d.la>=9.5)&d.clean&d.park&(d.occ&2==0)&(d.outs<2)),('   second empty, two out',lambda d:(d.la>=9.5)&d.clean&d.park&(d.occ&2==0)&(d.outs==2)),('   second taken, under two out',lambda d:(d.la>=9.5)&d.clean&d.park&(d.occ&2>0)&(d.outs<2)),('   second taken, two out',lambda d:(d.la>=9.5)&d.clean&d.park&(d.occ&2>0)&(d.outs==2)),('   on the ground, second empty, under two out',lambda d:(d.la<9.5)&d.clean&d.park&(d.occ&2==0)&(d.outs<2)),('   on the ground, second taken',lambda d:(d.la<9.5)&d.clean&d.park&(d.occ&2>0))]
        else: S+=[('   under two out',lambda d:(d.la>=9.5)&d.clean&d.park&(d.outs<2)),('   two out',lambda d:(d.la>=9.5)&d.clean&d.park&(d.outs==2)),('   on the ground',lambda d:(d.la<9.5)&d.clean&d.park),('   air and ground: 634',lambda d:d.clean&d.park)]
        print('--',f)
        for n,g in S: line(n,m[m.f==f],o[o.f==f],b,g)
