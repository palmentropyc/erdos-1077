# Notes on problem 1077

The question as printed (read 28 December 2026 through the page of plasma-ai/erdos) is answered: no. For constant D the right order n^α was known (Alon, Krivelevich and Sudakov 2008; JunGao's comment). This folder determines the dependence on D, for every D and every α in (0, 1).

## Submissions of others on the site, and its working report
- List of submissions (regenerated 28 December 2026, 2671 submissions): none on 1077. The working report for 1077 does not exist (page not found). So there is no identifier to compare with.
- Claims on the problem elsewhere (plasma-ai/erdos has a page for each): the clique (posted by Alexeev, who credits Aristotle, 24 December 2025), K_(a,n−a) (JunGao, 28 December 2025), and a Lean file with K_(a,n−a) at α = 1/4 (August 2026, in Alexeev's repository; the authors named there are Codex and GPT-5.6 Sol). They are upper bounds for the number of vertices, and they are our Theorem 2, with credit. None of them has a lower bound that depends on D, or a lower bound for regular subgraphs. JunGao's comment that the proof of Jiang and Longbrake gives n^α/2 vertices covers fixed D ≥ 6, with the right number of edges; the site adopted it on 8 January 2026. For 6 ≤ D < 8 our Theorem 1(a) does not apply (it needs D ≥ 8), and Theorem 1(b) is stronger only because the subgraph is regular.

## How the result was found
1. While working on problem 803 (the same question with n log n edges) we asked how the answer depends on D.
2. K_(a,b) with ab = n^(1+α) and a between n^α and n^((1+α)/2) suggests min(D·n^α, n^((1+α)/2)).
3. A proof with classes of degrees, as in 803, loses logarithms. Nested covers by stars with capacity D do not.
4. The step from D = 8 to regular subgraphs: vertex-disjoint r-regular subgraphs with the same r can be united.

## Searches (28 December 2026)
- Status lists: 1077 solved (disproved), three claims; no counted partial results.
- GitHub, repositories (all words): erdos 1077; erdos1077; balanced subgraph; almost regular subgraph; erdos simonovits regular. GitHub, code: Erdos1077 (19 files). Opened: the pages in plasma-ai/erdos (problem and claims), grandchallenge/MATH-PROGRAMME (editorial), rjwalters/lean-genius (open questions listed there: whether 6 is best possible in the lower bound, which Theorem 1(b) answers with 1; hypergraphs; edge density).
- arXiv through DataCite: "Erdős Problem 1077"; "almost regular" subgraph "number of vertices" Erdős Simonovits regularization; "biregular" subgraph "Pyber"; "unbalanced" "almost-regular" subgraph large; "regularization theorem" Erdős Simonovits graphs; and the queries of problem 803 on almost regular subgraphs.
- Web search (two on this problem): number of vertices of almost regular subgraphs and dependence on D; regular subgraphs on at least cn^α vertices. Only the papers cited, and arXiv 2409.10853 (abstract read).
- DataCite records since June 2026: 39 titles with the number 1077 (reviewer's count), none on this problem; none has the bare number as its title. The only short titles are two photographs and "FSE #1077" (figshare, anonymous; by its title an artifact of a software engineering conference, not opened).
- GitHub, repositories, by surnames of the authors of the sources and topic (28 December, before publication): jiang longbrake; janzer sudakov; chakraborti janzer; erdos simonovits; pyber regular; janzer regular; chakraborti regular; methuku montgomery; longbrake regular; simonovits balanced; sudakov regular; balanced question; regularization conjecture. Nothing on this problem. The index xiao-qiu-qiu/lean4-open-problems was read: nothing on almost regular subgraphs.
- Papers that cite the sources (lists obtained by the reviewer from Semantic Scholar): arXiv 2507.03261 (2), 2411.11785 (12), 2409.10853 (1), 0710.2106 (18). By title, and by abstract where close, none contains the result.
- arXiv 0710.2106 (Alon, Krivelevich, Sudakov), section 4, was missing in the first version and was found by the reviewer. Opened since. It has the order n^α for constant D and the example K_(k,n−k) with the factor D (for the number of edges).
- arXiv 1809.01468, Proposition A.1, opened: a bound for the degrees, not for the number of vertices, of balanced subgraphs in graphs with average degree N^ε.
- Opened: arXiv 2507.03261 (introduction, section 2 to the end of the proof of Theorem 1.5, section 6.1); arXiv 2411.11785 (sections 1, 4, 5, 6, proof of Theorem 1.13).

Not opened: Erdős and Simonovits 1970, Pyber 1985, Pyber, Rödl and Szemerédi 1995 (quoted from the papers above); the forum of the problem page (quoted from plasma-ai/erdos). MathSciNet, zbMATH and Google Scholar were not used.

## Weak points
- The proof of Theorem 1(a) is short and close to the proof of Theorem 1.3 and Lemma 2.5 of Jiang and Longbrake. New is the free capacity, with the two cases for the size, and the matching of the two bounds. The reviewer calls it a short change for someone who knows the proof, which does not follow from the published statements. Without the condition on the number of edges the lower bound for the vertices is easy.
- Theorem 1(b) uses Theorem 1.13 of arXiv 2411.11785 as given.
- In the runs of the program n is small, so the guaranteed numbers 1/512 and 1/128 are far from being reached. The tests of the single steps are the ones that say something.

## Review before publication
An independent review by a second AI agent (28 December 2026), which had not taken part in the work, rederived all statements by hand, compared the quotations with the sources, and tested the theorems with its own programs (all 1245 graphs with an edge on at most 7 vertices; its own version of the procedure on 550 runs). Verdict: all theorems correct, Theorem 1(b) given Theorem 1.13 of arXiv 2411.11785. It is not a review by a human mathematician. Changes made after it:
- the paper of Alon, Krivelevich and Sudakov (2008) is cited, and the order n^α for constant D is no longer presented as new;
- the procedure for K = 1 is credited to that paper and to Lemma 4.1 of arXiv 2411.11785;
- the cases α = 1/3 and α = 1/2 with D ≤ 512, where nothing is claimed, are named, and the part for α > 1/2 that was known;
- 200 graphs were added to the tests in which a tight set appears after steps without one;
- several sentences were made more precise.

The proof of Theorem 1.13 of arXiv 2411.11785 was not verified by the reviewer.

## Files
`logs/` has the output of the last run. The random graphs use a fixed seed.
