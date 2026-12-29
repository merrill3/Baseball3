# 7b2w (638): MLB, 2024 to 2026. Retrosheet's codes (public mirror, a clone outside the repository) joined pitch by pitch to
# Savant (r24-07b2o/fetch.sh). Writes /root/w/m638.pkl (pitches the engine's rule could draw on, with what Retrosheet says
# happened on them) and /root/w/r638.pkl (Retrosheet's plays with pitcher and catcher).
#   python3 -I -W ignore mlb638.py /root/w/retrosheet/seasons
# (The information used here was obtained free of charge from and is copyrighted by Retrosheet, www.retrosheet.org.)
import sys, glob, os, re, csv, collections, importlib.util as iu
import pandas as pd, numpy as np
H = os.path.dirname(os.path.abspath(__file__))
s = iu.spec_from_file_location('retro', H + '/../r24-07b2o/retro.py'); RT = iu.module_from_spec(s); s.loader.exec_module(RT)
TEAM = dict(ANA='LAA', ARI='AZ', CHA='CWS', CHN='CHC', KCA='KC', LAN='LAD', NYA='NYY', NYN='NYM', OAK='ATH', SDN='SD', SFN='SF', SLN='STL', TBA='TB', WAS='WSH')

def retro(root):
    rows = []; bad = 0
    for y in (2024, 2025, 2026):
        for f in sorted(glob.glob(os.path.join(root, str(y), '%d*.EV[AN]' % y))):
            G = None
            for c in csv.reader(open(f, encoding='latin-1')):
                k = c[0]
                if k == 'id': G = c[1]; info = {}; pos = [{}, {}]; hf = None; pend = None; pa = -1; last = None
                elif k == 'info' and len(c) > 2: info[c[1]] = c[2]
                elif k in ('start', 'sub'):
                    t, p = int(c[3]), int(c[5])
                    if 1 <= p <= 9: pos[t][p] = c[1]
                elif k == 'radj': pend = int(c[2])
                elif k == 'play':
                    if info.get('gametype', 'regular') != 'regular': continue
                    inn, h, bt, cnt, seq, ev = int(c[1]), int(c[2]), c[3], c[4], c[5], ','.join(c[6:])
                    if (inn, h) != hf: hf = (inn, h); occ = set(); outs = 0
                    if pend: occ.add(pend); pend = None
                    if ev == 'NP': continue
                    if (inn, h, bt) != last: last = (inn, h, bt); pa += 1
                    try: end, bat = RT.play(ev, occ)
                    except ValueError: bad += 1; end, bat = {r: r for r in occ}, None
                    e = re.sub(r'[!?#]', '', ev); head = e.split('.')[0]
                    term = bool(re.match(r'(K|W(?!P)|IW|I(?!N)|HP)', head))
                    n = len(re.sub(r'[^ABCFHIKLMOPQRSTVXY]', '', seq))  # pitches so far in the at bat
                    moved = [(4 if v == 4 else v) - r for r, v in end.items() if v]
                    d = info['date'].replace('/', '-')
                    rows.append((y, G, d, TEAM.get(info['hometeam'], info['hometeam']), int(info.get('number', 0)), inn, h, pa, n, cnt, e,
                                 pos[1 - h].get(1), pos[1 - h].get(2), sum(1 << (b - 1) for b in occ), outs,
                                 'WP' in e, 'PB' in e, term, bool(re.match('BK', head)), bool(re.match(r'PO(?:CS)?[123H]\([^)]*E', head)),
                                 bat, max(moved, default=0)))
                    occ = {v for v in list(end.values()) + ([bat] if bat else []) if v and v < 4}
                    outs += sum(v == 0 for v in end.values()) + (bat == 0)
    R = pd.DataFrame(rows, columns='y gid date home num inn half pa n cnt ev pit cat occ outs wp pb term bk poe bat two'.split())
    print('retro plays', len(R), 'not read', bad, 'games', R.groupby('y').gid.nunique().to_dict()); return R

COLS = 'game_date game_pk home_team inning inning_topbot at_bat_number pitch_number balls strikes outs_when_up on_1b on_2b on_3b description events plate_x plate_z pitch_type'.split()

