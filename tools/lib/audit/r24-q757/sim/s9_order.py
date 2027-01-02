# Why can the draws differ with a fixed seed? The seed fixes which game NUMBERS are drawn; a game's number is its order of first appearance in the files (lib757.py line 26, pd.factorize).
# Counts only: is that order a fixed sort of the game's id, or whatever order the server sent the rows in?
import sys, glob, numpy as np, pandas as pd
tot = dict(files=0, rows=0, games=0, files_games_not_one_block=0, files_first_seen_not_by_date=0, dates_with_ties=0, dates_not_ascending_id=0, dates_not_descending_id=0, dates_checked=0)
first = []
for k in ('bip', 'foul', 'miss'):
    for f in sorted(glob.glob('/root/w/%s/%s-*.csv' % (k, k))):
        d = pd.read_csv(f, low_memory=False, encoding='utf-8-sig', usecols=['game_pk', 'game_date'])
        if k != 'bip':
            continue
        tot['files'] += 1; tot['rows'] += len(d)
        g = d.game_pk.values; ch = np.flatnonzero(np.diff(g) != 0); runs = len(ch) + 1; ng = len(np.unique(g)); tot['games'] += ng
        tot['files_games_not_one_block'] += int(runs != ng)
        fs = d.drop_duplicates('game_pk')
        dt = pd.to_datetime(fs.game_date).values
        tot['files_first_seen_not_by_date'] += int(not (np.all(np.diff(dt.astype('i8')) >= 0) or np.all(np.diff(dt.astype('i8')) <= 0)))
        for _, x in fs.groupby('game_date'):
            if len(x) > 1:
                v = x.game_pk.values; tot['dates_checked'] += 1
                tot['dates_not_ascending_id'] += int(not np.all(np.diff(v) > 0)); tot['dates_not_descending_id'] += int(not np.all(np.diff(v) < 0))
        first.append(fs.game_pk.values)
a = np.concatenate(first)
print(tot)
print('games in order of first appearance over all bip files: ascending by id %s, share of neighbours in ascending order %.3f' % (bool(np.all(np.diff(a) > 0)), (np.diff(a) > 0).mean()))
