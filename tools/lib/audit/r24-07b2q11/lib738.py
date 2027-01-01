# 7b2q11: MLB's rows (r738.pkl) and ours (.h3) in one shape. k: what it got (H1 out at home, H2 home and another, D2 two elsewhere, O1 one elsewhere, N none); to: where the first throw or step went (4 3 2 1; 0 nowhere: a hit, a fumble; -1 all safe on a choice).
import pandas as pd,numpy as np,glob,json,os
C='outs occ inning diff pos px py T0 up lost dive force v3 rt rdy fl cv car tB went ch vb ev la dir e3 eB code park depth'.split(); SEEDS=(631,632,633,634)
def sprint():
    V=pd.concat([pd.read_csv(f,encoding='utf-8-sig').assign(y=int(f[-8:-4])) for f in sorted(glob.glob('/root/w/sprint-*.csv'))]).drop_duplicates(['player_id','y']).set_index(['player_id','y']).sprint_speed
    return lambda i,y:V.reindex(pd.MultiIndex.from_arrays([i,y])).values
def mlb():
    q=pd.read_pickle('/root/w/r738.pkl').drop(columns=['outs']).rename(columns=dict(outs_when_up='outs',hit_location='pos',launch_speed='ev',launch_angle='la')); sp=sprint(); q['v3']=sp(q.on_3b,q.y); q['vb']=sp(q.batter,q.y); q['diff']=q.fld_score-q.bat_score; q['pos']=q.pos.astype(int); q['to']=q['first']; q['hout']=q.x3==4; q['n']=q.got
    if os.path.exists('/root/w/s639.pkl'): q=q.merge(pd.read_pickle('/root/w/s639.pkl')[['game_pk','at_bat_number','at','d']],on=['game_pk','at_bat_number'],how='left')
    q['odd']=q.game_pk%2; return kind(q)
def ours(a,d='/root/w/n738'):
    import subprocess; P=json.loads(subprocess.run(['node','-e',"const {loadCore}=require('/root/w/c738/tools/lib/load.js');const B=loadCore();console.log(JSON.stringify(B.teams.list.map((t,i)=>[i,t.park.name||t.park])))"],capture_output=True,text=True).stdout); bad=[i for i,n in P if n in ('Parc du Vieux-Port','Arroyo Field')]; assert len(bad)==2
    o=[]
    for s in SEEDS: x=pd.DataFrame(np.fromfile('%s/%s-%d.h3'%(d,a,s),'f4').reshape(-1,30).astype('f8'),columns=C); x['y']=s; o.append(x)
    q=pd.concat(o,ignore_index=True); q=q[(q.la<9.5)&~q.park.isin(bad)].reset_index(drop=True); q['pos']=q.pos.astype(int); q['ev']=q.ev.round(1); q['hit']=(q.code==3)*1; q['to']=np.where((q.ch==1)&(q.code.isin((3,))),0,q.ch).astype(int); q['thrown']=1-np.where(q.ch==4,q.car,0); q['hout']=(q.e3==0)&(q.ch==4); q['err']=np.where(q.code==4,np.where(q.ch==4,'h','o'),''); q['n']=np.nan
    q['n']=np.where(q.code==2,2,np.where(q.code==3,0,np.where(q.code==4,0,1))); return kind(q)
def bip(a,d='/root/w/n738'): z=[json.load(open('%s/%s-%d.bip'%(d,a,s))) for s in SEEDS]; return sum(x['bip'] for x in z)/sum(x['games'] for x in z)
def kind(q): q['k']=np.where(q.hout&(q.n>1),'H2',np.where(q.hout,'H1',np.where(q.n>1,'D2',np.where(q.n==1,'O1','N')))); q['grp']=q.pos.map({1:'pitcher',2:'catcher',3:'first',4:'second',5:'third',6:'short'}); return q
