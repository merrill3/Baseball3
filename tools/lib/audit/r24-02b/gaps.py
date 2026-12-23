# The engine's tables beside MLB's (parts 2 of the packet) and the aim fork (fork.md defaults 3 to 5).
# python3 -I gaps.py ENGINE_OUT ENGINE_WORK MLB_WORK     (writes out/gaps.txt, out/gaps.json)
import sys, os, json, numpy as np, pandas as pd
eo, ew, mw_dir = sys.argv[1:4]
here = os.path.dirname(os.path.abspath(__file__)); mo = os.path.join(here, '..', 'r24-02', 'out')
load = lambda d, n: json.load(open(f'{d}/{n}.json'))
T = ['FF','SI','FC','SL','ST','CU','CH','FS']; CNT = [f'{b}-{s}' for b in range(4) for s in range(3)]; GR = ['ahead','even','behind','two strikes','3-0']
E = pd.concat([pd.read_pickle(f'{ew}/p{y}.pkl') for y in range(2021, 2027)], ignore_index=True)
N = len(E); L = []; J = {}
# engine's pitcher-seasons (300+): own-use among owners and role share of pitches
u = E.groupby(['y','pitcher','t']).size().unstack(fill_value=0).reindex(columns=range(8), fill_value=0); n = u.sum(axis=1); u = u[n >= 300]; n = n[u.index]
sh = u.values / n.values[:, None]; role = np.where(E.groupby(['y','pitcher']).start.mean().reindex(u.index) >= 0.5, 0, 1)
RS = {'SP': n.values[role == 0].sum() / n.sum(), 'RP': n.values[role == 1].sum() / n.sum()}
# ---- arsenals
e1, m1 = load(eo, 'part1'), load(mo, 'part1')
L.append('ARSENALS (3 %; engine all six seasons | MLB 2024-26)')
for r in ('SP','RP'):
    a, b = e1['sizes'][f'{r}|3|mean']['2021-26'], m1['sizes'][f'{r}|3|mean']['2024-26']
    L.append(f"  size {r}: engine {a['est']:.2f} [{a['lo']:.2f}, {a['hi']:.2f}] n={a['n']} | MLB {b['est']:.2f} [{b['lo']:.2f}, {b['hi']:.2f}] n={b['n']}")
    L.append('     % with 1..7 pitches, engine | MLB: ' + ', '.join(f"{s}: {e1['sizes'][f'{r}|3|{s}']['2021-26']['est']:.1f}|{m1['sizes'][f'{r}|3|{s}']['2024-26']['est']:.1f}" for s in range(1, 8)))
own = []
for r, k in (('SP', 0), ('RP', 1)):
    for h in ('all','R','L'):
        for i, t in enumerate(T):
            a, b = e1['own'][f'{r}|{h}|{t}|3']['2021-26'], m1['own'][f'{r}|{h}|{t}|3']['2024-26']
            owners = (role == k) & (sh[:, i] >= 0.03)
            use = float(sh[owners, i].mean()) if owners.any() else 0.0
            own.append(dict(role=r, hand=h, t=t, eng=a['est'], mlb=b['est'], eci=[a['lo'], a['hi']], mci=[b['lo'], b['hi']], en=a['n'], mn=b['n'],
                            touched=abs(a['est'] - b['est']) / 100 * use * RS[r] * 100))
J['own'] = own
L.append('  ownership, % of pitchers (gap ranked by % of the league\'s pitches touched), both hands:')
for o in sorted([o for o in own if o['hand'] == 'all'], key=lambda o: -o['touched']):
    L.append(f"    {o['role']} {o['t']}: engine {o['eng']:.1f} [{o['eci'][0]:.1f}, {o['eci'][1]:.1f}] n={o['en']} | MLB {o['mlb']:.1f} [{o['mci'][0]:.1f}, {o['mci'][1]:.1f}] n={o['mn']} | touches {o['touched']:.2f}")
