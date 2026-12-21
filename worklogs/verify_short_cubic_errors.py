"""Exact checks for simultaneous refinement by cubic error arrays."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from math import comb, factorial, log2, prod
from random import Random

from verify_mixing_two_cubic_extensions import K, Q, Y, Z
from verify_one_sided_cubic_entropy import at, index, inverse, joint, relation
from verify_relative_involutions import check_group

checks = Counter()


def residual(u, v, w, q, z):
    return tuple(a + b + c for a, b, c in joint(u, at(v, q), at(w, z)))


def differences(q, k, z, u, v, w):
    p = at(inverse(q), k)
    b = at(inverse(q), at(p, q))
    c = at(inverse(z), at(p, z))
    assert at(b, p) == c
    assert all(at(x, p) == x for x in (u, v, w))
    terms = (u, at(v, q), at(w, z))
    r = residual(u, v, w, q, z)
    other = residual(u, v, w, k, z)
    assert sum(x * x for x in r) == sum(x * x for x in other)
    for j, (field, first, second) in enumerate(
        zip(terms, (inverse(c), p, inverse(p)), (inverse(b), c, b), strict=True)
    ):
        image = at(field, first)
        assert image == at(field, second)
        d = tuple(x - y for x, y in joint(field, image))
        for m, g in enumerate(terms):
            if m != j:
                assert sum(x * y for x, y in joint(g, d)) == 0
        assert sum(x * x for x in d) == 2 * sum(x * y for x, y in joint(r, d))
        checks["differences"] += 1
        checks["nonzero"] += int(any(d))
        # Test the one-sided version separately with a private quantizer.
        for width in (1, 3, 5):
            tags = tuple(x // width for x in r)
            if at(tags, c if j == 0 else p) != tags:
                continue
            grouped = defaultdict(set)
            for colour, value in joint(tags, field):
                grouped[colour].add(value)
            if any(
                max(r[i] for i in range(len(r)) if tags[i] == colour)
                - min(r[i] for i in range(len(r)) if tags[i] == colour)
                >= y - x
                for colour, values in grouped.items()
                for x, y in zip(sorted(values), sorted(values)[1:])
            ):
                continue
            checks["quantized"] += int(
                len(set(tags)) < len(set(r)) and len(set(field)) > 1 and q != k
            )
            for perm in (tuple(range(len(q))), inverse(q), inverse(z)):
                a = at(field, perm)
                assert at(a, p) == a


def nullspace(rows):
    """Rational nullspace of a matrix with a nonempty row list."""
    basis = {}
    d = len(rows[0])
    for row in rows:
        a = list(map(Fraction, row))
        for j, b in sorted(basis.items()):
            if a[j]:
                a = [x - a[j] * y for x, y in joint(a, b)]
        lead = next((j for j, x in enumerate(a) if x), None)
        if lead is not None:
            basis[lead] = [x / a[lead] for x in a]
    out = []
    for free in sorted(set(range(d)) - set(basis)):
        a = [Fraction(0)] * d
        a[free] = Fraction(1)
        for j, b in sorted(basis.items(), reverse=True):
            a[j] = -sum(x * y for x, y in joint(a, b))
        assert all(sum(x * y for x, y in joint(a, b)) == 0 for b in rows)
        out.append(a)
    return out


def component_rows(rows):
    unused = set(range(len(rows)))
    while unused:
        batch = {unused.pop()}
        vertices = set()
        while batch:
            current = batch.pop()
            vertices.update(rows[current])
            found = {i for i in unused if vertices.intersection(rows[i])}
            batch.update(found)
            unused -= found
        yield sorted(vertices)


def indicators(fields, parts):
    d = len(set(fields[0]))
    return [
        tuple(d * i + field[j] for i, field in enumerate(fields) if i in parts)
        for j in range(len(fields[0]))
    ]


def nine(q, z, f, g, h):
    return [
        at(a, p)
        for a in (f, g, h)
        for p in (tuple(range(len(q))), inverse(q), inverse(z))
    ]


def closure(q, z, initial, others):
    c = index(initial)
    for _ in range(len(q)):
        assert all(at(c, at(inverse(q), k)) == c for k in others)
        fields = (c, at(c, q), at(c, z))
        count = len(set(c))
        triples = indicators(fields, (0, 1, 2))
        components = list(component_rows(triples))
        rows = [[int(i in t) for i in range(3 * count)] for t in triples]
        ker = nullspace(rows)
        extra = [c]
        for v in ker:
            terms = [tuple(v[t[k]] for t in triples) for k in range(3)]
            extra.extend(nine(q, z, *terms))
        refined = index(joint(*extra))
        stable = len(ker) == 2 * len(components)
        assert (c == refined) == stable
        if stable:
            for component in components:
                piece = [
                    [row[i] for i in component]
                    for row in rows
                    if any(row[i] for i in component)
                ]
                assert len(piece) >= len(component) - 2
                assert len(nullspace(piece)) == 2
            checks["closures"] += 1
            return c
        checks["strict steps"] += 1
        c = refined
    raise AssertionError("too many refinements")


def example():
    q, z = tuple(Q), tuple(Z)
    c = (0, 1, 1, 0, 1, 2, 2, 2)
    check_group(Q, Z)
    fields = (c, at(c, q), at(c, z))
    for j in range(3):
        pairs = indicators(fields, {(j + 1) % 3, (j + 2) % 3})
        assert len(list(component_rows(pairs))) == 1
    u = tuple(int(i == 0) for i in c)
    v = tuple(int(i == 2) for i in c)
    assert residual(u, v, v, q, z) == (1,) * 8
    assert len(set(joint(c, *nine(q, z, u, at(v, q), at(v, z))))) == 7
    assert len(set(closure(q, z, c, [q]))) == 8


def classes(p):
    ans = [-1] * len(p)
    for start in range(len(p)):
        i = start
        while ans[i] == -1:
            ans[i] = start
            i = p[i]
    return index(ans)


def check_family(y, z, roots, rng):
    n = len(y)
    assert all(relation(y, z, q) for q in roots)
    for q in roots:
        for k in roots:
            c = classes(at(inverse(q), k))
            for _ in range(8):
                labels = [
                    at([rng.randrange(-3, 4) for _ in set(c)], c) for _ in range(3)
                ]
                differences(q, k, z, *labels)
    # Use a given starting colour per class of roots, then independent
    # private labels that are never transmitted. Force the records to
    # collide sometimes by using only one coarse label on some blocks.
    for trial in range(10):
        seed = tuple(rng.randrange(2) if i < trial else 0 for i in range(n))
        grouped = defaultdict(list)
        arrays = {}
        for q in roots:
            err = [seed]
            stages = []
            for _ in range(2):
                c = index(joint(*err))
                u, v, w = (
                    at([rng.randrange(-2, 3) for _ in set(c)], c) for _ in range(3)
                )
                err.append(residual(u, v, w, q, z))
                stages.append((u, at(v, q), at(w, z)))
            arrays[q] = stages
            d = index(joint(*err))
            grouped[d, at(d, inverse(q)), at(at(d, inverse(z)), inverse(q))].append(q)
        for (d, _, _), group in grouped.items():
            checks["record collisions"] += len(group) > 1
            for q in group:
                certified = [d]
                for stage in arrays[q]:
                    certified.extend(nine(q, z, *stage))
                partition = index(joint(*certified))
                for k in group:
                    assert at(partition, at(inverse(q), k)) == partition
                assert len(group) <= prod(
                    factorial(m) for m in Counter(partition).values()
                )
            closure(group[0], z, d, group)

        # Common-label lattice shell estimate.
        for group in grouped_by_seed(roots, seed).values():
            u = tuple(2 * x - 1 for x in seed)
            costs = {sum(x * x for x in residual(u, seed, u, k, z)) for k in group}
            assert len(costs) == 1
            r = costs.pop()
            assert len({at(seed, k) for k in group}) <= 2 ** min(n, r) * comb(n + r, r)
            if r:
                a = r / n
                hist = Counter(residual(u, seed, u, group[0], z))
                entropy = sum(v / n * log2(n / v) for v in hist.values())
                assert entropy <= log2(1 + a) + a * log2(1 + 1 / a) + min(1, a) + 1e-12


def grouped_by_seed(roots, seed):
    groups = defaultdict(list)
    for k in roots:
        groups[seed, at(seed, inverse(k))].append(k)
    return groups


if __name__ == "__main__":
    example()
    rng = Random(391)
    check_family(tuple(Y), tuple(Z), [tuple(Q), tuple(K)], rng)
    z = (2, 4, 0, 7, 3, 5, 1, 6)
    roots = [at(z, h) for h in [(1, 0, 3, 2, 5, 4, 7, 6), (5, 4, 7, 6, 1, 0, 3, 2)]]
    q = roots[0]
    y = at(at(q, q), inverse(at(q, z)))
    check_family(y, z, roots, rng)
    z = tuple(3 * i + j for i in range(3) for j in (1, 0, 2))
    roots = [
        tuple(3 * i + (j + a) % 3 for i, a in enumerate(v) for j in range(3))
        for v in product(range(3), repeat=3)
    ]
    check_family(z, z, roots, rng)
    assert checks["nonzero"] and checks["record collisions"] and checks["quantized"]
    print(dict(checks))
