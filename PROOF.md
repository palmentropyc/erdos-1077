# Problem 1077: the largest D-balanced subgraph that n^{1+α} edges guarantee, for every D

Graphs are finite and simple. |H| and e(H) are the numbers of vertices and edges of H. A graph with at least one edge is *D-balanced* (D ≥ 1) if its maximum degree is at most D times its minimum degree. So a 1-balanced graph is a regular graph of positive degree, and a D-balanced graph has no isolated vertices.

## 1. What is known, and the results

**Problem 1077** (Erdős and Simonovits 1970): let ε, α > 0 and let D and n be sufficiently large. Must every graph with n vertices and at least n^{1+α} edges contain a D-balanced subgraph with m > n^{1−α} vertices and at least εm^{1+α} edges?

**The answer to the printed question is no.** Two graphs show it, both from comments of December 2025 on the page of the problem at erdosproblems.com (we know them through the wiki of plasma-ai/erdos):

- JunGao: K_{a,n−a} with a of order n^α. Every D-balanced subgraph has at most (D + 1)a vertices. This is less than n^{1−α} if α < 1/2.
- Boris Alexeev: a clique with about n^{(1+α)/2} vertices and isolated vertices. This is less than n^{1−α} if α < 1/3, whatever D is.

**Constant D.** The order n^α was known before. Alon, Krivelevich and Sudakov ("Large nearly regular induced subgraphs", 2008, arXiv 0710.2106, section 4), cited as [AKS], ask for the largest number g(n, m, c) of edges of a c-balanced subgraph that n vertices and m edges guarantee. They use K_{k,n−k} to show g(n, m, c) = O(c(m/n)²), and prove that a graph with average degree d and more edges than vertices has a 5-balanced subgraph with at least d²/2¹² edges [AKS, Theorem 4.1]; they say that the proof for any other constant c > 2 is similar. For d ≥ 2n^α such a subgraph H has |H|²/2 ≥ e(H) ≥ n^{2α}/2¹⁰, so |H| ≥ n^α/23. They do not consider the condition e(H) ≥ c|H|^{1+α} or a lower bound that grows with the balance.

**Lower bounds with the right number of edges.** JunGao's comment proposes n^α as the right number of vertices for D ≥ 6, with both bounds; the site has adopted this. The theorem of Erdős and Simonovits gives n^{α(1−α)/(1+α)} vertices for some D = D(α). Jiang and Longbrake (arXiv 2507.03261, Theorem 1.3), cited as [JL], find a 6-balanced subgraph H with e(H) ≥ ((2^α − 1)/48)|H|^{1+α} and average degree at least of order n^α/log n; so at least of order n^α/log n vertices; according to JunGao's comment their proof gives at least n^α/2 vertices. Chakraborti, Janzer, Methuku and Montgomery (arXiv 2411.11785, Theorem 1.15), cited as [CJMM], find a regular subgraph with e(H) ≥ β|H|^{1+α} and at least n^β vertices, for some β = β(α) > 0 that is not specified.

**What is new here** is the dependence on D when D grows with n: the factor D and the bound n^{(1+α)/2} at which it stops, both together with e(H) ≥ c(α)|H|^{1+α}; and regular subgraphs with this number of edges and with a number of vertices of the full order n^α.

**Theorem 1.** Let 0 < α < 1, let n ≥ 2 and let G be a graph with n vertices and at least n^{1+α} edges.

(a) For every D ≥ 8, G contains a D-balanced subgraph H with

  |H| ≥ min(D·n^α/512, n^{(1+α)/2}/8) and e(H) ≥ ((1 − 2^{−α})/128)·|H|^{1+α}.

(b) There are c > 0 and n₀, depending on α only, such that for n ≥ n₀, G contains a regular subgraph H with |H| ≥ n^α/64 and e(H) ≥ c|H|^{1+α}.

**Theorem 2.** Let 0 < α < 1. There is n₀ depending on α such that for all n ≥ n₀ and D ≥ 1 there is a graph with n vertices and at least n^{1+α} edges in which every D-balanced subgraph has at most 6·min(D·n^α, n^{(1+α)/2}) vertices.

