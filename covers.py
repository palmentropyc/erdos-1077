"""The procedure in the proof of Theorem 1 of PROOF.md: nested star covers R_1, R_2, ..., the long window, the subgraph H.  Standard library only."""
import math

def bipartite_part(n, edges, d0):
    """delete vertices of degree < d0 successively, then a cut in which every vertex has at least half of its neighbours on the other side; returns adjacency (dict of sets) and the two classes, |A| >= |B|"""
    adj = {v: set() for v in range(n)}
    for a, b in edges: adj[a].add(b); adj[b].add(a)
    st = [v for v in adj if len(adj[v]) < d0]
    while st:
        v = st.pop()
        if v not in adj: continue
        for u in adj.pop(v):
            adj[u].discard(v)
            if len(adj[u]) < d0: st.append(u)
    side = {v: i % 2 for i, v in enumerate(adj)}; todo = list(adj)
    while todo:
        v = todo.pop(); same = [u for u in adj[v] if side[u] == side[v]]
        if 2*len(same) > len(adj[v]): side[v] ^= 1; todo += [u for u in adj[v] if side[u] == side[v]]; todo.append(v)
    cut = {v: {u for u in adj[v] if side[u] != side[v]} for v in adj}; X = [{v for v in adj if side[v] == s} for s in (0, 1)]
    if len(X[0]) < len(X[1]): X.reverse()
    return cut, X[0], X[1]

def star_matching(nb, A, K):
    """maximal assignment a -> neighbour with every b used at most K times (augmenting paths); returns assignment, users of b, list of a that cannot be assigned"""
    to = {}; use = {}; free = []
    for a in A:
        for b in nb[a]:
            if len(use.get(b, ())) < K: to[a] = b; use.setdefault(b, set()).add(a); break
        else: free.append(a)
    left = []
    for a in free:
        prev = {}; q = [a]; seen = {a}; end = None
        while q and end is None:
            x = q.pop()
            for b in nb[x]:
                if b in prev: continue
                prev[b] = x
                if len(use.get(b, ())) < K: end = b; break
                for y in use[b]:
                    if y not in seen: seen.add(y); q.append(y)
        if end is None: left.append(a); continue
        while True:
            x = prev[end]; old = to.get(x); to[x] = end; use.setdefault(end, set()).add(x)
            if old is None: break
            use[old].discard(x); end = old
    return to, use, left

def reach(a, nb, use, K):
    """vertices of A reached from a by alternating paths; None if a vertex b with free capacity is reached"""
    seen = {a}; q = [a]; bs = set()
    while q:
        x = q.pop()
        for b in nb[x]:
            if b in bs: continue
            bs.add(b)
            if len(use.get(b, ())) < K: return None
            for y in use[b]:
                if y not in seen: seen.add(y); q.append(y)
    return seen

def minimal_tight(nb, A, K):
    """a minimal non-empty X in A with |X| >= K |N(X)|, or None"""
    to, use, left = star_matching(nb, A, K)
    if left:
        # the set reached from an unassigned a has K|N| + 1 vertices; without a it is tight and completely assigned
        a = left[0]; seen = {a}; q = [a]; bs = set()
        while q:
            x = q.pop()
            for b in nb[x]:
                if b not in bs:
                    bs.add(b)
                    for y in use[b]:
                        if y not in seen: seen.add(y); q.append(y)
        X = seen-{a}; to, use, left = star_matching(nb, X, K); Y = reach(next(iter(X)), nb, use, K)
    else:
        Y = None; bad = set()
        for a in A:
            if a in bad: continue
            Y = reach(a, nb, use, K)
            if Y is not None: break
            bad.add(a)
        if Y is None: return None
    while True:                                            # go to a smaller reachable set until all vertices reach each other
        y = next(iter(Y)); R = reach(y, nb, use, K); back = {y}; ch = True; rn = {}
        for x in R:
            for b in nb[x]:
                for z in use[b]: rn.setdefault(z, set()).add(x)
        q = [y]
        while q:
            z = q.pop()
            for x in rn.get(z, ()):
                if x not in back: back.add(x); q.append(x)
        if back >= R: return R
        Y = {next(iter(R-back))}

def nested_covers(cut, A, B, K, t):
    """lists of (A_i, B_i, R_i) for i = 1..t; R_i is a dict a -> b"""
    nb = {a: set(cut[a]) for a in A}; out = []; A = set(A); B = set(B); shrunk = []
    for i in range(t):
        X = minimal_tight(nb, A, K)
        if X is not None: A = set(X); B = set().union(*(nb[a] for a in A)); nb = {a: nb[a] for a in A}
        to, use, left = star_matching(nb, A, K)
        if left: raise ValueError('no cover')
        out.append((A, B, to)); shrunk.append(X is not None); nb = {a: nb[a]-{to[a]} for a in A}
    return out, shrunk

def window(cov, n, alpha, scale=1.0):
    """longest window relative to (n/2^j)^alpha; returns the indices"""
    I = {}
    for i, (A, B, R) in enumerate(cov): I.setdefault(int(math.floor(math.log2(n/len(A))+1e-12)), []).append(i)
    j = max(I, key=lambda j: len(I[j])/(n*2.0**-j)**alpha); return I[j]

def subgraph(cov, idx):
    """union of the covers in the window, then successive deletion of vertices of degree < s/8"""
    s = len(idx); adj = {}
    for i in idx:
        for a, b in cov[i][2].items(): adj.setdefault(('a', a), set()).add(('b', b)); adj.setdefault(('b', b), set()).add(('a', a))
    st = [v for v in adj if 8*len(adj[v]) < s]
    while st:
        v = st.pop()
        if v not in adj: continue
        for u in adj.pop(v):
            adj[u].discard(v)
            if 8*len(adj[u]) < s: st.append(u)
    return [(v[1], u[1]) for v in adj if v[0] == 'a' for u in adj[v]], s
