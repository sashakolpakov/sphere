"""Check the paired period-six substitutions and the integral determinant bound."""

from fractions import Fraction
from random import Random

from verify_period_six_wiring import (
    components,
    count,
    cycles,
    inverse,
    packet_table,
    reduce_word,
)


def mul(p, *rest):
    result = list(p)
    for q in rest:
        result = [result[i] for i in q]
    return result


def inv(p):
    return sorted(range(len(p)), key=p.__getitem__)


def determinant(a):
    if not a:
        return 1
    a = [list(map(Fraction, row)) for row in a]
    value = 1
    for i in range(len(a)):
        j = next((j for j in range(i, len(a)) if a[j][i]), None)
        if j is None:
            return 0
        if i != j:
            a[i], a[j] = a[j], a[i]
            value = -value
        value *= a[i][i]
        for j in range(i + 1, len(a)):
            if a[j][i]:
                ratio = a[j][i] / a[i][i]
                a[j] = [x - ratio * y for x, y in zip(a[j], a[i])]
    assert value.denominator == 1
    return int(value)


def paired(j, h, d, rng, exchange=False):
    n = len(j)
    q, p, k, _, _ = packet_table(n // 2, 0)
    f, alpha, beta, l, m, g = ([None] * n for _ in range(6))
    a = mul(j, h)
    pi = mul(j, inv(d), h)
    match = mul(pi, h, inv(pi))
    for offset, (i, b) in enumerate(cycles(match)):
        start = 12 * offset
        f[i], alpha[i], beta[i] = start, start + 1, start + 5
        f[b], alpha[b], beta[b] = start + 3, start + 4, start + 2
    for offset, (i, b) in enumerate(cycles(h)):
        start = 12 * offset + 6
        l[i], m[i], g[i] = start + 1, start + 5, start
        l[b], m[b], g[b] = start + 4, start + 2, start + 3
    s, t = {}, {}
    for i in range(n):
        s[f[i]], s[beta[match[i]]], s[alpha[pi[i]]] = l[i], m[i], g[i]
        t[l[i]], t[m[h[i]]], t[g[i]] = beta[a[i]], f[a[i]], alpha[pi[i]]
    if exchange:
        # Exchange a product with a one-letter wire and swap the mates.
        u, v = l[rng.randrange(n)], g[rng.randrange(n)]
        t[u], t[v] = t[v], t[u]
        t[k[u]], t[k[v]] = t[k[v]], t[k[u]]
    sig = s | t
    qs = {i: q[b] for i, b in sig.items()}
    assert all(sig[k[i]] == p[sig[i]] for i in sig)
    b = {i: sig[sig[i]] for i in s}
    c = {i: qs[qs[i]] for i in s}
    assert count(sig) == count(b) and count(qs) == count(c)
    parts = components(q, sig)
    connected = len(set(parts.values())) == 1
    sink = {z: i for i, z in s.items()}
    seen = set()
    stack = [f[0]]
    while stack:
        i = stack.pop()
        if i not in seen:
            seen.add(i)
            stack.extend((b[i], q[i], sink[q[s[i]]]))
    assert (len(seen) == len(s)) == connected

    x = {}
    for i in range(n):
        z = (i + 1,)
        w = z + (-h[i] - 1,)
        x[l[i]], x[m[i]], x[g[i]] = z, inverse(z), ()
        x[t[l[i]]], x[t[m[h[i]]]], x[t[g[i]]] = z, inverse(z), w
    assert all(x[p[i]] == inverse(x[i]) for i in sig)

    def output(i):
        word = ()
        for _ in range(4):
            word += x[i]
            i = q[p[i]]
        return reduce_word(word)

    for i in t:
        assert output(i) == x[t[i]]
    for i in range(n):
        assert output(alpha[i]) == ()
        assert output(f[i]) == reduce_word(x[f[i]] + x[alpha[i]])
        assert output(beta[match[i]]) == inverse(output(f[i]))
    if exchange:
        return
    for i in range(n):
        assert output(f[j[i]]) == reduce_word((-h[i] - 1, h[d[i]] + 1, -d[i] - 1))
    first = mul(j, j, inv(d), h, d, h)
    second = mul(j, h, j, inv(d))
    assert count(b) == n + count(first)
    assert count(c) == count(second) + count(d)
    if mul(d, h) == mul(h, d):
        jm = mul(j, j)
        # Use a direct orbit check since h, jm are permutations of the indices.
        if len(set(components(h, dict(enumerate(jm))).values())) == 1:
            assert connected
            if count(jm) + count(mul(h, jm)) == n // 2 + 2:
                assert (count(b) + count(c) == 5 * n // 2 + 2) == (
                    count(d) + count(second) == n + count(mul(j, h, j))
                )


def check_determinant(j, h, d):
    n = len(j)
    assert mul(d, h) == mul(h, d)
    rows = []
    for i in range(n):
        row = [0] * n
        row[j[i]] += 1
        row[h[i]] += 1
        row[h[d[i]]] -= 1
        row[d[i]] += 1
        rows.append(row)
    delta = abs(determinant(rows))
    reps = [i for i in range(n) if i < h[i]]
    columns = []
    for c in cycles(j):
        if not len(c) % 2:
            vals = [0] * n
            for k, i in enumerate(c):
                vals[i] = (-1) ** k
            columns.append([vals[i] - vals[h[i]] for i in reps])
    action = {i: min(d[i], h[d[i]]) for i in reps}
    for c in cycles(action):
        vals, sgn = {}, 1
        for i in c:
            vals[i] = sgn
            sgn *= 1 if d[i] in reps else -1
        if sgn == 1:
            columns.append([vals.get(i, 0) for i in reps])
    gram = determinant(
        [[sum(a * b for a, b in zip(u, v)) for u in columns] for v in columns]
    )
    bound = Fraction(2) ** (count(j) + count(action) - len(reps)) * gram
    assert (delta == 0) == (gram == 0)
    assert delta >= bound
    if len(columns) == len(reps):
        assert delta == bound
    if (
        all(len(o) == 4 for o in cycles(j))
        and all(len(o) == 2 for o in cycles(action))
        and all(d[d[i]] == i for i in range(n))
    ):
        assert delta % 16 == 0
    return delta, bound


def main():
    rng = Random(809)
    nonzero = exact = 0
    for n in range(2, 18, 2):
        h = [i ^ 1 for i in range(n)]
        for trial in range(24):
            j = rng.sample(range(n), n)
            d = rng.sample(range(n), n)
            paired(j, h, d, rng)
            paired(j, h, d, rng, True)
            if n % 4 == 0 and trial % 3 == 0:
                j = mul(inv(j), [4 * (i // 4) + (i + 1) % 4 for i in range(n)], j)
                d = [i ^ 2 for i in range(n)]
            else:
                d = []
                for i in rng.sample(range(n // 2), n // 2):
                    a = 2 * i + rng.randrange(2)
                    d.extend([a, a ^ 1])
            paired(j, h, d, rng)
            delta, bound = check_determinant(j, h, d)
            if delta:
                nonzero += 1
                exact += int(delta == bound)
        # Paired J^2 and H have one alternating circuit.
        if n % 4 == 0:
            j = [None] * n
            for i in range(0, n, 4):
                orbit = [i + 1, i + 3, (i + 2) % n, (i + 4) % n]
                for u, v in zip(orbit, orbit[1:] + orbit[:1]):
                    j[u] = v
            paired(j, h, list(range(n)), rng)
    assert nonzero > exact > 0
    print(
        f"Paired wiring verified, {nonzero} nonsingular determinants with {exact} exact lower estimates."
    )


if __name__ == "__main__":
    main()
