# 7b2g1c point 1: right-handers against right-handers, inside one hitter: his place, direction and climb against his own hand less the other, holding one more thing at a time.   python3 -W ignore hand.py [2026]
from lib import *
def load(Y,touched=True):
    d=mlb(Y); K=['game_pk','at_bat_number','pitch_number']; d[K]=d[K].astype('i4'); d=d.merge(pd.read_pickle('/root/w/rel.pkl'),on=K,how='inner'); s=np.where(d.R,-1.,1.)
    d['rs']=d.release_pos_x*s; d['rz']=d.release_pos_z; d['ha']=d.haa*s; d['tow']=d.pfx_x*12*s; d['rise']=d.pfx_z*12; d['zz']=d.z-2.4; d['id']=d.batter*2+d.R; d['oh']=np.where(d.p_throws=='R',d.release_pos_x,-d.release_pos_x)
    d=d[d[['ins','z','ad','aa','v','rise','tow','rs','rz','arm_angle','haa','vaa','release_extension']].notna().all(axis=1)&(d.ad.abs()<60)]; return (d[d.c>0] if touched else d).reset_index(drop=True)
def ctl(d,extra=()):
    s=d.gap.values>4; near,slow=~s*1.,s*1.; X=steps(d.gap.values,GB)+[d.ins*near,d.ins*slow,d.zz*near,d.zz*slow]+[((d.balls==b)&(d.strikes==k))*1. for b in range(4) for k in range(3) if b+k]
    P=dict(rise=lambda:[d.rise*near,d.rise*slow],break_=lambda:[d.tow*near,d.tow*slow],fb=lambda:steps(d.fb.values,[70,90,92,93,94,95,96,98,110]),kind=lambda:[(d.k==j)*1. for j in range(1,6)],side=lambda:steps(d.rs.values,[-9,-3,-2.5,-2,-1.5,-1,0,1,1.5,2,2.5,3,9]),height=lambda:steps(d.rz.values,[0,4.5,5,5.4,5.7,6,6.3,6.6,9]),across=lambda:steps(d.ha.values,[-20,-4,-3,-2,-1,0,1,2,3,4,20]),down=lambda:steps(d.vaa.values,[-40,-10,-9,-8,-7,-6,-5,-4,0]),arm=lambda:steps(d.arm_angle.values,[-90,10,20,30,40,50,60,150]),ext=lambda:steps(d.release_extension.values,[0,5.8,6.2,6.5,6.8,7.2,9]))
    for e in extra: X+=P[e]()
    return np.column_stack([np.asarray(x,float) for x in X])
def within(d,M): 
    g=d.id.values; u,i=np.unique(g,return_inverse=True); n=np.bincount(i); f=lambda x:x-(np.bincount(i,x)/n)[i]; return np.column_stack([f(M[:,j]) for j in range(M.shape[1])]) if M.ndim>1 else f(M)
def effect(d,extra,cols=('front','ad','aa')):   # own hand less other hand: right-handers, left-handers; hitters' clustered error
    s=d.gap.values>4; H=[(d.same&(d.R==R)&(s==q)).values*1. for R in (True,False) for q in (False,True)]; M=within(d,np.column_stack(H+[ctl(d,extra)])); y=within(d,d[list(cols)].values.astype(float)); G=np.linalg.pinv(M.T@M); b=G@(M.T@y); o=[]
    _,i=np.unique(d.id.values,return_inverse=True)
    for c in range(len(cols)): e=(y[:,c]-M@b[:,c]); S=np.zeros((i.max()+1,M.shape[1])); np.add.at(S,i,M*e[:,None]); V=G@(S.T@S)@G; o.append((b[:4,c],np.sqrt(np.diag(V))[:4],e.std()))
    return o
if __name__=='__main__':
    Y=(2026,) if '2026' in sys.argv else (2024,2025); d=load(Y); d=d[d.groupby('id').v.transform('size')>=100].reset_index(drop=True); print('##',Y,len(d),'touched; a hitter against his own hand less the other, same pitch otherwise. right-handers: near his fastball, 4 under and up | left-handers the same')
    for l,x in (('gap, place in the zone, count',[]),('+ rise',['rise']),('+ rise, break toward him',['rise','break_']),('  and his fastballs\' speed',['rise','break_','fb']),('  and the kind',['rise','break_','kind']),('  and release height',['rise','break_','height']),('  and arm angle',['rise','break_','arm']),('  and extension',['rise','break_','ext']),('  and angle down across the plate',['rise','break_','down']),('  and angle sideways across the plate',['rise','break_','across']),('  and release point sideways',['rise','break_','side']),('  all of them',['rise','break_','fb','kind','height','arm','ext','down','across','side'])):
        o=effect(d,x); print('%-40s'%l,' || '.join('%s %s | %s (%s)'%(n,T(b[:2],'%+5.2f'),T(b[2:],'%+5.2f'),T(s,'%.2f')) for n,(b,s,_) in zip(('place','direction','climb'),o)))
