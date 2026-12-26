# Where pitches land, by type and count (4b10b's landing gate, on the same frames for all): points in the wrong one of nine boxes; mean places by type, side and count off MLB's; zone share by count; share under 1 ft.   python3 -I land.py NAME=DIR,.. | NAME=FILE.f32,..
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib10e import *
def box(D): return np.where(D.z>3.4,0,np.where(D.z>=1.6,1,2))*3+np.where(D.x>.83,0,np.where(D.x>=-.83,1,2))
def one(D):
    D=D.reset_index(drop=True)
    D=D.assign(two=D.c%3==2,bx=box(D)); h=pd.crosstab([D.t,D.two],D.bx,normalize='index')*100; m=D.groupby(['t','same','c']).agg(n=('x','size'),x=('x','mean'),z=('z','mean')); iz=(abs(D.x)<=.83)&D.z.between(1.6,3.4); return h,m,100*iz.groupby(D.c).mean(),100*iz.mean(),100*(D.z<1).mean(),100*(D.z<1)[D.two].mean(),D
if __name__=='__main__':
    M=one(mlb()); show=lambda n,o:print('%-5s zone %.1f | by count %s | under 1 ft %.1f, two strikes %.1f'%(n,o[3],' '.join('%.1f'%v for v in o[2]),o[4],o[5])); show('MLB',M); base=None
    for a in sys.argv[1:]:
        n,x=a.split('='); o=one(again(x) if x.endswith('.f32') else played(x)); show(n,o); j=M[1].join(o[1],rsuffix='2').query('n>=300 and n2>=300'); wr=(o[0]-M[0]).abs().sum(axis=1).mean()/2
        s='      wrong box %.2f points | mean places off MLB by over .1 ft: side %d, height %d of %d; typical miss %.3f, %.3f'%(wr,((j.x-j.x2).abs()>.1).sum(),((j.z-j.z2).abs()>.1).sum(),len(j),(j.x-j.x2).abs().mean(),(j.z-j.z2).abs().mean())
        if base is not None: q=base.join(o[1],rsuffix='2').query('n>=1000'); s+=' | against the first arm: typical %.3f, %.3f, worst %.3f, %.3f'%((q.x-q.x2).abs().mean(),(q.z-q.z2).abs().mean(),(q.x-q.x2).abs().max(),(q.z-q.z2).abs().max())
        else: base=o[1]
        print(s)
