"""Replay repeated-block returns and invert the normalized planar factorization."""

from dataclasses import dataclass
from functools import reduce

from verify_four_cycle_rotations import expand
from verify_unrestricted_dihedral_returns import (
    cycles,
    inverse,
    mul,
    orbit_labels,
    permutation,
    reduced,
    regina_group,
)


def count(p):
    return len(cycles(p))


def length(p):
    return len(p) - count(p)


def power(p, n):
    if n < 0:
        return power(inverse(p), -n)
    return reduce(mul, [p] * n, tuple(range(len(p))))


def conj(g, p):
    return mul(g, mul(p, inverse(g)))


def order_product(perms):
    """Multiply in displayed order, with later indices on the right."""
    return reduce(mul, perms)


@dataclass
class Stock:
    p: tuple
    u: tuple
    v: tuple
    transports: list
    sigma: list

    @property
    def m(self):
        return len(self.p)

    @property
    def k(self):
        return len(self.sigma[0])

    def lift(self, slots, transports=None):
        return tuple(
            slots[i] * self.k + (transports[i][j] if transports else j)
            for i in range(self.m)
            for j in range(self.k)
        )

    def site_permutations(self):
        slots = tuple(range(self.m))
        forward = permutation(self.m, [slots])
        return (
            self.lift(forward, self.transports),
            self.lift(self.p),
            self.lift(self.u),
            self.lift(self.v),
            self.lift(slots, self.sigma),
        )

    def rename(self, gauges):
        labels, _ = orbit_labels(self.u)
        g = [gauges[labels[i]] for i in range(self.m)]
        transports = [
            mul(g[(i + 1) % self.m], mul(t, inverse(g[i])))
            for i, t in enumerate(self.transports)
        ]
        sigma = [conj(h, s) for h, s in zip(g, self.sigma, strict=True)]
        new = Stock(self.p, self.u, self.v, transports, sigma)
        change = self.lift(tuple(range(self.m)), g)
        assert new.site_permutations() == tuple(
            conj(change, p) for p in self.site_permutations()
        )
        return new


def marked(stock):
    phi, p, u, v, tau = stock.site_permutations()
    n = len(phi)
    rotation = permutation(4 * n, [(i, n + i, 2 * n + i, 3 * n + i) for i in range(n)])
    other = permutation(
        4 * n, [(i, 3 * n + tau[i], 2 * n + i, n + tau[i]) for i in range(n)]
    )
    j = permutation(
        4 * n,
        [(i, 2 * n + j) for i, j in enumerate(tau)]
        + [(n + i, 3 * n + j) for i, j in enumerate(tau)],
    )
    x = (*[2 * n + i for i in phi], *[n + i for i in u], *p, *[3 * n + i for i in v])
    return x, rotation, other, j


def numeric_difference(stock):
    x, rotation, _, j = marked(stock)
    n = stock.k * stock.m
    assert count(x) + count(rotation) + count(mul(x, inverse(rotation))) == 4 * n + 2
    positive = order_product(
        [
            mul(t, inverse(s))
            for t, s in reversed(list(zip(stock.transports, stock.sigma, strict=True)))
        ]
    )
    negative = sum(
        length(order_product([stock.sigma[i] for i in reversed(circuit)]))
        for circuit in cycles(stock.p)
    )
    defect = stock.k * (
        count(stock.u)
        + count(stock.v)
        + stock.m
        - 2 * count(stock.p)
        - count(mul(stock.u, stock.v))
    )
    diff = count(mul(x, j)) - count(x)
    assert diff == count(positive) - 1 - negative - defect
    return diff