def savant():
    S = pd.concat([pd.read_csv(g, usecols=COLS, low_memory=False) for g in sorted(glob.glob('/root/w/all/p-202[456]-*.csv'))])
    S = S.drop_duplicates(['game_pk', 'at_bat_number', 'pitch_number']).sort_values(['game_pk', 'at_bat_number', 'pitch_number']).reset_index(drop=True)
    S['y'] = S.game_date.str[:4].astype(int); S['h'] = (S.inning_topbot == 'Bot').astype(int)
    a = S.drop_duplicates(['game_pk', 'at_bat_number'])
    S['pa'] = S.merge(a.assign(pa=a.groupby('game_pk').cumcount())[['game_pk', 'at_bat_number', 'pa']], how='left', on=['game_pk', 'at_bat_number']).pa.values
    print('savant pitches', len(S), 'games', S.groupby('y').game_pk.nunique().to_dict()); return S

def match(R, S):  # a Retrosheet game -> a Savant game_pk: same day and home side; of two, the one whose at bats' innings agree
    sg = {k: list(v) for k, v in S.drop_duplicates('game_pk').groupby(['game_date', 'home_team']).game_pk}
    a = S.drop_duplicates(['game_pk', 'pa']); sig = {k: list(zip(v.inning, v.h)) for k, v in a.groupby('game_pk')}
    out = {}; miss = 0
    for gid, g in R.groupby('gid'):
        c = sg.get((g.date.iloc[0], g.home.iloc[0]), [])
        if not c: miss += 1; continue
        me = list(zip(*[g.drop_duplicates('pa')[x] for x in ('inn', 'half')]))
        out[gid] = max(c, key=lambda pk: sum(p == q for p, q in zip(me, sig[pk])) - abs(len(me) - len(sig[pk])))
    print('games matched', len(out), 'unmatched', miss, 'twice', len(out) - len(set(out.values()))); return out

if __name__ == '__main__':
    R = retro(sys.argv[1]); S = savant(); m = match(R, S); R['game_pk'] = R.gid.map(m); R.to_pickle('/root/w/r638.pkl')
    # the pitch a wild pitch or passed ball between pitches came on: the last pitch so far in that at bat
    w = R[(R.wp | R.pb) & R.game_pk.notna()].copy(); w['game_pk'] = w.game_pk.astype(int)
    k = S.set_index(['game_pk', 'pa', 'pitch_number'])
    j = w.join(k[['balls', 'strikes', 'events', 'on_1b', 'on_2b', 'on_3b', 'description']], on=['game_pk', 'pa', 'n'])
    mid = j[~j.term]; ok = mid.description.notna()
    occ = mid.on_1b.notna() * 1 + mid.on_2b.notna() * 2 + mid.on_3b.notna() * 4
    # Retrosheet's count on a play is the count of that pitch, before it (read off joined rows)
    agree = ok & (mid.cnt == (mid.balls.fillna(0).astype(int).astype(str) + mid.strikes.fillna(0).astype(int).astype(str))) & (occ == mid.occ)
    print('mid at bat WP/PB %d, pitch found %d, count and bases agree %d; pitch descriptions' % (len(mid), ok.sum(), agree.sum()), mid.description[agree].value_counts().to_dict())
    S['on'] = S.on_1b.notna() | S.on_2b.notna() | S.on_3b.notna()
    P = S[S.on & S.events.isna() & S.description.isin(['ball', 'blocked_ball', 'called_strike', 'swinging_strike', 'swinging_strike_blocked', 'foul_tip', 'pitchout', 'missed_bunt', 'automatic_ball', 'automatic_strike'])].copy()
    hit = mid[agree].drop_duplicates(['game_pk', 'pa', 'n'])
    P = P.join(hit.set_index(['game_pk', 'pa', 'n'])[['wp', 'pb']], on=['game_pk', 'pa', 'pitch_number'])
    P[['wp', 'pb']] = P[['wp', 'pb']].fillna(False).astype(bool)
    P.to_pickle('/root/w/m638.pkl')
    # third strikes with first open or two out, for k3
    K = S[S.events.fillna('').str.startswith('strikeout') & (S.on_1b.isna() | (S.outs_when_up == 2))]
    K.to_pickle('/root/w/k638.pkl'); print('rule pitches', len(P), 'third strikes eligible', len(K))
