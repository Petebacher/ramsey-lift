# R(9,17) ≥ 1561 from a lifted cyclotomic graph, with two further graphs: R(5,13) ≥ 241 (published first by C. J. Beisel) and R(7,20) ≥ 949 (superseded, not claimed)

This repository gives three graphs, each of which has no clique of one size and no independent set of another size, and so each proves a lower bound for a Ramsey number.  **Only one of the three bounds is claimed as new: R(9,17) ≥ 1561.**  The other two graphs are kept as evidence, with their status stated plainly:

- **R(9,17) ≥ 1561: new, as far as we could find on 17 December 2026.**  The best other values are 1411 (Xu, Xie and Radziszowski, 2004) and the author's own 1413 (24 November 2026).
- **R(5,13) ≥ 241: true, but not new.**  C. J. Beisel published this bound first (a 240-vertex graph uploaded to the Ramsey Graph Repository on 1 December 2026, and a note dated 3 December 2026).  Our graph is a slightly different member of the same family.  It is offered as an independent confirmation, and priority of publication is his.
- **R(7,20) ≥ 949: true, but superseded and not claimed.**  jamesal1/ramsey_records published R(7,20) ≥ 1009 on 6 December 2026.

The graphs were found and checked on 28 November 2026 (the commit history of this repository starts that day), but the repository was not made public until 17 December 2026.  The two changes of status above happened in between.

In each case the graph was checked **directly and completely** by exact computer search (using the fact that the graph looks the same from every vertex), by an exact search program that is shipped here and can be rerun by anyone.  It was written by a separate AI review.  Two earlier programs from the lab gave the same answers; they are not shipped (see "Where the checks came from").  Nothing here rests on an unchecked theorem.  Release version 1.0, 17 December 2026.

**Please read this first: what is new and what is not.**  The graphs belong to a classical family.  They are Mathon's 1987 cyclotomic covers of a complete graph (Mathon, J. Combin. Theory B 42, 1987), with color classes merged: for a single class the graph is Mathon's antipodal cover, and for a general set S it is a union of |S| of its e relations.  **The construction is not new.**  What is new is only the computation that the parameters q = 311, e = 5, S = {0,1,3} give R(9,17) ≥ 1561.  In the survey, Mathon is credited only with diagonal bounds (R(7,7) ≥ 205, R(9,9) ≥ 565 and R(10,10) ≥ 798 in Table Ia, and the multicolor diagonal rule of item 6.2.k); Xu and Radziszowski (Electronic J. Combin. 16, 2009, note N1) write that higher order cyclotomic relations "so far seem to be not much exploited in the context of Ramsey constructions".

**Others reached the same family for off-diagonal cells at about the same time, and we credit them.**  Beisel's note (3 December 2026) describes 240-vertex (5,13)-graphs on Z_3 × Z_79 with three points at infinity, built from the cubic residue classes mod 79, and relates them to Mathon's construction.  T. Heo (Zenodo 10.5281/zenodo.25317446, 17 December 2026) obtains R(5,24) ≥ 565 from two copies of the quartic-residue graph on Z_281 with two extra vertices, and calls it an off-diagonal analog of the Mathon and Shearer doubling.  jamesal1/ramsey_records (25 November 2026) has a 237-vertex 3-block circulant on Z_79 from the same cubic classes.  We found none of these when the graphs here were made, and none of them gives a (9,17)-graph.

## Results

