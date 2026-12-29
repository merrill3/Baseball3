# 7b2u3: our seasons 667 to 670 on the arm `when`, in 658's shape: /root/w/O.pkl.   python3 -I -W ignore ours661.py
import sys,os,pickle; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../r24-07b2u2')
import lib659 as L
if __name__=='__main__':
    o=L.ours('/root/w/r661','when',(667,668,669,670)); pickle.dump(o,open('/root/w/O.pkl','wb')); print('pitches with a man on',len(o['P']),'chances',o['C'].groupby('base').size().to_dict(),'tries',o['T'].groupby(['base','code']).size().to_dict())
