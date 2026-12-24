# The pitch AS DRAWN (measured from the joints, never from the keys): python audit_pitch.py [FOLDER of another version] [dial=number ...]
# 1 against the published studies, 2 against what three real deliveries share (../log.md, card 5), 3 what a body cannot do, 4 whether it flows.
# Sources: F = Fleisig 2010, elite adult pitchers; D = Dillman 1993, 29 elite pitchers (landing to release .145 +-.015 s, from a summary); S = PMC9720809, 157 professionals, speeds;
# B = Fortenbaugh, Fleisig, Andrews 2009 (when hips and chest turn fastest, from a search result's quote). N = neck turn on young players about 75 to 78 to a side (quote); the limit here is 80.
import sys,os,math,numpy as np
a=sys.argv[1:]; st={k:v if k=='kind' else float(v) for k,v in(x.split('=') for x in a if '=' in x)}; d=[x for x in a if '=' not in x]
if d: sys.path.insert(0,os.path.abspath(d[0]))
import motion as M; U=M.unit; Z=M.Z; dg=math.degrees; P=lambda t:M.pitch(t,**st); LAND=-.145
A=lambda a,b:dg(math.acos(np.clip(U(a)@U(b),-1,1))); yaw=lambda v:dg(math.atan2(-v[0],v[1])); wrap=lambda x:(x+180)%360-180
trunk=lambda J:J['sc']-J['pc']; hips=lambda J:yaw(J['hipF']-J['hipB']); chest=lambda J:yaw(J['shF']-J['shB'])      # 0 side-on, 90 square to the plate
def arm(J,s='B'):                               # an arm in the chest's own frame: up from the ribs, forward, laid back, elbow bend
    u=U(trunk(J)); o=(J['shF']-J['shB'])*(1 if s=='F' else -1); o=U(o-u*(o@u)); f=np.cross(o,u)*(1 if s=='F' else -1); v=U(J['elb'+s]-J['sh'+s]); w=U(J['wr'+s]-J['elb'+s]); e=math.acos(np.clip(-v@u,-1,1)); h=math.atan2(v@f,v@o)
    o1=o*math.cos(h)+f*math.sin(h); f1=f*math.cos(h)-o*math.sin(h); q=o1*math.cos(e)+u*math.sin(e); x=dg(math.atan2(w@q,w@f1)); return dg(e),dg(h),x if x>-120 else x+360,A(v,w)
def rate(f,t,h=.002): return wrap(f(P(t+h))-f(P(t-h)))/(2*h)
def spin(t,h=.002):                             # how fast the chest turns about the spine
    s=lambda J:U(J['shF']-J['shB']); a,b,m=P(t-h),P(t+h),P(t); u=U(trunk(m)); return dg((s(b)-s(a))@np.cross(u,s(m)))/(2*h)
F=np.arange(-.2,.0601,.002)
def top(f,sg=1): v=np.array([sg*rate(f,t) for t in F]); i=v.argmax(); return v[i],F[i]*1000
L,R=P(LAND),P(0); al,ar=arm(L),arm(R); hv,ht=top(hips); cv,ct=(lambda v:(v.max(),F[v.argmax()]*1000))(np.array([spin(t) for t in F])); X=np.array([arm(P(t))[2] for t in F]); ev,et=top(lambda J:arm(J)[3],-1); iv,it=top(lambda J:arm(J)[2],-1); bent=lambda J:(dg(math.atan2(trunk(J)[1],trunk(J)[2])),-dg(math.atan2(trunk(J)[0],trunk(J)[2])))
print('1. AS DRAWN, against the studies'); rows=[('stride at landing, % of height',np.linalg.norm((L['ankF']-P(-.6)['ankB'])[:2])/.74,83,4,'F'),('front knee bend at landing',M.BEND(L,'F'),45,9,'F'),('hips open at landing',hips(L),33,10,'F'),('chest closed at landing',-chest(L),15,9,'F; spread assumed'),('throwing arm from ribs at landing',al[0],93,11,'F'),('elbow bend at landing',al[3],90,15,'F'),('arm laid back at landing',al[2],56,22,'F'),
 ('most lay-back',X.max(),181,8,'F'),('front knee bend at release',M.BEND(R,'F'),35,12,'F'),('body forward at release',bent(R)[0],36,7,'F'),('body to the glove side at release',bent(R)[1],23,10,'F'),('SHOULDER LINE, glove side down',-dg(math.asin(U(R['shF']-R['shB'])[2])),23,10,'F: square to the leaning body'),('throwing arm from ribs at release',ar[0],94,8,'F'),('elbow bend at release',ar[3],29,12,'F'),
 ('hips fastest, deg/s',hv,680,93,'S'),('   at, ms',ht,-99,8,'B'),('chest fastest',cv,911,97,'S'),('   at, ms',ct,-72,8,'B'),('elbow opens fastest',ev,2450,250,'F'),('arm turns in fastest',iv,7500,900,'F')]