| Bound | Status on 17 December 2026 | Graph file | Vertices | Best other public value we could find | Gain |
|---|---|---|---|---|---|
| R(9,17) ≥ 1561 | **new, claimed** | `R9_17_1561.txt` | 1560 | 1411 (Xu, Xie, Radziszowski, J. Graph Theory 47, 2004; survey note 2.2.g; jamesal1/ramsey_records rebuilt a 1410-vertex witness on 10 December 2026), and the author's own 1413 (doi 10.5281/zenodo.24510951, 24 November 2026) | +150 over 1411, +148 over our own 1413 |
| R(5,13) ≥ 241 | **not new: independent confirmation of Beisel's bound** | `R5_13_241.txt` | 240 | 241 (C. J. Beisel, Ramsey Graph Repository graph 5-13-240-1, uploaded 1 December 2026; note "Explicit (5,13)-graphs on 240 vertices from cubic residues modulo 79", dated 3 December 2026).  Before it: 239 (jamesal1/ramsey_records, 2 December 2026), 238 (the same repository, 25 November 2026) and 233 (Kuznetsov, arXiv 1505.07186; survey DS1 revision 18, Table Ia) | 0 |
| R(7,20) ≥ 949 | **superseded, not claimed** | `R7_20_949.txt` | 948 | 1009 (jamesal1/ramsey_records, 6 December 2026: four copies of a 252-vertex (4,19)-graph).  When our graph was made the best value was 933 (Jang, github.com/8rulerstar/ramsey-lower-bounds) | −60 |

**R(9,17) ≥ 1561 supersedes the author's own earlier R(9,17) ≥ 1413** (doi 10.5281/zenodo.24510951), which used a different construction.  The 1413 repository stays as it is; 1561 is larger and is the value to use.

**How our R(5,13) graph relates to Beisel's graphs.**  Beisel's note defines graphs Γ_Z on the same 240 points and proves that all of them are (5,13)-graphs.  We rebuilt his definition on 17 December 2026 and compared entry by entry.  Our graph X(79,3,{0}) is his graph Γ_∅ with the three edges among the points at infinity removed.  His vertex-transitive graph Γ_P is our graph with 240 edges added, the three edges inside each of the 80 fibers.  So our graph is not one of his four isomorphism types (it has 9,480 edges; his have 9,483 to 9,720), but it is the same family and gives the same bound.  Our graph was found on 28 November 2026 without knowledge of his work, and his was published first.

**Corollary of R(5,13) ≥ 241 (no new graph, not claimed as ours).**  R(9,14) ≥ 961.  Survey item 2.3.i states R(2k−1, l) ≥ 4R(k, l−1) − 3 for l ≥ 5 and k ≥ 2 (credited there to Xu, Xie, Exoo and Radziszowski, Electronic J. Combin. 11, 2004, R35).  With k = 5 and l = 14 and R(5,13) ≥ 241 this gives R(9,14) ≥ 4·241 − 3 = 961.  Because Beisel's R(5,13) ≥ 241 is public, this value follows from his result as well as from our graph.  The largest value we found printed anywhere is 953 (jamesal1/ramsey_records, 6 December 2026, the same rule applied to their R(5,13) ≥ 239); the survey's Table Ia prints no entry for R(9,14).

### Limits of what we claim

- The checks prove the graphs have the stated properties, so the three bounds are true.  They do not prove that nobody has published a larger value.  Our first search of the literature (28 November 2026) was limited: survey revision 18 of April 2026, Jang's and Cremer's repositories, the AlphaEvolve paper arXiv 2603.09172, the Leaps in Bounds tracker, the paper of Xu, Xie and Radziszowski in full, and Xu and Radziszowski 2009 in full.  It missed jamesal1/ramsey_records, whose 237-vertex (5,13)-graph is dated 25 November 2026.
- **Recheck on 17 December 2026.**  We read Jang's repository (last commit 7 December), jamesal1/ramsey_records (last commit 10 December), ste-al/ramsey-zero (11 December), AlexxRussell/ramsey-lower-bounds (16 December), chrispbsmolen/ramsey-witnesses (14 December), the Ramsey Graph Repository (ramseygraphs.org; its pages for R(5,13), R(7,20), R(9,14) and R(9,17)), the Leaps in Bounds tracker, Zenodo records with "Ramsey" in the title or description up to 17 December, and arXiv math.CO listings up to 16 December.  This recheck is what found Beisel's R(5,13) ≥ 241 and the value 1009 for R(7,20).  For R(9,17) it found nothing above the author's own 1413: the Ramsey Graph Repository holds one (9,17)-graph, on 1412 vertices, and jamesal1 lists 1411.  We also closed the survey's rules (2.3.e, h, i and the others) and the published copy and gluing rules of Jang, Beisel, ste-al and Galyavin over every public value we know; the result for R(9,17) is 1413.  Absence of evidence is not proof.
- **We did not read Mathon's 1987 paper in full**, nor the full text of Su, Luo, Li and Li (Discrete Math 250, 2002; cyclic cubic-residue graphs on Z_p, related but a different graph family, judged from the survey and a catalog abstract).  It is possible that Mathon or a later paper lists some of these cases.
- The survey table has no entry for R(7,20) or R(9,14).  The value 929 that older trackers list for R(9,14) is 4·233 − 3, the same rule applied to Kuznetsov's R(5,13) ≥ 233.

