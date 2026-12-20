"""Check freely moved sites and both reductions to the unrestricted price."""

from random import Random

from verify_decreasing_batch_resets import (
    base,
    dist,
    insert,
    inverse,
    mul,
    normalized_check,
    random_basis,
    read,
    strip,
    variation,
    word,
)


def coordinates(m, visits, v, k):
    n = len(visits)
    l = [
        mul(*(g for g, j in zip(v[:t], visits[:t], strict=True) if j < i))
        for t, i in enumerate(visits)
    ]
    z = [mul(h, p) for h, p in zip(l, k, strict=True)]
    initial, b = [], [None] * n
    previous = []
    for i in range(m):
        members = [t for t in range(n) if visits[t] == i]
        if members:
            previous = z[members[0]]
        initial.append(previous)
        for j, t in enumerate(members):
            nxt = members[min(j + 1, len(members) - 1)]
            b[t] = mul(inverse(l[t]), z[nxt])
    a = initial.copy()
    cost = variation([[]] + a) + variation([[]] + k)
    for t, i in enumerate(visits):
        assert a[i] == k[t]
        cost += dist(k[t], mul(inverse(v[t]), k[t])) + dist(k[t], b[t])
        a[i] = b[t]
        for j in range(i + 1, m):
            a[j] = mul(inverse(v[t]), a[j])
    return l, z, initial, cost


def compact(m, visits, v, k):
    l, z, _, price = coordinates(m, visits, v, k)
    times = sorted(range(len(visits)), key=lambda t: (visits[t], -t))
    c = [mul(l[t], v[t], inverse(l[t])) for t in times]
    state = times, c, [z[t] for t in times]
    _, s, _, cost = read(state)
    assert s == k and cost <= 2 * price
    if not k[0]:
        assert price <= 2 * cost
    for t, i in enumerate(visits):
        j = times.index(t)
        h = mul(*(c[p] for p in reversed(range(j)) if times[p] < t))
        assert h == l[t] and mul(inverse(h), c[j], h) == v[t]
        assert all(visits[r] < i for r in times[:j] if r < t)
    normalized_check(state)


def expand(m, visits, v, k):
    _, z, a, price = coordinates(m, visits, v, k)
    n = len(v)
    state = base(a, [list(range(n + 1, n + j + 2)) for j in range(m)])
    base_prefixes = read(state)[0]
    for t, i in enumerate(visits):
        gap = state[0].index(m - 1 - i) + 1
        state, _, _ = insert(state, [gap], [[], k[t]], [[], v[t]])
        assert state[2][gap] == mul(base_prefixes[i + 1], z[t])
    t, _, _ = state
    assert [sum(j < m for j in t[: t.index(m + s)]) - 1 for s in range(n)] == visits
    assert read(state)[3] <= 3 * m + 2 * price
    normalized_check(state)


def unrestricted(m, visits, rng):
    n = len(visits)
    size = m + n
    times = list(reversed(range(m)))
    for t, i in enumerate(visits):
        times.insert(times.index(m - 1 - i) + 1, m + t)
    state = (
        times,
        random_basis(size, rng),
        [[]] + [word(rng, size) for _ in range(size - 1)],
    )
    _, s, _, cost = read(state)
    v = [None] * n
    for t in reversed(range(n)):
        state, _, k, _, g = strip(state, m + t)
        assert k[1] == s[m + t]
        v[t] = g[1]
    _, _, _, price = coordinates(m, visits, v, s[m:])
    assert price <= 2 * cost


def main():
    rng = Random(95341)
    for m, visits in (
        (1, [0]),
        (3, [2] * 5),
        (5, [3, 1, 1, 1, 3, 2, 1]),
        (6, [3, 2, 1, 4, 5, 0]),
        (8, [7, 0, 7, 5, 0, 2, 2, 0]),
        (6, [rng.randrange(6) for _ in range(15)]),
    ):
        n = len(visits)
        for _ in range(3):
            v = random_basis(n, rng)
            k = [[]] + [word(rng, n) for _ in visits[1:]]
            for first in ([], word(rng, n)):
                k[0] = first
                compact(m, visits, v, k)
                expand(m, visits, v, k)
            unrestricted(m, visits, rng)
    print("Repeated site movements, state inverse and both unrestricted prices passed.")


if __name__ == "__main__":
    main()
