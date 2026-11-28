# Three Ramsey lower bounds from lifted cyclotomic graphs: R(5,13) ≥ 241, R(7,20) ≥ 949, R(9,17) ≥ 1561

This repository gives three graphs, each of which has no clique of one size and no independent set of another size, and so each gives a lower bound for a Ramsey number. In each case the graph was checked **directly and completely** by exact computer search (using the fact that the graph looks the same from every vertex), by an exact search program that is shipped here and can be rerun by anyone. It was written by a separate AI review. Two earlier programs from the lab gave the same answers; they are not shipped (see "Where the checks came from"). Nothing here rests on an unchecked theorem.

**Please read this first: what is new and what is not.** The graphs belong to a classical family. They are Mathon's 1987 cyclotomic covers of a complete graph (Mathon, J. Combin. Theory B 42, 1987), with colour classes merged: for a single class the graph is Mathon's antipodal cover, and for a general set S it is a union of |S| of its e relations. **The construction is not new.** What is new is only the computation that these particular parameters give these Ramsey cells. Novelty statement: Mathon's 1987 cyclotomic covers, with colour classes merged, applied to off-diagonal two-colour cells where, as far as the published tables and the sources we checked show, they had not been applied. In the survey, Mathon is credited only with diagonal bounds (R(7,7) ≥ 205, R(9,9) ≥ 565 and R(10,10) ≥ 798 in Table Ia, and the multicolour diagonal rule of item 6.2.k); Xu and Radziszowski (Electronic J. Combin. 16, 2009, note N1) write that higher order cyclotomic relations "so far seem to be not much exploited in the context of Ramsey constructions". The construction is not new; only the computation for these parameters is.

## Results

| Bound | Graph file | Vertices | Previous best public bound we could find | Gain |
|---|---|---|---|---|
| R(5,13) ≥ 241 | `R5_13_241.txt` | 240 | 233 (Kuznetsov, arXiv 1505.07186; survey DS1 revision 18, Table Ia) | +8 |
| R(7,20) ≥ 949 | `R7_20_949.txt` | 948 | 933 (Jang, github.com/8rulerstar/ramsey-lower-bounds; the survey prints no entry for R(7,20)) | +16 |
| R(9,17) ≥ 1561 | `R9_17_1561.txt` | 1560 | 1411 (Xu, Xie, Radziszowski, J. Graph Theory 47, 2004; survey note 2.2.g) | +150 |

**R(9,17) ≥ 1561 supersedes the author's own earlier R(9,17) ≥ 1413** (doi 10.5281/zenodo.24510951), which used a different construction. The 1413 repository stays as it is; 1561 is larger and is the value to use.

**Corollary (no new graph).** R(9,14) ≥ 961. Survey item 2.3.i states R(2k−1, l) ≥ 4R(k, l−1) − 3 for l ≥ 5 and k ≥ 2 (credited there to Xu, Xie, Exoo and Radziszowski, Electronic J. Combin. 11, 2004, R35). With k = 5 and l = 14 and R(5,13) ≥ 241 this gives R(9,14) ≥ 4·241 − 3 = 961. The best value we could find in public is 929, which the Leaps in Bounds tracker lists under Kuznetsov (2016); the survey's Table Ia prints no entry for R(9,14). 929 equals 4·233 − 3, the same rule applied to the previous R(5,13) ≥ 233, so the corollary is +32, four times the gain in R(5,13). It inherits everything about R(5,13) ≥ 241, including the novelty caveat below.

### Limits of what we claim

- The checks prove the graphs have the stated properties, so the bounds are true. They do not prove that nobody has published a larger value: our search of the literature was limited (survey revision 18 of April 2026, Jang's and Cremer's repositories, the AlphaEvolve paper arXiv 2603.09172, the Leaps in Bounds tracker as of 28 November 2026, the paper of Xu, Xie and Radziszowski in full, and Xu and Radziszowski 2009 in full). Absence of evidence is not proof.
- **We did not read Mathon's 1987 paper in full**, nor the full text of Su, Luo, Li and Li (Discrete Math 250, 2002; cyclic cubic-residue graphs on Z_p, related but a different graph family, judged from the survey and a catalogue abstract). It is possible that Mathon or a later paper lists some of these cases.
- The survey table did not show a readable R(7,20) entry, so 933 comes from Jang's page, which says 931 follows from known results; and the R(9,14) value 929 is taken from the Leaps in Bounds tracker; the survey's Table Ia has no entry in that cell.
- For R(5,13), Quantavane's records repository (last commit 21 November 2026 when we read it on 28 November) and Wang's ScaleAutoResearch repository were read directly and had no R(5,13) entry. They were not checked for R(7,20) or R(9,17); our prior art note for those cells (28 November) says the Quantavane repository was not checked and does not mention Wang's. Row 5 is being actively improved by others (R(5,15) ≥ 283 on 5 November 2026).

