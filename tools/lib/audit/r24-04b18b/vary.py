# How far MLB's fielders stand from their average spot, play by play (Savant's positioning page, player rows, nobody on; state.md 508).   python3 vary.py DIR      DIR/p-SIDE-SHADED.json: ..position_data?type=player&firstBase=0&shift=SHADED&batSide=SIDE&season=2025&attempts=10
import json,sys,numpy as np,pandas as pd
D=pd.concat([pd.DataFrame(json.load(open(f'{sys.argv[1]}/p-{b}-{s}.json'))['positionData']).assign(side=b,sh=s) for b in 'RL' for s in(0,1)]); N=['n','avg_norm_start_pos_x','avg_norm_start_pos_y','avg_diff_from_midpoint','freq_close_to_midpoint','freq_medium_from_midpoint','freq_far_from_midpoint']; D[N]=D[N].apply(pd.to_numeric); D.columns=[c.replace('avg_norm_start_pos_','').replace('avg_diff_from_midpoint','diff').replace('_from_midpoint','').replace('_to_midpoint','') for c in D.columns]
w=lambda q,c:(q[c]*q.n).sum()/q.n.sum()
print('side pos | plays | mean feet from midpoint, close / medium / far % | fielders\' own averages differ (one SD, feet): sideways, in depth | all plays together: one SD a way if normal (mean / 1.253)')
for b in 'RL':
    for p in('1B','2B','3B','SS','LF','CF','RF'):
        q=D[(D.side==b)&(D.pos==p)]; mx,my=w(q,'x'),w(q,'y'); u=np.array([mx,my])/np.hypot(mx,my); r=(q.x-mx)*u[0]+(q.y-my)*u[1]; t=(q.x-mx)*u[1]-(q.y-my)*u[0]; big=q.n>=100
        s=lambda v:(np.average(v[big]**2,weights=q.n[big]))**.5; print(b,p,'%7d | %5.1f  %4.0f %4.0f %4.0f | %4.1f %4.1f | %4.1f'%(q.n.sum(),w(q,'diff'),w(q,'freq_close'),w(q,'freq_medium'),w(q,'freq_far'),s(t),s(r),w(q,'diff')/1.2533))
