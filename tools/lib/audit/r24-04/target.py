# MLB's table for gate 1: each cell on 454's own seasons (front.json's choice_ratio: six where starred, else 2024-26). [type][side x 12 + count]
import json, os, numpy as np
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); T = ['FF','SI','FC','SL','ST','CU','CH','FS']
_r = json.load(open(f'{A}/r24-02/out/part4.json'))['ratio']; _s = json.load(open(f'{A}/r24-02/out/front.json'))['choice_ratio']
CELLS = [f'{s}|{b}-{k}' for s in ('same','opp') for b in range(4) for k in range(3)]
MLB = np.array([[np.exp(_r[f'{t}|{c}'][_s[f'{t}|{c}']['seasons']]['logratio']['est']) for c in CELLS] for t in T])
_card = json.load(open(f'{A}/rule/mlb-card.json'))['seasons']; Y = ['2024','2025','2026']
USE = {k: np.array([np.mean([_card[y][f'{t}|{k}']['usage'] for y in Y]) for t in T]) for k in ('same','opp','SP','RP')}
OPP = 0.563   # MLB's share of pitches to a batter of the other side, 2024-26 (state.md 459)
def move(O, E):
    """choicefit.py's measure: the share of pitches off the table, %, misses both ways summed. O, E: (..., 8, 24)."""
    return 100 * np.abs(O - MLB * E).sum(axis=(-1, -2)) / O.sum(axis=(-1, -2))
