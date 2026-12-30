# 7b2f30 (699), part 2 item 2: the guards. MLB with its years, the null pair's shift (t5n less t5), each arm less MLB, and t7 and t7b less t6 (one error). MOVED: past two errors and past the null shift.   python3 -I -W ignore read30.py t5 t5n t6 t7 t7b
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib30 import *; from multiprocessing import Pool
AR=sys.argv[1:]; HI_=set(open('/root/w/high.txt').read().split())
def liners(a):   # balls in play off launch 0 to 25, 70 up: launch, speed, caught, year
    if a!='MLB':
        L=[]
        for s in SE:
            d=pd.concat([pd.read_csv(f,sep='\t',usecols='launch_speed launch_angle bb_type events home_team'.split()) for f in sorted(glob.glob(W+'s30/%s-%d/pitches-*.tsv.gz'%(a,s)))]); d['y']=s; L.append(d)
        d=pd.concat(L); d=d[~d.home_team.isin(HI_)]
    else:
        d=pd.concat([pd.read_csv(f,encoding='utf-8-sig',usecols='launch_speed launch_angle bb_type events home_team game_year des game_pk at_bat_number'.split()) for f in sorted(glob.glob(W+'bip/bip-*.csv'))]).drop_duplicates(['game_pk','at_bat_number']); d=d[(d.home_team!='COL')&~d.des.fillna('').str.lower().str.contains('bunt')].rename(columns=dict(game_year='y'))
    d=d[d.launch_speed.ge(70)&d.launch_angle.ge(0)&d.launch_angle.lt(25)]
    d['c']=(d.events.isin(['field_out','force_out','grounded_into_double_play','double_play','fielders_choice_out','sac_fly','triple_play','sac_fly_double_play'])&(d.bb_type!='ground_ball'))*1.; return d[['launch_speed','launch_angle','y','c']].rename(columns=dict(launch_speed='ev',launch_angle='la'))
def one(a):
    if a=='MLB': return liners(a)
    m,o=both29(a); return m,k30(o,a),liners(a)
if __name__=='__main__':
    both29(AR[0])                                   # the shared caches first
    with Pool(3) as p: R=p.map(one,['MLB']+AR,chunksize=1)
    ML=R[0]; m=R[1][0]; O={a:r[1] for a,r in zip(AR,R[1:])}; LI={a:r[2] for a,r in zip(AR,R[1:])}
    print('* past two errors from MLB; MOVED: past two errors from t6 and past the null shift')
    def row(n,A,B,k=1.,d=2):
        f='%%.%df'%d; g='%%+.%df'%d; nul=abs(B['t5n'][0]-B['t5'][0]) if 't5n' in B else 0
        s='%-30s MLB '%n+f%(k*A[0])+' ('+' '.join(f%(k*v) for v in A[2])+') null '+g%(k*(B['t5n'][0]-B['t5'][0]))+' |'
        for a in AR:
            if a=='t5n': continue
            e=np.hypot(A[1],B[a][1]); D=B[a][0]-A[0]; s+=' %s '%a+g%(k*D)+'('+f%(k*e)+')'+('*' if abs(D)>2*e else '')
        for a in ('t7','t7b'):
            if a in B: e=np.hypot(B[a][1],B['t6'][1]); D=B[a][0]-B['t6'][0]; s+=' | %s-t6 '%a+g%(k*D)+'('+f%(k*e)+')'+(' MOVED' if abs(D)>2*e and abs(D)>nul else '')
        print(s)
    al=slice(None)
    def th(n,f,w='w',k=10.,d=2): row(n,rM(m,al,lambda d_:f(d_)*1.),{a:rO(o,al,(f(o)*1.).values,o[w].values) for a,o in O.items()},k,d)
    def hu(n,q,x,w='w',d=2): row(n,rM(m,q(m),x),{a:rO(o,q(o).values,x(o).values,o[w].values) for a,o in O.items()},1.,d)
    print("the four, hits of 1,000 low balls by the bat (695's weights)")
    for p in P4: th('  '+nm[p],lambda d,p=p:(d.end==p)&d.hit,'wb')
    print("the four, errors of 100 had (693's weights)")
    for p in P4: hu('  '+nm[p],lambda d,p=p:d.end==p,ER,'wf')
    print('all hits of 1,000 low balls'); th('  by the bat',lambda d:d.hit,'w'); th("  693's weights",lambda d:d.hit,'wf'); th('  less his own, by the bat',lambda d:d.hit&(d.end!=1),'w')
    print('caught by anyone, of 100 balls 70 up, by the bat'); BN=lambda d:np.digitize(d.ev,[80,90,95,100,105])*10+np.digitize(d.la,[2.5,5,7.5,10,13,16,19,22]); wl={a:mix(ML.assign(b=0),l,lambda d:pd.Series(BN(d),index=d.index)) for a,l in LI.items()}
    for n,a0,b0 in (('  launch 0 to 10',0,10),('  launch 10 to 25',10,25)):
        q=lambda d:(d.la>=a0)&(d.la<b0); row(n,rM(ML,q(ML),lambda d:d.c),{a:rO(l,q(l).values,l.c.values,wl[a]) for a,l in LI.items()})
    print('launch 0 to 10 through the middle (within 7 degrees), of 1,000 low balls, by the bat'); M=lambda d:(d.lb==3)&(d.spr==1)
    for n,f in (('pitcher',lambda d:d.end==1),('second',lambda d:d.end==4),('short',lambda d:d.end==6),('outfield',lambda d:d.end>=7)): th('  ends with '+n,lambda d,f=f:M(d)&f(d))
    th('  hits, all',lambda d:M(d)&d.hit); th('  outs, all',lambda d:M(d)&~d.hit&~d.err)
    print('all launch 0 to 10, any direction, who ends with it'); 
    for n,f in (('pitcher',lambda d:d.end==1),('second',lambda d:d.end==4),('short',lambda d:d.end==6),('outfield',lambda d:d.end>=7)): th('  '+n,lambda d,f=f:(d.lb==3)&f(d))
    print('double plays he starts'); dp=lambda d:(d.bases%2==1)&(d.outs<2)&(d.end==1)
    for o in O.values(): o['turn']=o.code==5
    hu('  of 100 chances he had',dp,lambda d:d.turn*1.,'w',1); th('  of 1,000 low balls',lambda d:dp(d)&d.turn)
