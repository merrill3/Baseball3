# 7b2g1j: arm angle and exit speed by pitch, out of MLB's files into scratch.   python3 -I arm.py OUT.pkl FILES..
import sys,pandas as pd
c=['game_pk','at_bat_number','pitch_number','arm_angle','release_pos_z','p_throws','description']
d=pd.concat([pd.read_csv(f,sep='\t',usecols=c) for f in sys.argv[2:]]); d.to_pickle(sys.argv[1]); print(len(d),d.arm_angle.notna().mean().round(3)); print(d.groupby('p_throws').arm_angle.describe().round(1)); print(d.description.value_counts().head(14))
