"""Direct checks for arbitrary oriented red and blue noncrossing chord systems."""

from itertools import product
from random import Random

from verify_all_commuting_registers import invariants
from verify_alternating_paired_products import back, literal, read
from verify_paired_activations import det
from verify_positive_three_letter_return import (
    cycles,
    inv,
    mul,
    orbits,
    perm,
    transitive,
)
from verify_single_group_walks import single, tables


def chords(sites, rng):
    if not sites:
        return []
    j = rng.randrange(1, len(sites), 2)
    a, b = sites[0], sites[j]
    return (
        [(a, b) if rng.randrange(2) else (b, a)]
        + chords(sites[1:j], rng)
        + chords(sites[j + 1 :], rng)
    )


def path_rows(red, blue):
    n = 4 * len(red)
    changes = [0] * n
    for i, (p, u) in enumerate(red, 1):
        changes[p], changes[u] = i, -i
    rows = []
    for i, (w, q) in enumerate(blue, 1):
        steps = [
            changes[t % n] for t in range(w + 1, w + (q - w) % n) if changes[t % n]
        ]
        rows.append(steps + [-i])
    return rows


def matrix(words):
    return [[w.count(i) - w.count(-i) for i in range(1, len(words) + 1)] for w in words]


def check(red, blue, full=False):
    r = len(red)
    n = 4 * r
    pairs = [(p, w, u, q) for (p, u), (w, q) in zip(red, blue, strict=True)]
    H = perm(n, list(range(n)))
    P = perm(n, *pairs)
    D = mul(P, H)
    M = perm(n, *(c for p, w, u, q in pairs for c in ((p, w), (q, u))))
    N = perm(n, *(c for p, w, u, q in pairs for c in ((p, q), (w, u))))
    assert mul(M, P) == perm(n, *blue)
    assert mul(N, P) == perm(n, *red)
    assert cycles(mul(M, D)) == cycles(mul(N, inv(D))) == r + 1
    raw = path_rows(red, blue)
    dual = path_rows([(q, w) for w, q in blue], red)
    assert matrix(raw) == list(map(list, zip(*matrix(dual), strict=True)))
    faces = list(orbits(D))
    letter = {t: j + 1 for j, c in enumerate(faces) for t in c}
    rows = [[-letter[w], letter[p], -letter[q], letter[u]] for p, w, u, q in pairs] + [
        [1]
    ]
    if len(faces) <= 4:
        for tail in product(range(6), repeat=len(faces) - 1):
            h = (0, *tail)
            if not literal(rows, h):
                continue
            y = [h[letter[t] - 1] for t in range(n)]
            z = [read([back[y[w]], y[p]]) for p, w, u, q in pairs]
            b = [read([y[q], back[y[p]]]) for p, w, u, q in pairs]
            assert literal(raw, z)
            assert literal([w[:-1][::-1] + [w[-1]] for w in dual], b)
    if transitive(D, M) and len(faces) == r + 1:
        assert invariants(r, raw) == invariants(r + 1, rows)
        if r <= 4:
            for z in product(range(6), repeat=r):
                if not literal(raw, z):
                    continue
                labels = [None] * n
                for (p, w, u, q), a in zip(pairs, z, strict=True):
                    labels[p] = labels[q] = a
                    labels[u] = labels[w] = back[a]
                assert all(read(labels[i] for i in c) == 0 for c in orbits(mul(M, D)))
                values = {1: 0}
                queue = [1]
                for j in queue:
                    for i in faces[j - 1]:
                        k = letter[M[i]]
                        v = read((values[j], labels[M[i]]))
                        if k not in values:
                            values[k] = v
                            queue.append(k)
                        assert values[k] == v
                assert literal(rows, [values[i + 1] for i in range(len(faces))])
    if det(matrix(raw)) == 0:
        return
    assert transitive(D, M) and transitive(D, N)
    assert len(faces) <= r + 1
    if len(faces) != r + 1:
        return
    order = [i for p, w, u, q in pairs for i in (w, p, q, u)]
    slots = [[i for i in order if letter[i] == j + 1] for j in range(len(faces))]
    rotations = [[seq.index(i) for i in f] for seq, f in zip(slots, faces, strict=True)]
    rotations[0].append(len(slots[0]))
    t, pair, right = single(rows, rotations)
    # Recover D by following source orders and skipping the pin.
    sources = {2 * i + int(rows[i // 4][i % 4] < 0): x for i, x in enumerate(order)}
    source = {i: k for k, i in sources.items()}
    recovered = []
    for i in range(n):
        j = t[source[i]]
        if j not in sources:
            j = t[j]
        recovered.append(sources[j])
    assert mul(inv(P), tuple(recovered)) == H
    assert len(t) == 8 * r + 2
    if full:
        for words in tables(t, pair, right):
            assert invariants(
                max(abs(i) for w in words for i in w), words
            ) == invariants(r + 1, rows)


def main():
    rng = Random(77211)
    check([(0, 1)], [(2, 3)], True)
    check([(0, 2)], [(1, 3)], True)
    for r in range(1, 10):
        for _ in range(18):
            sites = range(4 * r)
            a = sorted(rng.sample(sites, 2 * r))
            b = sorted(set(sites) - set(a))
            red = chords(a, rng)
            blue = chords(b, rng)
            rng.shuffle(blue)
            check(red, blue)
    print(
        "Verified ordered red and blue substitutions, transpose, rotations and signed mother."
    )


if __name__ == "__main__":
    main()