def native_test(stock, expected_free_rank=None):
    assert numeric_difference(stock) == 0
    x, rotation, other, j = marked(stock)
    raw_v = mul(x, inverse(rotation))
    w = mul(rotation, j)
    group_rank = stock.k * (stock.m - 1)
    n = stock.k * stock.m
    tau = stock.site_permutations()[-1]
    for a, b in [(x, inverse(rotation)), (x, other), (raw_v, w)]:
        assert orbit_labels(a, b)[1] == 1
        assert count(a) + count(b) + count(mul(a, b)) == 4 * n + 2
    assert count(x) == count(mul(x, j))
    # Convert C_i,D_i to the original a_(tau^-1 i),b_(tau^-1 i) coordinates.
    ti = inverse(tau)
    to_original = (*range(2 * n), *[2 * n + i for i in ti], *[3 * n + i for i in ti])
    canonical_v = conj(to_original, raw_v)
    cm, dm, ff = expand(tau, canonical_v)
    native_f = mul(ff, mul(dm, cm))
    assert count(native_f) == count(ff)
    data = reduced(cm, mul(cm, mul(dm, cm)), native_f, 0)
    full_group = regina_group(count(native_f) - 1, data[2])

    phi, p, u, v, tau = stock.site_permutations()
    rows = []
    for i in range(n):
        rows.append(
            [
                a
                for a in [
                    -i,
                    p[v[i]],
                    -v[i],
                    tau[p[v[i]]],
                    -tau[p[i]],
                    tau[u[i]],
                    -tau[i],
                    phi[i],
                ]
                if a
            ]
        )
    small_group = regina_group(n - 1, rows)
    if expected_free_rank is None:
        expected_free_rank = group_rank
    for grp in (full_group, small_group):
        assert grp.countRelations() == 0 and grp.countGenerators() == expected_free_rank


def normalized(stock):
    """Delete one directed edge per Cu circuit and choose gauges on the resulting tree."""
    m, k = stock.m, stock.k
    unit = tuple(range(k))
    c = permutation(m, [list(range(m))])
    lab, size = orbit_labels(stock.u)
    tree = [[] for _ in range(size)]
    for row in cycles(mul(c, stock.u)):
        for i in row[1:]:
            e = stock.u[i]
            src, dst = lab[e], lab[c[e]]
            tr = stock.transports[e]
            tree[src].append((dst, inverse(tr)))
            tree[dst].append((src, tr))
    assert sum(map(len, tree)) == 2 * (size - 1)
    gauges = {lab[0]: unit}
    stack = [lab[0]]
    while stack:
        b = stack.pop()
        for nb, move in tree[b]:
            if nb not in gauges:
                gauges[nb] = mul(gauges[b], move)
                stack.append(nb)
    assert len(gauges) == size
    new = stock.rename(gauges)
    assert sum(map(length, new.transports)) == k - 1
    return new


def block_forest(stock):
    """Return the preorder, parent and count of parent letters to the right."""
    lab, _ = orbit_labels(stock.u)
    sequence = list(reversed(lab))
    bounds = {
        b: (sequence.index(b), len(sequence) - 1 - sequence[::-1].index(b)) for b in lab
    }
    preorder = sorted(bounds, key=lambda b: bounds[b][0])
    parents = {}
    for b in preorder:
        left, right = bounds[b]
        containers = [a for a in preorder if bounds[a][0] < left < bounds[a][1]]
        if containers:
            parent = max(containers, key=lambda a: bounds[a][0])
            assert right < bounds[parent][1]
            parents[b] = (
                parent,
                sequence[right + 1 : bounds[parent][1] + 1].count(parent),
            )
    return lab, preorder, parents


