# Erdős Problem 1077: the largest D-balanced subgraph for every D

Erdős and Simonovits asked in 1970 whether every graph with n vertices and at least n^(1+α) edges contains a D-balanced subgraph (maximum degree at most D times the minimum degree) with m > n^(1−α) vertices and at least εm^(1+α) edges. As printed the answer is no: JunGao and Boris Alexeev, December 2025, for α < 1/2 and α < 1/3.

For constant D the right order n^α was also known: Alon, Krivelevich and Sudakov 2008 for the number of vertices, and JunGao's comment, from the proof of Jiang and Longbrake, with the right number of edges.

Here: the dependence on D when D grows with n. The largest number of vertices of a D-balanced subgraph with at least c(α)·m^(1+α) edges that can be guaranteed has the order min(D·n^α, n^((1+α)/2)), also for regular subgraphs (D = 1). The two graphs for the upper bound are not ours (Alon, Krivelevich and Sudakov, JunGao; Alexeev).

- `PROOF.md` – statements and proofs (by hand). The case 1 ≤ D < 8 uses a theorem of Chakraborti, Janzer, Methuku and Montgomery.
- `covers.py`, `check_covers.py` – the procedure of the lower bound, carried out on graphs of six kinds, with tests of steps 0 to 2 and of the output; step 1 also on 200 graphs in which a tight set appears late; minimal tight sets against all subsets in small graphs; with controls.
- `check_bounds.py` – the upper bound by complete search in small complete bipartite graphs, the constants, and the remark on ε > 1; with controls.
- `run_all.sh` – runs everything (Python 3 without other packages; less than a minute). Output in `logs/`.

## Use of AI
Claude Opus 5.6 in Claude Code wrote the proof, the code and the text at the request of Daniel Seijo. No human mathematician has checked it.
