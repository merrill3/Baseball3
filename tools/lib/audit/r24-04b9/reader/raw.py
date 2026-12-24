# My own reading of MLB's raw pitches: one row a pitch with every plain fact the count needs, nothing thrown out here, so each population can be tried.   PYTHONPATH=SITE python3 raw.py CACHES_DIR OUT.npz
import sys, glob, gzip, numpy as np, pandas as pd
from concurrent.futures import ProcessPoolExecutor
TY = dict(FF=0, SI=1, FC=2, SL=3, ST=4, CU=5, KC=5, CS=5, SV=5, CH=6, FS=7, FO=7)
U = 'game_pk game_date at_bat_number pitch_number batter pitcher stand p_throws balls strikes pitch_type plate_x plate_z sz_top sz_bot description events release_speed pfx_x pfx_z bunt'.split()
def one(f): return pd.read_csv(gzip.open(f), sep='\t', low_memory=False, usecols=U)
if __name__ == '__main__':
    with ProcessPoolExecutor(3) as p: d = pd.concat(p.map(one, sorted(glob.glob(sys.argv[1] + '/*/pitches-*.gz'))), ignore_index=True)
    d['y'] = d.game_date.str[:4].astype(int); d = d.sort_values(['game_pk', 'at_bat_number', 'pitch_number']).reset_index(drop=True)
    g = d.groupby(['y', 'batter']); D = pd.Categorical(d.description.fillna('')); E = pd.Categorical(d.events.fillna(''))
    np.savez(sys.argv[2], y=d.y.values.astype('i2'), gm=d.game_pk.values.astype('i8'), ab=d.at_bat_number.values.astype('i2'), bid=d.batter.values.astype('i8'), pid=d.pitcher.values.astype('i8'), b=d.balls.values.astype('i1'), s=d.strikes.values.astype('i1'), t=d.pitch_type.map(TY).fillna(9).values.astype('u1'), px=d.plate_x.values.astype('f4'), z=d.plate_z.values.astype('f4'), top=g.sz_top.transform('median').values.astype('f4'), bot=g.sz_bot.transform('median').values.astype('f4'), v=d.release_speed.values.astype('f4'), hx=d.pfx_x.values.astype('f4'), iz=d.pfx_z.values.astype('f4'), sl=(d.stand == 'L').values, tl=(d.p_throws == 'L').values, bunt=d.bunt.fillna(0).values != 0, d=D.codes.astype('i1'), dn=np.array(list(D.categories), 'U40'), e=E.codes.astype('i1'), en=np.array(list(E.categories), 'U40'))
    print(len(d)); print(d.description.value_counts().to_string()); print(d.events.value_counts().to_string())
