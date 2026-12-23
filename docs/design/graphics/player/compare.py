# Before and after as moving stick figures, side, front and from above: python compare.py OUT.mp4 BEFORE_MODULE AFTER_MODULE [who] [moments in ms, for a .png]   (true speed twice, then 6 times slower)
import sys,subprocess,importlib,numpy as np
from PIL import Image,ImageDraw,ImageFont
out,a,b=sys.argv[1:4]; WHO={'plain':{}}; exec(open('players.py').read()); st=WHO[sys.argv[4] if len(sys.argv)>4 else 'plain'].get('swing',{})
F=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s); W,H1,H3=480,430,300; f1,f2=F(22),F(15)
V=((lambda p:(p[1],p[2]),'from the side',5.0,0,H1,(0,8)),(lambda p:(-p[0],p[2]),'from the pitcher',5.0,H1,H1,(-4,8)),(lambda p:(p[1],-p[0]),'from above: hips yellow, shoulders red',6.6,2*H1,H3,None))
def draw(t):
    im=Image.new('RGB',(2*W,2*H1+H3),(14,18,34)); d=ImageDraw.Draw(im)
    for c,(m,name) in enumerate(((a,'BEFORE'),(b,'AFTER'))):
        M=importlib.import_module(m); J=M.swing(t,**({k:v for k,v in st.items() if k in M.SWING_STYLE}))
        for P,lab,k,y0,h,cen in V:
            o=(W*c+W*.5-cen[0]*k,y0+h-22) if cen else (W*c+W*.5,y0+h*.36); q0=(0,0) if cen else P(J['pc']); q=lambda p:(o[0]+(P(p)[0]-q0[0])*k,o[1]-(P(p)[1]-q0[1])*k if cen else o[1]+(P(p)[1]-q0[1])*k*-1)
            L=lambda p,r,col,w:d.line([q(p),q(r)],fill=col,width=w)
            if cen:
                d.line([(W*c+10,o[1]),(W*(c+1)-10,o[1])],fill=(70,80,110),width=2)
                for s,col in(('B',(255,150,70)),('F',(110,200,255))):
                    for x,y in(('hip','knee'),('knee','ank'),('sh','elb'),('elb','wr'),('wr','hand')): L(J[x+s],J[y+s],col,9)
                    bl,yaw,_=J['foot'+s]; L(J['ank'+s],bl,col,7); L(bl,bl+M.face(yaw)*2.5,col,7)
                L(J['pc'],J['sc'],(225,)*3,12); L(J['shF'],J['shB'],(240,80,80),11)
                if lab=='from the side':     # where the hips are between the two feet
                    a_,b_=J['footB'][0],J['footF'][0]; x=q(J['pc'])[0]; d.line([(q(a_)[0],o[1]+12),(q(b_)[0],o[1]+12)],fill=(120,130,160),width=4); d.polygon([(x,o[1]+3),(x-9,o[1]+19),(x+9,o[1]+19)],fill=(90,230,120))
            else:
                for s,col in(('B',(255,150,70)),('F',(110,200,255))):
                    for x,y in(('sh','elb'),('elb','hand')): L(J[x+s],J[y+s],tuple(v//2 for v in col),6)
            kn,bt=J['bat']; L(kn,kn+bt*33,(200,160,100),5); L(J['hipF']+(J['hipF']-J['pc'])*.6,J['hipB']+(J['hipB']-J['pc'])*.6,(255,220,60),11); L(J['shF'],J['shB'],(240,80,80),11); r=4.6*k; x,y=q(J['head']); d.ellipse((x-r*.9,y-r,x+r*.9,y+r),outline=(235,210,180),width=3)
            d.text((W*c+12,y0+8),lab,font=f2,fill=(150,160,190))
        u=J['up']; s_=J['sl']-u*(J['sl']@u); g=np.degrees(np.arctan2(np.cross(s_,J['hl'])@u,s_@J['hl'])); d.text((W*c+12,30),name,font=f1,fill=(255,)*3); d.text((W*c+12,2*H1+h-34),f'hips ahead of shoulders: {max(0,g):.0f} degrees',font=f1,fill=(255,220,60))
    d.line([(W,0),(W,2*H1+H3)],fill=(60,70,100),width=2); d.text((2*W-150,30),f'{t*1000:.0f} ms',font=f1,fill=(180,190,220)); return im
if out.endswith('.png'):
    T=[float(x)/1000 for x in sys.argv[5].split(',')] if len(sys.argv)>5 else [-.9,-.45,-.25,-.15,-.09,-.03]; I=[draw(t).resize((480,580)) for t in T]; o=Image.new('RGB',(480*len(T),580)); [o.paste(x,(480*i,0)) for i,x in enumerate(I)]; o.save(out); sys.exit()
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{2*W}x{2*H1+H3}','-r','30','-i','-','-c:v','libx264','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',out],stdin=subprocess.PIPE)
S1=[draw(t).tobytes() for t in np.arange(-1.05,.6,1/30)]
for _ in range(2): [p.stdin.write(x) for x in S1+[S1[-1]]*12]
for t in np.arange(-.8,.35,1/180):
    f=draw(t).tobytes(); [p.stdin.write(f) for _ in range(45 if abs(t+.15)<1/361 else 1)]      # stop for a moment as the front foot lands
for _ in range(20): p.stdin.write(draw(.35).tobytes())
p.stdin.close(); p.wait()
