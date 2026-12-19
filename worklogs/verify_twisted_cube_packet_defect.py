"""Check the packet matrix and the correction to the registered cycle order."""

from math import gcd
from random import Random

from verify_positive_tree_branch_extension import cycles, inverse, product


def rank(rows, prime):
    basis = {}
    for v in rows:
        v = [n % prime for n in v]
        while any(v):
            pivot = next(i for i, a in enumerate(v) if a)
            if pivot not in basis:
                factor = pow(v[pivot], -1, prime)
                basis[pivot] = [a * factor % prime for a in v]
                break
            mul = v[pivot]
            v = [(a - mul * b) % prime for a, b in zip(v, basis[pivot])]
    return len(basis)


def indices(p):
    blocks = cycles(p)
    return blocks, {j: i for i, block in enumerate(blocks) for j in block}


def verify(t, z):
    n = len(t)
    s = product(t, t)
    a = product(s, t)
    aa = product(z, product(a, inverse(z)))
    y = product(a, product(inverse(z), inverse(s)))
    cc, left = indices(aa)
    ss, right = indices(s)
    pp, where = indices(t)
    comps = list(range(len(cc) + len(ss)))
    cut = set()
    for i in range(n):
        l, r = comps[left[i]], comps[len(cc) + right[i]]
        if l == r:
            cut.add(i)
        else:
            comps = [l if c == r else c for c in comps]
    comp = {c: j for j, c in enumerate(sorted(set(comps)))}
    matrix = [[0] * len(pp) for _ in comp]
    for i, c in enumerate(cycles(a)):
        site = c[0]
        j = where[site]
        matrix[comp[comps[left[z[site]]]]][j] += 3 // gcd(3, len(pp[j]))
    for i, c in enumerate(ss):
        j = where[c[0]]
        matrix[comp[comps[len(cc) + i]]][j] -= 2 // gcd(2, len(pp[j]))
    native = []
    for i in range(n):
        row = [0] * n
        for j in [i, t[i], s[i]]:
            row[j] += 1
        for j in [z[i], t[z[i]]]:
            row[j] -= 1
        native.append(row)
    for p in (2, 3, 5, 7):
        assert n - rank(native, p) >= len(matrix) - rank(matrix, p)
    reduced = list(range(n))
    correction = list(range(n))
    for c in cc:
        keep = [i for i in c if i not in cut]
        assert keep
        for i, j in zip(keep, keep[1:] + keep[:1]):
            reduced[i] = j
            run = []
            h = aa[i]
            while h in cut:
                run.append(h)
                h = aa[h]
            assert h == j
            ring = [j] + list(reversed(run))
            for src, dst in zip(ring, ring[1:] + ring[:1]):
                correction[src] = dst
    fixed = product(reduced, inverse(s))
    assert len(cycles(fixed)) + n == len(cycles(reduced)) + len(ss)
    assert fixed == product(correction, product(z, y))


if __name__ == "__main__":
    rng = Random(3802)
    for n in range(1, 29):
        for _ in range(8):
            verify(tuple(rng.sample(range(n), n)), tuple(rng.sample(range(n), n)))
    print("Checked four fields, the cotree correction, and the forest prefix for arbitrary cycle lengths.")
