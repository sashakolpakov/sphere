"""Check the equal-difference reduction and component joins."""

from random import Random

from verify_cross_cycle_label_exchanges import reduced_group
from verify_fixed_coset_joins import first
from verify_inverse_flag_transfer import (
    action,
    arrows_and_orders,
    cut_walks,
    delete_walks,
)
from verify_one_conjugator_words import count, positive
from verify_register_first_return import hom
from verify_residue_complements import cycles, from_cycles, inv, mul
from verify_simultaneous_forest import orbits


def equality(r, c):
    assert len(cycles(r)) + len(cycles(c)) + len(cycles(mul(r, c))) == len(
        r
    ) + 2 * count(r, c)


def split(a, b, h):
    k = mul(inv(b), a)
    p = mul(inv(a), h, a)
    r = from_cycles([[j for i in row for j in (2 * i, 2 * i + 1)] for row in cycles(k)])
    c = tuple(j for i in range(len(a)) for j in (2 * h[i], 2 * p[i] + 1))
    ia = inv(a)
    d = tuple(j for i in range(len(a)) for j in (2 * ia[i] + 1, 2 * a[i]))
    equality(r, c)
    equality(r, d)
    assert mul(c, d) == mul(d, c)
    assert count(r, c) == 1
    keep = tuple(i for i, j in enumerate(c) if i != j)
    assert count(r, d) == count(first(r, keep), first(d, keep))
    assert len(cycles(first(r, keep))) == len(cycles(r))
    # Reinsert transpositions in reverse order, each splitting a circuit.
    rd = list(mul(r, tuple(i if i == c[i] else d[i] for i in range(len(r)))))
    for i in reversed(range(len(r))):
        if i == c[i] and i < d[i]:
            n = len(cycles(rd))
            rd[i], rd[d[i]] = rd[d[i]], rd[i]
            assert len(cycles(rd)) == n + 1
    return (
        first(r, keep),
        first(c, keep),
        first(d, keep),
        tuple(i % 2 == 0 for i in keep),
    )


def gradients(r, c, d):
    name = {i: j for j, row in enumerate(cycles(r), 1) for i in row}
    rows = [
        [name[c[i]], -name[i], name[d[i]], -name[c[d[i]]]]
        for i in range(len(r))
        if i == min(i, c[i], d[i], c[d[i]])
    ]
    components = orbits(r, d)
    rows.extend([name[i]] for i in set(components))
    return len(cycles(r)), rows


def inverse(r, c, d, red, small):
    equality(r, c)
    equality(r, d)
    assert count(r, c) == 1
    assert mul(c, d) == mul(d, c)
    assert all(red[c[i]] == red[i] != red[d[i]] for i in range(len(r)))
    h = tuple(c[i] if red[i] else i for i in range(len(r)))
    a, b = d, mul(d, inv(r))
    prog = positive(a, b, h)
    grad = gradients(r, c, d)
    if small:
        assert hom(*grad, {}) == hom(*prog, {})
    else:
        assert not reduced_group(*grad)[0]
        assert not reduced_group(*prog)[0]


def step(r, c, d, red):
    comp = orbits(r, d)
    i = next(i for i in range(len(c)) if comp[i] != comp[c[i]])
    j = c[i]
    a, b, u, v = range(len(r), len(r) + 4)
    rows = []
    for row in cycles(r):
        new = []
        for x in row:
            if x == j:
                new.append(b)
            new.append(x)
            if x == i:
                new.extend((a, u, v))
        rows.append(new)
    out = (
        from_cycles(rows),
        c + (b, a, v, u),
        d + (u, v, a, b),
        red + (True, True, False, False),
    )
    assert count(out[0], out[2]) == len(set(comp)) - 1
    return out


def main():
    rng = Random(4232)
    tried = set()
    for n in (4, 8):
        c = tuple(i ^ 1 for i in range(n))
        d = tuple(i ^ 2 for i in range(n))
        red = tuple(not i & 2 for i in range(n))
        for _ in range(90):
            r = tuple(rng.sample(range(n), n))
            if count(r, c) != 1:
                continue
            if any(
                len(cycles(r)) + len(cycles(mul(r, j))) != n // 2 + 2 * count(r, j)
                for j in (c, d)
            ):
                continue
            inverse(r, c, d, red, True)
            tried.add(hom(*gradients(r, c, d), {}) > 1)
    assert tried == {True, False}
    joins = 0
    for n in (1, 4, 8):
        table = tuple(tuple(i ^ (j % n) for i in range(n)) for j in (0, 1, 2, 4))
        edges, orders, words = arrows_and_orders(table, delete_walks(table, rng))
        cut_walks(edges, orders, words)
        r, s, occ = action(n, edges, orders, words)
        plus = [i for i, e in enumerate(occ) if edges[e][0] < n]
        minus = list(map(s.__getitem__, plus))
        a = tuple(plus.index(r[i]) for i in plus)
        b = inv(tuple(minus.index(r[i]) for i in minus))
        h = tuple(plus.index(s[i]) for i in minus)
        if h == tuple(range(len(h))):
            continue
        data = split(a, b, h)
        inverse(*data, False)
        while count(data[0], data[2]) > 1:
            data = step(*data)
            joins += 1
            inverse(*data, False)
    assert joins
    print("Checked slot removal, group equations, joins and both rotation counts.")


if __name__ == "__main__":
    main()