L.append('  by hand: ' + '; '.join(f"{o['role']} {o['hand']}HP {o['t']} {o['eng']:.0f}|{o['mlb']:.0f}" for o in own if o['hand'] != 'all'))
L.append('  pairs owned together, lift over independence (engine | MLB), pairs where MLB\'s interval leaves 1:')
for r in ('SP','RP'):
    out = []
    for i in range(8):
        for j in range(i + 1, 8):
            k = f'{r}|{T[i]}+{T[j]}|3'; b = m1['pairs'][k]['2024-26']['lift']; a = e1['pairs'][k]['2021-26']['lift']
            if b['lo'] is not None and (b['lo'] > 1 or b['hi'] < 1) and a['est'] is not None:
                out.append(f"{T[i]}+{T[j]} {a['est']:.2f} [{a['lo']:.2f}, {a['hi']:.2f}]|{b['est']:.2f}")
    L.append(f'    {r}: ' + ', '.join(out))
e3, m3 = load(eo, 'part3'), load(mo, 'part3')
L.append('RANK: mean use of 1st..6th pitch, engine | MLB')
for r in ('SP','RP'):
    L.append(f'  {r}: ' + ', '.join(f"#{i} {e3[f'{r}|all|{i}']['2021-26']['est']:.1f}|{m3[f'{r}|all|{i}']['2024-26']['est']:.1f}" for i in range(1, 7)))
# ---- choice
e4, m4 = load(eo, 'part4'), load(mo, 'part4')
ch = []
for t in T:
    for s in ('same','opp'):
        for c in CNT:
            k = f'{t}|{s}|{c}'; a = e4['ratio'][k]['2021-26']; b = m4['ratio'][k]['2024-26']
            Re, Rm = np.exp(a['logratio']['est']), np.exp(b['logratio']['est']); exp_p = a['type_pitches'] / Re / N
            ch.append(dict(k=k, Re=float(Re), Rm=float(Rm), Reci=[float(np.exp(a['logratio']['lo'])), float(np.exp(a['logratio']['hi']))],
                           Rmci=[float(np.exp(b['logratio']['lo'])), float(np.exp(b['logratio']['hi']))], use_e=a['use']['est'], use_m=b['use']['est'],
                           n=a['use']['n'], mn=b['use']['n'], touched=float(100 * abs(Re - Rm) * exp_p)))
for key, lab, share in (('risp','runner in scoring position', E.risp.mean()), ('tto2','2nd time through', ((E.tto == 2) & (E.start == 1)).mean()),
                        ('tto3','3rd+ time through', ((E.tto == 3) & (E.start == 1)).mean()), ('again','same type again', (E.prev >= 0).mean())):
    for k2, v in m4['conditions'].items():
        kk, t = k2.split('|')
        if kk != key or (key in ('risp','tto2','tto3') and t != 'fastballs (FF SI FC)'): continue
        a, b = e4['conditions'][k2]['2021-26'], v['2024-26']
        use = sum(sh[:, T.index(x)].mean() for x in (['FF','SI','FC'] if t.startswith('fast') else [t]))
        ch.append(dict(k=f'{lab}: {t}', cond=True, Re=a['est'], Rm=b['est'], Reci=[a['lo'], a['hi']], Rmci=[b['lo'], b['hi']], n=a['n'], mn=b['n'],
                       touched=float(100 * abs(a['est'] - b['est']) / 100 * (((E.prev == T.index(t)).mean()) if key == 'again' else share))))
J['choice'] = ch
L.append('CHOICE: use in the cell / the pitcher\'s own season use (engine | MLB), and use in points; ranked by % of the league\'s pitches that would move')
for c in sorted([c for c in ch if not c.get('cond')], key=lambda c: -c['touched'])[:25]:
    L.append(f"  {c['k']:16s} ratio {c['Re']:.2f} [{c['Reci'][0]:.2f}, {c['Reci'][1]:.2f}] | {c['Rm']:.2f} [{c['Rmci'][0]:.2f}, {c['Rmci'][1]:.2f}]  use {c['use_e']:.1f} | {c['use_m']:.1f}  n={c['n']}|{c['mn']}  touches {c['touched']:.2f}")
