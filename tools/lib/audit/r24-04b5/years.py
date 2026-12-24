# MLB's season lines by year, and what is left without plays the game lacks: intentional walks and sacrifice bunts (always out), other bunts, and substitutes' at-bats (a batter who is at least his club's tenth of the game: pinch hitters and a few late replacements).   python3 -I years.py RAW_DIR
import sys, glob, numpy as np, pandas as pd
from concurrent.futures import ProcessPoolExecutor
def year(y):
    d = pd.concat([pd.read_csv(f, sep='\t', usecols=['game_pk', 'at_bat_number', 'pitch_number', 'inning_topbot', 'batter', 'events', 'bunt', 'balls', 'strikes', 'description'], low_memory=False) for f in sorted(glob.glob(f'{sys.argv[1]}/pitches-{y}-*.tsv.gz'))]).sort_values(['game_pk', 'at_bat_number', 'pitch_number'], kind='stable')
    k = ['game_pk', 'inning_topbot', 'batter']; a = d.drop_duplicates(['game_pk', 'at_bat_number'], keep='last'); f = a.drop_duplicates(k)[k].copy(); f['sub'] = f.groupby(k[:2]).cumcount() >= 9; d = d.merge(f, how='left', on=k); a = d.drop_duplicates(['game_pk', 'at_bat_number'], keep='last')
    e = np.array(a.events.fillna('').astype(str).tolist(), 'U32'); ok = ~np.isin(e, ['', 'truncated_pa', 'intent_walk', 'sac_bunt', 'sac_bunt_double_play', 'catcher_interf']); bunt = a.bunt.fillna(0).values == 1; sub = a['sub'].values.astype(bool); team = 2 * a.game_pk.nunique(); o = [f'{y}']
    p = d[(d.balls == 0) & (d.strikes == 0) & (d.bunt.fillna(0) != 1) & ~d.description.isin(['automatic_ball', 'automatic_strike', 'pitchout', 'intent_ball'])]; ps = p['sub'].values.astype(bool); ball = p.description.isin(['ball', 'blocked_ball', 'hit_by_pitch']).values; sw = p.description.isin(['swinging_strike', 'swinging_strike_blocked', 'foul_tip', 'foul', 'hit_into_play']).values
    last = a.description.values == 'called_strike'
    for n, m, q in (('as counted', ok, ps < 2), ('no bunts', ok & ~bunt, ps < 2), ('no substitutes either', ok & ~bunt & ~sub, ~ps)):
        x = e[m]; N = len(x); K = np.char.startswith(x, 'strikeout'); c = lambda *v: int(np.isin(x, v).sum()); h = c('single', 'double', 'triple'); o.append(f"   {n:22s}{N:7d}  K {100 * K.mean():5.2f}  BB {100 * c('walk') / N:4.2f}  HBP {100 * c('hit_by_pitch') / N:4.2f}  HR a batter {100 * c('home_run') / N:5.3f} %  BABIP {h / (N - K.sum() - c('home_run', 'walk', 'hit_by_pitch')):.4f}  first-pitch strikes {100 * (1 - ball[q].mean()):.2f}  first-pitch swings {100 * sw[q].mean():.2f}  strikeouts looking {100 * last[m][K].mean():.1f} %")
    return '\n'.join(o)
if __name__ == '__main__':
    with ProcessPoolExecutor(2) as P: print('\n'.join(P.map(year, range(2021, 2027))))
