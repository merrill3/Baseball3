# 7b2g1b: bench.js from Python: run(setup, d) -> d's swings as ours took them; score(x, d) -> every row the door is judged by, beside MLB's.   from benchlib import *
from lib import *; import subprocess,tempfile
def rel(d): K=['game_pk','at_bat_number','pitch_number']; d[K]=d[K].astype('i4'); return d.merge(pd.read_pickle('/root/w/rel.pkl')[K+['release_pos_x']],on=K,how='left')   # rel.py
H=os.path.dirname(os.path.abspath(__file__)); R2=json.load(open(os.environ.get('BASELEV',H+'/../r24-07b2f-reach/arms/r2.json'))); NT={t:i for i,t in enumerate('FF SI FC SL ST CU CH FS'.split())}; TM=dict(FF=0,FA=0,SI=1,FC=2,SL=3,ST=4,SV=4,CU=5,KC=5,CS=5,CH=6,FS=7,FO=7,SC=6); W=os.environ.get('BENCH','/root/w/bench')
def swings(n=200000,y=(2024,2025),seed=1): d=rel(mlb(y,least=0)); d=d[d[['ins','z','pfx_x','pfx_z','v','fb','release_pos_x']].notna().all(axis=1)]; return d.sample(n,random_state=seed).reset_index(drop=True) if n and n<len(d) else d.reset_index(drop=True)
def sweep(d):   # 7b2g1e: inches toward the hitter past this pitcher's own fastballs to that side of hitters; nought where he threw under 15
    f=pd.read_pickle('/root/w/lead.pkl')[['yr','pitcher','R','k','tow']]; f=f[f.k.isin([0,1])].groupby(['yr','pitcher','R']).tow.agg(['mean','size']); f=f[f['size']>=15]['mean']; y=d.yr if 'yr' in d else d.game_year; return np.nan_to_num(np.where(d.R,-1,1)*d.pfx_x*12-f.reindex(pd.MultiIndex.from_arrays([y,d.pitcher,d.R])).values)
def write(d,parts=4):
    os.makedirs(W,exist_ok=True); L=np.where(d.R,-1.,1.); a=np.column_stack([d.pitch_type.map(TM),d.v,d.ff.fillna(d.fb),d.ins*L,d.z,d.pfx_x*12,d.pfx_z*12,d.balls.clip(0,3),d.strikes.clip(0,2),d.R,(d.p_throws=='R'),d.release_extension.fillna(0),(d.n_thruorder_pitcher.fillna(1)-1).clip(0,4),d.gap,d.release_pos_x]+([sweep(d)] if 'SWEEP' in os.environ else [])+([pd.read_pickle('/root/w/trait.pkl').reindex(pd.MultiIndex.from_arrays([d.pitcher,d.k])).fillna(0).values] if 'OWNP' in os.environ else [])).astype('f4')   # 7b2g1f: OWNP=1 (with SWEEP=1), the pitcher's own place in inches, told by that pitcher's other kinds in 2024-25 (r24-07b2g1f/trait.py)
   
    for i,x in enumerate(np.array_split(a,parts)): x.tofile('%s/in%d.f32'%(W,i))
def run(q,name='x',parts=4):
    q={**q,'levers':{**R2,**q.get('levers',{})}}; P=[]
    for i in range(parts): s='%s/%s%d.json'%(W,name,i); json.dump({**q,'seed':q.get('seed',7)*10+i},open(s,'w')); P.append(subprocess.Popen(['node',H+'/bench.js','%s/in%d.f32'%(W,i),'%s/%s%d.f32'%(W,name,i),s],stderr=subprocess.PIPE,text=True,cwd=H+'/../../../..'))
    for p in P: e=p.communicate()[1]; assert p.returncode==0,e[-1500:]
    return pd.DataFrame(np.concatenate([np.fromfile('%s/%s%d.f32'%(W,name,i),'f4').reshape(-1,11) for i in range(parts)]).astype('f8'),columns='r front ad aa la ev tm land bat off hid'.split())
def told(d,x):  # the swing's own columns with our result in place of MLB's
    e=d[['k','v','gap','g','ins','z','balls','strikes','R','same','fb','pitch_type']].copy(); e=pd.concat([e,x],axis=1); e['r']=np.where((e.r==2)&(np.random.default_rng(3).random(len(e))>np.interp(e.la,[8,12,23,27,48,52],[.9,.975,.975,.9,.9,.563])),3,e.r);   # caught, or dropped fair by the bases: landcheck.py's shares
    e['c']=np.array([0,1,1,2])[e.r.astype(int)]; return e
def score(M0,e,txt='',full=True):   # misses and fouls on every swing; places only where the bat read 50 mph up, as tab.py's
    M=M0; i=(M0.bat_speed>=50).values
    f=lambda x,c:np.array([100*(x[x.k==k].c==0).mean() for k in range(6)]); o={}
    o['miss']=f(e,0)-f(M,0); o['missall']=100*((e.c==0).mean()-(M.c==0).mean()); T1,T2=e[e.c>0],M[M.c>0]; o['foul']=100*(T1.c==1).mean(); o['foulM']=100*(T2.c==1).mean(); o['past']=100*(T1.r==2).mean(); o['glance']=100*(T1.r==1).mean()
    o['place']=np.array([[a-b for a,b in zip(q5(e[i&(e.g==g)&m(e)].front),q5(M[i&(M.g==g)&m(M)].front))] for m in (lambda x:x.c>0,lambda x:x.c==0,lambda x:x.c==2) for g in range(9)]).reshape(3,9,5)
    if txt:
        print('== %s: misses less MLB by kind %s all %+.1f | fouls %.1f (MLB %.1f): glanced %.1f, past a line %.1f | place less MLB, middle by gap: touched %s; missed %s'%(txt,T(o['miss'],'%+5.1f'),o['missall'],o['foul'],o['foulM'],o['glance'],o['past'],T(o['place'][0,:,2],'%+5.1f'),T(o['place'][1,:,2],'%+5.1f')))
        if full: [print('     touched, %s: %s'%(l,T(o['place'][0,:,i],'%+5.1f'))) for i,l in enumerate(('10','25','50','75','90'))]; [print('     missed,  %s: %s'%(l,T(o['place'][1,:,i],'%+5.1f'))) for i,l in enumerate(('10','25','50','75','90'))]
    return o
