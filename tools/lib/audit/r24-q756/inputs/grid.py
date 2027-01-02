# where is the grid's origin? Counts of tracked infield plays by the cell of the place the ball could be had (ix, iy), near both foul lines.
import pandas as pd,numpy as np
a=pd.read_pickle('/root/w/v756in/oaa_mine.pkl'); a=a[a.pos.between(3,6)]
t=a.groupby(['iy','ix']).size().unstack(fill_value=0)
pd.set_option('display.width',300); pd.set_option('display.max_columns',40)
print('INTERCEPT cells, infielders (rows iy label, columns ix label), counts'); print(t.loc[[y for y in t.index if y<=142],[x for x in t.columns if -130<=x<=130]].to_string())
s=a.groupby(['sy','sx']).size().unstack(fill_value=0)
print('\nSTART cells, infielders, counts'); print(s.loc[[y for y in s.index if y<=172],[x for x in s.columns if -130<=x<=130]].to_string())
for p in (3,5):
    s=a[a.pos==p].groupby(['sy','sx']).size().unstack(fill_value=0); print('\nSTART cells, pos',p); print(s.to_string())
