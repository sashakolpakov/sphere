"""Check simultaneous compression of two consecutive powers in the free mother."""

from itertools import pairwise, permutations, product
from random import Random

from verify_residue_complements import clock, cycles, inv, mul
from verify_signed_run_compression import Record
from verify_three_active_roles import ids


def advance(w, i, d):
    for _ in range(d):
        i = w[i]
    return i


def build(w, z, d):
    n = len(w)
    r = Record(n)
    lab = {}
    for i in range(n):
        row = []
        for s, j in enumerate((i, z[i])):
            win = []
            for k in range(d[j] + 1 - s):
                tok = r.token(j)
                lab[j, s, k] = tok
                win.append(tok)
                j = w[j]
            row.append(win)
        r.runs.append(row)
    for i in range(n):
        r.rot[i] = [lab[i, s, k] for k in range(d[i] - 1, -1, -1) for s in (1, 0)] + [
            lab[i, 0, d[i]]
        ]
    return r, lab


def substitute(r, pairs):
    # Combine positive readings. A pair on the right is reversed
    # with both signs negative in the actual word.
    for pos in range(2):
        x = pairs[0][pos][0]
        used = {p[pos] for p in pairs}
        a = r.rot[x]
        k = next(i for i, t in enumerate(a) if t in used and a[i - 1] not in used)
        r.rot[x] = a[k:] + a[:k]
    r.runs = [[run, []] for row in r.runs for run in row]
    result = r.substitute(pairs, 0)
    r.runs = [[u[0], v[0]] for u, v in zip(r.runs[::2], r.runs[1::2], strict=True)]
    return result


def compress(r, lab, block, d):
    b = len(block)
    for i in range(1, b):
        uses = [(s, j) for s in range(2) for j in range(i, d + 1 - s)]
        pairs = [(lab[block[i - 1], s, j - 1], lab[block[i], s, j]) for s, j in uses]
        for (s, j), t in zip(uses, substitute(r, pairs), strict=True):
            lab[block[i], s, j] = t
    for i in range(b - 2, 0, -1):
        uses = [(s, j) for s in range(2) for j in range(i)]
        pairs = [(lab[block[i], s, j], lab[block[i + 1], s, j + 1]) for s, j in uses]
        for (s, j), t in zip(uses, substitute(r, pairs), strict=True):
            lab[block[i], s, j] = t


def recover(r, n):
    expanded = [[i] for i in range(n)]
    for row in r.defs:
        (a, b, c) = [t[0] for t, _ in row]
        assert c == len(expanded)
        expanded.append(expanded[a] + expanded[b])
    w, z, d = ([-1] * n for _ in range(3))

    def read(run):
        return [i for tok in run for i in expanded[tok[0]]]

    for left, right in r.runs:
        x, y = read(left), read(right)
        i = x[0]
        w[i], z[i], d[i] = x[1], y[0], len(x) - 1
    for left, right in r.runs:
        for run, extra in ((left, 1), (right, 0)):
            seq = read(run)
            assert len(seq) == d[seq[0]] + extra
            assert all(w[i] == j for i, j in pairwise(seq))
    return tuple(w), tuple(z), d


def check(w, z, d):
    n = len(w)
    a = tuple(advance(w, i, d[i]) for i in range(n))
    f = mul(w, a, inv(z), inv(a))
    if (
        len(set(ids(f, z))) > 1
        or sum(len(cycles(p)) for p in (f, z, mul(inv(f), z))) != n + 2
    ):
        return False
    y = mul(f, a, z)
    assert mul(y, a) == mul(a, y) and mul(y, inv(a)) == w
    assert len(cycles(w)) == len(set(ids(y, a)))
    for row in cycles(w):
        i = row[0]
        rotation = (row.index(a[i]) - 1) % len(row) + 1
        assert all(
            advance(w, j, rotation) == a[j] and (d[j] - rotation) % len(row) == 0
            for j in row
        )
    r, lab = build(w, z, d)
    assert r.verify() == 2 * sum(d) + n
    h = 0
    for orb in cycles(w):
        length = d[orb[0]]
        h += length
        assert all(d[i] == length for i in orb)
        for j in range(0, len(orb), length):
            compress(r, lab, orb[j : j + length], length)
    assert r.verify() <= 10 * n + 2 * h
    assert recover(r, n) == (w, z, d)
    return True


def main():
    for n in range(1, 5):
        for w, z in product(permutations(range(n)), repeat=2):
            for k in range(1, 5):
                check(w, z, [k] * n)
    rng = Random(154442)
    for n in (2, 3, 7, 11, 17):
        for k in (1, 2, n - 1, n, n + 1, 2 * n + 5):
            assert check(clock(n), tuple(range(n)), [k] * n)
        for _ in range(5):
            w = tuple(rng.sample(range(n), n))
            d = [0] * n
            z = list(range(n))
            # Join the cycles along a tree of disjoint transpositions.
            free = []
            possible = True
            for row in sorted(cycles(w), key=len, reverse=True):
                k = len(row) * rng.choice([1, 2, 3])
                for i in row:
                    d[i] = k
                if free:
                    u, v = free.pop(), row[0]
                    z[u], z[v] = v, u
                    free.extend(row[1:])
                elif any(i != j for i, j in enumerate(z)):
                    possible = False
                    break
                else:
                    free.extend(row)
            if possible:
                assert check(w, tuple(z), d)
    print("Verified the two run orders, joint substitutions, length bound and inverse.")


if __name__ == "__main__":
    main()
