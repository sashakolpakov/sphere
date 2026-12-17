"""Compare the protected cotree presentation with the original braid returns."""

from collections import Counter

from verify_full_wreath_native_doubling import compose, cycles, inverse
from verify_reversing_cycle_registrations import group_from_words
from verify_tree_square_groups_for_the_four_letter_test import rooted_trees
from verify_two_block_cubic_six_words import filled_group


def rev(word):
    return tuple(-j for j in reversed(word))


def word(*parts):
    result = []
    for part in parts:
        for j in part:
            if result and result[-1] == -j:
                result.pop()
            else:
                result.append(j)
    return tuple(result)


def cycle_labels(p):
    parts = list(cycles(p))
    labels = [0] * len(p)
    for j, orbit in enumerate(parts):
        for i in orbit:
            labels[i] = j
    return parts, labels


def forest(labels, mu):
    parent = list(range(max(labels) + 1))

    def root(i):
        while parent[i] != i:
            i = parent[i]
        return i

    extra = []
    for i, j in enumerate(mu):
        if i >= j:
            continue
        a, b = root(labels[i]), root(labels[j])
        if a == b:
            extra.append((i, j))
        else:
            parent[a] = b
    return extra, [root(v) for v in labels]


def planar_comparison(k, rho):
    # The full cycle meets the three sites of each index in order 0,1,2.
    ends = list(range(3 * len(k)))
    for i, j in enumerate(k):
        a, b = 3 * i + 1, 3 * j
        ends[a], ends[b] = b, a
        ends[3 * i + 2] = 3 * rho[i] + 2
    stack = []
    for i, j in enumerate(ends):
        if j > i:
            stack.append(j)
        if j < i and (not stack or stack.pop() != i):
            return False
    return not stack


def eliminate_ports(rows, protected, largest):
    for name in range(protected + 1, largest + 1):
        j = next(
            i for i, row in enumerate(rows) if sum(abs(a) == name for a in row) == 1
        )
        row = rows.pop(j)
        p = next(i for i, a in enumerate(row) if abs(a) == name)
        tail = word(row[p + 1 :], row[:p])
        value = rev(tail) if row[p] > 0 else tail
        substitution = {name: value, -name: rev(value)}
        rows = [word(*(substitution.get(a, (a,)) for a in r)) for r in rows]
    return rows


def cotree_certificate(k, mu, *, compare=True):
    m = len(k)
    r = tuple((i + 1) % m for i in range(m))
    f = compose(k, inverse(r))
    delta = compose(mu, f)
    delta_cycles = list(cycles(delta))
    if m % 2 == 0 or len(delta_cycles) != 1:
        return None
    order = delta_cycles[0]
    tau = [0] * m
    for i, j in enumerate(order):
        tau[j] = order[(i + (m + 1) // 2) % m]
    pi = compose(inverse(r), compose(tau, r))
    rho = compose(pi, compose(mu, inverse(pi)))
    if not planar_comparison(k, rho):
        return None
    f_cycles, f_labels = cycle_labels(f)
    k_cycles, k_labels = cycle_labels(k)
    assert len(f_cycles) + len(k_cycles) == m + 1
    assert all(f_labels[tau[r[i]]] == f_labels[tau[r[mu[i]]]] for i in range(m))
    k_extra, components = forest(k_labels, mu)
    fixes = [components[i] for i in range(m) if mu[i] == i]
    if k_extra or len(set(fixes)) != len(fixes):
        return None
    extra, _ = forest(f_labels, mu)
    e = len(extra)
    assert e % 2 == 0 and e == len(set(components)) - len(fixes)

    h = [()] * m
    for label, (i, j) in enumerate(extra, 1):
        h[i], h[j] = (label,), (-label,)
    protected = e + 1
    z = [None] * m
    z[0] = (protected,)
    i = 0
    for _ in range(m - 1):
        z[tau[i]] = word(h[delta[i]], rev(z[i]))
        i = tau[i]
    assert tau[i] == 0
    closure = word(rev(z[0]), h[delta[i]], rev(z[i]))
    names = protected
    v = [None] * m
    for i, j in enumerate(mu):
        if i > j:
            continue
        names += 1
        v[i] = (names,)
        if i != j:
            t = word(rev(z[r[i]]), z[r[j]])
            v[j] = word(rev(t), v[i], h[i])
    rows = [word(*(v[i] for i in reversed(orbit))) for orbit in k_cycles]
    rows = eliminate_ports(rows, protected, names) + [closure]
    assert len(rows) == e + 1
    if compare:
        small = group_from_words(protected, rows)
        x = tuple((j + 1) % (3 * m) for j in range(3 * m))
        y = [0] * (3 * m)
        for i in range(m):
            y[3 * i] = 3 * mu[i]
            a, b = 3 * i + 1, 3 * pi[i] + 2
            y[a], y[b] = b, a
        large = filled_group({"x": x, "y": tuple(y)}, ("x", "y", "xyxYXY"))
        large.simplify()
        assert large.abelianisation() == small.abelianisation()
        small_c2 = (
            small.countGenerators() == 1 and small.abelianisation().str() == "Z_2"
        )
        large_c2 = (
            large.countGenerators() == 1 and large.abelianisation().str() == "Z_2"
        )
        assert small_c2 == large_c2
        return e // 2, small_c2
    return protected, rows


def involutions(sites):
    if not sites:
        yield {}
        return
    i, *rest = sites
    for p in involutions(rest):
        yield {**p, i: i}
    for j in rest:
        for p in involutions([k for k in rest if k != j]):
            yield {**p, i: j, j: i}


def main():
    for m in (1, 3, 5, 7):
        results = Counter()
        stock = [tuple(p[i] for i in range(m)) for p in involutions(list(range(m)))]
        for k, _ in rooted_trees(m):
            for mu in stock:
                result = cotree_certificate(k, mu)
                if result is not None:
                    results[result] += 1
        print(m, dict(results))


if __name__ == "__main__":
    main()
