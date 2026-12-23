# Where the hips sit between the feet through a swing, before and after a change: python balance.py  (needs the old motion.py saved as motion_before.py)
import sys,importlib,numpy as np
for m in('motion_before','motion'):
    M=importlib.import_module(m); print(m)
    for T in(-.45,-.15,-.05,0,.05,.1,.2,.4,.75):
        J=M.swing(T); b=J['footB'][0][1]; f=J['footF'][0][1]; print(f"{T*1000:5.0f} hips forward {J['pc'][1]:5.1f} between the feet {100*(J['pc'][1]-b)/(f-b):3.0f}% head {J['head'][1]:5.1f} front knee {M.BEND(J,'F'):.0f} back knee {M.BEND(J,'B'):.0f} back foot {b:.1f}")
