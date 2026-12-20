"""Check the involution, directed map, contour and converse in right actions."""

from random import Random

from verify_alternating_transport_products import many
from verify_cross_cycle_label_exchanges import reduced_group
from verify_one_registration_planes import words
from verify_positive_to_three import Components, first, labels, universal
from verify_residue_complements import cycles, from_cycles, inv


def insert(p, i, x):
    assert len(p) == x
    p.append(p[i])
    p[i] = x


def connected(*perms):
    a = Components()
    for p in perms:
        for i, j in enumerate(p):
            a.link(i, j)
    return len({a(i) for i in range(len(perms[0]))}) == 1


def plane(p, q):
    return (
        connected(p, q)
        and len(cycles(p)) + len(cycles(q)) + len(cycles(many([p, q]))) == len(p) + 2
    )


def registration(p, q, t):
    assert plane(p, q) and plane(p, many([t, q, inv(t)]))
    assert len(cycles(t)) == len(cycles(p)) + len(cycles(q)) - 1
    _, s, d, rows, _ = words(p, q, t, 0)
    assert reduced_group(max(d.values()), rows) == ([], [])
    assert reduced_group(max(d.values()) + 1, s) == ([], [])


def expand(u, w, rng):
    n = len(u)
    p, q, t = list(u), list(many([w, inv(u), inv(w)])), list(inv(w))
    h = labels(p)
    graph = Components()
    for i in rng.sample(range(n), n):
        if graph.link(h[i], h[w[i]]):
            j = len(t)
            insert(p, i, j)
            insert(q, inv(q)[i], j)
            t.append(j)
    registration(p, q, t)
    old = len(t)
    for i in range(n):
        # i' first, then the fixed polygon connectors
        j = old + i
        p.append(j)
        q.append(j)
        t.append(i)
        t[i] = j
    for i in range(n):
        j = len(t)
        insert(p, t[inv(w)[i]], j)
        insert(q, t[i], j)
        t.append(j)
    for c in cycles(w):
        i = rng.choice(c)
        j = len(t)
        insert(p, i, j)
        insert(q, inv(q)[t[i]], j)
        t.append(j)
    registration(p, q, t)
    assert first(p, n) == u
    # Follow the fixed connector to find the next auxiliary arrow.
    read = []
    for i in range(n):
        fixed = next(
            k for k in range(old + n, old + 2 * n) if q[k] == t[i] or q[t[i]] == k
        )
        read.append(t[p[fixed]])
    assert inv(tuple(read)) == w
    return tuple(p), tuple(q), tuple(t)


def contract(p, q, t, n):
    # Number the ends of surviving arrows 2i,2i+1.
    sigma = tuple(x for i in range(len(p)) for x in (2 * p[i], 2 * q[i] + 1))
    tree = list(range(len(sigma)))
    for i, j in enumerate(t):
        if i == j:
            tree[2 * i], tree[2 * i + 1] = 2 * i + 1, 2 * i
    live = [i for i, j in enumerate(t) if i != j]
    order = live + [i for i, j in enumerate(t) if i == j]
    order = tuple(k for i in order for k in (2 * i, 2 * i + 1))
    sigma = first(many([order, sigma, tree, inv(order)]), 4 * n)
    assert len(cycles(sigma)) == n + 1
    return sigma


def transversal(sigma, pairs, switched):
    h = labels(sigma)
    # Binary independence of the sums yields a selection. Use recursion on
    # eliminating one column modulo a chosen edge.
    col = [(1 << h[a]) ^ (1 << h[b]) for a, b in pairs]
    alt = [(1 << h[c]) ^ (1 << h[d]) for c, d in switched]

    def full(vectors):
        basis = {}
        for v in vectors:
            while v and v.bit_length() in basis:
                v ^= basis[v.bit_length()]
            if not v:
                return False
            basis[v.bit_length()] = v
        return True

    columns = [x ^ y for x, y in zip(col, alt, strict=True)]
    assert full(columns)
    pick = []
    for j, x in enumerate(col):
        columns[j] = x
        if full(columns):
            pick.append(False)
        else:
            columns[j] = alt[j]
            assert full(columns)
            pick.append(True)
    return pick


def test_map(sigma, t):
    n = len(sigma) // 4
    pairs = [(2 * i, 2 * i + 1, 2 * j, 2 * j + 1) for i, j in enumerate(t) if i < j]
    assert len(pairs) == n
    a = from_cycles([(2 * i, 2 * i + 1) for i in range(2 * n)])
    b = from_cycles([(2 * i, 2 * t[i] + 1) for i in range(2 * n)])
    for g in (a, b):
        assert connected(sigma, g) and len(cycles(many([sigma, g]))) == n + 1
    v = {i: j + 1 for j, c in enumerate(cycles(sigma)) for i in c}
    rows = [(v[y], -v[x], v[z], -v[w]) for x, y, w, z in pairs] + [(1,)]
    assert reduced_group(n + 1, rows) == ([], [])
    # Convert back by making each head a separate q doublet.
    registration(sigma, a, tuple(i if i % 2 else 2 * t[i // 2] for i in range(4 * n)))
    left = transversal(
        sigma, [(x, y) for x, y, w, z in pairs], [(w, z) for x, y, w, z in pairs]
    )
    right = transversal(
        sigma, [(x, z) for x, y, w, z in pairs], [(w, y) for x, y, w, z in pairs]
    )
    old = list(range(4 * n))
    new = old.copy()
    change = old.copy()
    other = old.copy()
    for (x, y, w, z), i, j in zip(pairs, left, right, strict=True):
        if i:
            x, y, w, z = w, z, x, y
        if i != j:
            x, y, w, z = y, x, z, w
        old[x], old[y] = y, x
        new[x], new[z] = z, x
        change[x], change[y], change[z] = y, z, x
        other[w], other[y] = y, w
    c = many([sigma, old])
    d = many([c, change])
    assert len(cycles(c)) == len(cycles(d)) == 1
    assert d == many([sigma, new])
    assert many([d, other]) == many([sigma, b])


def main():
    rng = Random(10423)
    for k in (1, 2, 3, 5, 9):
        w, u = universal(k)
        for _ in range(3):
            p, q, t = expand(u, w, rng)
            n = len(w)
            s = contract(p, q, t, n)
            h = [i for i, j in enumerate(t) if i != j]
            test_map(s, tuple(h.index(t[i]) for i in h))
        print("Passed both registrations and contour at", n, "pairs.")


if __name__ == "__main__":
    main()
