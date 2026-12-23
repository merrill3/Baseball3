# Every joint through the follow-through, printed and drawn from four sides: python joints.py OUT.png [who]
import sys; sys.path.insert(0,'.'); import motion as M,numpy as np
from PIL import Image,ImageDraw
A=lambda a,b:np.degrees(np.arccos(np.clip(a@b/np.linalg.norm(a)/np.linalg.norm(b),-1,1)))
st={}
if len(sys.argv)>2: W={}; exec(open('players.py').read().replace('WHO','W')); st=W[sys.argv[2]]['swing']
print('  ms | front: elbow wrist  upperarm(out,fwd,up) elb-to-spine speed | back: same')
for t in np.arange(0,.8,.04):
    J=M.swing(t,**st); J2=M.swing(t+.002,**st); r=f'{t*1000:4.0f}'
    for s,sg in(('F',1),('B',-1)):
        ua=J['elb'+s]-J['sh'+s]; fa=J['wr'+s]-J['elb'+s]; ha=J['hand'+s]-J['wr'+s]; u=ua/np.linalg.norm(ua)
        r+=f" | {M.ELB(J,s):4.0f} {A(fa,ha):4.0f} ({sg*u@J['sl']:5.2f},{u@J['sf']:5.2f},{u@J['up']:5.2f}) {np.linalg.norm(J2['elb'+s]-J['elb'+s])/.002:5.0f}"
    print(r, 'miss',np.round(J['miss'],1))
ts=[.04,.1,.16,.22,.28,.34,.42,.55,.75]; W=230; o=Image.new('RGB',(W*len(ts),W*4),(14,18,34)); d=ImageDraw.Draw(o)
for v,P in enumerate((lambda p:(p[1],p[2]),lambda p:(-p[1],p[2]),lambda p:(p[0],p[2]),lambda p:(p[1],-p[0]+50))):
    for c,t in enumerate(ts):
        J=M.swing(t,**st); k=4.6; cx=P(J['sc']); q=lambda p:(W*c+W*.5+(P(p)[0]-cx[0])*k,W*v+W*.5-(P(p)[1]-cx[1])*k)
        d.line([q(J['pc']),q(J['sc'])],fill=(230,)*3,width=9); d.line([q(J['shF']),q(J['shB'])],fill=(230,)*3,width=7)
        for s,col in(('B',(255,150,70)),('F',(110,200,255))):
            for a,b in(('sh','elb'),('elb','wr'),('wr','hand')): d.line([q(J[a+s]),q(J[b+s])],fill=col,width=6)
        kn,b=J['bat']; d.line([q(kn),q(kn+b*33)],fill=(230,190,110),width=4); h=q(J['head']); d.ellipse((h[0]-16,h[1]-20,h[0]+16,h[1]+20),outline=(235,210,180)); d.text((W*c+5,W*v+4),f"{['side','far side','behind','top'][v]} {t*1000:.0f}",fill=(220,)*3)
o.save(sys.argv[1])
