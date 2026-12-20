"""Check both readings of the ordered component graph and the character calculation."""

from random import Random

from verify_monotone_coset_words import schedule
from verify_positive_three_letter_return import inv, mul, orbits
from verify_relative_power_words import power


def blocks(s, r, d):
    sites = [(i, j) for i, w in enumerate(d) for j in range(2 * w)]
    name = {v: k for k, v in enumerate(sites)}
    h = tuple(name[(i, j + 1) if j + 1 < 2 * d[i] else (s[i], 0)] for i, j in sites)
    t = tuple(
        name[
            (i, j + 2) if j + 2 < 2 * d[i] else ((s[i], 0) if j % 2 == 0 else (r[i], 1))
        ]
        for i, j in sites
    )
    return sites, h, t


def graph(sites, h, t, a, b):
    H, T = power(h, a), power(t, b)
    n = len(h)
    # The marked output gives ordered H and T lists with paired ports,
    # stripped of their original row numbering.
    heads = sorted(range(n), key=lambda v: (H[v], a[v]))
    tails = sorted(range(n), key=lambda v: (T[v], -b[v]))
    starts = [v for v, (_, j) in enumerate(sites) if j % 2]
    odd = sorted(starts, key=lambda v: (T[v], -b[v]))
    start_of = {
        heads.index(k): v
        for k, v in zip((x for x in tails if sites[T[x]][1] % 2), odd, strict=True)
    }
    edges = {}
    for k, v in enumerate(heads):
        key = sites[H[v]][0]
        left = (key, 0, sum(sites[H[x]][0] == key for x in heads[:k]))
        if k in start_of:
            i, j = sites[start_of[k]]
            right = (i, 2, j // 2)
        else:
            i, _ = sites[T[v]]
            right = (
                i,
                1,
                sum(
                    sites[T[x]][0] == i and sites[T[x]][1] % 2 == 0
                    for x in tails[: tails.index(v)]
                ),
            )
        edges[v] = left, right
    return edges


def read_s_component(sites, h, t, a, b):
    H = power(h, a)
    T = power(t, [k if j % 2 == 0 else 0 for (_, j), k in zip(sites, b, strict=True)])
    result = {}
    for c in orbits(h):
        for v in c:
            i = sites[H[v]][0]
            k = sum(sites[H[x]][0] == i and (H[x], a[x]) < (H[v], a[v]) for x in c)
            if sites[v][1] % 2:
                end = (sites[v][0], 2, sites[v][1] // 2)
            else:
                j = sites[T[v]][0]
                z = sum(
                    sites[x][1] % 2 == 0
                    and sites[T[x]][0] == j
                    and (T[x], -b[x]) < (T[v], -b[v])
                    for x in c
                )
                end = j, 1, z
            result[v] = (i, 0, k), end
    return result


def check(s, r, d, rng):
    sites, h, t = blocks(s, r, d)
    U = mul(inv(t), h)
    for k, (i, j) in enumerate(sites):
        prev = inv(r)[i]
        assert sites[U[k]] == ((i, j - 1) if j else (prev, 2 * d[prev] - 1))
    a, b = schedule(h, rng), schedule(t, rng)
    edges = graph(sites, h, t, a, b)
    assert edges == read_s_component(sites, h, t, a, b)
    # One integer assignment of block potentials.
    labels = [(1 << i) - (1 << inv(s)[i]) if j == 0 else 0 for i, j in sites]
    for v, (l, w) in edges.items():
        value = 0
        for p, length, sign in [(h, a[v], 1), (t, b[v], -1)]:
            x = v
            for _ in range(length):
                x = p[x]
                value += sign * labels[x]
        assert value == (1 << l[0]) - (1 << w[0])


def main():
    rng = Random(90123)
    for n in (1, 2, 4, 7, 13):
        for _ in range(12):
            s, r = (tuple(rng.sample(range(n), n)) for _ in range(2))
            check(s, r, [rng.randint(1, 4) for _ in range(n)], rng)
    print("Checked the two orders, endpoint graphs and potential substitution.")


if __name__ == "__main__":
    main()
