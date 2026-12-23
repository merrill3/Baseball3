# Puts renders of ball.py side by side with a name and the spin axis drawn as a pin (needs numpy and pillow).
#   python sheet.py OUT.jpg name:TITLE:picture.png ...      name is a view in ball.py; '-' draws no axis
import sys,math,ast,os,re
from PIL import Image,ImageDraw,ImageFont
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'ball.py')).read(); VIEWS=ast.literal_eval(re.search(r'^VIEWS=(\{.*\})',src,re.M).group(1))
R,CAM,F=1.452,10.2,100/36; font=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
def pin(im,point):
    W=im.width; l=math.sqrt(sum(a*a for a in point)); u=[a/l for a in point]; ov=Image.new('RGBA',(W*2,W*2)); d=ImageDraw.Draw(ov)
    pr=lambda k:(W+u[0]*k*F*W*2/(CAM+u[1]*k), W-u[2]*k*F*W*2/(CAM+u[1]*k)); G=(255,196,60,255)
    for sg in(1,-1):
        near=u[1]*sg<-.05                                        # this end comes toward us: the pin starts on the leather
        a=pr(sg*R*1.0) if near else None
        if a is None:                                            # it leaves behind the edge: start where the ball's outline ends
            q=pr(sg*R*1.24); L=math.hypot(q[0]-W,q[1]-W); e=2*W*F*R/math.sqrt(CAM**2-R*R)
            if L<e*1.02: continue                                # hidden behind the ball
             a=(W+(q[0]-W)/L*e,W+(q[1]-W)/L*e)
        b=pr(sg*R*1.24); d.line([a,b],fill=G,width=W//50); c=W//60; d.ellipse((b[0]-c,b[1]-c,b[0]+c,b[1]+c),fill=G)
        if near: c=W//45; d.ellipse((a[0]-c,a[1]-c,a[0]+c,a[1]+c),fill=G)
    return Image.alpha_composite(im.convert('RGBA'),ov.resize((W,W),Image.LANCZOS)).convert('RGB')
if __name__=='__main__':
    it=[a.split(':',2) for a in sys.argv[2:]]; ims=[(n,t,Image.open(p).convert('RGB')) for n,t,p in it]; W=ims[0][2].width; c=2 if len(ims)==4 else len(ims); r=-(-len(ims)//c); o=Image.new('RGB',(W*c,W*r))
    for i,(n,t,im) in enumerate(ims):
        if n!='-': im=pin(im,VIEWS[n][1])
        ImageDraw.Draw(im).text((W*.04,W*.03),t,font=font(W//20),fill=(235,238,245)); o.paste(im,(W*(i%c),W*(i//c)))
    o.save(sys.argv[1],quality=92)