for n,o,m,sd,s in rows: print(f'  {n:36}{o:7.0f}   study {m:5.0f} +-{sd:<4.0f} {s}'+('' if abs(o-m)<=sd else f'   <-- off by {abs(o-m)/sd:.1f} spreads'))
hd=lambda t:P(t)['wrB']+U(P(t)['handB']-P(t)['wrB'])*5.3; r=hd(0); print(f'  release: {r[1]/12:.1f} ft out, {(r[2]+10)/12:.1f} ft up, {r[0]/12:.1f} ft to the side; arm angle {dg(math.atan2(r[2]-R["shB"][2],r[0]-R["shB"][0])):.0f}; hand {np.linalg.norm(hd(0)-hd(-.004))/.004/17.6:.0f} mph')
T=[-800,-600,-500,-400,-300,-200,-145,0,100,200,400]
SPAN=[('hips forward',lambda J,b:J['pc'][1]-b[1],'0:6 6:8 9:10 10:15 17:21 24:28 29:35 34:42 43:49 48:55 54:62'),('hips up',lambda J,b:J['pc'][2]-b[2],'34:35 34:37 32:35 26:31 24:26 19:23 18:22 23:27 25:31 24:32 30:34'),('front ankle forward',lambda J,b:J['ankF'][1]-b[1],'-2:3 -8:7 -7:7 3:18 24:41 44:57 51:62 - - - -'),('front ankle up',lambda J,b:J['ankF'][2]-b[2],'8:23 7:34 4:24 0:8 1:3 -2:3 - - - - -'),
 ('back ankle forward',lambda J,b:J['ankB'][1]-b[1],'0:0 0:0 0:0 0:0 0:0 0:0 0:4 11:22 16:22 20:47 51:88'),('back ankle up',lambda J,b:J['ankB'][2]-b[2],'0:0 0:0 0:0 0:0 0:0 0:0 -1:2 8:9 14:20 9:35 6:22'),('body leans to the plate',lambda J,b:bent(J)[0],'-5:-1 -7:3 -10:-1 -16:-5 -23:-11 -17:-7 -13:-1 25:36 31:49 23:44 15:48'),('nose above shoulders',lambda J,b:(J['head']+J['look']*3.5)[2]-(J['shF'][2]+J['shB'][2])/2,'7:7 6:7 6:8 6:9 5:8 2:7 3:7 3:3 0:4 2:3 2:5'),('glove wrist forward',lambda J,b:(J['wrF']-(J['shF']+J['shB'])/2)[1],'-3:9 -3:12 -3:17 3:22 11:26 16:25 15:21 -5:9 -15:-14 -25:-6 -20:5'),('glove wrist up',lambda J,b:(J['wrF']-(J['shF']+J['shB'])/2)[2],'-6:-5 -14:-4 -16:-4 -17:-6 -16:-5 -8:6 -11:6 -16:-6 -17:-11 -11:-6 -17:0')]
b=P(-1)['ankB']; Js={t:P(t/1000) for t in T}; print('\n2. AGAINST THREE REAL DELIVERIES (theirs lowest:highest; ! more than 3 in or 6 deg outside)\n'+' '*24+''.join(f'{t:>12}' for t in T))
for n,f,sp in SPAN:
    s=f'  {n:22}'
    for t,q in zip(T,sp.split()):
        v=f(Js[t],b); lo,hi=(map(float,q.split(':')) if q!='-' else (-99,99)); k=6 if 'leans' in n else 3; s+=f'{v:4.0f} {q if q!="-" else "":>6}'+('!' if v<lo-k or v>hi+k else ' ')
    print(s)
S,C={},{}; TT=np.arange(M.PI['t0'],M.PI['t1']+1e-6,.01); JJ=[P(t) for t in TT]
def hi(k,v,lim,t):
    if v>lim: C[k]=C.get(k,0)+10; S[k]=max(S.get(k,(-1e9,)),(v,lim,t))
def lo(k,v,lim,t):
    if v<lim: C[k]=C.get(k,0)+10; S[k]=min(S.get(k,(1e9,)),(v,lim,t))
def ss(a,b,c,d):
    return min(np.linalg.norm(p-c-(d-c)*np.clip((p-c)@(d-c)/((d-c)@(d-c)),0,1)) for p in(a+(b-a)*s for s in np.linspace(0,1,9)))
