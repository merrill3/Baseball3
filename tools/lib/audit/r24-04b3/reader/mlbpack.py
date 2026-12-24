# The reader's own pack of MLB's raw pitches: every hash checked against the manifests, one .npz a season.   python3 -I mlbpack.py RAW_DIR,RAW_DIR OUT_DIR
import sys, os, glob, json, gzip, io, hashlib, numpy as np, pandas as pd
from concurrent.futures import ProcessPoolExecutor
TYPES = {'FF':0,'SI':1,'FC':2,'SL':3,'ST':4,'CU':5,'KC':5,'CS':5,'SV':5,'CH':6,'FS':7,'FO':7}
# what happened: 0 ball 1 called strike 2 swing and miss 3 foul tip held 4 foul 5 in play 6 hit by pitch 7 anything a CPU can't do (automatic, pitchout, bunt)
WHAT = {'ball':0,'blocked_ball':0,'called_strike':1,'swinging_strike':2,'swinging_strike_blocked':2,'foul_tip':3,'foul':4,'hit_into_play':5,'hit_by_pitch':6}
WOBA = {'walk':.7,'hit_by_pitch':.7,'single':.9,'double':1.25,'triple':1.6,'home_run':2.}
COL = 'game_pk at_bat_number pitch_number inning batter pitcher stand p_throws balls strikes pitch_type plate_x plate_z sz_top sz_bot description events launch_speed launch_angle bat_speed bunt'.split()
def month(j):
    f, want = j; raw = open(f, 'rb').read(); assert hashlib.sha256(raw).hexdigest() == want, f
    d = pd.read_csv(io.BytesIO(gzip.decompress(raw)), sep='\t', usecols=COL, low_memory=False)
    if not len(d): return None
    d = d.sort_values(['game_pk','at_bat_number','pitch_number'], kind='stable').reset_index(drop=True); g = d.groupby(['game_pk','at_bat_number'], sort=False); d['ev'] = g['events'].transform('last').fillna(''); last = ~d.duplicated(['game_pk','at_bat_number'], keep='last')
    o = d.description.map(WHAT).fillna(7).astype('u1').values.copy(); auto = d.description.isin(['automatic_ball','automatic_strike']).values; o[(d.bunt.fillna(0) == 1).values & (o != 6)] = 7
    n = lambda c, t='f4': pd.to_numeric(d[c], errors='coerce').values.astype(t)
    ev = np.array(d.ev.tolist(), 'U32')
    return dict(gm=n('game_pk','i4'), pa=d.game_pk.values * 1000 + d.at_bat_number.values, inn=n('inning','u1'), bid=n('batter','i4'), pid=n('pitcher','i4'), L=(d.stand == 'L').values, TL=(d.p_throws == 'L').values, b=n('balls','u1'), s=n('strikes','u1'), t=d.pitch_type.map(TYPES).fillna(9).astype('u1').values,
        px=n('plate_x'), pz=n('plate_z'), top=n('sz_top'), bot=n('sz_bot'), o=o, auto=auto, last=last.values, ev=n('launch_speed'), la=n('launch_angle'), bat=n('bat_speed'), w=np.array([WOBA.get(x, 0) for x in ev], 'f4'),
        end=np.select([ev == 'walk', np.char.startswith(ev, 'strikeout'), ev == 'hit_by_pitch', ev == 'intent_walk', np.isin(ev, ['', 'truncated_pa', 'sac_bunt', 'sac_bunt_double_play', 'catcher_interf'])], [1, 2, 3, 4, 5], 0).astype('u1'))
if __name__ == '__main__':
    J = {}
    for r in sys.argv[1].split(','):
        for f in glob.glob(r + '/manifest-sc*.json'):
            for k, m in json.load(open(f))['months'].items(): J.setdefault(int(k[:4]), []).append((f'{r}/{m["file"]}', m['sha256']))
    os.makedirs(sys.argv[2], exist_ok=True)
    with ProcessPoolExecutor(3) as p:
        for y in sorted(J):
            X = [x for x in p.map(month, sorted(J[y])) if x]; A = {k: np.concatenate([x[k] for x in X]) for k in X[0]}; np.savez(f'{sys.argv[2]}/{y}.npz', **A); e = A['last'] & (A['end'] < 4)
            z = A['end'][e]; print(y, len(J[y]), 'files, hashes right', len(A['o']), 'pitches', e.sum(), 'batters: walks %.2f strikeouts %.2f hit %.2f; automatic calls %d' % (100 * (z == 1).mean(), 100 * (z == 2).mean(), 100 * (z == 3).mean(), A['auto'].sum()), flush=True)
