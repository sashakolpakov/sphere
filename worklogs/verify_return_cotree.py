"""Read selected M strands, then recover both banks by free incidence brackets."""

from collections import Counter
from random import Random

from verify_positive_cycle_blocks import labels
from verify_positive_cycle_reflection import forest
from verify_two_hub_rotations import cyc, inv, mul, orbs


def records(T, E, M, rng, stats):
    f = labels(orbs(T, M))
    W = orbs(E, M)
    rng.shuffle(W)
    s = [rng.choice(z) for z in W]
    tree = forest(f, [(x, E[x]) for x in s])
    known = [(x, M[x]) for j, x in enumerate(s) if j not in tree]
    star = list(E)
    for x, y in known:
        star[x], star[y] = y, x
        star[E[x]], star[E[y]] = E[y], E[x]
    assert len(orbs(T, tuple(star))) == len(set(f.values())) - len(tree)
    stats["selected"] += len(known)
    stats["forest"] += len(tree)
    return known


def contours(T, E, known):
    star = list(E)
    for x, y in known:
        for a, b in ((x, y), (E[x], E[y])):
            assert star[a] == E[a] and star[b] == E[b]
            star[a] = b
            star[b] = a
    circuits = []
    seen = set()
    for x in range(len(E)):
        if x in seen:
            continue
        order = []
        i = x
        while i not in seen:
            seen.update([i, star[i]])
            if star[i] == E[i]:
                order.append(i)
            i = T[star[i]]
        assert i == x
        circuits.append(order)
    return star, circuits


def code(T, E, known, M):
    _, circuits = contours(T, E, known)
    out = []
    for w in circuits:
        pos = {v: i for i, x in enumerate(w) for v in (x, E[x])}
        for i, x in enumerate(w):
            j = pos[M[x]]
            assert j != i
            out.append(2 if j < i else int(M[x] == w[j]))
    return out


def decode(T, E, known, out):
    W, circuits = contours(T, E, known)
    symbols = iter(out)
    for w in circuits:
        stack = []
        for x in w:
            b = next(symbols)
            if b < 2:
                stack.append((x, b))
                continue
            y, straight = stack.pop()
            if not straight:
                y = E[y]
            W[x], W[y] = y, x
            W[E[x]], W[E[y]] = E[y], E[x]
        assert not stack
    assert next(symbols, None) is None
    return tuple(W)


def main():
    rng = Random(71717)
    stats = Counter()
    for m in range(1, 33):
        n = 2 * m
        for _ in range(24):
            A = tuple(rng.sample(range(n), n))
            v = rng.sample(A, n)
            h = cyc(n, *zip(v[::2], v[1::2]))
            p = mul(inv(A), h, A)
            E = tuple(2 * x + b for row in zip(h, p) for b, x in enumerate(row))
            M = cyc(2 * n, *[(2 * i + 1, 2 * A[i]) for i in range(n)])
            assert mul(M, E) == mul(E, M)
            for t in (0, 1):
                T = cyc(2 * n, *[(2 * i + 1, 2 * ((i + t) % n)) for i in range(n)])
                known = records(T, E, M, rng, stats)
                symbols = code(T, E, known, M)
                assert len(symbols) == 2 * (m - len(known))
                assert decode(T, E, known, symbols) == M
                stats["cases"] += 1
    print(stats)
    assert min(stats.values()) > 0


if __name__ == "__main__":
    main()
