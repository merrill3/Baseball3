# What each swing setting looks like at its lowest, on the plain hitter, and at its highest: python settings.py OUT.png   (stick figures; settings the engine sets are left out)
import sys; sys.path.insert(0,'.'); import motion as M,numpy as np
from params import PARAMS
from PIL import Image,ImageDraw,ImageFont
AT=dict(bar=(-.17,'side','front arm straighter in the load'),fold=(-.17,'side','back elbow bend in the load'),gather=(-.25,'top','how far hips and chest coil'),sep=(-.12,'top','hips (yellow) ahead of shoulders (red)'),back=(-.5,'side','lean onto the back leg'),shift=(0,'side','drive onto the front leg'),stride=(0,'side','feet apart at contact'),kick=(-.47,'side','leg kick'),crouch=(-.95,'side','crouch'),feet=(-.95,'side','stance width'),angle=(-.95,'front','closed, plain, open'),depth=(0,'side','where the ball is met'),tilt=(0,'front','flat to steep swing'),hands=(-.95,'side','hand height'),dip=(-.5,'side','hands drop as the leg lifts'),bat=(-.95,'side','bat upright or flat'),wrap=(-.95,'front','bat tipped toward the pitcher'),toe=(.24,'side','front toe up after contact'),sink=(.12,'side','hips drop through contact'),early=(-.35,'side','how soon the stride starts'),onehand=(.5,'side','one or two hands in the finish'))
P=dict(side=lambda p:(p[1],p[2]),front=lambda p:(-p[0],p[2]),top=lambda p:(p[1],-p[0])); F=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s); C=230; H=270; cols=3; W=C*3+30; rows=-(-len(AT)//cols); im=Image.new('RGB',(W*cols,H*rows),(14,18,34)); d=ImageDraw.Draw(im)
for i,(k,(t,v,name)) in enumerate(AT.items()):
    X,Y=W*(i%cols),H*(i//cols); _,u,p,_,_,a,b,_=PARAMS[k]; d.text((X+10,Y+6),f'{k}: {name}',font=F(15),fill=(255,220,60)); d.line([(X,Y),(X+W,Y)],fill=(50,60,90))
    for j,(x,l) in enumerate(((a,'least'),(p,'plain'),(b,'most'))):
        J=M.swing(t,**{k:x}); f=P[v]; K=2.45 if v!='top' else 3.4; o=(X+C*j+C*.5+(-8*K if v!='top' else 0),Y+H-24) if v!='top' else (X+C*j+C*.5,Y+H*.55); q=lambda p:(o[0]+f(p)[0]*K,o[1]-f(p)[1]*K*(1 if v!='top' else -1)); L=lambda y,z,c,w:d.line([q(y),q(z)],fill=c,width=w)
        for s,c in(('B',(255,150,70)),('F',(110,200,255))):
            for y,z in((('hip','knee'),('knee','ank')) if v!='top' else ())+(('sh','elb'),('elb','wr'),('wr','hand')): L(J[y+s],J[z+s],c,5)
            bl,yaw,_=J['foot'+s]; L(J['ank'+s],bl+M.face(yaw)*2.5,c,5)
        L(J['pc'],J['sc'],(225,)*3,7); L(J['hipF'],J['hipB'],(255,220,60),7); L(J['shF'],J['shB'],(240,80,80),7); kn,bt=J['bat']; L(kn,kn+bt*33,(200,160,100),4); h=q(J['head']); r=4.6*K; d.ellipse((h[0]-r*.9,h[1]-r,h[0]+r*.9,h[1]+r),outline=(235,210,180),width=2); d.text((X+C*j+10,Y+H-20),f'{l} ({x:g})',font=F(13),fill=(170,180,205))
im.save(sys.argv[1])
