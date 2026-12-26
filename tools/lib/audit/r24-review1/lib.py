# Shared by the season review (state.md 518): MLB's seasons from Baseball-Reference's season pages and ours from play.js, in the same columns; the table every item prints.
#   Pages (read Dec 26, 2026): https://www.baseball-reference.com/leagues/majors/YYYY-{standard-batting,standard-pitching,standings,schedule}.shtml, YYYY 2021 to 2026, saved in $BREF (get.sh). Player ids stay in memory; no name is written anywhere.
import re, os, json, gzip, glob, functools, numpy as np, pandas as pd
BREF, REV, RUL = os.environ.get('BREF', '/root/b3-audit/bref'), os.environ.get('REV', '/root/b3-audit/rev'), '/root/b3-audit/ruled'; YEARS = range(2021, 2027)
SEEDS = [s for s in range(505, 537) if os.path.exists(f'{REV}/{s}/ok')]
B = dict(b_games='G', b_pa='PA', b_ab='AB', b_r='R', b_h='H', b_doubles='2B', b_triples='3B', b_hr='HR', b_rbi='RBI', b_sb='SB', b_cs='CS', b_bb='BB', b_so='K', b_hbp='HBP', b_sf='SF', b_gidp='GIDP', b_ibb='IBB', b_sh='SH')
P = dict(p_w='W', p_l='L', p_g='G', p_gs='GS', p_cg='CG', p_sho='SHO', p_sv='SV', p_ip='IP', p_h='H', p_r='R', p_er='ER', p_hr='HR', p_bb='BB', p_so='K', p_hbp='HBP', p_bfp='BF')
def _page(y, k): return open(f'{BREF}/{y}-{k}.shtml', encoding='utf8').read()
def _table(y, kind, cols):
    s = _page(y, f'standard-{kind}'); s = s[s.index(f'id="players_standard_{kind}"'):]; s = s[:s.index('</table>')]; o, seen = [], {}
    for r in re.findall(r'<tr.*?</tr>', s, re.S):
        c = {a: re.sub('<.*?>', '', v).strip() for a, v in re.findall(r'data-stat="([^"]+)"[^>]*>(.*?)</t[dh]>', r, re.S)}; m = re.search(r'data-append-csv="([^"]+)"', r)
        if not m: continue
        d = {n: float(c.get(k) or 0) for k, n in cols.items()}; tm = c.get('team_name_abbr', '')
        if m[1] in seen: q = o[seen[m[1]]]; q['team'] = q['team'] if len(q['team']) == 3 and not q['team'][0].isdigit() else tm; continue   # a traded player's whole line comes first
        seen[m[1]] = len(o); o.append(dict(id=m[1], age=float(c.get('age') or 0), team=tm, pos=c.get('pos', ''), lg=c.get('comp_name_abbr', ''), **d))
    return pd.DataFrame(o)
def _pit(d):
    if 'outs' not in d: d['outs'] = np.floor(d.IP) * 3 + np.round((d.IP % 1) * 10)
    d['IP'] = d.outs / 3; return d
def rates(d):
    d['AVG'] = d.H / d.AB; d['OBP'] = (d.H + d.BB + d.HBP) / (d.AB + d.BB + d.HBP + d.SF); d['TB'] = d.H + d['2B'] + 2 * d['3B'] + 3 * d.HR; d['SLG'] = d.TB / d.AB; d['ISO'] = d.SLG - d.AVG; d['OPS'] = d.OBP + d.SLG
    d['wOBA'] = (.69 * (d.BB - d.get('IBB', 0)) + .72 * d.HBP + .88 * (d.H - d['2B'] - d['3B'] - d.HR) + 1.25 * d['2B'] + 1.58 * d['3B'] + 2.04 * d.HR) / (d.AB + d.BB - d.get('IBB', 0) + d.SF + d.HBP); d['Kp'] = 100 * d.K / d.PA; d['BBp'] = 100 * d.BB / d.PA; d['BABIP'] = (d.H - d.HR) / (d.AB - d.K - d.HR + d.SF); d['HRp'] = 100 * d.HR / d.PA; return d
def prates(d):
    d['ERA'] = 9 * d.ER / d.IP; d['WHIP'] = (d.BB + d.H) / d.IP; d['Kp'] = 100 * d.K / d.BF; d['BBp'] = 100 * d.BB / d.BF; d['HR9'] = 9 * d.HR / d.IP; d['K9'] = 9 * d.K / d.IP; d['BABIP'] = (d.H - d.HR) / (d.BF - d.BB - d.HBP - d.K - d.HR); return d
