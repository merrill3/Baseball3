# Writes motion-data.js: every joint of the four players, swinging and throwing, for index.html. One command takes a newer version of the motion:
#   python export.py [commit or branch] [an older one: also writes pitch-before.js, its plain pitch, and pitch-switches.js, the new one with things switched off, for pitch.html]          for example: python export.py origin/claude/graphics     (needs numpy and scipy; git fetch first)
# It reads docs/design/graphics/player/ from that commit into a temporary folder; that branch is never changed.
# Each player and motion is a table: one row per moment, 16-bit whole numbers, kept as base64 text. The page draws a smooth curve between rows.
# Places in 1/100 inch, directions in 1/10000, angles in 1/50 degree. All as right-handed on a 74-inch body: the page mirrors and scales.
import sys,os,subprocess,tempfile,base64,json,math,gzip,importlib,numpy as np
from scipy.interpolate import CubicHermiteSpline
REF=sys.argv[1] if len(sys.argv)>1 else 'HEAD'; HERE=os.path.dirname(os.path.abspath(__file__)); SRC='docs/design/graphics/player/'
git=lambda *a:subprocess.run(['git','-C',HERE,*a],check=True,capture_output=True).stdout
tmp=tempfile.mkdtemp(); top=git('rev-parse','--show-toplevel').decode().strip(); commit=git('-C',top,'rev-parse','--short=8',REF).decode().strip()
for f in git('-C',top,'ls-tree','--name-only',REF,SRC).decode().split():
    if f.endswith(('.py','.json')): open(os.path.join(tmp,os.path.basename(f)),'wb').write(git('show',f'{REF}:{f}'))
sys.path.insert(0,tmp); sys.dont_write_bytecode=True; M=importlib.import_module('motion'); unit=M.unit
WHO=dict(plain=dict(look={},swing={},pitch={})); exec(open(os.path.join(tmp,'players.py')).read())
STEP,FINE,WIN=1/30,1/240,(-.2,.2)              # rows: 30 a second, 240 a second around contact and release, where a hand turns 100 degrees in a sixtieth
def times(a,b): t=np.concatenate([np.arange(a,WIN[0]-1e-9,STEP),np.arange(WIN[0],WIN[1]+1e-9,FINE),np.arange(WIN[1]+STEP,b,STEP),[b]]); return np.round(t,5)
PTS=['pc','sc','hipF','hipB','kneeF','kneeB','ankF','ankB','shF','shB','elbF','elbB','wrF','wrB','handF','handB','head']
ss=lambda t,a,b:(lambda x:x*x*(3-2*x))(min(1,max(0,(t-a)/(b-a))))
def settle(t,st,H=.01,c={}):                   # later the hand only follows the arm, and eases round until it hangs facing back and in: never a quick spin of its own
    k=repr(sorted(st.items()))
    if k not in c:
        J=M.pitch(.15,**st); b=palms(J,.15,st)[0]; c[k]=[b]
        for q in np.arange(.15+H,1.13,H):
            J=M.pitch(q,**st); d=unit(J['handB']-J['wrB']); b=unit(b-d*(b@d)); r=J['sl']*.7-J['sf']*.7; r=r-d*(r@d); n=np.linalg.norm(r); g=math.atan2(np.cross(b,r)@d,b@r); g=g+2*math.pi if g<-math.pi/2 else g; g=np.clip(g*.06,-.05,.05)*ss(q,.2,.35)*ss(n,.3,.7); b=b*math.cos(g)+np.cross(d,b)*math.sin(g); c[k].append(b)
    x=min((t-.15)/H,len(c[k])-1.001); j=int(x); return c[k][j]*(1-x+j)+c[k][j+1]*(x-j)
