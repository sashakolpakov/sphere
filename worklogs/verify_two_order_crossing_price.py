"""Test the two walks for the optimized permutation crossing price."""

from itertools import pairwise
from random import Random

from verify_one_walk_free_group import check, inverse, mul
from verify_permutation_crossing_coordinates import coordinates, metric, read, row


def variation(words):
    return metric(mul(inverse(a), b) for a, b in pairwise(words))


def witnesses(t, basis, walk):
    # Only the version with no vacancy uses the last site in the basis.
    n = len(basis)
    assert not walk[0] and len(walk) == len(t)
    assert n in (len(t) - 1, len(t))
    spatial = [None] * len(t)
    active = {}
    for i, p in enumerate(t):
        h = mul(*(basis[j] for j in reversed(range(i)) if t[j] < p))
        spatial[p] = mul(inverse(h), walk[i])
        if i < n:
            active[i + 1] = mul(inverse(walk[i]), basis[i], walk[i])
    assert not spatial[t[0]]
    cost = metric(active.values()) + variation(walk) + variation(spatial)

    source = list(range(n, 0, -1))
    target = sorted(source, key=lambda j: t[j - 1])
    assert mul(*reversed(basis)) == mul(
        *(mul(spatial[t[j - 1]], active[j], inverse(spatial[t[j - 1]])) for j in target)
    )
    times = [walk[j - 1] for j in source] + [spatial[t[j - 1]] for j in target]
    normalized = [mul(inverse(times[0]), w) for w in times]
    assert check(source + [-j for j in target], normalized, active) <= 2 * cost

    # Supply the omitted final position and recover the permutation.
    recovered = [None] * len(t)
    if n < len(t):
        recovered[-1] = t[-1]
    positions = [p for p in range(len(t)) if p not in recovered]
    for j, p in zip(target, positions, strict=True):
        recovered[j - 1] = p
    assert recovered == t
    return spatial, active, cost


def vertical_to_walk(t, triples):
    u, v = row(t, triples)
    pars, z, again, _ = read(t, u, v)
    assert again == triples
    basis = []
    last = []
    for i, (p, q) in enumerate(pairwise(t)):
        signed = z[i] if p < q else inverse(z[i])
        assert signed == mul(inverse(pars[i, False]), u[i], pars[i, True])
        assert signed == mul(inverse(pars[i + 1, False]), v[i], pars[i + 1, True])
        basis.append(mul(signed, inverse(last)))
        last = signed
    walk = [inverse(pars[i, False]) for i in range(len(t))]
    spatial, active, cost = witnesses(t, basis, walk)
    if t[0] + 1 < len(t):
        assert not spatial[t[0] + 1]
    for i, p in enumerate(t):
        old = v[i - 1] if i else []
        if p + 1 < len(t):
            assert old == mul(inverse(spatial[p]), spatial[p + 1])
        if i < len(u):
            assert active[i + 1] == mul(u[i], inverse(old))
    assert cost <= 3 * sum(map(metric, triples))
    return basis, walk


def walk_to_vertical(t, basis, walk, final=None):
    spatial, active, cost = witnesses(t, basis, walk)
    spatial.append(spatial[-1] if final is None else final)
    old = [mul(inverse(spatial[p]), spatial[p + 1]) for p in t]
    assert not old[0]
    u = [mul(active[i + 1], old[i]) for i in range(len(t) - 1)]
    pars, z, triples, _ = read(t, u, old[1:])
    # Recover the same triples by solving the original crossing equations.
    _, _, free, _ = coordinates(t, z, iter([[]] * len(z)))
    _, rebuilt, _, again = coordinates(t, z, iter(pars[key] for key in free))
    assert (rebuilt, again) == (pars, triples)
    assert vertical_to_walk(t, triples) == (basis, walk)
    if final is None:
        assert sum(map(metric, triples)) <= 4 * cost
    return triples


def random_basis(n, rng):
    basis = [[j + 1] for j in range(n)]
    rng.shuffle(basis)
    if n > 1:
        for _ in range(n + 1):
            a, b = rng.sample(range(n), 2)
            basis[a] = mul(basis[a], inverse(basis[b]))
    return basis


def verify(t, rng):
    m = len(t)

    def word(rank):
        return mul(*([rng.choice((-1, 1)) * rng.randint(1, rank)] for _ in range(4)))

    if m > 1:
        z = random_basis(m - 1, rng)
        extra = (word(m - 1) for _ in range(m - 1))
        _, _, _, triples = coordinates(t, z, extra)
        basis, walk = vertical_to_walk(t, triples)
        walk_to_vertical(t, basis, walk)
        # Restore the exterior prefix too, for an exact round trip.
        _, v = row(t, triples)
        entries = dict(zip(t[1:], v, strict=True))
        end = mul(*(entries[p] for p in range(t[0] + 1, m)))
        assert walk_to_vertical(t, basis, walk, end) == triples

    basis = random_basis(m, rng)
    walk = [[]] + [word(m) for _ in range(m - 1)]
    spatial, _, cost = witnesses(t, basis, walk)
    g = [m + 1]
    padded = [0] + [p + 2 for p in t] + [1]
    extended = [g] + basis
    times = [[]] + walk + [g]
    positions, _, new_cost = witnesses(padded, extended, times)
    assert positions == [[], []] + [mul(inverse(g), x) for x in spatial]
    assert new_cost <= 2 * cost + 3
    walk_to_vertical(padded, extended, times)


def main():
    rng = Random(18609)
    for t in ([0], [0, 1], [1, 0], [1, 3, 0, 2], [3, 2, 1, 0], [3, 0, 5, 2, 4, 1]):
        verify(t, rng)
    for m in (3, 5, 8, 13, 23):
        for _ in range(5):
            verify(rng.sample(range(m), m), rng)
    print(
        "Two walks, both vertical conversions, costs, padding and registration passed."
    )


if __name__ == "__main__":
    main()