@functools.lru_cache(None)
def mlb(y):
    b, p = _table(y, 'batting', B), _pit(_table(y, 'pitching', P)); b['qual'] = b.PA >= 502; p['qual'] = p.IP >= 162; pid = set(p[p.BF > 60].id)
    s = _page(y, 'standings'); s = s[s.index('id="expanded_standings_overall"'):]; s = s[:s.index('</table>')]; C = []
    for r in re.findall(r'<tr.*?</tr>', s, re.S):
        c = {a: re.sub('<.*?>', '', v).strip() for a, v in re.findall(r'data-stat="([^"]+)"[^>]*>(.*?)</t[dh]>', r, re.S)}
        if c.get('W', '').isdigit() and c.get('team_ID', c.get('team_name', '')) not in ('', 'Average'): C.append(c)
    w = _page(y, 'schedule'); w = w.split('data-label="Postseason Schedule"')[0]; G = []; day = None
    for m in re.finditer(r'<h3>(.*?)</h3>|<p class="game">(.*?)</p>', w, re.S):
        if m[1]: day = m[1]; continue
        t = re.findall(r'/teams/(\w+)/\d+\.shtml">.*?</a>\s*\((\d+)\)', m[2], re.S)
        if len(t) == 2: G.append((day, t[0][0], t[1][0], int(t[0][1]), int(t[1][1]), re.search(r'/boxes/\w+/(\w+)\.shtml', m[2])[1]))
    g = pd.DataFrame(G, columns='day away home a h box'.split()); g['day'] = pd.to_datetime(g.day); b['pitcher'] = b.id.isin(pid) & (b.PA < 300); return dict(bat=rates(b), pit=prates(p), st=C, games=g)
def js(f): return json.load(gzip.open(f))
@functools.lru_cache(None)
def our(s):
    J = js(f'{REV}/{s}/season.json.gz'); b = pd.DataFrame([dict(id=k, **v) for k, v in J['bat'].items()]); p = pd.DataFrame([dict(id=k, **v) for k, v in J['pit'].items()]); b['IBB'] = 0.; p['IP'] = p.outs / 3; b['qual'] = b.PA >= 502; p['qual'] = p.IP >= 162; b['pitcher'] = False; Q = js(f'{REV}/{s}/games.json.gz')
    g = pd.DataFrame([dict(day=x['day'], pk=x['pk'], away=x['t'][0]['id'], home=x['t'][1]['id'], a=x['s'][0], h=x['s'][1], inn=x['inn']) for x in Q['games']]); return dict(bat=rates(b), pit=prates(p[p.outs > 0].copy()), games=g, J=J, Q=Q)
def table(f, M, O, title='', only=None, fmt='%.3g', first=None):       # M: {year: {name: value}}, O: {seed: {name: value}}; the mean, MLB's own year-to-year step (its seasons' sd), how far ours is in those steps, and how many of our seasons lie outside MLB's range
    ks = [k for k in next(iter(O.values())) if only is None or k in only]; Y = sorted(M); out = [title, '%-40s %s | %8s %7s | %8s %8s %8s | %6s %s' % ('', ' '.join('%7d' % y for y in Y), 'MLB', 'step', 'ours', 'least', 'most', 'steps', 'seasons outside')]; R = {}
    for k in ks:
        m = np.array([M[y].get(k, np.nan) for y in Y], float); o = np.array([v[k] for v in O.values()], float); q = m[np.isfinite(m)]
        if first and k in first: q = m[[y >= first[k] for y in Y]]     # a rule changed: only the years after it
        if not len(q): c = sd = x = np.nan; ou = 0
        else: c, sd = q.mean(), (q.std(ddof=1) if len(q) > 1 else np.nan); x = (np.nanmean(o) - c) / sd if sd > 0 else np.nan; ou = int(((o < q.min()) | (o > q.max())).sum())
        F = lambda v: '%7s' % ('' if not np.isfinite(v) else (('%.0f' if abs(v) >= 1000 else '%.4g') % v if fmt == 'g' else fmt % v)); out.append('%-40s %s | %8s %7s | %8s %8s %8s | %+6.1f %d of %d' % (k, ' '.join(F(v) for v in m), F(c), F(sd), F(np.nanmean(o)), F(np.nanmin(o)), F(np.nanmax(o)), x, ou, len(o))); R[k] = (c, sd, float(np.nanmean(o)), x)
    t = '\n'.join(out); print(t); f and open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out', f), 'a').write(t + '\n\n'); return R
