# 7b2f (543): the sizes. Each try tosses MLB's balls of 2024-25 (every third, or every one with FULL) through the field with those levers and reads two things on MLB's own plays: of 100 balls, how many get by and how many are hits, by seconds to his depth, feet and position (cover.py's cells); and the pitcher's share by speed and feet. Steps by Gauss and Newton.
#   Not fitted to: hits, runs, or any gate's total.   python3 -W ignore fit43.py START.json OUT.json [ROUNDS]
from lib43 import *; import subprocess,json; from scipy.interpolate import RegularGridInterpolator as I
N=['at1','fall','past','P late','P side','1B side','2B side','3B side','SS side','1B late','3B late']; LO=np.array([.05,.5,.2,0,1,1,1,1,1,-.1,-.1]); HI=np.array([.6,8,.95,.9,6,5,4,5,4,.4,.4]); H=np.array([.04,.6,.12,.12,.5,.35,.25,.35,.25,.06,.06])
T_=pd.read_pickle('/root/w/time.pkl'); tt=I((T_['ev'],T_['la'],T_['r']),T_['t'],bounds_error=False,fill_value=None); TB=np.array([.7,.9,1.05,1.2,1.35,1.5,1.75,2.1]); FB=np.array([-32.5,-22.5,-17.5,-12.5,-7.5,-2.5,2.5,7.5,12.5,17.5,22.5,32.5])
def lev(x): return {'BALL.quick':dict(at1=round(x[0],4),fall=round(x[1],3),most=.45,past=round(x[2],3)),'BALL.after':{'P':[round(x[3],3),round(x[4],3)],'1B':[round(x[9],3),round(x[5],3)],'2B':[0,round(x[6],3)],'3B':[round(x[10],3),round(x[7],3)],'SS':[0,round(x[8],3)]}}
def cells(d,w):   # rates by position, seconds, feet: past, hit he has or can't throw out
    d=d[(d.ev>=70)]; t=tt(np.c_[d.ev,d.la,d.deep]); i=np.digitize(t,TB)-1; j=np.digitize(d.feet,FB)-1; ok=(i>=0)&(i<7)&(j>=0)&(j<11); k=((d.pos.values.astype(int)-3)*77+i*11+j)[ok]; W=w[d.index.values][ok] if w is not None else np.ones(ok.sum()); n=np.bincount(k,W,308); c=np.bincount(k,minlength=308); f=lambda v:np.bincount(k,W*v.values[ok],308)/np.maximum(n,1e-9); return np.r_[f(d.thru*1.),f(((d.hit>0)&~d.thru)*1.)],np.r_[c,c]
def pit(d): f=55*np.sin(np.radians(d.q.abs())); e=np.digitize(d.ev,[50,60,70,80,90,98]); g=np.digitize(f,[2.,4,6,8,11,15,22])   # the pitcher's share
def pit(d): f=55*np.sin(np.radians(d.q.abs())).values; e=np.digitize(d.ev,[50,60,70,80,90,98]); g=np.digitize(f,[2.,4,6,8,11,15]); ok=f<22; k=(e*7+g)[ok]; n=np.bincount(k,minlength=49); return np.bincount(k,(d.pos.values[ok]==1)*1.,49)/np.maximum(n,1),n
A=sav(); j=pd.read_pickle('/root/w/j.pkl'); j=j[(j.y<2026)&(j.launch_angle<10)].reset_index(drop=True); j['ev']=j.mph; j['la']=j.launch_angle; j['out']=j.out==1; j=feet(j,[j.sx+7,j.sy-6.5,j.ix+7,j.iy-6.5]); j['thru']=(j.hit==1)&(j.hit_location>=7); K=lambda d:d.pos*100+np.clip(d.ev//5,0,24)+1000*(d.hit>0); w=K(j).map(K(A).value_counts()/K(j).value_counts()).fillna(0).values
Mc,Mn=cells(j,w); M0=real(); Pm,Pn=pit(M0); B=json.load(open('arms/s.json'))
if 'FULL' not in sys.argv:
    q=pd.read_pickle('/root/w/q.pkl'); keep=np.flatnonzero((q.y<2026).values)[::2]; X=np.fromfile('/root/w/q.f32','f4').reshape(-1,7)[keep]; X.tofile('/root/w/qf.f32')
def play(xs):   # one after another, four processes each
    r=[]
    for n,x in enumerate(xs):
        nm='fit%d'%n; json.dump({**B,**lev(x)},open('arms/_fit.json','w')); subprocess.run(['sh','toss43.sh',nm,'_fit'],env=dict(os.environ,IN='/root/w/qf.f32'),check=True)
        o=pd.DataFrame(np.fromfile('/root/w/t/%s.f32'%nm,'f4').reshape(-1,28).astype('f8'),columns=OC); s=q.iloc[keep[o.i.astype(int).values]]
        for c in 'R ev la'.split(): o[c]=s[c].values
        o=o[o.foul==0].copy(); o['pos']=o.who+1; o['hit']=(o.tb>0)*1; o['err']=(o.code==7)*1; o['out']=(o.hit==0)&(o.err==0); o['thru']=o.pos>=7; o['q']=grid(o); a,n1=cells(asked(o),None); p,n2=pit(o); r.append((a,n1,p,n2))
    return r
def res(r):
    a,n,p,k=r; ok=(Mn>=40)&(n>=30); v=lambda m,n1,n2:np.sqrt(np.clip(m*(1-m),.02,1)*(1/np.maximum(n1,1)+1/np.maximum(n2,1))+.02**2); z=np.where(ok,(a-Mc)/v((a+Mc)/2,n,Mn),0); g=(Pn>=100)&(k>=50); y=np.where(g,(p-Pm)/v((p+Pm)/2,k,Pn),0); return np.r_[z,y]
if __name__=='__main__':
    x=np.array(json.load(open(sys.argv[1]))); R=int(sys.argv[3]) if len(sys.argv)>3 else 3; r=res(play([x])[0]); print('start %.0f'%(r@r),flush=True); lam=.02
    for it in range(R):
        P=[]; S=[]
        for i in range(len(x)): h=H[i] if x[i]+H[i]<=HI[i] else -H[i]; y=x.copy(); y[i]+=h; P.append(y); S.append(h)
        J=np.array([(res(a)-r)/h for a,h in zip(play(P),S)]).T; A_=J.T@J; g=J.T@r
        for t in range(3):
            y=np.clip(x-np.linalg.solve(A_+lam*np.diag(np.diag(A_)),g),LO,HI); r2=res(play([y])[0])
            if r2@r2<r@r: x,r=y,r2; lam=max(lam/3,1e-3); break
            lam*=6
        print('round %d %.0f of %d cells | '%(it+1,r@r,(r!=0).sum())+' '.join('%s %.3f'%z for z in zip(N,x)),flush=True); json.dump(list(map(float,x)),open(sys.argv[2],'w'))
    print('errors '+' '.join('%.3f'%v for v in np.sqrt(np.diag(np.linalg.inv(A_))*max(1,(r@r)/(r!=0).sum())))); os.remove('arms/_fit.json')
