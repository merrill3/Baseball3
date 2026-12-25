# Both games read by one code (the cache's columns): fouls of contact a SD of a steeper swing, and harder contact in the air with the side of the field held.   python3 side22.py SEASONDIR ..
import sys, os, glob, json; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/../r24arch'); import numpy as np, pandas as pd; from multiprocessing import Pool; ARG = sys.argv[1:]; sys.argv = sys.argv[:1]; from uppershape import fit
C = 'batter stand plate_z sz_top sz_bot pitch_type attack_angle bat_speed launch_speed launch_angle hc_x hc_y swing whiff foul inplay bunt'.split()
def load(f):
    ours_ = 'ruled' not in f
    d = pd.read_csv(f, sep='\t', usecols=C + (['spray'] if ours_ else []), low_memory=False)
    for c in C + (['spray'] if ours_ else []):
        if c not in ('stand', 'pitch_type'): d[c] = pd.to_numeric(d[c], errors='coerce')
    d = d[(d.swing == 1) & (d.bunt != 1)].copy(); d['y'] = int(f.split('pitches-')[1][:4]) if 'ruled' in f else int(f.split('/')[-2].split('-')[-1])
    if 'ruled' not in f: P = json.load(open(glob.glob(os.path.dirname(f) + '/players-*.json')[0]))['players']; d['attack_angle'] = pd.to_numeric(d.batter.map({int(k.strip('p')): v['tendencies'].get('swingPath') for k, v in P.items()}), errors='coerce')
    return d
def read(F, n):
    with Pool(4) as P: d = pd.concat(P.map(load, F), ignore_index=True)
    d['id'] = d.batter; b = d.bat_speed.where(d.bat_speed >= 50); ip = (d.inplay == 1) & d.launch_angle.notna(); N = ip.groupby([d.id, d.y]).transform('sum'); d = d[N >= 150]; A = d.assign(b=b, a=d.attack_angle.where(b.notna())).groupby(['id', 'y']).agg(aa=('a', 'mean'), bat=('b', 'mean')); S = A.aa.std()
    def per(v): t = v.groupby([d.id, d.y]).agg(['mean', 'count']); t = t[t['count'] > 0].join(A).dropna().reset_index().rename(columns={'mean': 'v', 'count': 'n'}); r = fit(t, 'v', ['aa', 'bat']); return '%+.2f (%.2f)' % (S * r[0], S * r[1])
    h = (d.plate_z - d.sz_bot) / (d.sz_top - d.sz_bot); la, e = d.launch_angle.where(d.inplay == 1), d.launch_speed.where(d.inplay == 1); sp = np.degrees(np.arctan2(d.hc_x - 125.42, 198.27 - d.hc_y)) * np.where(d.stand == 'R', -1, 1); sp = d.spray * np.where(d.stand == 'R', -1, 1) if n != 'MLB' else sp; print('   middle of the side, balls under 0 degrees (pulled above 0): %.1f' % sp[la < 0].median()); side = pd.cut(sp, [-99, -30, -15, 0, 15, 30, 99], labels=False); con = (100. * (d.foul == 1)).where(d.whiff != 1)
    def held(v): return v - v.groupby(side).transform('mean') + v.mean()
    fly = la.between(20, 40); air = la.between(8, 40); E, G = e.where(fly), (100. * (e >= 95)).where(air); print(n, len(A), 'hitter seasons'); print('   fouls of contact, points: all %s; high %s, middle %s, low %s' % (per(con), *[per(con.where(k)) for k in (h > 2 / 3, (h <= 2 / 3) & (h > 1 / 3), h <= 1 / 3)])); print('   exit speed at 20 to 40: %s, side held %s; 95+ in the air %s, side held %s; pulled 15+ at 20 to 40 %s' % (per(E), per(held(E)), per(G), per(held(G)), per((100. * (sp > 15)).where(fly & sp.notna()))))
    print('   worst-met pulled grounders: balls in play under 0 degrees pulled 30+, %% of balls in play: level %.1f, a SD %s' % (100 * ((la < 0) & (sp > 30))[ip.reindex(d.index)].mean(), per((100. * ((la < 0) & (sp > 30))).where(la.notna()))))
if __name__ == '__main__':
    read([f for y in (2024, 2025, 2026) for f in glob.glob(f'/root/b3-audit/ruled/pitches-{y}-*.tsv.gz')], 'MLB'); read([f for x in ARG for f in glob.glob(x + '/pitches-*.tsv.gz')], 'ours: ' + ' '.join(os.path.basename(x) for x in ARG))
