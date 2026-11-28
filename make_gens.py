"""Optional helper (needs pynauty; the shipped gens_*.txt files were made with it, so you do not need to run this).
Writes generators of the automorphism group of each graph, one permutation per line (0-based images of 0..n-1).
verify_lift.py does not trust these files: it checks every permutation directly against the matrix.
usage: uv run --with pynauty python make_gens.py"""
import pynauty
for name in ["R5_13_241", "R7_20_949", "R9_17_1561"]:
    d = [int(c) for c in open(name + ".txt").read() if c in "01"]
    n = int(round(len(d) ** 0.5))
    adj = {v: [u for u in range(n) if d[v * n + u]] for v in range(n)}
    gens, m1, m2, orbs, norb = pynauty.autgrp(pynauty.Graph(n, adjacency_dict=adj))
    print(name, "n", n, "group order", m1 * 10 ** m2, "orbits", norb, "generators", len(gens))
    open("gens_" + name + ".txt", "w").write("".join(" ".join(map(str, g)) + "\n" for g in gens))
