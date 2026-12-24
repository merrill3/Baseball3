# Looks for things a body cannot do, at every 10 ms of a swing: python audit.py [who ...]
import sys,math,numpy as np,motion as M
from limits import L as LIM
WHO={'plain':{}}; exec(open('players.py').read()); U=M.unit
A=lambda a,b:math.degrees(math.acos(np.clip(U(a)@U(b),-1,1)))
def ss(a,b,c,d):                               # shortest distance between two segments
    best=1e9
    for s in np.linspace(0,1,9):
        p=a+(b-a)*s; t=np.clip((p-c)@(d-c)/((d-c)@(d-c)),0,1); best=min(best,np.linalg.norm(p-c-(d-c)*t))
    return best
def audit(n):
    st=WHO[n].get('swing',{}); T=np.arange(-1.05,.8,.01); W={}
    def low(k,v,lim,t):
        if v<lim and (k not in W or v<W[k][0]): W[k]=(v,lim,t)
        if v<lim: C[k]=C.get(k,0)+10
    def high(k,v,lim,t):
        if v>lim and (k not in W or v>W[k][0]): W[k]=(v,lim,t)
        if v>lim: C[k]=C.get(k,0)+10
    C={}; Js=[M.swing(t,**st) for t in T]; ball=M.stance.base({**M.SWING_STYLE,**st})['ball']
    for t,J in zip(T,Js):
        k,b=J['bat']; tip=k+b*33; hd=J['head']; pc,sc=J['pc'],J['sc']
        low('bat to head centre',ss(k,tip,hd,hd+M.Z*.1),5.6,t); low('bat to spine',ss(k+b*10,tip,pc,sc),6.5,t)
        for s,o in('FB','BF'):
            e,w,sh=J['elb'+s],J['wr'+s],J['sh'+s]; low(f'{s} forearm to spine',ss(e,w,pc,sc-J['up']*2),6.2,t); low(f'{s} forearm to head',ss(e,w,hd,hd-M.Z*2),5.2,t); low(f'{s} upper arm to head',ss(sh+(e-sh)*.5,e,hd,hd-M.Z*2),5.3,t)
            high(f'{s} wrist bend',A(w-e,J['hand'+s]-w),LIM['wrist'],t); high(f'{s} elbow bend',M.ELB(J,s),LIM['elbow'],t); high(f'{s} knee bend',M.BEND(J,s),LIM['knee'],t); low(f'{s} elbow locked',M.ELB(J,s),8,t)
            kn=J['knee'+s]-J['hip'+s]; f=J['foot'+s]; toe=M.face(f[1]); kd=J['knee'+s]-.5*(J['hip'+s]+J['ank'+s])
            if M.BEND(J,s)>20: high(f'{s} knee points away from its toe',A(np.array([kd[0],kd[1],0]),toe),LIM['kneetoe'],t)
            shin=J['knee'+s]-J['ank'+s]; high(f'{s} ankle folded',A(shin,M.Z) if f[2]<5 else 0,LIM['ankle'],t)
            hipyaw=math.degrees(math.atan2(J['hf'][1],J['hf'][0])); d=(f[1]-hipyaw+180)%360-180; high(f'{s} foot turned from hips',abs(d),LIM['footturn'],t)
        for s in 'FB':                         # can the forearm and wrist hold the bat like this?
            if t<0 or (s=='B' and J['letgo']>.05): continue
            high(f'{s} grip past what an arm can do',M.strain(J,s),LIM['grip'],t); fl=M.anatomy(J,s)[2]; high(f'{s} palm bent',abs(fl),LIM['palm'],t)
        t>-.21 and J['letgo']<.9 and high('back arm in the ribs',M.overlap(J,J['t'],st.get('girth',0)),1.4,t)      # inches, skin to skin, against the live body's trunk
        low('forearms cross',ss(J['elbF'],J['wrF'],J['elbB'],J['wrB']),2.6,t); low('knees together',np.linalg.norm(J['kneeF']-J['kneeB']),5.5,t)
        tw=A(J['sl']-J['up']*(J['sl']@J['up']),J['hl']-J['up']*(J['hl']@J['up'])); high('chest twisted from hips',tw,LIM['twist'],t)      # Morishita's measured hitter reaches 53
        nk=A(J['look']-M.Z*J['look'][2],J['sf']-M.Z*J['sf'][2]); high('neck turned from chest',nk,LIM['neck'],t)
        com=.55*(pc*.55+sc*.45)+.08*hd+.12*(J['kneeF']+J['kneeB'])/2*1.5+.19*(J['ankF']+J['ankB'])/2*1.; ya,yb=J['footB'][0][1],J['footF'][0][1]; bal=(pc*.6+sc*.4)[1]
        low('balance behind back foot',bal-ya,-1,t); low('balance ahead of front foot',yb-bal,-3,t)
    X={k:np.array([J[k] for J in Js]) for k in('head','elbF','elbB','kneeF','kneeB','pc','sc')}; jerk={}
    for k,x in X.items():
        a=np.linalg.norm(x[2:]-2*x[1:-1]+x[:-2],axis=1)/1e-4/386; i=a.argmax(); jerk[k]=(round(float(a[i])),round(T[i+1]*1000))
    print('\n'+n); [print(f'   {k:32} {v[0]:6.1f} (limit {v[1]}) at {v[2]*1000:5.0f} ms, for {C[k]} ms') for k,v in W.items()]
    h=X['head']; g=lambda t:int(round((t+1.05)*100)); print('   hardest shove, g:',jerk); print('   head travels: load to landing',np.round(h[g(-.18)]-h[g(-.6)],1),' landing to contact',np.round(h[g(0)]-h[g(-.18)],1),' contact to 0.2',np.round(h[g(.2)]-h[g(0)],1))
    print('   look, degrees left of the pitcher / down:',[(t,round(math.degrees(math.atan2(-Js[g(t)]['look'][0],Js[g(t)]['look'][1])),0)*-1,round(-math.degrees(math.asin(Js[g(t)]['look'][2])))) for t in(-.8,-.4,-.2,-.1,0,.1,.3)],' ball at contact is at',round(math.degrees(math.atan2(ball[0]-h[g(0)][0],ball[1]-h[g(0)][1]))),round(math.degrees(math.atan2(h[g(0)][2]-37.4,np.linalg.norm((ball-h[g(0)])[:2])))))
if __name__=='__main__':
    for n in sys.argv[1:] or WHO: audit(n)
