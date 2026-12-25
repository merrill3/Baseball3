# Shared by 4b21's build: MLB's swings and w2's loose swings with each pitch's nearness to the eight types, as lever21b.py reads it.   SCR=..; needs r24-04b21 and r24-04b12 on the path (added here)
import os, sys, json, numpy as np; HN = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HN + '/../r24-04b21', HN + '/../r24-04b12', HN + '/../r24-04b9']
TAU = .8; KEYS = ['mid', 'slope', 'up', 'low', 'inside', 'outside', 'off', 'reach', 'core', 'lift', 'loss']
def centers(d):                                                        # each type's own average: mph under the pitcher's fastball, rise, side to the arm; and the spread inside a type, pooled
    X = np.column_stack([d['dvaa'], d['spd'] * 0 + d['ivb'], d['vaa']]); t = d['t']; C = np.array([X[t == i].mean(0) for i in range(8)]); s = np.sqrt(np.mean([X[t == i].var(0) for i in range(8)], 0)); return C.round(3), s.round(3)
def nearness(d, C, s, tau=TAU): X = np.column_stack([d['dvaa'], d['ivb'], d['vaa']]); D = (((X[:, None] - C[None]) / s) ** 2).sum(2) / (2 * tau * tau); W = np.exp(D.min(1)[:, None] - D); return W / W.sum(1)[:, None]
