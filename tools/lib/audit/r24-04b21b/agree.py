# Two verdict files line by line: how many of the 490 lines get the same verdict, and how far apart they stand in shares of half a band.   python3 agree.py A.txt B.txt [all]
import re, sys
def rd(f):
    o = {}
    for l in open(f):
        m = re.match(r'(.+?) \| (\S+) \| head (\S+) \| \[(\S*), (\S*)\] \| (.*)$', l.strip())
        if m and 'read only' not in m[6]: o[m[1]] = (float(m[2]), float(m[4]) if m[4] else None, float(m[5]) if m[5] else None, 'MISS' in m[6])
    return o
def over(v): x, lo, hi, _ = v; w = (hi - lo) / 2 if lo is not None and hi is not None else abs(hi if hi is not None else lo) or 1; return max((lo - x) / w if lo is not None else -9, (x - hi) / w if hi is not None else -9)   # above 0: out
if __name__ == '__main__':
    A, B = rd(sys.argv[1]), rd(sys.argv[2]); K = [k for k in A if k in B]; s = sum(A[k][3] == B[k][3] for k in K); print('%d lines, same verdict %d (%.1f %%); out %d and %d, both %d' % (len(K), s, 100 * s / len(K), sum(A[k][3] for k in K), sum(B[k][3] for k in K), sum(A[k][3] and B[k][3] for k in K)))
    print('%-28s %8s %8s   %-18s' % ('line', 'first', 'second', 'band')); [print('%-28s %8.2f %8.2f   [%s, %s] %s' % (k, A[k][0], B[k][0], A[k][1], A[k][2], ('out > in' if A[k][3] and not B[k][3] else 'in > OUT' if B[k][3] and not A[k][3] else 'OUT both' if A[k][3] else ''))) for k in K if A[k][3] or B[k][3]]
    n = [(over(B[k]), k) for k in K]; print('inside but within .15 of half a band, second: ' + ', '.join('%s (%.2f)' % (k, -o) for o, k in sorted(n, reverse=True) if -.15 < o <= 0))