So, for all D ≥ 1 and up to constants that depend on α, the largest number of vertices that can be guaranteed is min(D·n^α, n^{(1+α)/2}); and this many can be had together with e(H) ≥ c|H|^{1+α}, while Theorem 2 holds for subgraphs with any number of edges. For the number of vertices, D = n^{(1−α)/2} is as good as any larger D, up to a constant factor.

**Corollary (the printed question with n^{1−α}, for a small constant ε = ε(α)).** Consider the statement S(α, D): for all large n, every graph with n vertices and at least n^{1+α} edges has a D-balanced subgraph with m > n^{1−α} vertices and at least εm^{1+α} edges. Here D may depend on n.

- For 1/2 < α < 1, S(α, D) is true for every D ≥ 1, already with regular subgraphs. For α = 1/2 it is true for every constant D > 512.
- For 1/3 < α < 1/2 it is true if D ≥ 513·n^{1−2α}, and false if D ≤ n^{1−2α}/7.
- For 0 < α < 1/3 it is false for every D.

*Proof.* Compare n^{1−α} with min(D·n^α, n^{(1+α)/2}); 1 − α < (1 + α)/2 exactly if α > 1/3. For α = 1/2 and D > 512, and for 1/3 < α < 1/2 and D ≥ 513·n^{1−2α}, D·n^α/512 > n^{1−α}. ∎

For α = 1/3, and for α = 1/2 with D ≤ 512, constants decide, and we claim nothing. For 1/2 < α < 1 and D ≥ 6 the first statement already follows from [JL, Theorem 1.3], because n^α/log n is greater than n^{1−α} for large n; with [CJMM, Theorem 1.13] it follows for regular subgraphs too.

**Remark (every ε).** In the printed question ε is an arbitrary positive number. For ε > 1 the answer is no for every α in (0, 1), whatever D is. Take a random graph with edge probability 2(1 + δ)n^{α−1}, where 1 + δ < ε and δ > 0; with high probability it has more than n^{1+α} edges. A set of m vertices spans on average at most (1 + δ)m²n^{α−1} ≤ (1 + δ)m^{1+α} edges. By the Chernoff bound the probability that it spans at least εm^{1+α} edges is at most exp(−c·m^{1+α}) with c = c(ε, δ) > 0. There are at most (en/m)^m such sets, and m^α/log n → ∞ uniformly for m > n^{1−α}. So with high probability no subgraph with m > n^{1−α} vertices has εm^{1+α} edges.

