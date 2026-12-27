# 7b2a: the rule on our own balls before a season is played (rec7.js's rows; which balls glance away stays the game's).   python3 told7.py ONCE.json F32 ..   [env AD=shift,scale]
import map7; from map7 import *; X,K=json.load(open(sys.argv[1]))['all']; o=ours(*sys.argv[2:]); a,b=[float(v) for v in os.environ.get('AD','-.8,.885').split(',')]; M=mlb(); M=M[(M.y>=2025)&M.la.notna()]
o['ad0']=o.ad; o['ad']=a+b*o.ad; o['z']=o.z; d=data(o.assign(p=0.,hin=o.hin.fillna(0))); K1=np.full(len(KN),40.); C=np.asarray(cells({**X,'kf':0.},J.array(K1),d)); g=(o.r>0).values; f=(o.r==2).values
print('fouls a ball touched: now %.3f, told %.3f'%(1-f.mean(),1-C[g].sum()/len(o)))
for n,lo,hi in KIND:
    i=(o.la>=lo).values&(o.la<hi).values; h=H(M.p[M.fair&(M.la>=lo)&(M.la<hi)]); c=C[i&g].sum(0); print('%-9s wrong: now %.1f, told %.1f | fair of those not glanced: now %.3f told %.3f'%(n,tv(H(o.p[i&f]),h),tv(c,h),f[i&g].mean(),c.sum()/(i&g).sum()),'\n   MLB ',np.round(h/h.sum()*100,1),'\n   told',np.round(c/c.sum()*100,1)); s=np.arange(-44,45,8.); R=o.R.values; mm=lambda j:C[j].sum(0)@s/C[j].sum(); print('   left less right %+.1f'%(mm(i&g&~R)-mm(i&g&R)))
