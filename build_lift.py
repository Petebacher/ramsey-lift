"""Rebuild the three lifted cyclotomic graphs X(q,e,S) from their definition, standard library only, and check
that each equals the shipped file entry by entry.

Definition. q prime, e a divisor of q-1 with (q-1)/e even, g a primitive root mod q, S a subset of Z_e.
Vertices (a,i), a in GF(q) or infinity, i in Z_e. Vertex (a,i) has index i*(q+1)+a, with a = 0..q-1 the field
element and a = q standing for infinity (so infinity is last inside each block of q+1).
(a,i) and (b,j) with a != b are adjacent iff (log_g(b-a) + i + j) mod e lies in S, where the logarithm is read
as 0 when a or b is infinity. Vertices with the same a are never adjacent. Because (q-1)/e is even,
log_g(-1) = 0 mod e, so the relation is symmetric.

Shipped file format (the layout of the earlier R(9,17) release): n rows of n entries 0/1 separated by single
spaces, no header line. The compact form (header line n, then rows without spaces) is what the exact checker
reads; both forms and their sha256 values are printed.

usage: python3 build_lift.py            rebuild all three and compare with the shipped files
       python3 build_lift.py --write    also write the files (only needed if they are missing)
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
# claim, file, q, e, S, g
CASES = [
    ("R(5,13) >= 241", "R5_13_241.txt", 79, 3, (0,), 3),
    ("R(7,20) >= 949", "R7_20_949.txt", 157, 6, (0, 1, 2, 4), 5),
    ("R(9,17) >= 1561", "R9_17_1561.txt", 311, 5, (0, 1, 3), 17),
]


def is_primitive_root(g, q):
    x = 1
    for k in range(1, q):
        x = x * g % q
        if x == 1:
            return k == q - 1
    return False


def build(q, e, S, g):
    assert all(q % d for d in range(2, int(q ** 0.5) + 1)), "q must be prime"
    assert (q - 1) % e == 0 and ((q - 1) // e) % 2 == 0
    assert is_primitive_root(g, q), "g is not a primitive root mod q"
    log = [None] * q
    x = 1
    for k in range(q - 1):
        log[x] = k
        x = x * g % q
    assert log[q - 1] % e == 0
    Sset = set(S)
    n = (q + 1) * e
    # cls[a][b] = log(b-a) mod e for finite a != b, 0 if one of them is infinity, None on the diagonal
    cls = [[None] * (q + 1) for _ in range(q + 1)]
    for a in range(q):
        for b in range(q):
            if a != b:
                cls[a][b] = log[(b - a) % q] % e
        cls[a][q] = 0
        cls[q][a] = 0
    rows = [None] * n
    for i in range(e):
        for a in range(q + 1):
            r = []
            for j in range(e):
                for b in range(q + 1):
                    c = cls[a][b]
                    r.append(0 if c is None else int((c + i + j) % e in Sset))
            rows[i * (q + 1) + a] = r
    for u in range(n):
        assert rows[u][u] == 0
        for v in range(u):
            assert rows[u][v] == rows[v][u]
    return rows


def spaced(rows):
    return "".join(" ".join(map(str, r)) + "\n" for r in rows)


def compact(rows):
    return str(len(rows)) + "\n" + "".join("".join(map(str, r)) + "\n" for r in rows)


def sha(s):
    return hashlib.sha256(s.encode()).hexdigest()


def read_matrix(path):
    d = [c for c in open(path).read() if c in "01"]
    n = int(round(len(d) ** 0.5))
    assert n * n == len(d)
    return [[int(c) for c in d[i * n:(i + 1) * n]] for i in range(n)]


def main():
    write = "--write" in sys.argv
    ok = True
    for claim, fname, q, e, S, g in CASES:
        rows = build(q, e, S, g)
        n = len(rows)
        deg = sorted(set(sum(r) for r in rows))
        path = os.path.join(HERE, fname)
        if write:
            open(path, "w").write(spaced(rows))
        shipped = read_matrix(path)
        same = shipped == rows
        ok = ok and same
        print(f"{claim}: X({q},{e},{{{','.join(map(str, S))}}}), g = {g}: {n} vertices, degree {deg}, "
              f"{sum(map(sum, rows)) // 2} edges")
        print(f"  sha256 shipped-format {sha(spaced(rows))}  {fname}")
        print(f"  sha256 compact-format {sha(compact(rows))}  (header line n, rows without spaces)")
        print(f"  rebuilt graph equals shipped file entry by entry: {same}")
    print("BUILD PASSED" if ok else "BUILD FAILED")
    sys.exit(0 if ok else 1)


main()