L.append('  conditions, points of use with side and count held (engine | MLB):')
for c in sorted([c for c in ch if c.get('cond')], key=lambda c: -c['touched']):
    L.append(f"  {c['k']:44s} {c['Re']:+.2f} [{c['Reci'][0]:+.2f}, {c['Reci'][1]:+.2f}] | {c['Rm']:+.2f} [{c['Rmci'][0]:+.2f}, {c['Rmci'][1]:+.2f}]  n={c['n']}|{c['mn']}  touches {c['touched']:.2f}")
L.append('  totals: sum of cell touches by type (% of league pitches): ' + ', '.join(f"{t} {sum(c['touched'] for c in ch if not c.get('cond') and c['k'].startswith(t+'|')):.2f}" for t in T))
# league use by side (every pitch), engine | MLB 2024-26 from the cache's prepared tables is in cols; here the side split of the engine
L.append('  engine use by side (all pitches), same | opposite: ' + ', '.join(f"{t} {100*(E[E.side==0].t==i).mean():.1f}|{100*(E[E.side==1].t==i).mean():.1f}" for i, t in enumerate(T)))
MB = pd.concat([pd.read_pickle(f'{mw_dir}/p{y}.pkl', ) for y in (2024, 2025, 2026)], ignore_index=True)[['t','side']]
L.append('  MLB use by side (all pitches, 2024-26), same | opposite:    ' + ', '.join(f"{t} {100*(MB[MB.side==0].t==i).mean():.1f}|{100*(MB[MB.side==1].t==i).mean():.1f}" for i, t in enumerate(T)))
# ---- aim
e5, m5 = load(eo, 'part5'), load(mo, 'part5')
cells = []
def get(o, k, nm, sets):
    """n-weighted mean over season sets (the engine: 2021-26)."""
    cs = [o['cells'][k][nm][s] for s in sets]; n = [c['n'] for c in cs]
    return (sum((c['est'] or 0) * c['n'] for c in cs if c['est'] is not None) / max(sum(c['n'] for c in cs if c['est'] is not None), 1)), sum(n)
for t in T:
    for s in ('same','opp'):
        for g in GR:
            k = f'recorded|{t}|{s}|{g}'
            row = dict(k=f'{t}|{s}|{g}')
            h_in = m5['cells'][k]['h_in_per_zone']
            for mlbset, sets in (('2024-26', ['2024-26']), ('2024-25', ['2024','2025']), ('2026', ['2026'])):
                v = {}
                for nm in ('x_mean','h_mean','chase','waste','heart','shadow','x_sd','h_sd'):
                    a, an = get(e5, k, nm, ['2021-26']); b, bn = get(m5, k, nm, sets); v[nm] = (a, b)
                dx = v['x_mean'][0] - v['x_mean'][1]; dh = (v['h_mean'][0] - v['h_mean'][1]) * h_in
                cw = (v['chase'][0] + v['waste'][0]) - (v['chase'][1] + v['waste'][1])
                row[mlbset] = dict(dx=dx, dh=dh, cw=cw, x=v['x_mean'], h=v['h_mean'], chase=v['chase'], waste=v['waste'])
                row[f'n_{mlbset}'] = bn
            row['n_eng'] = an
            cells.append(row)
J['aim'] = cells
def fork(which, weight):
    w = np.array([c[f'n_{which}'] if weight == 'MLB' else c['n_eng'] for c in cells], float); w /= w.sum()
    return {m: float((w * np.abs([c[which][m] for c in cells])).sum()) for m in ('dx','dh','cw')}
