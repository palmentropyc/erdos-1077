"""Check 1: runs the procedure of covers.py on graphs of several kinds and tests every statement of the proof of Theorem 1, and the conclusion from the list of edges alone."""
import sys, time, math, random, itertools
from covers import *
bad = 0; t0 = time.time(); rng = random.Random(1077)
def need(c, s):
    global bad
    print(('ok   ' if c else 'FAIL ')+s, flush=True); bad += not c

def verify(n, edges, H, alpha, K):
    """conclusion of Theorem 1 with D = 8K; H is a list of edges"""
    E = set(map(frozenset, edges)); S = set(map(frozenset, H)); deg = {}
    if not H or len(S) != len(H) or not S <= E: return 'not a subgraph'
    for a, b in H: deg[a] = deg.get(a, 0)+1; deg[b] = deg.get(b, 0)+1
    if max(deg.values()) > 8*K*min(deg.values()): return 'not balanced'
    if len(deg) < min(8*K*n**alpha/256, n**((1+alpha)/2)/8): return 'too few vertices'
    if len(H) < (1-2**-alpha)/128*len(deg)**(1+alpha): return 'too few edges'
    return 'accepted'

def steps_ok(n, alpha, cut, A0, B0, K, cov, shrunk, d=None):
    """(a), (b), (c) of the proof and the lower bound for |A_i|; with d given, d takes the place of n^alpha/4 and only |B_i| >= d-i+1 is tested for the sizes"""
    used = {a: set() for a in A0}; pa, pb = set(A0), set(B0); first = True
    for i, ((A, B, R), sh) in enumerate(zip(cov, shrunk), 1):
        if not (A <= pa and B <= pb and A): return f'nested {i}'
        if set(R) != A: return f'(a) {i}'
        cnt = {}
        for a, b in R.items():
            if b not in cut[a] or b in used[a] or b not in B: return f'edge {i}'
            used[a].add(b); cnt[b] = cnt.get(b, 0)+1
        if max(cnt.values()) > K: return f'capacity {i}'
        first = first and not sh
        if not first and len(A) != K*len(B): return f'(b) {i}'
        if first and len(B) > len(A): return f'(b0) {i}'
        if any(len((cut[a] & B)-used[a]) < (n**alpha/4 if d is None else d)-i for a in A): return f'(c) {i}'
        if d is not None and (len(B) < d-i+1 or len(B) > len(A) or not first and not sh): return f'size of B or order of the cases {i}'
        if d is None and len(A) < min(n**((1+alpha)/2)/2, K*n**alpha/8): return f'size {i}'
        pa, pb = A, B
    return 'ok'

def edges_needed(n, al): return math.ceil(n**(1+al))
def clique(vs): return list(itertools.combinations(vs, 2))
def bip(a, n): return [(i, j) for i in range(a) for j in range(a, n)]
def random_graph(n, m):
    E = set()
    while len(E) < m:
        a, b = rng.randrange(n), rng.randrange(n)
        if a != b: E.add((min(a, b), max(a, b)))
    return list(E)
def graphs(n, al):
    m = edges_needed(n, al); a = math.ceil(2*n**al)
    if a <= n//2: yield 'K_(a,n-a)', bip(a, n)
    N = math.ceil(2*n**((1+al)/2))
    if N <= n: yield 'clique', clique(range(N))
    yield 'random', random_graph(n, m)
    # cliques of sizes c, 2c, 4c, ... with equal numbers of edges
    c = math.ceil(2*n**al)+2; E = []; pos = 0; sz = c
    while pos+c <= n:
        if pos+sz > n: sz = c
        E += clique(range(pos, pos+sz)); pos += sz; sz *= 2
    if len(E) >= m: yield 'cliques of different sizes', E
    # random bipartite levels: the vertices of A choose neighbours in classes of sizes 1/2, 1/4, ... of the other half
    h = n//2; E = set(); pos = h; b = h//2; k = 0; lv = []
    while b >= 4*n**al: lv.append((pos, b)); pos += b; b //= 2
    for v in range(h):
        for p, b in lv:
            for u in rng.sample(range(p, p+b), min(b, math.ceil(2.2*n**al/len(lv)))): E.add((v, u))
    if lv and len(E) >= m: yield 'levels', list(E)
    # power law
    E = set(); tr = 0
    while len(E) < m and tr < 60*m:
        a, b = int(n*rng.random()**2.2), int(n*rng.random()**2.2); tr += 1
        if a != b: E.add((min(a, b), max(a, b)))
    if len(E) >= m: yield 'power law', list(E)

