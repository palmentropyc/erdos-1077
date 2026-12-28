"""Check 2: Theorem 2 (upper bound) by complete search in small complete bipartite graphs, the edge numbers of the two graphs, the constants in the proof of Theorem 1, and the remark on random graphs."""
import sys, time, math, itertools
bad = 0; t0 = time.time()
def need(c, s):
    global bad
    print(('ok   ' if c else 'FAIL ')+s, flush=True); bad += not c

def largest(a, b, D):
    """largest number of vertices of a D-balanced subgraph with an edge of K_(a,b), over all sets of edges; D = p/q as a pair"""
    p, q = D; best = 0
    for mask in range(1, 1 << (a*b)):
        dx = [0]*a; dy = [0]*b
        for i in range(a):
            r = mask >> (i*b) & ((1 << b)-1); dx[i] = bin(r).count('1')
            for j in range(b): dy[j] += r >> j & 1
        d = [x for x in dx+dy if x]
        if max(d)*q <= p*min(d): best = max(best, len(d))
    return best
res = []; ok = True
for a, b in ((1, 6), (2, 4), (2, 6), (2, 7), (3, 4), (3, 5)):
    for D in ((1, 1), (3, 2), (2, 1), (3, 1), (4, 1)):
        m = largest(a, b, D); bound = min(a+b, a+a*D[0]//D[1]); ok = ok and m <= bound; res.append(m == bound)
need(ok, f'D-balanced subgraphs of K_(a,b) have at most a + min(b, floor(Da)) vertices: complete search for 6 pairs (a,b) and 5 values of D; equality in {sum(res)} of {len(res)} cases')
need(largest(2, 6, (3, 1)) > 2+2*2, 'control: the bound with D = 2 is violated by D = 3')

ok = True; first = {}
for al in (.05, .1, .25, 1/3, .5, .75, .9, .95):
    good = None
    for k in range(4, 400):
        n = 2**k; a = math.ceil(2*n**al); N = math.ceil(2*n**((1+al)/2))
        c = 2*a <= n and a*(n-a) >= n**(1+al)*(1-1e-12) and N <= n and N*(N-1)/2 >= n**(1+al)*(1-1e-12) and a <= 3*n**al and N <= 3*n**((1+al)/2)
        if c and good is None: good = k
        if not c: good = None
    first[round(al, 2)] = good; ok = ok and good is not None and good < 100
need(ok, f'K_(a,n-a) and the clique have at least n^(1+a) edges and the stated sizes from n = 2^k on, k = {first}')

ok = True
for al in [i/50 for i in range(1, 50)]:
    g = (1-2**-al)/8; ok = ok and abs(sum(g*2.0**(-j*al) for j in range(20000))-1/8) < 1e-6            # the short windows cover less than n^a/8 indices
    for a in (10., 1e3, 1e9):
        s = g*a**al                                                                                   # e(H) >= a s/4, |H| <= 2a
        ok = ok and a*s/4 >= (1-2**-al)/128*(2*a)**(1+al)*(1-1e-12)
for D in [8+i/7 for i in range(3000)]: ok = ok and math.floor(D/8) >= D/16
need(ok, 'constants in the proof of Theorem 1: sum over the windows, e(H) >= (1-2^-a)/128 |H|^(1+a), floor(D/8) >= D/16')

# remark: a random graph with (1+d) n^(1+a) expected edges; expected number of sets of m > n^(1-a) vertices with at least eps m^(1+a) edges, by the Chernoff bound
def lnexp(n, al, d, m, eps=1.3):
    mu = (1+d)*n**(al-1)*m*m; x = eps*m**(1+al); r = x/mu
    return m*(1+math.log(n/m))-mu*(r*math.log(r)-r+1)
ok = True
for al, k in ((.1, 400), (.3, 120), (.5, 80), (.7, 120), (.9, 400)):
    n = 2.0**k; ms = [n**(1-al)*2.0**(i/4) for i in range(int(4*al*k)+1)]; ok = ok and max(lnexp(n, al, .1, min(m, n))+math.log(n) for m in ms) < -10
need(ok, 'remark: for epsilon = 1.3 the first moment is less than exp(-10) for m between n^(1-a) and n, for one n for each of a = .1, .3, .5, .7, .9')
need(lnexp(2.0**80, .5, .1, 2.0**80, eps=1.1) > 0, 'control: when epsilon m^(1+a) is the expected number of edges, the first moment is greater than 1')
print('SOME CHECK FAILED' if bad else 'check_bounds: all ok', '(%.0f s)' % (time.time()-t0)); sys.exit(1 if bad else 0)