## The construction

Let q be a prime, e a divisor of q−1 with (q−1)/e even, g a primitive root mod q, and S a subset of Z_e.  X(q,e,S) is the graph on the (q+1)·e vertices (a,i), with a in GF(q) ∪ {∞} and i in Z_e, in which (a,i) and (b,j) with a ≠ b are adjacent iff log_g(b−a) + i + j (mod e) lies in S (the logarithm is read as 0 when a or b is ∞), and vertices with the same a are never adjacent.  Because (q−1)/e is even, log(−1) is 0 mod e and the relation is symmetric.  For |S| = 1 this is Mathon's antipodal e-fold cover of the complete graph K_(q+1); for general S it is a union of |S| of the e relations of that construction.

| Bound | Graph | q | e | S | g (primitive root) | Independence number | Clique number |
|---|---|---|---|---|---|---|---|
| R(5,13) ≥ 241 | X(79,3,{0}) | 79 | 3 | {0} | 3 | 12 | 4 |
| R(7,20) ≥ 949 | X(157,6,{0,1,2,4}) | 157 | 6 | {0,1,2,4} | 5 | 6 | 19 |
| R(9,17) ≥ 1561 | X(311,5,{0,1,3}) | 311 | 5 | {0,1,3} | **17** | 8 | 16 |

For X(79,3,{0}) the clique side is already Mathon's theorem (clique number at most one more than that of the cubic residue graph on GF(79), which is 3); the independence number 12 is the computed part.

**The primitive root must be named for R(9,17).**  For q = 311 and e = 5, changing the primitive root can give a graph that is not isomorphic to this one (the roots in the classes of 17 and 33 give the claimed graph, those in the classes of 19 and 23 give a different one, which we did not test).  For q = 157 every primitive root gives an isomorphic graph, and for q = 79 the two kinds of root give isomorphic graphs, but we name g = 5 and g = 3, the smallest roots, anyway.

**Vertex order and file format.**  Vertex (a,i) is row and column i·(q+1) + a, with a = 0 .. q−1 the field element and a = q standing for ∞ (so ∞ is last inside each block of q+1).  Each `.txt` file is n rows of n entries 0/1 separated by single spaces, no header line (the layout of the earlier R(9,17) release).  The checker reads the same matrix with a header line n and rows written without spaces; the sha256 values of both forms are below.

| File | Shipped form sha256 | Compact form (header line n, rows without spaces) sha256 |
|---|---|---|
| `R5_13_241.txt` | `254e5744caea88ffbc3dae8d45d01b4f43a087fa71af6eab98adf578cc94ddf9` | `84078463b5cbf861c6f29076840d81eb0c4bf5a4ee81d43faa5dd37a410563b3` |
| `R7_20_949.txt` | `2f3a2567d6215408c4e97b869a35758550215deeb1de930015c0e0135e53714d` | `4a58e2b34c5862725e73725f0be4e367665ca724f97e976f8a347c306d22661c` |
| `R9_17_1561.txt` | `41ab3b9b4f9377ff99da6c9444a82a969ec0730fff99ef46c6e05a69be364c2a` | `9e4b718b96da9a50ef17d0d89134fcc4249cefe63df57de427e3a65fe55dd207` |

