# Step 4b16: the worth of a ball in play by exit speed (3 mph) and launch (5 degrees), MLB 2024 to 2026, wOBA; one table for both sides.
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib16 import *
d = pd.concat([pd.read_parquet(f'{T}/mlb{y}.parquet', columns=['inplay', 'launch_speed', 'launch_angle', 'woba_value', 'woba_denom']) for y in (2024, 2025, 2026)]); d = d[(d.inplay == 1) & d.launch_speed.notna() & d.launch_angle.notna() & (d.woba_denom == 1)]
a = np.clip(((d.launch_speed - 30) / 3).astype(int), 0, 29).values; b = np.clip(((d.launch_angle + 90) / 5).astype(int), 0, 35).values
S = np.zeros((30, 36)); N = S.copy(); np.add.at(S, (a, b), d.woba_value.fillna(0).values); np.add.at(N, (a, b), 1); m = S.sum() / N.sum(); L = (S.sum(0) + 20 * m) / (N.sum(0) + 20)
np.save(T + '/worth.npy', (S + 8 * L) / (N + 8)); print('balls', int(N.sum()), 'mean', round(m, 3))