## The construction

Let q be a prime, e a divisor of q−1 with (q−1)/e even, g a primitive root mod q, and S a subset of Z_e. X(q,e,S) is the graph on the (q+1)·e vertices (a,i), with a in GF(q) ∪ {∞} and i in Z_e, in which (a,i) and (b,j) with a ≠ b are adjacent iff log_g(b−a) + i + j (mod e) lies in S (the logarithm is read as 0 when a or b is ∞), and vertices with the same a are never adjacent. Because (q−1)/e is even, log(−1) is 0 mod e and the relation is symmetric. For |S| = 1 this is Mathon's antipodal e-fold cover of the complete graph K_(q+1); for general S it is a union of |S| of the e relations of that construction.

| Bound | Graph | q | e | S | g (primitive root) | Independence number | Clique number |
|---|---|---|---|---|---|---|---|
| R(5,13) ≥ 241 | X(79,3,{0}) | 79 | 3 | {0} | 3 | 12 | 4 |
| R(7,20) ≥ 949 | X(157,6,{0,1,2,4}) | 157 | 6 | {0,1,2,4} | 5 | 6 | 19 |
| R(9,17) ≥ 1561 | X(311,5,{0,1,3}) | 311 | 5 | {0,1,3} | **17** | 8 | 16 |

For X(79,3,{0}) the clique side is already Mathon's theorem (clique number at most one more than that of the cubic residue graph on GF(79), which is 3); the independence number 12 is the computed part.

**The primitive root must be named for R(9,17).** For q = 311 and e = 5, changing the primitive root can give a graph that is not isomorphic to this one (the roots in the classes of 17 and 33 give the claimed graph, those in the classes of 19 and 23 give a different one, which we did not test). For q = 157 every primitive root gives an isomorphic graph, and for q = 79 the two kinds of root give isomorphic graphs, but we name g = 5 and g = 3, the smallest roots, anyway.

**Vertex order and file format.** Vertex (a,i) is row and column i·(q+1) + a, with a = 0 .. q−1 the field element and a = q standing for ∞ (so ∞ is last inside each block of q+1). Each `.txt` file is n rows of n entries 0/1 separated by single spaces, no header line (the layout of the earlier R(9,17) release). The checker reads the same matrix with a header line n and rows written without spaces; the sha256 values of both forms are below.

| File | Shipped form sha256 | Compact form (header line n, rows without spaces) sha256 |
|---|---|---|
| `R5_13_241.txt` | `254e5744caea88ffbc3dae8d45d01b4f43a087fa71af6eab98adf578cc94ddf9` | `84078463b5cbf861c6f29076840d81eb0c4bf5a4ee81d43faa5dd37a410563b3` |
| `R7_20_949.txt` | `2f3a2567d6215408c4e97b869a35758550215deeb1de930015c0e0135e53714d` | `4a58e2b34c5862725e73725f0be4e367665ca724f97e976f8a347c306d22661c` |
| `R9_17_1561.txt` | `41ab3b9b4f9377ff99da6c9444a82a969ec0730fff99ef46c6e05a69be364c2a` | `9e4b718b96da9a50ef17d0d89134fcc4249cefe63df57de427e3a65fe55dd207` |

## Verification

Everything below was run on the files in this repository (the sha256 values of the files are in `SHA256SUMS`; outputs are in `logs/`).

