# 7b2g1k job 2's shared parts: swings with the place along the bat, MLB's and ours, read alike.   from jamlib import *
import os,sys; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[HERE+'/../r24-04b15c',HERE+'/../r24-07b2g1b']; os.chdir(HERE+'/../r24-07b2g1b'); from door import *; import benchlib; from coll import hit
KN='spot end loff lbar xin top'.split(); Q7=[.05,.1,.25,.5,.75,.9,.95]; PN=['RvR','RvL','LvL','LvR']; RIDE=dict(FF=15.8,SI=8,FC=7.2,SL=1.4,ST=.2,CU=-9.3,CH=5.2,FS=3); M8=setup(json.load(open('out/door-m8.json'))); rng=np.random.default_rng(16)
def go(q,name,js=False):
    base=dict(benchlib.R2); 
    q={**q,'levers':{**({'SWING.steer':base['SWING.steer']} if js else base),**q.get('levers',{})}}; P=[]
    for i in range(4): s='%s/%s%d.json'%(W,name,i); json.dump({**q,'seed':q.get('seed',7)*10+i},open(s,'w')); P.append(subprocess.Popen(['node',HERE+'/kbench.js','%s/in%d.f32'%(W,i),'%s/%s%d.f32'%(W,name,i),s],stderr=subprocess.PIPE,text=True,cwd=HERE+'/../../../..'))
    for p in P: e=p.communicate()[1]; assert p.returncode==0,e[-1500:]
    a=pd.DataFrame(np.concatenate([np.fromfile('%s/%s%d.f32'%(W,name,i),'f4').reshape(-1,11) for i in range(4)]).astype('f8'),columns='r front ad aa la ev tm land bat off hid'.split()); k=np.concatenate([np.fromfile('%s/%s%d.f32.k'%(W,name,i),'f4').reshape(-1,6) for i in range(4)]).astype('f8')
    for j,n in enumerate(KN): a[n]=k[:,j]
    return a
def get(Y):   # MLB's swings; al: inches along the bat from the body (516): the ball's side and front, turned by the bat's direction
    d=swings(None,Y); d=d[(d.bat_speed>=50)&d.off.notna()&d.front.notna()&d.ad.notna()].reset_index(drop=True); d['same']=d.same.astype(bool); f=np.radians(d.ad); d['al']=np.where(d.c>0,d.off*np.cos(f)+d.front*np.sin(f),np.nan); d['p']=((~d.R)*2+(~d.same)*1); d['pt']=np.where(d.k==1,0,np.where(d.k==0,1,2)); d['sq']=d.launch_speed/(1.23*d.bat_speed+.2116*d.v); d['corner']=(d.z>2.75)&(d.ins>.25); d['ev']=d.launch_speed; d['la']=d.launch_angle; write(d); return d
def ours(d,q,name,js=False):
    e=told(d,go(q,name,js)); e['al']=np.where(e.c>0,e.spot,np.nan); e['sq']=e.ev/(1.23*e.bat+.2116*e.v)
    for c in ('p','pt','corner'): e[c]=d[c].values
    return e
def missin(v,bat,aa,la,vaa,t):   # inches the bat's center passed under (+) the ball's, worked back from the launch through the game's collision (4b23's cause.py)
    vb=np.asarray(v*.915,float); va=np.asarray(bat,float); dn=-np.asarray(vaa,float); at=np.asarray(aa,float); sp=1.25*np.asarray([RIDE.get(x,5) for x in t]); la=np.asarray(la,float); best=np.full(len(la),9e9); th=np.zeros(len(la))
    for x in np.radians(np.arange(-88,89,1.)): e=abs(hit(x,vb,va,dn,at,sp,E0=.2242,ES=.00091,MU=.3)[0]-la); m=e<best; best[m]=e[m]; th[m]=x
    f0=np.arctan2(vb*np.sin(np.radians(dn))+va*np.sin(np.radians(at)),vb*np.cos(np.radians(dn))+va*np.cos(np.radians(at))); ec=hit(th,vb,va,dn,at,sp,E0=.2242,ES=.00091,MU=.3)[1]; return 2.7*np.sin(np.clip(th-f0,-1.57,1.57)),ec