def planar_factorization(stock):
    assert numeric_difference(stock) == 0
    stock = normalized(stock)
    phi, p, u, _, tau = stock.site_permutations()
    m, k = stock.m, stock.k
    assert count(phi) == 1 and count(mul(phi, u)) == k * (m - count(stock.u)) + 1
    assert orbit_labels(mul(phi, p), mul(u, inverse(p)))[1] == 1
    lab, preorder, parents = block_forest(stock)
    packet = {b: inverse(stock.sigma[lab.index(b)]) for b in preorder}
    unit = tuple(range(k))
    powers = {
        b: [len(row) for row in cycles(stock.p) if lab[row[0]] == b] for b in preorder
    }
    assert all(1 in block for block in powers.values())
    delta = sum(length(power(packet[b], a)) for b in preorder for a in powers[b])

    factors = []
    prefix = unit
    for i in reversed(range(m)):
        factors.append(conj(prefix, stock.transports[i]))
        prefix = mul(prefix, packet[lab[i]])
    ancestors = {}
    for b in preorder:
        if b in parents:
            parent, after = parents[b]
            ancestors[b] = mul(ancestors[parent], power(packet[parent], -after))
        else:
            ancestors[b] = unit
        qb = conj(ancestors[b], packet[b])
        factors.extend(power(qb, a) for a in powers[b])
    holonomy = order_product(
        [mul(stock.transports[i], packet[lab[i]]) for i in reversed(range(m))]
    )
    assert order_product(factors) == holonomy
    assert count(holonomy) == 1 + delta
    assert orbit_labels(*factors)[1] == 1
    assert sum(map(length, factors)) + length(holonomy) == 2 * k - 2

    # Decode from the factors and slot data alone.
    learned = {}
    ancestors = {}
    pos = m
    for b in preorder:
        if b in parents:
            parent, after = parents[b]
            ancestors[b] = mul(ancestors[parent], power(learned[parent], -after))
        else:
            ancestors[b] = unit
        singleton = factors[pos + powers[b].index(1)]
        learned[b] = conj(inverse(ancestors[b]), singleton)
        pos += len(powers[b])
    recovered = [None] * m
    prefix = unit
    for i, old in zip(reversed(range(m)), factors[:m], strict=True):
        recovered[i] = conj(inverse(prefix), old)
        prefix = mul(prefix, learned[lab[i]])
    assert pos == len(factors) and learned == packet and recovered == stock.transports
    assert count(mul(phi, inverse(tau))) == count(holonomy)


def full_extension(q):
    """Return full H such that c(Hq)=1+|q|."""
    joins = permutation(len(q), [[row[0] for row in cycles(q)]])
    h = mul(joins, inverse(q))
    assert count(h) == 1 and count(mul(h, q)) == 1 + length(q)
    return h


def main():
    for m, k, sigma in [
        (2, 3, (1, 0, 2)),
        (2, 4, (2, 3, 0, 1)),
        (3, 4, (1, 2, 0, 3)),
        (4, 3, (2, 1, 0)),
        (2, 1, (0,)),
        (6, 6, (1, 0, 3, 4, 2, 5)),
    ]:
        slots = permutation(m, [list(range(m))])
        ident = tuple(range(k))
        h = permutation(k, [list(range(k))])
        example = Stock(
            inverse(slots), inverse(slots), slots, [ident] * (m - 1) + [h], [sigma] * m
        )
        native_test(example)

    # Numerical exclusion when the third power of the registration crosses the clock.
    slot_cycle = permutation(3, [[0, 1, 2]])
    packet_clock = permutation(8, [list(range(8))])
    crossing = permutation(8, [[0, 4], [2, 6]])
    neg = Stock(
        inverse(slot_cycle),
        inverse(slot_cycle),
        slot_cycle,
        [tuple(range(8))] * 2 + [packet_clock],
        [crossing] * 3,
    )
    assert numeric_difference(neg) < 0

    k = 6
    ident = tuple(range(k))
    # The three pair transports do not commute; nested blocks include a proper child.
    m = 5
    u = permutation(m, [(0, 4, 2)])
    p = permutation(m, [(0, 2)])
    outer = permutation(k, [(0, 1)])
    one = permutation(k, [(1, 2)])
    two = permutation(k, [(2, 3)])
    sigma = [outer, one, outer, two, outer]
    q = order_product(list(reversed(sigma)))
    assert length(q) == 3
    sample = Stock(p, u, inverse(p), [ident] * (m - 1) + [full_extension(q)], sigma)
    planar_factorization(sample)
    labels, _ = orbit_labels(u)
    gauges = {
        labels[0]: permutation(k, [(0, 4, 5)]),
        labels[1]: permutation(k, [(0, 3), (1, 5)]),
        labels[3]: permutation(k, [(1, 2, 5)]),
    }
    planar_factorization(sample.rename(gauges))

    # Actual passes with independent registrations and nonconstant windings.
    slot_unit = tuple(range(3))
    sigma = [outer, one, two]
    h = full_extension(order_product(list(reversed(sigma))))
    successful = Stock(slot_unit, slot_unit, slot_unit, [ident, ident, h], sigma)
    native_test(successful, 0)
    changed = successful.rename({i: g for i, g in enumerate(gauges.values())})
    native_test(changed, 0)
    planar_factorization(changed)
    print(
        "Verified six factorial-family native ranks, two trivial native groups, and three packet factorization round trips."
    )


if __name__ == "__main__":
    main()