**Method and credit.** The proof of Theorem 1(a) is the argument of Pyber (1985) in the form of [JL]: nested matchings M₁, M₂, … in a graph whose degrees on one side are large, and a long interval of indices in which their sizes do not halve. For K = 1, step 1 below (a minimal set X with |N(X)| ≤ |X|, Hall's theorem, and stopping when half of the degree is used) is in the proofs of [AKS, Theorem 4.1] and [CJMM, Lemma 4.1]. [JL, Lemma 2.5] uses covers by stars ("roofs", from Pyber, Rödl and Szemerédi) with the capacity given by the quotient of the class sizes. For K at most this quotient, Theorem 1(a) is their argument with K in place of the quotient. The change here is to use covers by stars with a capacity K = ⌊D/8⌋ that is chosen in advance, and to let the process stay at the full classes as long as there is no obstruction. This gives the factor D and the bound n^{(1+α)/2}. Part (b) uses [CJMM, Theorem 1.13].

## 2. Proof of Theorem 2

*First graph.* Let a = ⌈2n^α⌉. For large n, a ≤ n/2 and a ≤ 3n^α, and K_{a,n−a} has a(n − a) ≥ 2n^α·n/2 = n^{1+α} edges. Let H be a D-balanced subgraph with minimum degree δ ≥ 1 and maximum degree Δ ≤ Dδ, with x vertices in the class of size a and y in the other one. Then yδ ≤ e(H) ≤ xΔ ≤ xDδ, so y ≤ Dx, and |H| ≤ (D + 1)a ≤ 2D·3n^α.

*Second graph.* Let N = ⌈2n^{(1+α)/2}⌉. For large n, N ≤ n and N ≤ 3n^{(1+α)/2}. A clique with N vertices and n − N isolated vertices has N(N − 1)/2 ≥ N²/4 ≥ n^{1+α} edges, and a D-balanced subgraph has at most N vertices.

For given n and D take the first graph if D·n^α ≤ n^{(1+α)/2} and the second one otherwise. ∎

## 3. Proof of Theorem 1(a)

Let K = ⌊D/8⌋, so K ≥ 1 is an integer, 8K ≤ D and K ≥ D/16.

**Step 0: a bipartite graph with large degrees.** Delete from G, one after the other, vertices of degree less than n^α/2 in the current graph. Fewer than n^{1+α}/2 edges are lost. The remaining graph G′ is not empty, has at least n^{1+α}/2 edges and minimum degree at least n^α/2. Take a partition of V(G′) into two classes with the largest number of edges between them. Every vertex has at least half of its neighbours in the other class. So the bipartite graph G₀ of the edges between the classes has minimum degree at least n^α/4 and at least n^{1+α}/4 edges. Let A₀ and B₀ be the classes, |A₀| ≥ |B₀|. Then |A₀|² ≥ |A₀||B₀| ≥ n^{1+α}/4, so |A₀| ≥ n^{(1+α)/2}/2.

**Step 1: nested covers by stars.** Let t = ⌈n^α/8⌉. We construct non-empty sets A₀ ⊇ A₁ ⊇ … ⊇ A_t, sets B₀ ⊇ B₁ ⊇ … ⊇ B_t and pairwise edge-disjoint subgraphs R₁, …, R_t of G₀ such that for 1 ≤ i ≤ t, with G_i = G₀[A_i ∪ B_i] − R₁ − … − R_i:

(a) R_i lies between A_i and B_i; every vertex of A_i has degree exactly 1 in R_i, every vertex of B_i has degree at most K;

(b) (A_i, B_i) = (A₀, B₀) or |A_i| = K|B_i|;

(c) every vertex of A_i has degree at least n^α/4 − i in G_i.

Suppose that this is done up to i − 1, where 1 ≤ i ≤ t. By (c), or by step 0 if i = 1, every vertex of A_{i−1} has degree at least n^α/4 − (i − 1) in G_{i−1}. As i − 1 ≤ t − 1 < n^α/8, this is positive, so the degree is at least 1. For X ⊆ A_{i−1} let N(X) be the set of neighbours of X in G_{i−1}. Call X *tight* if it is not empty and |X| ≥ K|N(X)|.

*There is a tight set.* Let A_i be a tight set that is minimal under inclusion, and B_i = N(A_i). Then |A_i| = K|B_i|: let v ∈ A_i. If A_i = {v}, then 1 ≥ K|N(v)| ≥ K ≥ 1, so equality holds. Otherwise A_i ∖ {v} is not empty and not tight, so |A_i| − 1 < K|N(A_i ∖ {v})| ≤ K|B_i|, that is |A_i| ≤ K|B_i|. By minimality, |X| ≤ K|N(X)| for every X ⊆ A_i.

*There is no tight set.* Let A_i = A_{i−1} and B_i = B_{i−1}. Then |X| ≤ K|N(X)| for every X ⊆ A_i.

In both cases Hall's theorem, applied after replacing each vertex of B_i by K copies, gives a subgraph R_i of G_{i−1} as in (a). Statement (b) holds by construction. All neighbours of a vertex of A_i in G_{i−1} lie in B_i, and it loses one edge, so (c) holds.

**Sizes.** For all i ≤ t:

  |B_i| ≤ |A_i|, and |A_i| ≥ min(n^{(1+α)/2}/2, K·n^α/8).       (1)

This is clear if (A_i, B_i) = (A₀, B₀). Otherwise |A_i| = K|B_i|, and a vertex of A_i has at least n^α/4 − i neighbours in B_i by edges of G_i and one more by R_i. So |B_i| ≥ n^α/4 − t + 1 ≥ n^α/8.

**Step 2: a long window.** Let γ = (1 − 2^{−α})/8. For j = 0, 1, 2, … let I_j be the set of i ∈ {1, …, t} with n/2^{j+1} < |A_i| ≤ n/2^j. These are disjoint intervals of consecutive integers with union {1, …, t}. If |I_j| < γ(n/2^j)^α for all j with I_j ≠ ∅, then t < γn^α/(1 − 2^{−α}) = n^α/8, a contradiction. So there is j with s := |I_j| ≥ 1 and s ≥ γ(n/2^j)^α. Let h be the smallest element of I_j and a = |A_h|. Then s ≥ γa^α, and |A_i| > a/2 for all i ∈ I_j, because |A_i| > n/2^{j+1} ≥ a/2.

**Step 3: the subgraph.** Let F be the union of the R_i with i ∈ I_j. It lies between A_h and B_h, so it has at most 2a vertices by (1). It has Σ|A_i| > sa/2 edges. Degrees in F are at most s in A_h and at most Ks in B_h. Delete from F, one after the other, vertices of degree less than s/8 in the current graph. At most 2a·s/8 = as/4 edges are lost. So a graph H with more than as/4 edges remains. Its minimum degree is at least s/8 and its maximum degree at most Ks, so it is 8K-balanced and therefore D-balanced. Since the vertices of H in A_h have degree at most s, there are at least a/4 of them. With (1) and K ≥ D/16,

  |H| ≥ a/4 ≥ min(n^{(1+α)/2}/8, K·n^α/32) ≥ min(n^{(1+α)/2}/8, D·n^α/512).

Finally |H| ≤ 2a gives e(H) ≥ as/4 ≥ (γ/4)a^{1+α} ≥ (γ/4)(|H|/2)^{1+α} ≥ (γ/16)|H|^{1+α}, and γ/16 = (1 − 2^{−α})/128. ∎

## 4. Proof of Theorem 1(b)

We use [CJMM, Theorem 1.13]: for each λ ≥ 1 there is c(λ) > 0 such that every graph with average degree d and maximum degree at most λd contains an r-regular subgraph for every positive integer r ≤ c(λ)d.

Carry out section 3 with D = 8, so K = 1, and let H, a and s be as in step 3: H has at most 2a vertices, more than as/4 edges and maximum degree at most s. By (1), a ≥ n^α/8 for large n. Let r = ⌊c(8)s/8⌋. As s ≥ γa^α ≥ γ(n^α/8)^α, we have r ≥ 1 and r ≥ c(8)s/16 for large n.

Choose vertex-disjoint r-regular subgraphs of H, as many as possible, and let U be the set of all their vertices. If |U| < a/8, then H − U has more than as/4 − |U|s > as/8 edges and at most 2a vertices, so its average degree d′ is more than s/8, and its maximum degree is at most s < 8d′. By the theorem quoted it contains an r-regular subgraph, because r ≤ c(8)s/8 ≤ c(8)d′. This contradicts the choice. So |U| ≥ a/8.

The union of the chosen subgraphs is an r-regular graph with the vertex set U. It has |U| ≥ a/8 ≥ n^α/64 vertices and r|U|/2 ≥ (c(8)γ/32)·a^α·|U| ≥ (c(8)γ/64)|U|^{1+α} edges, since |U| ≤ 2a and 2^α < 2. ∎

## 5. Checks by computer

The proofs are by hand. Two programs test different parts.

`check_covers.py` with `covers.py`: the procedure of section 3, carried out on graphs of six kinds with up to 1500 vertices and for K = 1, 2, 3, 8, 30; the statements (a), (b), (c) and (1) are tested after every step, and the conclusion from the lists of edges alone. In these runs either all steps have a tight set or none has. Therefore step 1 is also carried out on 200 graphs built so that a tight set can appear after steps without one. The minimal tight sets are compared with all subsets in 3000 small graphs. The deletion in step 3 is little tested, because s is at most 11 in these graphs.

`check_bounds.py`: the largest D-balanced subgraph of K_{a,b} by complete search over all sets of edges, for six pairs (a, b) and five values of D; the sizes of the two graphs of section 2; the constants of section 3; the first moment bound in the remark, for one n for each of five values of α.

Both contain controls that must fail.

## 6. What is not claimed

- Constants are not optimised, and the dependence of the constants on α is not claimed to be right. The constant in Theorem 1(b) is c(8)(1 − 2^{−α})/512, with the absolute constant c(8) of [CJMM], which we have not computed.
- For n^{1+α} replaced by κn^{1+α} the same proof gives min(κD·n^α/512, √κ·n^{(1+α)/2}/8) vertices and a factor κ in the number of edges.
- How the density e(H)/|H| depends on D is a different question, treated in our text on Problem 803; Theorem 2 there also applies to graphs with n^{1+α} edges. Neither result contains the other.
- Theorem 1(b) relies on [CJMM, Theorem 1.13]. Theorem 1(a) and Theorem 2 have complete proofs here.
