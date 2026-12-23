# Turns ball.py's frames of one full turn into a clip at any spin rate: real motion blur, by averaging the turn over the shutter time.
#   python spin.py OUT.mp4 FRAMES RPM name:TITLE:/path/prefix ...   (prefix_000.png ...; top row at true speed, bottom row one frame at a time)
import sys,math,subprocess,numpy as np
from scipy.ndimage import map_coordinates
from PIL import Image,ImageDraw
from sheet import pin,VIEWS,font,R,CAM,F
FPS,SEC=60,6; out,N,rpm=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]); it=[a.split(':',2) for a in sys.argv[4:]]
lin=lambda a:(a.astype('f4')/255)**2.2
fr=[np.stack([lin(np.asarray(Image.open(f'{p}_{i:03d}.png').convert('RGB'))) for i in range(N)]) for _,_,p in it]; W=fr[0].shape[1]
step=rpm/60/FPS*N; sh=step/2                          # frames of the turn per video frame; the shutter is open half of it
H=(W*2+1)//2*2; WW=(W*len(it)+1)//2*2; slow=rpm/60/(FPS/N)
def between(a,point,m=6):                              # fill the gaps between frames by turning each picture on the sphere, so the blur has no ripples
    u=np.array(point,float); u/=np.linalg.norm(u); y,x=np.mgrid[:W,:W]; d=np.stack([(x+.5-W/2)/W/F,np.ones((W,W)),-(y+.5-W/2)/W/F],-1); d/=np.linalg.norm(d,axis=-1)[...,None]
    b=CAM*d[...,1]; q=b*b-(CAM**2-R*R); ok=q>0; p=d*(b-np.sqrt(np.maximum(q,0)))[...,None]-[0,CAM,0]; out=np.zeros_like(a)
    for k in range(m):
        g=-((k+.5)/m-.5)*2*math.pi/N; o=p*math.cos(g)+np.cross(u,p)*math.sin(g)+u*(p@u)[...,None]*(1-math.cos(g)); see=ok&((o[...,0]**2+(o[...,1]+CAM)*o[...,1]+o[...,2]**2)<-.15)
        X=np.where(see,o[...,0]/(CAM+o[...,1])*F*W+W/2-.5,x); Y=np.where(see,W/2-.5-o[...,2]/(CAM+o[...,1])*F*W,y)
        for i in range(N):
            for c in range(3): out[i,...,c]+=map_coordinates(a[i,...,c],[Y,X],order=1,mode='nearest')/m
    return out
def fast(a,t):
    k=max(1,round(sh)); return a[(np.floor(t*step+np.arange(k)*sh/k).astype(int))%N].mean(0)
ff=[between(a,VIEWS[n][1]) for (n,_,_),a in zip(it,fr)]
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{WW}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','20','-preset','fast','-pix_fmt','yuv420p','-movflags','+faststart',out],stdin=subprocess.PIPE)
im8=lambda a:Image.fromarray((np.clip(a,0,1)**(1/2.2)*255+.5).astype('u1'))
for t in range(FPS*SEC):
    o=Image.new('RGB',(WW,H))
    for i,((n,ti,_),a,b) in enumerate(zip(it,fr,ff)):
        for r,x in enumerate((fast(b,t),a[t%N])):
            q=pin(im8(x),VIEWS[n][1]); ImageDraw.Draw(q).text((W*.04,W*.03),ti if r==0 else f'{slow:.0f}x slower',font=font(W//18),fill=(235,238,245)); o.paste(q,(W*i,W*r))
    p.stdin.write(o.tobytes())
p.stdin.close(); p.wait(); print(f'{step:.0f} frames of {N} per picture, blur over {sh/N*360:.0f} degrees; slow row {slow:.0f}x slower')
