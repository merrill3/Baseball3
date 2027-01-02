import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v752/fouls'); from vlib import *
RAD=np.pi/180
def collide(tilt,vb,va,down,up,spin,q=.2242,qs=.00091,grip=.2857,fric=.3):
    c=np.cos(tilt); n=np.sin(tilt); bx=-vb*np.cos(down*RAD); bz=-vb*np.sin(down*RAD); ax=va*np.cos(up*RAD); az=va*np.sin(up*RAD)
    bn=bx*c+bz*n; bt=-bx*n+bz*c; an=ax*c+az*n; at=-ax*n+az*c; w=np.maximum(0,an-bn)
    out=(1+q+qs*(160-np.hypot(ax-bx,az-bz)))*w; g=grip*(at-bt-spin); slip=np.clip(g,-fric*out,fric*out); vn=bn+out; vt=bt+slip; ox=vn*c-vt*n; oz=vn*n+vt*c
    return np.degrees(np.arctan2(oz,ox)),np.hypot(ox,oz)
if __name__=='__main__':
    oa=ours(False); p=pd.read_pickle(W+'/o752.pkl'); oa['evp']=p.evp.values; o=oa[oa.res>0]
    vb=.915*o.mph.values; fall=-o.vaa.values; spin=1.25*o.vz.values; line=np.arctan2(vb*np.sin(fall*RAD)+o.bs.values*np.sin(o.aa.values*RAD),vb*np.cos(fall*RAD)+o.bs.values*np.cos(o.aa.values*RAD))
    la,ev=collide(np.arcsin(o.x.values)+line,vb,o.bs.values,fall,o.aa.values,spin); sla,sev=collide(line,vb,o.bs.values,fall,o.aa.values,spin)
    g=(o.route<=2).values; w=np.maximum(20,ev)
    print('glanced (routes 1,2): written ev less my own collision (raw bounce, no loss): max abs %.3f, mean abs %.4f'%(np.abs(o.ev.values[g]-np.round(w[g],1)).max(),np.abs(o.ev.values[g]-np.round(w[g],1)).mean()))
    print('route 2 (not glanced, leaves backward): share with |collision la|>=90: %.3f ; route 1: %.3f'%((np.abs(la[(o.route==2).values])>=90).mean(),(np.abs(la[(o.route==1).values])>=90).mean()))
    f=(o.route>=3).values; print('in-front balls (routes 3+): written ev less raw bounce: mean %.1f, 10 50 90 %s  (the losses a ball in play pays); evp==ev there: %s'%((o.ev.values[f]-ev[f]).mean(),T(pct(o.ev.values[f]-ev[f],[10,50,90])),np.nanmax(np.abs(o.ev.values[f]-o.evp.values[f]))<1e-3))
    print('raw bounce / most (1.23 bat + .2116 pitch): square hit mean %.3f ; glanced written mean %.3f ; fair written mean %.3f'%((sev/o.top.values).mean(),(o.ev.values[g]/o.top.values[g]).mean(),(o.ev.values[(o.res==2).values]/o.top.values[(o.res==2).values]).mean()))
    # glance chance by |x| share: of touched balls in each |x| step, glanced share, and raw speed
    xe=[.1,.2,.3,.4,.5,.6,.7,.8,.9]; b=np.digitize(np.abs(o.x.values),xe)
    print('by |x| share of the rim (steps of .1): touched of 100: %s'%T([100*(b==j).mean() for j in range(10)]))
    print('   glanced of 100 in the step:        %s'%T([100*g[b==j].mean() for j in range(10)]))
    print('   raw bounce median mph:              %s'%T([np.median(w[b==j]) for j in range(10)]))
    print('   fair balls written median:          %s'%T([np.median(o.ev.values[(b==j)&(o.res==2).values]) for j in range(10)]))
    print('   glanced 95 up, a game, by step:     %s'%T([((b==j)&g&(o.ev.values>=95)).sum()/9077 for j in range(10)],'%5.2f'))
    under=o.x.values>0; print('glanced: bat under the ball %.1f of 100; median written ev under %.1f, over %.1f ; launch median under %.1f, over %.1f'%(100*under[g].mean(),np.median(o.ev.values[g&under]),np.median(o.ev.values[g&~under]),np.median(o.la.values[g&under]),np.median(o.la.values[g&~under])))
    # the engine's roll: launch written vs collision launch
    print('glanced: collision launch |la| median %.1f -> written |la| median %.1f (rolled over the tilted bat)'%(np.median(np.abs(la[g])),np.median(np.abs(o.la.values[g]))))
