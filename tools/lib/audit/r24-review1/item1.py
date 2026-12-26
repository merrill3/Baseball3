# Item 1, the leaderboard page: first, tenth, median and last for every usual number, and how many reach the round marks.   python3 item1.py     MLB: Baseball-Reference's season pages
import lib, numpy as np
def rd(d, bat):
    r = {}; q = d[d.qual]
    def line(n, v, low=False): v = np.sort(v.values)[::1 if low else -1]; r.update({f'{n}: first': v[0], f'{n}: tenth': v[9], f'{n}: median': np.median(v), f'{n}: last': v[-1]})
    if bat:
        r['hitters qualified'] = len(q)
        for c in 'AVG OBP SLG OPS wOBA ISO BABIP Kp BBp HRp'.split(): line(c, q[c])
        for c in 'HR 2B 3B SB H R RBI BB K HBP GIDP CS'.split(): line(c + ' (qualified last)', q[c]); v = np.sort(d[c].values)[::-1]; r[f'{c} (qualified last): first'] = v[0]; r[f'{c} (qualified last): tenth'] = v[9]
        r.update({'.300 hitters': (q.AVG >= .3).sum(), 'under .220': (q.AVG < .22).sum(), '.400 on-base': (q.OBP >= .4).sum(), '.500 slugging': (q.SLG >= .5).sum(), '.900 OPS': (q.OPS >= .9).sum(), '40 homers': (d.HR >= 40).sum(), '30 homers': (d.HR >= 30).sum(), '20 homers': (d.HR >= 20).sum(), '100 RBI': (d.RBI >= 100).sum(), '100 runs': (d.R >= 100).sum(), '40 doubles': (d['2B'] >= 40).sum(), '200 hits': (d.H >= 200).sum(), '30 steals': (d.SB >= 30).sum(), '100 walks': (d.BB >= 100).sum(), '200 strikeouts (hitters)': (d.K >= 200).sum(), 'under 15 % strikeouts': (q.Kp < 15).sum(), '20 homers and 20 steals': ((d.HR >= 20) & (d.SB >= 20)).sum(), 'hitters who batted (not pitchers)': ((d.PA > 0) & ~d.pitcher).sum()})
    else:
        r['starters qualified'] = len(q)
        for c in 'ERA WHIP HR9 BBp BABIP'.split(): line(c, q[c], True)
        for c in 'Kp K9'.split(): line(c, q[c])
        for c in 'K IP W L SV HR BB GS G'.split(): v = np.sort(d[c].values)[::-1]; r[f'{c}: first'] = v[0]; r[f'{c}: tenth'] = v[9]; r[f'{c}: 30th'] = v[29]; r[f'{c}: 100th'] = v[99]
        s = d[(d.GS >= 20)]; r.update({'ERA, 20+ starts: median': s.ERA.median(), 'ERA, 20+ starts: worst': s.ERA.max(), '20+ starts': len(s), '30+ starts': (d.GS >= 30).sum(), 'starters under 3.00 (qualified)': (q.ERA < 3).sum(), 'starters under 3.00 (100+ innings)': ((d.ERA < 3) & (d.IP >= 100) & (d.GS >= 15)).sum(), 'starters over 5.00 (100+ innings)': ((d.ERA > 5) & (d.IP >= 100) & (d.GS >= 15)).sum(), '200 strikeouts (pitchers)': (d.K >= 200).sum(), '200 innings': (d.IP >= 200).sum(), '180 innings': (d.IP >= 180).sum(), '15 wins': (d.W >= 15).sum(), '40 saves': (d.SV >= 40).sum(), '30 saves': (d.SV >= 30).sum(), 'saves': d.SV.sum(), 'complete games': d.CG.sum() if 'CG' in d else np.nan, 'relievers under 2.00 (50+ innings)': ((d.ERA < 2) & (d.IP >= 50) & (d.GS < 5)).sum(), 'relievers over 5.00 (50+ innings)': ((d.ERA > 5) & (d.IP >= 50) & (d.GS < 5)).sum(), 'pitchers used': len(d), 'pitchers with 50+ innings': (d.IP >= 50).sum(), 'pitchers with 100+ innings': (d.IP >= 100).sum()})
    return r
def league(x):
    b, p = x['bat'].sum(numeric_only=True), x['pit'].sum(numeric_only=True); b, p = lib.rates(b), lib.prates(p); n = 2 * len(x['games']); o = {k: b[k] for k in 'AVG OBP SLG wOBA BABIP Kp BBp'.split()}; o.update({k + ' a game': b[k] / n for k in 'R H 2B 3B HR SB CS HBP GIDP'.split()}); o['steals that work, %'] = 100 * b.SB / (b.SB + b.CS); o['ERA'] = p.ERA; o['runs that are earned, %'] = 100 * p.ER / p.R; s = x['pit']; o['starters\' ERA (half their games starts)'] = 9 * s[s.GS * 2 >= s.G].ER.sum() / s[s.GS * 2 >= s.G].IP.sum(); o['relievers\' ERA'] = 9 * s[s.GS * 2 < s.G].ER.sum() / s[s.GS * 2 < s.G].IP.sum(); return o
if __name__ == '__main__':
    open('out/item1.txt', 'w').close(); f = 'item1.txt'; SB = {k: 2023 for k in ['30 steals', '20 homers and 20 steals', 'SB a game', 'CS a game', 'steals that work, %'] + [f'{c} (qualified last): {w}' for c in ('SB', 'CS') for w in ('first', 'tenth', 'median', 'last')]}; M = {y: lib.mlb(y) for y in lib.YEARS}; O = {s: lib.our(s) for s in lib.SEEDS}
    lib.table(f, {y: league(m) for y, m in M.items()}, {s: league(o) for s, o in O.items()}, 'THE LEAGUE (MLB 2021 holds its pitchers\' bats)', fmt='g', first=SB)
    lib.table(f, {y: rd(m['bat'], 1) for y, m in M.items()}, {s: rd(o['bat'], 1) for s, o in O.items()}, '\nHITTERS (rates: 502 plate appearances; steals against 2023 on, the bigger bases)', fmt='g', first=SB)
    lib.table(f, {y: rd(m['pit'], 0) for y, m in M.items()}, {s: rd(o['pit'], 0) for s, o in O.items()}, '\nPITCHERS (rates: 162 innings)', fmt='g')
