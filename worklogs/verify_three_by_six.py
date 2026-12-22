"""Check the six-copy construction with right actions, including word readback."""

from collections import Counter
from random import Random

from verify_bounded_commutator import connected
from verify_positive_to_three import face, labels, many, universal
from verify_residue_complements import cycles, from_cycles, inv


def check(p, b, nielsen=False):
    n = len(p)
    pi, bi = inv(p), inv(b)
    q = many((b, p, bi))
    qi = inv(q)
    o, z, u, v, s, t = [range(j * n, (j + 1) * n) for j in range(6)]
    j = from_cycles([(i, u[i], v[pi[i]]) for i in o] + [(z[i], s[i], t[i]) for i in o])
    k = from_cycles([(i, s[i], t[qi[i]]) for i in o] + [(z[i], u[i], v[i]) for i in o])
    r = (
        tuple(b)
        + tuple(z[bi[i]] for i in o)
        + tuple(s[bi[i]] for i in o)
        + tuple(t[bi[i]] for i in o)
        + tuple(u[b[i]] for i in o)
        + tuple(v[b[i]] for i in o)
    )
    assert many((k, r)) == many((r, j))
    f = face(j, r)
    assert f == tuple(z[pi[i]] for i in o) + tuple(q) + tuple(s) + tuple(
        v[p[i]] for i in o
    ) + tuple(u) + tuple(t[qi[i]] for i in o)
    assert len(cycles(f)) == n + 2 * len(cycles(p)) + len(cycles(face(p, b)))
    assert r[:n] == b and many((j, k, j))[:n] == p
    colour = (0, 0, 1, 2, 1, 2)
    for i in range(6 * n):
        assert colour[j[i] // n] == (colour[i // n] + 1) % 3 == colour[k[i] // n]
        assert colour[r[i] // n] == colour[i // n]
        if i >= 2 * n:
            assert r[i] != i == r[r[i]]

    letter = labels(j)
    old = labels(p)
    for i in o:
        for a, x in [(s[i], b[i]), (t[i], p[b[i]])]:
            assert r[r[a]] == a
            assert letter[a] == z[i] and letter[r[a]] == x

    def read(i):
        j0 = letter[i]
        if j0 < n:
            return old[j0] + 1
        return -old[b[j0 - n]] - 1

    for row in cycles(b):
        word = [old[i] + 1 for i in row]
        assert [read(i) for i in row] == word
        reverse = [z[bi[i]] for i in reversed(row)]
        assert all(r[i] == a for i, a in zip(reverse, reverse[1:] + reverse[:1]))
        assert [read(i) for i in reverse] == [-x for x in reversed(word)]
    if nielsen:
        assert n % 9 == 0
        h = n // 9
        connected(j, k)
        # The coefficient pair alone recovers the six symbols after one choice.
        sym = {0: 0}
        queue = [0]
        for i in queue:
            for a, code in [(j, (2, 4, 3, 0, 5, 1)), (k, (4, 2, 3, 1, 5, 0))]:
                idx = a[i]
                val = code[sym[i]]
                if idx not in sym:
                    sym[idx] = val
                    queue.append(idx)
                assert sym[idx] == val
        assert all(sym[i] == i // n for i in range(6 * n))
        assert all(sym[r[i]] == (0, 1, 4, 5, 2, 3)[sym[i]] for i in range(6 * n))
        ji = inv(j)
        for i in o:
            assert ji[k[i]] == z[i] and k[j[i]] == v[i] and j[k[i]] == t[i]
            assert k[t[i]] == q[i] and j[v[i]] == p[i]
        assert all(len(row) % 2 == 0 for row in cycles(f) if row[0] < 2 * n)
        assert len(cycles(f)) == 18 * h + 2
        assert Counter(map(len, cycles(r))) == {2: 24 * h, 3: 2 * h}


if __name__ == "__main__":
    rng = Random(436)
    for n in range(1, 40):
        for _ in range(4):
            check(tuple(rng.sample(range(n), n)), tuple(rng.sample(range(n), n)))
    for d in (1, 2, 3, 4, 5, 19, 101, 997):
        check(*universal(d), nielsen=True)
    print(
        "Verified the six-copy identities and the three-block actions through",
        54 * d,
        "cosets.",
    )
