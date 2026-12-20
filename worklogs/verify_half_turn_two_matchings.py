"""From two noncrossing matchings to Klein orbits and the half-turn action."""

from itertools import product
from random import Random

from verify_all_commuting_registers import invariants
from verify_commuting_matching_expansion import reduce_word
from verify_commuting_tree_slope import ONE, S3
from verify_five_directed_returns import orbits, parts
from verify_maximum_cycle_defect import evaluate, graph_rows
from verify_order_on_run_ends import first
from verify_three_coefficients_free_mother import positive
from verify_two_cubic_banks import det
from verify_uniform_eight_cycle import cycles, inv, mul, perm, transitive


def nc(seq, rng):
    if not seq:
        return []
    j = rng.randrange(1, len(seq), 2)
    return [(seq[0], seq[j])] + nc(seq[1:j], rng) + nc(seq[j + 1 :], rng)


def oriented(w):
    return [(i, j) for i, j in enumerate(w) if i < j]


def test_split(h, z, l, w):
    n = len(z)
    k = n // 4
    j = mul(h, z)
    faces = parts(h)
    assert len(faces) == k + 1
    pairs = oriented(w)
    cols = [
        [int(i in c) - int(t in c) - int(z[i] in c) + int(z[t] in c) for c in faces[1:]]
        for i, t in pairs
    ]
    if det(cols) != 1:
        return False
    changed = False
    for bits in product([0, 1], repeat=k):
        ll = perm(
            n,
            *[
                (i, t) if x else (z[i], z[t])
                for x, (i, t) in zip(bits, pairs, strict=True)
            ],
        )
        ww = mul(z, ll, z)
        assert mul(ww, ll) == mul(w, l)
        pp = mul(h, ll)
        if cycles(pp) == 1:
            assert cycles(mul(pp, ww)) == k + 1
            assert mul(pp, z, ww) == j
            changed |= ll != l
    return changed


def check(l, w, z, deep):
    n = len(l)
    k = n // 4
    p = perm(n, list(range(n)))
    h = mul(p, l)
    j = mul(h, z)
    r = mul(z, l, w)
    assert mul(l, w) == mul(w, l) == mul(r, z) == mul(z, r)
    assert mul(r, r) == perm(n)
    assert all(len(o) == 4 for o in parts(z, r))
    assert mul(j, r) == mul(p, w)
    assert j == mul(p, z, w)
    assert cycles(mul(j, z)) == cycles(mul(j, r)) == k + 1
    rows = []
    for a, b in oriented(l):
        left = reduce_word(
            [i + 1 if w[i] > i else -1 - w[i] for i in range(a, b) if w[i] != i]
        )
        expected = {i + 1 for i, t in oriented(w) if (a < i < b) != (a < t < b)}
        assert {abs(i) for i in left} == expected and len(expected) == len(left)
        rows.append([z[b] + 1] + [-1 - i for i in reversed(range(a, b))])
    rows += [[i + 1 for i in o] for o in parts(w)]
    key = invariants(n, rows)
    face = graph_rows(w, h, z)
    assert key == invariants(n, face)
    if key[0] == 0:
        assert transitive(j, z)
    if cycles(j) != k + 1 or not transitive(j, z):
        return set()
    cyc = orbits(j)
    letters = {t: i + 1 for i, t in enumerate(sorted(set(cyc.values())))}
    g = [letters[cyc[i]] for i in range(n)]
    sq = [[1]] + [[-g[i], g[z[i]], -g[t], g[z[t]]] for i, t in oriented(w)]
    assert invariants(k + 1, sq) == key
    if key[0] == 0:
        assert transitive(j, r)
    result = {1}
    if test_split(h, z, l, w):
        result.add(2)
    if not deep:
        return result
    u = perm(2 * n, list(range(2 * n)))
    v = mul(*([u] * n))

    def ext(m):
        return m + tuple(range(n, 2 * n))

    y = mul(v, ext(w), v)
    hb = mul(u, ext(l))
    jb = mul(hb, ext(z))
    assert mul(y, v, ext(z)) == mul(v, inv(jb), u)
    assert cycles(mul(inv(y), hb)) == 2 * k + 1
    assert first(jb, range(n)) == ext(j)
    assert transitive(jb, ext(z))
    _, raw = positive(jb, ext(z), u, n)
    assert invariants(2 * n, raw) == key
    if k <= 3:
        for vals in product(S3, repeat=k):
            images = [ONE] * n
            for (i, t), x in zip(oriented(w), vals, strict=True):
                images[i] = x
                images[t] = inv(x)
            assert all(evaluate(images, row) == ONE for row in rows) == all(
                evaluate(images, row) == ONE for row in face
            )
            labels = [ONE] + list(vals)
            yval = [
                mul(inv(labels[g[i] - 1]), labels[g[z[i]] - 1]) if w[i] != i else ONE
                for i in range(n)
            ]
            assert all(evaluate(labels, row) == ONE for row in sq) == all(
                evaluate(yval, row) == ONE for row in rows
            )
    return result | {3}


def main():
    rng = Random(219)
    seen = set()
    for k in range(1, 6):
        n = 4 * k
        for i in range(250):
            v = rng.sample(range(n), n)
            x = nc(sorted(v[: 2 * k]), rng)
            y = nc(sorted(v[2 * k :]), rng)
            rng.shuffle(y)
            bridges = []
            for pair, q in zip(x, y, strict=True):
                bridges.extend(zip(pair, q[:: rng.choice([1, -1])], strict=True))
            seen |= check(perm(n, *x), perm(n, *y), perm(n, *bridges), i < 25)
    assert seen == {1, 2, 3}, seen
    print(
        "Half-turn action, rotated powers, square products and alternative tree splits verified."
    )


if __name__ == "__main__":
    main()