for t,J in zip(TT,JJ):
    u=U(trunk(J)); f=J['sf']; lk=J['look']; fl=lambda v:v-u*(v@u); hi('neck turned from the chest',abs(dg(math.atan2(np.cross(fl(f),fl(lk))@u,fl(f)@fl(lk)))),80,t); hi('head thrown back from the chest',dg(math.asin(np.clip(lk@u,-1,1))),69,t); hi('neck bent from the spine',A(J['head']-J['sc'],u),45,t)
    hi('chest twisted from hips',abs(wrap(chest(J)-hips(J))),60,t); hi('arm laid back',arm(J)[2],189,t)
    for s,n in(('F','front/glove'),('B','back/throwing')):
        hi(n+' knee bend',M.BEND(J,s),125,t); hi(n+' elbow bend',M.ELB(J,s),145,t); lo(n+' elbow locked',M.ELB(J,s),8,t); hi(n+' wrist bend',A(J['wr'+s]-J['elb'+s],J['hand'+s]-J['wr'+s]),70,t)
        q=J['foot'+s]; hi(n+' foot turned from hips',abs(wrap(q[1]-dg(math.atan2(J['hf'][1],J['hf'][0])))),75,t); hi(n+' ankle folded',A(J['knee'+s]-J['ank'+s],Z) if q[2]<5 and q[0][2]<M.ground(q[0][1])+.4 else 0,52,t); lo(n+' foot under the ground',min(q[0][2],J['ank'+s][2]-3.4*math.cos(min(90,abs(q[2]))*M.D))-M.ground(q[0][1]),-.6,t)
        k=.5*(J['knee'+s]*2-J['hip'+s]-J['ank'+s])
        if M.BEND(J,s)>25 and q[2]<30 and np.hypot(*U(k)[:2])>.6: hi(n+' knee points off its toe',A(k*[1,1,0],M.face(q[1])),60,t)
        lo(n+' forearm into the body',ss(J['elb'+s],J['wr'+s],J['pc'],J['sc']-u*3),5.6,t); lo(n+' forearm into the head',ss(J['elb'+s],J['wr'+s],J['head'],J['head']-Z),5.2,t)
    if t<-.2:                                  # the lifted leg against both arms and the glove, middle line to middle line: thigh or shin about 2.8 thick, forearm 1.6, glove 2.4
        kn=J['hipF']*.55+J['kneeF']*.45; gl=J['handF']+U(J['handF']-J['wrF'])*3
        lo('front leg into a forearm',min(ss(a,b,J['elb'+s],J['wr'+s]) for s in 'FB' for a,b in((kn,J['kneeF']),(J['kneeF'],J['ankF']))),4.4,t); lo('front leg into the glove',min(ss(a,b,J['wrF'],gl) for a,b in((kn,J['kneeF']),(J['kneeF'],J['ankF']))),5.2,t)
    lo('legs through each other',min(ss(J['kneeF'],J['ankF'],J['kneeB'],J['ankB']),ss(J['hipF']*.3+J['kneeF']*.7,J['kneeF'],J['hipB']*.3+J['kneeB']*.7,J['kneeB'])),4.2,t); hi('leg out of reach, in',max(J['miss'][:2]),.3,t); lo('hands lower than the ground',min(J['handF'][2],J['handB'][2])-M.ground(J['pc'][1]),3,t)
print('\n3. WHAT A BODY CANNOT DO'+('' if S else ': nothing found')); [print(f'  {k:34}{v[0]:7.1f} (limit {v[1]:g}) at {v[2]*1000:5.0f} ms, for {C[k]} ms') for k,v in S.items()]
if 'neck turned from the chest' not in S: print('  (neck turn stays inside its limit)')
print('\n4. DOES IT FLOW'); g=lambda k:np.array([J[k] for J in JJ]); lift=g('ankF')[:,2]; w=TT<LAND-.05; tp=lift[w].max(); i=lift[w].argmax(); print(f'  front foot highest at {TT[w][i]*1000:.0f} ms, within 1 in of it for {10*(lift[w]>tp-1).sum()} ms, within 3 in for {10*(lift[w]>tp-3).sum()} ms (three real ones: top at -600 to -720)')
pk=lambda s,a,b,k=0:np.ptp(np.array([J['foot'+s][k] for t,J in zip(TT,JJ) if a<=t<=b]),axis=0).max(); T0=M.PI['t0'] if M.PI['t0']>-2.5 else -2.15
print(f'  back foot slides {pk("B",T0,-.22):.2f} in from the start to -220 ms; front foot {pk("F",LAND,.9):.2f} in after landing')
V={k:np.linalg.norm(np.gradient(g(k),.01,axis=0),axis=1) for k in('pc','sc','kneeF','ankF','handF','handB')}; print('  speed of hips, chest, front knee, front foot, glove, throwing hand, in/s:')
for t in(-1.2,-1.1,-1,-.9,-.8,-.7,-.65,-.6,-.5,-.4,-.3,-.2,-.1,0,.1,.2,.3,.4,.6,.8): j=int(round((t-TT[0])*100)); print(f'   {t*1000:5.0f}'+''.join(f'{V[k][j]:7.0f}' for k in V))
jk={k:np.linalg.norm(np.diff(g(k),2,axis=0),axis=1)/1e-4/386 for k in('pc','sc','head','kneeF','kneeB','ankF','ankB','elbF','elbB')}; print('  hardest shove, g (at ms):',', '.join(f'{k} {v.max():.0f} ({TT[v.argmax()+1]*1000:.0f})' for k,v in jk.items()))