1. **Rebuild** (`build_lift.py`, standard library only). It builds each graph from the definition above and checks that it equals the shipped file in every entry. Output: `logs/build_lift.log` (BUILD PASSED).
2. **Vertex-transitivity** (`verify_lift.py`). Generators of the automorphism group (`gens_*.txt`, made with nauty through pynauty by `make_gens.py`) are read and each one is checked directly against the matrix: it is a permutation and maps the adjacency matrix to itself. The orbit of vertex 0 under these checked generators is computed and is every vertex. So nothing depends on trusting nauty. The group has order q(q²−1) (492,960; 3,869,736; 30,079,920), and the verifier recomputes the size of the stabiliser of vertex 0.
3. **The N0 / M0 split.** Because the graph is vertex-transitive, any clique can be moved to contain vertex 0 and any independent set can be moved to contain vertex 0. So the graph has a k-clique iff N0 (the neighbours of vertex 0) has a (k−1)-clique, and it has an independent t-set iff M0 (the non-neighbours of vertex 0) has an independent (t−1)-set. The exact search program `clq.c` (a bitset branch and bound with a greedy colouring bound) decides these. It was written by the independent AI review for this work and shipped unchanged (see below); its self test, `selftest_clq.py`, compares it with brute force on random graphs (2,809 decisions, 0 mismatches, in the review's run and again in ours: `logs/selftest_clq.log`).
4. **Further symmetry reduction, at four levels, which must all agree.** Level 0: no symmetry at all, the whole graph (only the small R(5,13) graph). Level 1: one search over all of N0 or M0. Level 2: one search per orbit of the stabiliser of vertex 0. Level 3: the same once more with the stabiliser of vertex 0 and the orbit representative. The argument for levels 2 and 3 is in the header of `verify_lift.py`; it only needs that the permutations used are automorphisms, so a missing group element could slow the search but never make it wrong.
5. **Positive controls.** Every "none" is paired with a run with the target one smaller, which must find a set, and the set is checked pair by pair in Python. This shows the search can say yes.

Facts checked (clique number and independence number are exact, since the controls find sets one smaller):

| Graph | M0 | N0 |
|---|---|---|
| X(79,3,{0}), 240 vertices | no independent 12-set (found 11) | no 4-clique (found 3) |
| X(157,6,{0,1,2,4}), 948 vertices | no independent 6-set (found 5) | no 19-clique (found 18) |
| X(311,5,{0,1,3}), 1560 vertices | no independent 8-set (found 7) | no 16-clique (found 15) |

Where the checks came from, for the record. Two lab programs and an independent review checked each graph. The lab's two exact programs (`fclq4100`, a branch and bound written by an AI review for an earlier release, and `chk.c`, written in a separate session, which runs one search per lowest vertex) found NONE for every fact and found the planted positives. Those two programs and their outputs are in the lab's records and are not part of this repository, so they cannot be rerun from here; read them as history, not as evidence you can check. The evidence you can check is the review's program `clq.c`, shipped here with its self test and run at every symmetry level. The review (an AI agent working only from the written definition, with its own code) rebuilt each graph, proved vertex-transitivity from checked generators, and ran its own search at levels 1, 2 and 3 for every fact; all levels agreed. The review's own timings: the hardest fact (X(311), N0, no 16-clique, level 1) took 8.43 billion search nodes and 35 minutes at 5 threads; at level 3 it takes under a second. For R(5,13) a separate review (its own C program and a pure-Python program, with no symmetry at all for the K5 side) also agrees (82,160 triangles, 123,240 K4, 0 K5; no independent 13-set); that review is in the lab's records, not in this repository.

**Outputs of the runs in this repository**: `logs/build_lift.log`, `logs/verify_lift_default.log` (all levels for all facts, `ALL CHECKS PASSED`), `logs/selftest_clq.log` (the self test of `clq.c`), and `logs/verify_full_R7_20.log` (the independent reviewer's run of `verify_lift.py --full` on the R(7,20) graph only, 13 PASS, including level 1 on N0 with no symmetry reduction: no 19-clique, about 2.73 billion nodes, 835 s at 4 threads; it was not run for the R(9,17) graph). The default run does not include level 1 on N0 for the two large graphs; `reproduce.sh full` does, and we did not run it for this release (the machine was heavily loaded). The independent review's level 1 runs of exactly those two facts, with no symmetry at all, are the evidence for them: no 19-clique in N0 of X(157,6,{0,1,2,4}) (2.72 billion nodes, 675 s) and no 16-clique in N0 of X(311,5,{0,1,3}) (8.43 billion nodes, 2100 s), both with 5 threads, in the lab's records (`verify_main/fable_lift_1128/`), not in this repository. In this repository those two facts are covered at levels 2 and 3.

## How to reproduce

```
bash reproduce.sh           # checksums, rebuild, exact checks (a few minutes at 4 threads)
bash reproduce.sh full      # also the no-symmetry search of N0 for the two large graphs (about 15 and 45 minutes)
bash reproduce.sh selftest  # also the self test of clq.c against brute force
```
Needs python3 with numpy, and gcc with OpenMP. `make_gens.py` (needs pynauty) is only used to regenerate the `gens_*.txt` files; the verifier does not trust them, it checks every permutation.

## Files

- `R5_13_241.txt`, `R7_20_949.txt`, `R9_17_1561.txt`: the graphs (format above).
- `build_lift.py`: rebuild from the definition and compare. `verify_lift.py`: the verifier (adapted from the review's `check.py`). `clq.c`: the exact search program (the review's, unchanged). `selftest_clq.py`: its self test. `make_gens.py`, `gens_*.txt`: automorphism generators.
- `reproduce.sh`, `SHA256SUMS`, `publish.json`, `CITATION.cff`, `LICENSE`, `logs/`.

## Credits and references

- R. Mathon, "Lower bounds for Ramsey numbers and association schemes", J. Combin. Theory Ser. B 42 (1987) 122-127: the cyclotomic covers. We read secondary descriptions, not the paper.
- X. Xu and S. P. Radziszowski, "An improvement to Mathon's cyclotomic Ramsey colorings", Electronic J. Combin. 16 (2009) N1 (read in full): describes the construction; remark that higher-order cyclotomic relations are not much exploited.
- S. P. Radziszowski, "Small Ramsey Numbers", Electronic J. Combin. dynamic survey DS1, revision 18 (April 2026): the table of previous bounds, and rule 2.3.i, R(2k−1,l) ≥ 4R(k,l−1) − 3, used for the corollary. This survey is also the source we used for R(9,17) ≥ 1411.
- X. Xu, Z. Xie and S. P. Radziszowski, "A constructive approach for the lower bounds on the Ramsey numbers R(s,t)", J. Graph Theory 47 (2004) 231-239: the previous R(9,17) ≥ 1411, obtained by gluing two copies of a 564-vertex graph (an unrelated construction).
- W. Su, H. Luo, G. Li and Q. Li, "Lower bounds of Ramsey numbers based on cubic residues", Discrete Math. 250 (2002) 197-209 (SLLL): cyclic cubic-residue graphs on Z_p; related in using cyclotomic classes but a different graph family. Not read in full.
- E. Kuznetsov, "Computational lower limits on small Ramsey numbers", arXiv 1505.07186: R(5,13) ≥ 233. The Leaps in Bounds tracker (daniel-munro/leaps-in-bounds) lists 929 for R(9,14) under the same source; 929 = 4·233 − 3.
- A. Jang, github.com/8rulerstar/ramsey-lower-bounds: R(7,20) ≥ 933.

## How AI was used

This work was directed by Peter J. Chrisbacher. The search, the construction and the checks were carried out with AI coding agents (Anthropic's Claude Code), working under fixed rules: every claim needs independently written exact checks and a check of published results before any announcement. The idea of merging the classes of Mathon's covers for off-diagonal cells came from an AI strategy review. A separate AI review rebuilt each graph from the written definition with its own code, proved vertex-transitivity from checked generators, wrote `clq.c`, and ran the searches at three symmetry levels (all agreeing). Another AI session searched for prior art, which is why the limits above are stated as they are.

## Changelog

- **v1.0 (28 November 2026).** First release: R(5,13) ≥ 241, R(7,20) ≥ 949, R(9,17) ≥ 1561, and the corollary R(9,14) ≥ 961.

## Glossary

- **Ramsey number R(s,t):** the smallest n such that every graph on n vertices has a clique of size s or an independent set of size t. A graph on n vertices with no K_s and no independent t-set shows R(s,t) ≥ n + 1. Since R(s,t) = R(t,s) (swap edges and non-edges), a graph with no independent s-set and no K_t shows the same thing.
- **Clique, K_k:** a set of k vertices that are all joined to each other. **Independent set:** a set of vertices with no edges among them.
- **N0, M0:** the neighbours of vertex 0, and the non-neighbours of vertex 0 (vertex 0 itself excluded).
- **Vertex-transitive:** for any two vertices some symmetry (automorphism) of the graph moves one to the other.
- **Stabiliser, orbit:** the symmetries that keep a vertex in place, and the places a vertex can be moved to by a set of symmetries.
- **Primitive root g mod q:** a number whose powers give every nonzero residue mod q; log_g(x) is the exponent k with g^k = x.
- **Planted positive (control):** a run of the same search with the target one smaller, which is known to have an answer, to show the search can find one.
- **Nodes:** the number of branching steps a search program made, a measure of work.

## License

- Code (`build_lift.py`, `verify_lift.py`, `make_gens.py`, `selftest_clq.py`, `clq.c`, `reproduce.sh`): MIT.
- The graphs, the generator files and this text: CC BY 4.0. No third-party data is redistributed here, so there is no `LICENSES/` folder (the earlier release had one for Google's input file).

## How to cite

See `CITATION.cff`. No Zenodo record exists yet for this release; it will be added after upload.
