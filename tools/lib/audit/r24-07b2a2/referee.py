# 7b2f's referee with the outfield cells' own shift in y (541a: +7.5, was -6.5), an argument. The same two readings (tracked grid point, written point) for outfielders' caught flies, where the written one is known to be good (507c): do both frames agree there?   python3 -W ignore referee.py
Y0=float(__import__('sys').argv[1]); from lib import *; import json,glob; from multiprocessing import Pool
def one(f): return [(int(x['target_id']),x['resp_bat_side'],int(x['intercept_point_x']),int(x['intercept_point_y']),float(x['h_launch_speed'] or 0),int(x['is_hit_into_play_basehit'])) for x in json.load(open(f)) if str(x['target_id']) in '789']
if __name__=='__main__':
    with Pool(4) as P: a=pd.DataFrame(sum(P.map(one,sorted(glob.glob('/root/w/oaa/202[45]-*.json')),chunksize=1),[]),columns='pos R x yy ev hit'.split())
    b=pd.read_pickle('/root/w/b.pkl'); b=b[b.y<2026]; b['wx']=(b.hc_x-126)*2.375; b['wy']=(205-b.hc_y)*2.375
    print('grid of x:',sorted(a.x.unique())[:4]); print('outfield outs (la 25+ in the search files): tracked mean x+7, y+7.5 | written mean x, y | n; angle difference written less tracked')
    for R in 'RL':
        for p in (7,8,9):
            t=a[(a.pos==p)&(a.R==R)&(a.hit==0)&(a.ev>70)]; w=b[(b.pos==p)&(b.stand==R)&b.out&(b.ev>70)]; tx,ty=t.x.mean()+7,t.yy.mean()+Y0
            print(R,p,'%.1f %.1f | %.1f %.1f | %d %d | %+.1f degrees'%(tx,ty,w.wx.mean(),w.wy.mean(),len(t),len(w),np.degrees(np.arctan2(w.wx.mean(),w.wy.mean())-np.arctan2(tx,ty))))
