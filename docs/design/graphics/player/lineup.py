# The three invented players as stick figures, side and behind, at eight moments: python lineup.py OUT.png
import sys; sys.path.insert(0,'.'); import motion as M,numpy as np
from PIL import Image,ImageDraw
WHO={}; exec(open('players.py').read()); names=['slugger','sparkplug','kicker']; ts=[-.95,-.5,-.38,-.2,-.09,0,.08,.4]; W=230; o=Image.new('RGB',(W*len(ts),W*6),(14,18,34)); d=ImageDraw.Draw(o)
for r,n in enumerate(names):
    st=WHO[n]['swing']; m=max(max(M.swing(t,**st)['miss']) for t in np.arange(-1.05,.62,.02)); sw=lambda t:M.swing(t,**st)['bat'][0]+M.swing(t,**st)['bat'][1]*28; print(n,'out of reach',round(m,2),'barrel mph',round(np.linalg.norm(M.speed(sw,0))/17.6,1))
    for v,P in enumerate((lambda p:(p[1],p[2]),lambda p:(p[0],p[2]))):
        for c,t in enumerate(ts):
            J=M.swing(t,**st); ox,oy=W*c+W*.45,W*(2*r+v)+W*.95; q=lambda p:(ox+P(p)[0]*2.4,oy-P(p)[1]*2.4)
            for s,col in(('B',(255,150,70)),('F',(110,200,255))):
                for a,b in(('hip','knee'),('knee','ank'),('sh','elb'),('elb','wr'),('wr','hand')): d.line([q(J[a+s]),q(J[b+s])],fill=col,width=6)
                d.line([q(J['ank'+s]),q(J['foot'+s][0])],fill=col,width=5)
            d.line([q(J['pc']),q(J['sc'])],fill=(230,)*3,width=9); d.line([q(J['shF']),q(J['shB'])],fill=(230,)*3,width=7); k,b=J['bat']; d.line([q(k),q(k+b*33)],fill=(230,190,110),width=4); h=q(J['head']); d.ellipse((h[0]-10,h[1]-12,h[0]+10,h[1]+12),fill=(235,210,180))
            if v==0: d.text((W*c+5,W*2*r+4),f'{n} {t*1000:.0f}',fill=(220,)*3)
o.save(sys.argv[1])