L.append('AIM FORK: mean absolute miss over the 80 cells, weighted by pitches. Place = x (in), height = h (in), chase-and-waste (points). 4b goes in over 1.0 / 1.0 / 2.0.')
J['fork'] = {}
for which in ('2024-26','2024-25','2026'):
    for weight in ('MLB','engine'):
        f = fork(which, weight); J['fork'][f'{which}|{weight}'] = f
        L.append(f"  MLB {which}, weighted by {weight:6s} pitches: place {f['dx']:.2f}, height {f['dh']:.2f}, chase+waste {f['cw']:.2f}  -> {'4b goes in' if f['dx'] > 1 or f['dh'] > 1 or f['cw'] > 2 else 'aim closed'}")
# interval: bootstrap is not available cell by cell here; the seasons' spread is (six seeds, each cell's mean against MLB), printed below
mw = np.array([c['n_2024-26'] for c in cells], float); mw /= mw.sum()
per = []
for y in range(2021, 2027):
    k = [get(e5, f"recorded|{c['k']}", 'x_mean', [str(y)])[0] for c in cells]
    h = [get(e5, f"recorded|{c['k']}", 'h_mean', [str(y)])[0] for c in cells]
    cw = [get(e5, f"recorded|{c['k']}", 'chase', [str(y)])[0] + get(e5, f"recorded|{c['k']}", 'waste', [str(y)])[0] for c in cells]
    per.append((float((mw * np.abs([a - c['2024-26']['x'][1] for a, c in zip(k, cells)])).sum()),
                float((mw * np.abs([(a - c['2024-26']['h'][1]) * m5['cells'][f"recorded|{c['k']}"]['h_in_per_zone'] for a, c in zip(h, cells)])).sum()),
                float((mw * np.abs([a - c['2024-26']['chase'][1] - c['2024-26']['waste'][1] for a, c in zip(cw, cells)])).sum())))
p = np.array(per)
L.append(f"  one engine season at a time (MLB 2024-26, MLB weights), mean [min, max] over the six: place {p[:,0].mean():.2f} [{p[:,0].min():.2f}, {p[:,0].max():.2f}], height {p[:,1].mean():.2f} [{p[:,1].min():.2f}, {p[:,1].max():.2f}], chase+waste {p[:,2].mean():.2f} [{p[:,2].min():.2f}, {p[:,2].max():.2f}]")
tot = sum(c['n_2024-26'] for c in cells)
for c in cells:
    m = c['2024-26']; c['over'] = max(abs(m['dx']), abs(m['dh']), abs(m['cw']) / 2)
    c['touched'] = 100 * c['n_2024-26'] / tot * c['over'] if c['over'] > 1 else 0.0
L.append('AIM, ten largest (cell share of MLB pitches x how many limits over); engine | MLB 2024-26')
for c in sorted(cells, key=lambda c: -c['touched'])[:10]:
    m = c['2024-26']
    L.append(f"  {c['k']:24s} x {m['x'][0]:+.2f}|{m['x'][1]:+.2f} in  h {m['h'][0]:.3f}|{m['h'][1]:.3f}  chase+waste {m['chase'][0]+m['waste'][0]:.1f}|{m['chase'][1]+m['waste'][1]:.1f}  n={c['n_eng']}|{c['n_2024-26']}  share {100*c['n_2024-26']/tot:.2f} %, {c['over']:.1f} x limit")
# by type: the weighted signed misses
L.append('  by type x side (weighted by MLB pitches), signed miss engine less MLB: place in / height in / chase+waste points')
for t in T:
    for s in ('same','opp'):
        cs = [c for c in cells if c['k'].startswith(f'{t}|{s}|')]; w = np.array([c['n_2024-26'] for c in cs], float)
        L.append(f"    {t} {s:4s}: " + ' / '.join(f"{(w*np.array([c['2024-26'][m] for c in cs])).sum()/w.sum():+.2f}" for m in ('dx','dh','cw')))
os.makedirs(f'{here}/out', exist_ok=True)
json.dump(J, open(f'{here}/out/gaps.json', 'w'), separators=(',', ':'))
open(f'{here}/out/gaps.txt', 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