runs = 0; probs = []; sh = 0; kinds = {}; ratio = 9e9; Hs = []
for n, al in ((60, .5), (150, .4), (150, .6), (400, .5), (400, .65), (900, .55), (1500, .6)):
    for name, E in graphs(n, al):
        if len(E) < n**(1+al): probs.append((name, n, 'edges')); continue
        cut, A, B = bipartite_part(n, E, n**al/2)
        if min(len(x) for x in cut.values()) < n**al/4 or sum(len(cut[a]) for a in A) < n**(1+al)/4: probs.append((name, n, al, 'step 0'))
        for K in (1, 2, 3, 8, 30):
            t = math.ceil(n**al/8); cov, shr = nested_covers(cut, A, B, K, t); r = steps_ok(n, al, cut, A, B, K, cov, shr); idx = window(cov, n, al)
            H, s = subgraph(cov, idx); v = verify(n, E, H, al, K); runs += 1; sh += any(shr); kinds[name] = kinds.get(name, 0)+1
            if idx != list(range(idx[0], idx[0]+len(idx))) or s < (1-2**-al)/8*len(cov[idx[0]][0])**al: r = 'window'
            if r != 'ok' or v != 'accepted': probs.append((name, n, al, K, r, v))
            deg = {x for e in H for x in e}; ratio = min(ratio, len(deg)/min(K*n**al, n**((1+al)/2)))
need(not probs, f'procedure of Theorem 1: {runs} runs, {sh} of them with a tight set; kinds {kinds}; smallest |H|/min(K n^a, n^((1+a)/2)) = {ratio:.2f}'+(f'; problems {probs[:3]}' if probs else ''))

# --- step 1 on graphs in which a tight set appears only after steps without one: X has a few edges to a large class, and these are used up first
def late(K, c, extra, m, rng):
    X = range(K*c+extra); C = range(10**6, 10**6+c); M = range(2*10**6, 2*10**6+m); cut = {x: set(C) for x in X}
    for j in range(extra*rng.randint(1, 3)): cut[X[j % len(X)]].add(M[j % m])
    for y in range(10**5, 10**5+m*K-rng.randint(5, 25)): cut[y] = set(rng.sample(M, c+4))
    return cut, set(cut), set(C) | set(M)
pat = {}; probs = []
for _ in range(200):
    K = rng.choice((2, 3, 4)); c = rng.randint(8, 14); cut, A, B = late(K, c, rng.randint(1, min(3, K-1)*2), 40, rng); d = min(map(len, cut.values())); cov, shr = nested_covers(cut, A, B, K, c-2)
    r = steps_ok(0, 0, cut, A, B, K, cov, shr, d); j = shr.index(True) if True in shr else -1; pat[j] = pat.get(j, 0)+1
    if r != 'ok': probs.append((K, c, r))
need(not probs and sum(v for j, v in pat.items() if j > 0) > 50, f'step 1 on 200 graphs: number of steps before the first tight set (-1: none appears) {dict(sorted(pat.items()))}'+(f'; problems {probs[:3]}' if probs else ''))
need(steps_ok(0, 0, cut, A, B, K, cov, shr, d+2) != 'ok', 'control: with a larger minimum degree than the graph has, the same test fails')

# --- minimal tight sets against all subsets, small graphs
cnt = 0; ok = True; none = 0
for _ in range(3000):
    na, nbn, K = rng.randint(1, 8), rng.randint(1, 5), rng.randint(1, 3); nb = {a: set(rng.sample(range(nbn), rng.randint(1, min(nbn, 3)))) for a in range(na)}
    tight = [set(X) for r in range(1, na+1) for X in itertools.combinations(range(na), r) if len(X) >= K*len(set().union(*(nb[a] for a in X)))]
    X = minimal_tight(nb, set(range(na)), K); cnt += 1; none += X is None
    ok = ok and ((X is None) == (not tight)) and (X is None or (X in tight and not any(Y < X for Y in tight) and len(X) == K*len(set().union(*(nb[a] for a in X)))))
    if X is not None: to, use, left = star_matching({a: nb[a] for a in X}, X, K); ok = ok and not left
need(ok and none > 100 and cnt-none > 100, f'minimal tight sets: equality |X| = K|N(X)| and a complete star cover, against all subsets, {cnt} small graphs ({none} without tight set)')

# --- controls
n, al = 400, .5; E = bip(40, n); cut, A, B = bipartite_part(n, E, n**al/2); cov, shr = nested_covers(cut, A, B, 2, 3); H, s = subgraph(cov, window(cov, n, al))
M = [(2*i, 2*i+1) for i in range(500)]
c = [verify(n, E, H+[(0, 1)], al, 2), verify(n, E, E[:360], al, 2), verify(1500, bip(300, 1500), [(0, 300)], .6, 30), verify(2000, M, M, .9, 1)]
need(c == ['not a subgraph', 'not balanced', 'too few vertices', 'too few edges'], f'control: wrong outputs are rejected: {c}')
A2, B2, R2 = cov[1]; broken = [cov[0], (A2, B2, {a: cov[0][2].get(a, b) for a, b in R2.items()}), cov[2]]
need(steps_ok(n, al, cut, A, B, 2, broken, shr) != 'ok' and steps_ok(n, al, cut, A, B, 1, cov, shr) != 'ok', 'control: a repeated cover and a wrong capacity are rejected')
print('SOME CHECK FAILED' if bad else 'check_covers: all ok', '(%.0f s)' % (time.time()-t0)); sys.exit(1 if bad else 0)
