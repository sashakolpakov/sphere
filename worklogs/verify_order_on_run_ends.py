"""Test the run-end presentation including omitted cycles and the orbit tree."""

from random import Random

from verify_all_commuting_registers import invariants
from verify_commuting_matching_expansion import reduce_word
from verify_five_directed_returns import orbits, parts
from verify_monotone_interval_forests import lift, marker, test
from verify_uniform_eight_cycle import cycles, inv, mul, perm


def first(p, subset):
    return perm(len(p), *[[x for x in row if x in subset] for row in parts(p)])


def paths(r, e, ends):
    d = first(mul(inv(r), e), ends)
    tag = {}
    names = {j: k + 1 for k, j in enumerate(ends)}
    for j in ends:
        x = e[j]
        while True:
            assert x not in tag
            tag[x] = d[j]
            if x == r[d[j]]:
                break
            x = e[inv(r)[x]]
    for row in parts(mul(e, inv(r))):
        if row[0] not in tag:
            label = len(r) + len(names)
            names[label] = len(names) + 1
            for x in row:
                assert x not in tag
                tag[x] = label
    return d, tag, names


def check(r, s):
    m = len(r)
    p = perm(m, list(range(m)))
    ends = [i for i in range(m) if s[i] < lift(s, i + 1, m)]
    starts = {j % m for j in s}
    chi = {j: s[j] % m for j in ends}
    f = first(p, ends)
    e = mul(p, inv(f))
    a = {x: j for j in ends for x in range(m) if orbits(e)[j] == orbits(e)[x]}
    d, tag, names = paths(r, e, ends)
    assert len(starts) == len(ends) == cycles(e)
    pt = first(p, starts)
    assert all(pt[chi[j]] == chi[f[j]] for j in ends)
    uid = [names[tag[i]] for i in range(m)]
    words = [[-uid[i], uid[r[i]]] for i in range(m)]
    native = []
    compressed = []
    for i, t in enumerate(s):
        q = [j % m for j in range(t, i)]
        w = [x for j in q for x in words[j]]
        raw = (
            [j + 1 for j in q]
            + [i + 1]
            + [-1 - j % m for j in reversed(range(s[r[i]], r[i]))]
        )
        native.append(raw)
        j = a[i]
        row = [-uid[chi[j]]]
        for x in q:
            if x in ends:
                row.extend([names[x], -names[d[f[x]]]])
        assert reduce_word(w + [-uid[i]]) == reduce_word(row)
        if i in ends:
            compressed.append(row)
    invs = invariants(m, native)
    assert invs == invariants(len(names), compressed)
    if len(names) > len(ends):
        assert invs[0] >= len(names) - len(ends)
    if not test(r, s) or len(names) > len(ends):
        return 0
    h, k = marker(r, s)
    b = inv(k)
    b0 = first(b, ends)
    assert mul(b, inv(b0)) == e
    ht = first(inv(h), starts)
    assert all(ht[chi[j]] == chi[b0[j]] for j in ends)
    g = mul(d, f)
    assert cycles(g) == cycles(b0)
    z = orbits(g)
    assert all(z[tag[chi[j]]] == z[tag[chi[b0[j]]]] for j in ends)
    return tree(r, e, d, b0, ends, starts, a, tag, z, compressed, names, invs, chi)


def tree(r, e, d, b0, ends, starts, a, tag, z, rows, names, invs, chi):
    first_kind = parts(r, e)
    second_kind = [set(c) for c in parts(d, b0) if c[0] in ends]
    w = cycles(d) - len(r) + len(ends)
    assert w == len(first_kind) + len(second_kind) - 1
    assert cycles(r) + len(ends) + w == len(r) + 2 * len(first_kind)
    c = orbits(d)
    flat = {names[j]: [1 + c[j], 1 + len(r) + z[j]] for j in ends}
    for j, row in zip(ends, rows, strict=True):
        exp = []
        for v in row:
            i, k = flat[abs(v)]
            exp.extend([i, k] if v > 0 else [-k, -i])
        x = chi[j]
        assert reduce_word(exp) == reduce_word(
            [-1 - len(r) - z[tag[x]], -1 - c[tag[x]], 1 + c[a[x]], -1 - c[j]]
        )
    for orbit in first_kind:
        reps = {c[j] for j in orbit if j in ends}
        links = [(c[a[x]], c[tag[x]]) for x in starts if x in orbit]
        reached = {min(reps)}
        for _ in reps:
            for i, j in links:
                if i in reached or j in reached:
                    reached.update((i, j))
        if reached != reps:
            assert invs[0] > 0
            return 2
    return 1 if len(second_kind) > 1 and invs[0] == 0 else 0


def main():
    rng = Random(85)
    seen = set()
    for m in range(1, 11):
        for it in range(250):
            r = tuple(rng.sample(range(m), m))
            s = sorted(rng.choices(range(m), k=m))
            x = max(t - i for i, t in enumerate(s))
            shift = x + (it % 3) * m
            seen.add(check(r, [t - shift for t in s]))
    assert {1, 2} <= seen, seen
    print(
        "Path substitutions, closed cycles, orbit tree, quotient and marked links checked."
    )


if __name__ == "__main__":
    main()