def palms(J,t,st):                             # which way the throwing palm and the glove's pocket face, blended where player.py jumps
    f=J['sf'];u=J['up'];l=J['sl']; k=ss(t,-.45,-.3); w=ss(t,-.15,-.09)*(1-ss(t,.02,.12)); v=unit(M.speed(lambda q:M.pitch(q,**st)['handB'],min(t,-.01)))
    b=unit(unit((f*.4-u)*(1-k)+f*k)*(1-w)+v*w); d=unit(J['handB']-J['wrB']); g1=unit(-f-l*.6); g2=unit(f*.2-u); g3=unit(f*.6-u*.7); a=ss(t,-.64,-.42); c=ss(t,-.12,0); g=unit((g1*(1-a)+g2*a)*(1-c)+g3*c); e=unit(J['handF']-J['wrF'])
    if t>0:                                    # after release the forearm turns over: from facing where the hand goes, the palm turns out, thumb down, then hangs loose facing back and in. That it turns: clips; how far: by eye
        v=unit(M.speed(lambda q:M.pitch(q,**st)['handB'],min(t-.01,.09))); v=unit(v-d*(v@d)); th=math.radians(80*ss(t,0,.05)+20*ss(t,.05,.11)); b=v*math.cos(th)-np.cross(d,v)*math.sin(th); 
        if t>.15: b=settle(t,st)
    return unit(b-d*(b@d)),unit(g-e*(g@e))
def row(move,t,st):
    J=M.MOVES[move][0](t,**st); r=[*np.concatenate([J[k] for k in PTS])*100]
    for s in 'FB': r+=[*J['foot'+s][0]*100,J['foot'+s][1]*50,J['foot'+s][2]*50]
    for k in('look','sl','hl'): r+=[*J[k]*1e4]
    if move=='swing': r+=[*J['bat'][0]*100,*J['bat'][1]*1e4,J['letgo']*1e4]
    else: a,b=palms(J,t,st); r+=[*a*1e4,*b*1e4]
    return np.array(r,float)
def curve(T,V):                                # the same curve the page draws
    d=np.gradient(V,T,axis=0,edge_order=1); return CubicHermiteSpline(T,V,d,axis=0)
out=dict(commit=commit,points=PTS,moves={},players={}); worst={}; size={}
for m,(fn,S) in M.MOVES.items():
    T=times(S['t0'],S['t1']); out['moves'][m]=[float(x) for x in T]
    for n,w in WHO.items():
        st=w.get(m,{}); V=np.array([row(m,t,st) for t in T]); assert abs(V).max()<32767,(n,m,abs(V).max()); q=np.round(V).astype('<i2'); C=curve(T,q.astype(float))
        mid=(T[1:]+T[:-1])/2; P=3*len(PTS); e=np.array([np.linalg.norm((C(t)[:P]-row(m,t,st)[:P]).reshape(-1,3),axis=1).max() for t in mid])/100; worst[n,m]=(e.max(),mid[e.argmax()])
        p=out['players'].setdefault(n,dict(look={k:v for k,v in w.get('look',{}).items()},bats=w.get('bats','R'),throws=w.get('throws','R'))); p[m]=base64.b64encode(q.tobytes()).decode(); size[n]=size.get(n,0)+q.nbytes; size[n,'gz']=size.get((n,'gz'),0)+len(gzip.compress(np.diff(q,axis=0,prepend=0).astype('<i2').T.tobytes()))
        if m=='swing': k,b=fn(0,**st)['bat']; p['contact']=[round(float(x),2) for x in k+b*28]
        else: J=fn(0,**st); p['release']=[round(float(x),2) for x in J['handB']+unit(J['handB']-J['wrB'])*2.2]
