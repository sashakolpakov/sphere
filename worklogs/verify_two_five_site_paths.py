"""Verify the local replacements and their permutation and group identities."""

from itertools import permutations, product
from random import Random

from verify_five_site_signed_wires import PORTS, components, local, trace
from verify_residue_complements import cycles, inv, mul

ROT = (1, 0, 4, 2, 3, 7, 5, 6)
# Signs give the orientation, absolute values name ports from 1 through 8.
REPLACEMENTS = {
    "AB": ([(1, 8), (5, 4)], [-3, -7, 2, -6]),
    "CD": ([(3, -6), (7, -2)], [4, 8, 1, -5]),
    "AD": ([(5, -4), (7, 2)], [3, -8, -6, 1]),
    "BC": ([(5, -4), (7, 2)], [-8, 3, -1, 6]),
}


def port(i):
    k = abs(i) - 1
    v = tuple(8 * (k // 4) + t for t in PORTS[k % 4])
    return v if i > 0 else v[::-1]


def pair(mu, i, j):
    for x, y in zip(port(i), port(j), strict=True):
        assert mu[x] == x and mu[y] == y and x != y
        mu[x], mu[y] = y, x


def patch(key):
    inn, out = REPLACEMENTS[key]
    names = {}
    j = list(range(16))
    for a, b in inn:
        pair(j, a, b)
    for i, u in enumerate(out):
        names.update(zip(PORTS[i], port(u), strict=True))
        assert (abs(u) % 2 == 1) == ("ABCD"[i] in key)
    em = tuple(names[k] for k in range(8))
    assert sorted(em) == [i for i, v in enumerate(j) if i == v]
    pi = local(2, ROT)
    assert trace(mul(pi, j), em) == ROT
    assert len(cycles(mul(pi, j))) == 4 and components(pi, j) == 3
    return tuple(j), em


def group():
    values = list(permutations(range(3)))
    for inn, out in REPLACEMENTS.values():
        seen = set()
        for b, u, d, v in product(values, repeat=4):
            r = (mul(b, u), b, u, u, mul(d, v), d, v, v)

            def val(i, r=r):
                return r[i - 1] if i > 0 else inv(r[-i - 1])

            if any(val(i) != val(j) for i, j in inn):
                continue
            a, x, c, t = map(val, out)
            assert a == mul(x, c) and c == t and (a, x) not in seen
            seen.add((a, x))
        assert len(seen) == len(values) ** 2


def full(m, rng):
    keys = rng.choices(list(REPLACEMENTS), k=m)
    red = [
        4 * i + j + 1
        for i, key in enumerate(keys)
        for j, u in enumerate("ABCD")
        if u in key
    ]
    blue = [i for i in range(1, 4 * m + 1) if i not in red]
    rng.shuffle(blue)
    mu = list(range(8 * m))
    for x, y in zip(red, blue, strict=True):
        pair(mu, x, y * rng.choice((1, -1)))
    new = []
    em = []
    for i, key in enumerate(keys):
        j, p = patch(key)
        new.extend(16 * i + x for x in j)
        em.extend(16 * i + x for x in p)
    for i, j in enumerate(mu):
        new[em[i]] = em[j]
    pi = local(2 * m, ROT)
    assert components(pi, new) == components(local(m, ROT), mu)
    assert trace(mul(pi, new), em) == mul(local(m, ROT), mu)
    assert len(cycles(mul(pi, new))) == m + len(cycles(mul(local(m, ROT), mu)))
    # Recover pair candidates directly from the signed wiring.
    edges = []
    for i in range(2 * m):
        for key in ("AB", "CD", "AD"):
            inn = REPLACEMENTS[key][0]
            external = next(u for row in inn for u in row if abs(u) <= 4)
            k = new[8 * i + port(external)[0]] // 8
            if k == i or (key != "AD" and k < i):
                continue

            def ii(s, i=i, k=k):
                return i if s < 8 else k

            if all(
                new[8 * ii(x) + x % 8] == 8 * ii(y) + y % 8
                for a, b in inn
                for x, y in zip(port(a), port(b), strict=True)
            ):
                edges.append((i, k))
    assert all((2 * j, 2 * j + 1) in edges for j in range(m))
    assert all(sum(i in e for e in edges) <= 2 for i in range(2 * m))


def cycles_mod_three(m):
    n = 2 * m
    for directed in (True, False):
        mu = list(range(8 * n))
        c = [1 if directed or i % 2 == 0 else -1 for i in range(n)]
        labels = []
        for i in range(n):
            j = (i + 1) % n
            if directed:
                pair(mu, 4 * i + 1, -(4 * j + 4))
                pair(mu, 4 * i + 3, 4 * j + 2)
            elif i % 2:
                pair(mu, 4 * i + 3, -(4 * j + 2))
                pair(mu, 4 * j + 3, -(4 * i + 2))
            else:
                pair(mu, 4 * i + 1, 4 * j + 4)
                pair(mu, 4 * j + 1, 4 * i + 4)
            values = [c[i] * 2, c[i], c[i], c[i]]
            row = [0] * 8
            for (p, q), v in zip(PORTS, values, strict=True):
                row[p], row[q] = v, -v
            labels.extend(row)
        assert all((labels[i] - labels[j]) % 3 == 0 for i, j in enumerate(mu))


if __name__ == "__main__":
    group()
    rng = Random(55221)
    for n in (1, 2, 3, 8, 20):
        cycles_mod_three(n)
        for _ in range(30):
            full(n, rng)
    print("Verified four S3 substitutions and 150 signed systems")