## Verification

Everything below was run on the files in this repository (the sha256 values of the files are in `SHA256SUMS`; outputs are in `logs/`).

1.  **Rebuild** (`build_lift.py`, standard library only).  It builds each graph from the definition above and checks that it equals the shipped file in every entry.  Output: `logs/build_lift.log` (BUILD PASSED).
2.  **Vertex-transitivity** (`verify_lift.py`).  Generators of the automorphism group (`gens_*.txt`, made with nauty through pynauty by `make_gens.py`) are read and each one is checked directly against the matrix: it is a permutation and maps the adjacency matrix to itself.  The orbit of vertex 0 under these checked generators is computed and is every vertex.  So nothing depends on trusting nauty.  The group has order q(q²−1) (492,960; 3,869,736; 30,079,920), and the verifier recomputes the size of the stabilizer of vertex 0.
3.  **The N0 / M0 split.**  Because the graph is vertex-transitive, any clique can be moved to contain vertex 0 and any independent set can be moved to contain vertex 0.  So the graph has a k-clique iff N0 (the neighbors of vertex 0) has a (k−1)-clique, and it has an independent t-set iff M0 (the non-neighbors of vertex 0) has an independent (t−1)-set.  The exact search program `clq.c` (a bitset branch and bound with a greedy coloring bound) decides these.  It was written by the independent AI review for this work and shipped unchanged (see below); its self test, `selftest_clq.py`, compares it with brute force on random graphs (2,809 decisions, 0 mismatches, in the review's run and again in ours: `logs/selftest_clq.log`).
4.  **Further symmetry reduction, at four levels, which must all agree.**  Level 0: no symmetry at all, the whole graph (only the small R(5,13) graph).  Level 1: one search over all of N0 or M0.  Level 2: one search per orbit of the stabilizer of vertex 0.  Level 3: the same once more with the stabilizer of vertex 0 and the orbit representative.  The argument for levels 2 and 3 is in the header of `verify_lift.py`; it only needs that the permutations used are automorphisms, so a missing group element could slow the search but never make it wrong.
5.  **Positive controls.**  Every "none" is paired with a run with the target one smaller, which must find a set, and the set is checked pair by pair in Python.  This shows the search can say yes.

Facts checked (clique number and independence number are exact, since the controls find sets one smaller):

| Graph | M0 | N0 |
|---|---|---|
| X(79,3,{0}), 240 vertices | no independent 12-set (found 11) | no 4-clique (found 3) |
| X(157,6,{0,1,2,4}), 948 vertices | no independent 6-set (found 5) | no 19-clique (found 18) |
| X(311,5,{0,1,3}), 1560 vertices | no independent 8-set (found 7) | no 16-clique (found 15) |

Where the checks came from, for the record.  Two lab programs and an independent review checked each graph.  The lab's two exact programs (`fclq4100`, a branch and bound written by an AI review for an earlier release, and `chk.c`, written in a separate session, which runs one search per lowest vertex) found NONE for every fact and found the planted positives.  Those two programs and their outputs are in the lab's records and are not part of this repository, so they cannot be rerun from here; read them as history, not as evidence you can check.  The evidence you can check is the review's program `clq.c`, shipped here with its self test and run at every symmetry level.  The review (an AI agent working only from the written definition, with its own code) rebuilt each graph, proved vertex-transitivity from checked generators, and ran its own search at levels 1, 2 and 3 for every fact; all levels agreed.  The review's own timings: the hardest fact (X(311), N0, no 16-clique, level 1) took 8.43 billion search nodes and 35 minutes at 5 threads; at level 3 it takes under a second.  For R(5,13) a separate review (its own C program and a pure-Python program, with no symmetry at all for the K5 side) also agrees (82,160 triangles, 123,240 K4, 0 K5; no independent 13-set); that review is in the lab's records, not in this repository.

**Outputs of the runs in this repository**: `logs/build_lift.log`, `logs/verify_lift_default.log` (all levels for all facts, `ALL CHECKS PASSED`), `logs/selftest_clq.log` (the self test of `clq.c`), and `logs/verify_full_R7_20.log` (the independent reviewer's run of `verify_lift.py --full` on the R(7,20) graph only, 13 PASS, including level 1 on N0 with no symmetry reduction: no 19-clique, about 2.73 billion nodes, 835 s at 4 threads; it was not run for the R(9,17) graph).  The default run does not include level 1 on N0 for the two large graphs; `reproduce.sh full` does, and we did not run it for this release (the machine was heavily loaded).  The independent review's level 1 runs of exactly those two facts, with no symmetry at all, are the evidence for them: no 19-clique in N0 of X(157,6,{0,1,2,4}) (2.72 billion nodes, 675 s) and no 16-clique in N0 of X(311,5,{0,1,3}) (8.43 billion nodes, 2100 s), both with 5 threads, in the lab's records (`verify_main/fable_lift_1128/`), not in this repository.  In this repository those two facts are covered at levels 2 and 3.

## How to reproduce

```
bash reproduce.sh           # checksums, rebuild, exact checks (a few minutes at 4 threads)
bash reproduce.sh full      # also the no-symmetry search of N0 for the two large graphs (about 15 and 45 minutes)
bash reproduce.sh selftest  # also the self test of clq.c against brute force
```
Needs python3 with numpy, and gcc with OpenMP.  `make_gens.py` (needs pynauty) is only used to regenerate the `gens_*.txt` files; the verifier does not trust them, it checks every permutation.

## Files

- `R5_13_241.txt`, `R7_20_949.txt`, `R9_17_1561.txt`: the graphs (format above).
- `build_lift.py`: rebuild from the definition and compare.  `verify_lift.py`: the verifier (adapted from the review's `check.py`).  `clq.c`: the exact search program (the review's, unchanged).  `selftest_clq.py`: its self test.  `make_gens.py`, `gens_*.txt`: automorphism generators.
- `reproduce.sh`, `SHA256SUMS`, `publish.json`, `CITATION.cff`, `LICENSE`, `logs/`.

## Credits and references

- R. Mathon, "Lower bounds for Ramsey numbers and association schemes", J. Combin. Theory Ser. B 42 (1987) 122-127: the cyclotomic covers.  We read secondary descriptions, not the paper.
- X. Xu and S. P. Radziszowski, "An improvement to Mathon's cyclotomic Ramsey colorings", Electronic J. Combin. 16 (2009) N1 (read in full): describes the construction; remark that higher-order cyclotomic relations are not much exploited.
- S. P. Radziszowski, "Small Ramsey Numbers", Electronic J. Combin. dynamic survey DS1, revision 18 (April 2026): the table of previous bounds, and rule 2.3.i, R(2k−1,l) ≥ 4R(k,l−1) − 3, used for the corollary.  This survey is also the source we used for R(9,17) ≥ 1411.
- X. Xu, Z. Xie and S. P. Radziszowski, "A constructive approach for the lower bounds on the Ramsey numbers R(s,t)", J. Graph Theory 47 (2004) 231-239: the previous R(9,17) ≥ 1411, obtained by gluing two copies of a 564-vertex graph (an unrelated construction).
- W. Su, H. Luo, G. Li and Q. Li, "Lower bounds of Ramsey numbers based on cubic residues", Discrete Math. 250 (2002) 197-209 (SLLL): cyclic cubic-residue graphs on Z_p; related in using cyclotomic classes but a different graph family.  Not read in full.
- E. Kuznetsov, "Computational lower limits on small Ramsey numbers", arXiv 1505.07186: R(5,13) ≥ 233.  The Leaps in Bounds tracker (daniel-munro/leaps-in-bounds) lists 929 for R(9,14) under the same source; 929 = 4·233 − 3.
- B. Jang, github.com/8rulerstar/ramsey-lower-bounds: R(7,20) ≥ 933, the best value when our graph was made.
- C. J. Beisel, "Explicit (5,13)-graphs on 240 vertices from cubic residues modulo 79, and a vertex-transitive non-Cayley witness for R(5,13) ≥ 241", note dated 3 December 2026, posted on the Ramsey Graph Repository (ramseygraphs.org/writeups); graph 5-13-240-1 there, uploaded 1 December 2026.  The first publication of R(5,13) ≥ 241.  Read in full on 17 December 2026.
- jamesal1, github.com/jamesal1/ramsey_records (Apache-2.0): R(5,13) ≥ 238 (25 November 2026) and ≥ 239 (2 December 2026), R(7,20) ≥ 1009 and R(9,14) ≥ 953 (6 December 2026), R(9,17) ≥ 1411 (10 December 2026).
- T. Heo, "A new lower bound R(5,24) ≥ 565 from two-block cyclotomic graphs", Zenodo 10.5281/zenodo.25317446 (17 December 2026): a related two-block construction; no bound at our cells.

## How AI was used

This work was directed by Peter J. Chrisbacher.  The search, the construction and the checks were carried out with AI coding agents (Anthropic's Claude Code), working under fixed rules: every claim needs independently written exact checks and a check of published results before any announcement.  The idea of merging the classes of Mathon's covers for off-diagonal cells came from an AI strategy review.  A separate AI review rebuilt each graph from the written definition with its own code, proved vertex-transitivity from checked generators, wrote `clq.c`, and ran the searches at three symmetry levels (all agreeing).  Another AI session searched for prior art, and a further AI review on 17 December 2026 repeated that search and found the earlier publications credited above, which is why the status of each bound is stated as it is.

## Changelog

- **v1.0 (17 December 2026).**  First public release.  The graphs, programs and checks are those of 28 November 2026 and have not changed.  The comparison with other published values was redone on 17 December 2026: R(9,17) ≥ 1561 is the one bound claimed as new; R(5,13) ≥ 241 is marked as an independent confirmation of Beisel's earlier bound; R(7,20) ≥ 949 is marked superseded (1009, jamesal1) and is not claimed; the corollary R(9,14) ≥ 961 is no longer claimed as ours.  `reproduce.sh` was rerun on 17 December 2026 and passes, and a freshly written exact program with no symmetry reduction confirmed clique number 4 and independence number 12 for the R(5,13) graph, and independence numbers 6 and 8 for the other two graphs.

## Glossary

- **Ramsey number R(s,t):** the smallest n such that every graph on n vertices has a clique of size s or an independent set of size t.  A graph on n vertices with no K_s and no independent t-set shows R(s,t) ≥ n + 1.  Since R(s,t) = R(t,s) (swap edges and non-edges), a graph with no independent s-set and no K_t shows the same thing.
- **Clique, K_k:** a set of k vertices that are all joined to each other.  **Independent set:** a set of vertices with no edges among them.
- **N0, M0:** the neighbors of vertex 0, and the non-neighbors of vertex 0 (vertex 0 itself excluded).
- **Vertex-transitive:** for any two vertices some symmetry (automorphism) of the graph moves one to the other.
- **Stabilizer, orbit:** the symmetries that keep a vertex in place, and the places a vertex can be moved to by a set of symmetries.
- **Primitive root g mod q:** a number whose powers give every nonzero residue mod q; log_g(x) is the exponent k with g^k = x.
- **Planted positive (control):** a run of the same search with the target one smaller, which is known to have an answer, to show the search can find one.
- **Nodes:** the number of branching steps a search program made, a measure of work.

## License

- Code (`build_lift.py`, `verify_lift.py`, `make_gens.py`, `selftest_clq.py`, `clq.c`, `reproduce.sh`): MIT.
- The graphs, the generator files and this text: CC BY 4.0.  No third-party data is redistributed here, so there is no `LICENSES/` folder (the earlier release had one for Google's input file).

## How to cite

See `CITATION.cff`.  No Zenodo record exists yet for this release; it will be added after upload.