m=json.load(open(os.path.join(tmp,'measured_swing.json'))); out['tilt']=[[m['t'][i]/1000,m['pelvTilt'][i]] for i in range(0,len(m['t']),4)]      # how the pelvis tips in the swing, measured, degrees: minus is forward
js='// Made by export.py from the motion at commit '+commit+'. Do not edit by hand.\nwindow.LIVE='+json.dumps(out,separators=(',',':'))+';\n'; open(os.path.join(HERE,'motion-data.js'),'w').write(js)
print('motion at',commit,'| file',len(js),'bytes, zipped',len(gzip.compress(js.encode())),'| rows',{m:len(T) for m,T in out['moves'].items()},'of',{m:len(row(m,0,{})) for m in out['moves']},'numbers')
for n in WHO: print(f'{n:10} {size[n]} bytes of numbers, {size[n,"gz"]} zipped; the curve is off by at most',', '.join(f'{worst[n,m][0]:.2f} in at {worst[n,m][1]*1000:.0f} ms ({m})' for m in out['moves']))
if len(sys.argv)>2:                            # the older pitch, on the same moments, to stand beside the new one
    # the plain pitch with each new thing switched off, in every mix, for the page's switches: a 1 is on, in the order of OFF
    OFF=dict(load=-.08,fold=-22,sep=-9); T=out['moves']['pitch']; js='// Made by export.py: the plain pitch at commit '+commit+' with things switched off (0): '+', '.join(OFF)+'. Do not edit by hand.\n'
    for i in range(7):
        bits=format(i,'03b'); st={k:v for k,v,c in zip(OFF,OFF.values(),bits) if c=='0'}; q=np.round(np.array([row('pitch',t,st) for t in T])).astype('<i2'); J=M.pitch(0,**st)
        js+='window.LIVE.players.d'+bits+'='+json.dumps(dict(of='plain',look={},bats='R',throws='R',pitch=base64.b64encode(q.tobytes()).decode(),release=[round(float(x),2) for x in J['handB']+unit(J['handB']-J['wrB'])*2.2]),separators=(',',':'))+';\n'
    open(os.path.join(HERE,'pitch-switches.js'),'w').write(js)
    js='// Made by export.py: the six kinds of delivery (player/deliveries.py) at commit '+commit+', nobody on and (_on) with a runner on, on the plain body. Do not edit by hand.\n'
    for i,st in [(k+x,dict(kind=k,**({'clock':1.05} if x else {}))) for k in M.pitch.__globals__['KINDS'] for x in('','_on') if k+x!='plain']:      # _on: with a runner on, on the engine's clock (B3.tune.STEAL.delivery)
        q=np.round(np.array([row('pitch',t,st) for t in T])).astype('<i2'); J=M.pitch(0,**st)
        js+='window.LIVE.players.'+i+'='+json.dumps(dict(of='plain',look={},bats='R',throws='R',pitch=base64.b64encode(q.tobytes()).decode(),release=[round(float(x),2) for x in J['handB']+unit(J['handB']-J['wrB'])*2.2]),separators=(',',':'))+';\n'
    open(os.path.join(HERE,'pitch-kinds.js'),'w').write(js)
    tmp=tempfile.mkdtemp(); old=git('-C',top,'rev-parse','--short=8',sys.argv[2]).decode().strip()
    for f in git('-C',top,'ls-tree','--name-only',old,SRC).decode().split():
        if f.endswith(('.py','.json')): open(os.path.join(tmp,os.path.basename(f)),'wb').write(git('show',f'{old}:{f}'))
    for k in('motion','skeleton','pitching'): sys.modules.pop(k,None)
    sys.path[0]=tmp; importlib.invalidate_caches(); M=importlib.import_module('motion'); T=out['moves']['pitch']; q=np.round(np.array([row('pitch',t,{}) for t in T])).astype('<i2'); J=M.pitch(0)
    b=dict(of='plain',look={},bats='R',throws='R',pitch=base64.b64encode(q.tobytes()).decode(),release=[round(float(x),2) for x in J['handB']+unit(J['handB']-J['wrB'])*2.2])
    open(os.path.join(HERE,'pitch-before.js'),'w').write('// Made by export.py: the plain pitch as it was at commit '+old+'. Do not edit by hand.\nwindow.LIVE.players.before='+json.dumps(b,separators=(',',':'))+';\n'); print('before: motion at',old)
