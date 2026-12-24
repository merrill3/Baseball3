# MLB's targets again, the reader's own way: straight comparisons, no code shared with mlb.py.   python3 -I mlb2.py D.pkl TARGETS.json OUT.json MLB.json (MLB.json: only for the seasons each zone % used)
import sys, json, numpy as np, pandas as pd
d = pd.read_pickle(sys.argv[1]); J = json.load(open(sys.argv[2])); M = json.load(open(sys.argv[4])); d = d[d.t.notna() & (d.balls<4) & (d.strikes<3)].dropna(subset=['plate_x','plate_z','sz_top','sz_bot']).copy()
r = 1.45; d['px'] = 12*d.plate_x; d['armx'] = d.px.where(d.p_throws.astype(str)=='L', -d.px); d['same'] = np.where(d.stand.astype(str)==d.p_throws.astype(str),'same','opp')
bot, top = 12*d.sz_bot, 12*d.sz_top; z = 12*d.plate_z; H = top-bot; d['hgt'] = (z-bot)/H; d['H'] = H; d['zin'] = z; d['mid'] = (top+bot)/2
def box(k): w = k*(8.5+r); h = k*(H/2+r); return (d.px.abs()<=w) & ((z-d.mid).abs()<=h)
d['zone'] = 100.*box(1); d['cw'] = 100.*(~box(1.33)); d['heart']=100.*box(.67)
def grp(b,s): return 'two strikes' if s==2 else '3-0' if (b,s)==(3,0) else 'ahead' if s>b else 'even' if s==b else 'behind'
m = {(b,s):grp(b,s) for b in range(4) for s in range(3)}; d['g'] = [m[q] for q in zip(d.balls,d.strikes)]
d['cell'] = d.t.astype(str)+'|'+d.same+'|'+d.g
print('zone height by season', d.groupby('y').H.mean().round(2).to_dict()); print('zone middle, in', d.groupby('y').mid.mean().round(2).to_dict()); print('pitch height above ground, in', d.groupby('y').zin.mean().round(2).to_dict())
w = d[d.y>=2024].groupby('cell').size(); w = 100*w/w.sum(); out = {}
gap = {k:[] for k in ('place','height','chase_waste','zone','weight')}
for k,v in J['cells'].items():
    c = d[d.cell==k]; a = {}
    for nm,col,u,i in (('place','armx',1,0),('height','hgt',1,1),('chase_waste','cw',1,2),('zone','zone',1,2)):
        y0,y1 = map(int, (M['cells'][k]['zone']['seasons'] if nm=='zone' else v['seasons'][i]).split('-')); a[nm] = c[col][(c.y>=y0)&(c.y<=y1)].mean()
    a['weight'] = w[k]; out[k] = a
    for n in gap: gap[n].append((abs(a[n]-v[n]),k))
for n in gap: print('largest gap to targets.json:', n, max(gap[n]))
b = d[d.balls>d.strikes]; T = ['FF','SI','FC','SL','ST','CU','CH','FS']; g = b.groupby(['t','y'],observed=True).zone.mean().unstack()
print('behind by type and season\n', g.round(1)); print('2024-25', {t:round(float(b.zone[(b.t==t)&b.y.isin([2024,2025])].mean()),2) for t in T}); print('2021-25', {t:round(float(b.zone[(b.t==t)&(b.y<2026)].mean()),2) for t in T}); print('targets', {t:(J['5 zone % behind by type'][t]['target'],J['5 zone % behind by type'][t]['seasons'],J['5 zone % behind by type'][t]['limit, points']) for t in T})
print('all behind by season', b.groupby('y').zone.mean().round(2).to_dict())
# hands apart: is the flip to the arm side even-handed?
q = d[d.y<2026]; e = q.groupby(['t','same','p_throws'],observed=True).armx.mean().unstack(); print('place by the pitcher\'s hand\n', e.round(2))
# 2026: weighted signed and plain gap over cells, by number, share of the zone against height above the ground
A = d[d.y.isin([2024,2025])].groupby('cell')[['armx','hgt','zin','zone','cw']].mean(); B = d[d.y==2026].groupby('cell')[['armx','hgt','zin','zone','cw']].mean(); ww = w.reindex(A.index)/100
P = d[d.y==2023].groupby('cell')[['armx','hgt','zin','zone','cw']].mean(); Q = d[d.y==2025].groupby('cell')[['armx','hgt','zin','zone','cw']].mean(); R4 = d[d.y==2024].groupby('cell')[['armx','hgt','zin','zone','cw']].mean()
for nm,X,Y in (('2026 less 2024-25',B,A),('2025 less 2024',Q,R4),('2024 less 2023',R4,P)):
    D = (X-Y); D['hgt'] *= 21.615; print(nm, 'signed', {c:round(float((ww*D[c]).sum()),2) for c in D}, 'plain', {c:round(float((ww*D[c].abs()).sum()),2) for c in D})
# does leaving 2026 out move the target? 2024-26 against the target, in cells
C = d[d.y>=2024].groupby('cell')[['hgt','zone','cw']].mean(); tg = pd.DataFrame(J['cells']).T
print('height target with 2026 in, mean plain move, in', round(float((ww*(C.hgt-tg.height.astype(float).reindex(C.index)).abs()*21.615).sum()),2))
f = d[d.inplay==1]; f = f[(f.bunt!=1)&f.launch_angle.notna()&f.launch_speed.notna()]; gb = (100.*(f.launch_angle<10)).groupby([f.t,f.y],observed=True).mean().unstack(); print('ground balls\n', gb.round(1)); G = J['7 ground balls by type']
for t in T: y0,y1 = int(G[t]['seasons'][:4]), 2026; q=f[(f.t==t)&(f.y>=y0)&(f.y<=y1)]; print(t, round(100*(q.launch_angle<10).mean(),2), G[t]['MLB'], end='; ')
print(); json.dump(out, open(sys.argv[3],'w'), indent=0)
