# CORRECTED: reads /root/w/br, which lacks thousands of tries; use full71.py. # 571, part 3c: Savant's own chance of the extra base, a play, read back out of its running table (runner_runs: +.25 less E when safe, 0 less E when held, -.75 less E when out; E = .25 x the chance). It comes from tracking (where ball, fielder, runner were), not from whether he went.   python3 -W ignore sav71.py
from lib71 import *; import json,glob
R=pd.DataFrame([x for f in glob.glob('/root/w/br/*.json') for x in json.load(open(f))['data']]).drop_duplicates('play_id')
def back(d,c,s): v=d[c]*s; return np.clip(4*(np.select([d.result=='Safe',d.result=='Out'],[.25,-.75],0)-v),0,1)
pp=pd.read_pickle('/root/w9/pp.pkl').drop_duplicates(['ab','kind']); q=get('g4x'); W=q[q.kind=='b2'].copy(); W['R']=np.hypot(W.x,W.yy)*W.w; W['tt']=W.t*W.w; W['wl']=(W.wall>0)*W.w; W['m']=new(W); W['mm']=W.m*W.w; g=W.groupby('id'); d=g[['ab','la','ev','p','far','tried','out','y','outs','v','full','pos','L','who']].first(); d['R'],d['t'],d['wl'],d['m']=g.R.sum(),g.tt.sum(),g.wl.sum(),g.mm.sum()
h,sf,ou=curves(0,.001,.17,.121,0,.01); W['go']=(sf+ou)[np.clip(((W.m.clip(-5.9,5.9)+6)/.01).astype(int),0,1200)]*W.w; d['ours']=W.groupby('id').go.sum(); d['id']=d.index
d=d.merge(pp[pp.kind=='b2'][['ab','play']],on='ab',how='left').merge(R[R.base_out_text=='Batter 1B, Going for 2B'].drop(columns='game_date'),left_on='play',right_on='play_id',how='left'); d['has']=d.result.notna(); d['sr'],d['sf']=back(d,'runner_runs',1),back(d,'fielder_runs',-1); d['line']=d.p.abs()>=38; d.to_pickle('/root/w9/sav.pkl')
if __name__=='__main__':
    e=d[d.has&(d.full==0)]; print('agrees on went:',(e.tried==(e.result!='Hold')).mean().round(4),'| every chance inside 0 to 1 before clipping:',np.mean((4*(np.select([e.result=='Safe',e.result=='Out'],[.25,-.75],0)-e.runner_runs)).between(0,1)).round(4))
    print('is it a chance? went of 100, by his chance: '+' | '.join('%.0f: %.0f (%d), out of tries %.1f'%(100*a,100*z.tried.mean(),len(z),100*z.out.sum()/max(1,z.tried.sum())) for a,z in e.groupby((e.sr*10).round()/10)))
    for y,ys in Y:
        for n,a,b in (('under 10',-90,10),('10 to 20',10,20),('20 up',20,90)):
            for l,k in (('left line',e.p<=-38),('right line',e.p>=38),('gaps',e.p.abs().between(12,38)),('center',e.p.abs()<12)):
                z=e[k&e.y.isin(ys)&e.la.between(a,b,inclusive='left')]; al=d[(d.full==0)&d.y.isin(ys)&d.la.between(a,b,inclusive='left')&(d.p<=-38 if l=='left line' else d.p>=38 if l=='right line' else d.p.abs().between(12,38) if l=='gaps' else d.p.abs()<12)]
                print('%-6s %-9s %-11s listed %5d of %5d | went %3.0f | Savant\'s chance: runner\'s %3.0f, fielder\'s %3.0f | ours %3.0f | of tries out %.1f | spread of Savant\'s, 10 25 50 75 90: %s, ours %s'%(y,n,l,len(z),len(al),100*z.tried.mean(),100*z.sr.mean(),100*z.sf.mean(),100*z.ours.mean(),100*z.out.sum()/z.tried.sum(),pc(100*z.sr,None,(10,25,50,75,90),'%.0f'),pc(100*z.ours,None,(10,25,50,75,90),'%.0f')))
