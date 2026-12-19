"""Check the cubic trade entropy identities on explicit finite families."""

from collections import Counter, defaultdict
from math import factorial, log, prod

TOL = 1e-8
checks = Counter()


def at(f, p):
    return tuple(f[i] for i in p)


def inverse(p):
    q = [None] * len(p)
    for i, j in enumerate(p):
        q[j] = i
    return tuple(q)


def joint(*fields):
    return tuple(zip(*fields))


def index(field):
    ids = {}
    return tuple(ids.setdefault(x, len(ids)) for x in field)


def fixed(p):
    return frozenset(i for i, j in enumerate(p) if i == j)


def transitive(p, q):
    seen = {0}
    frontier = [0]
    while frontier:
        i = frontier.pop()
        for j in (p[i], q[i]):
            if j not in seen:
                seen.add(j)
                frontier.append(j)
    return len(seen) == len(p)


def entropy(items):
    counts = Counter(items)
    n = sum(counts.values())
    return sum(x * log(n / x) for x in counts.values()) / n if n else 0


def size_entropy(n):
    return n * log(max(1, n))


def relation(y, z, k):
    return at(k, k) == at(y, at(k, z))


def tau_of(c, a):
    tau = dict(zip(c, at(c, a)))
    assert all(tau[x] == y and tau[y] == x for x, y in zip(c, at(c, a)))
    return tau


def matching_count(c, a):
    tau = tau_of(c, a)
    sizes = Counter(c)
    inv = [1, 1]
    for j in range(2, len(c) + 1):
        inv.append(inv[-1] + (j - 1) * inv[-2])
    return prod(inv[s] if tau[x] == x else factorial(s)
                for x, s in sizes.items() if x <= tau[x])


def round_checks(z, l, roots, c, f):
    n = len(z)
    a0 = roots[0]
    tau = tau_of(c, a0)
    h = at(f, a0)
    b = at(f, z)
    known = joint(b, at(h, l))
    by_table = defaultdict(lambda: defaultdict(list))
    margin = None
    inv_z = inverse(z)
    third = at(c, z)  # A separate alphabet g=C for the one-sided test.
    all_arrays = set()
    for a in roots:
        assert tau_of(c, a) == tau
        k = at(z, a)
        arr = at(f, k)
        x = joint(arr, at(arr, inv_z))
        assert x == at(known, a)
        table = tuple(sorted(Counter(joint(c, known, x)).items()))
        by_table[table][arr].append(a)
        all_arrays.add(arr)
        m = Counter(joint(c, arr)), Counter(joint(c, third)), Counter(joint(arr, third))
        if margin is None:
            margin = m
        assert m == margin

    mixture = [t for arr in all_arrays for t in zip(c, third, arr)]
    assert log(len(all_arrays)) <= n * (entropy(mixture) - entropy(joint(c, third))) + TOL
    counts = Counter(joint(c, known))
    table_limit = 1
    for label, s in Counter(c).items():
        r = s - max(t for (d, _), t in counts.items() if label == d)
        table_limit *= (r + 1) ** 12
    assert len(by_table) <= table_limit

    rematch = 0
    children = []
    loops = fixed(z)
    for table, families in by_table.items():
        arrays = list(families)
        v = entropy(joint(c, known)) - entropy(c)
        u = entropy(t for t, freq in table for _ in range(freq)) - entropy(joint(c, known))
        assert u <= v + TOL
        cover = sum(entropy((arr[i], arr[inv_z[i]]) for arr in arrays) for i in range(n))
        extra = sum(entropy(arr[i] for arr in arrays) for i in loops)
        price = log(len(arrays))
        assert 2 * price <= cover + extra + TOL
        assert cover <= n * u + TOL
        checks["nonconstant table branches"] += len(arrays) > 1
        for arr, subfamily in families.items():
            a = subfamily[0]
            x = joint(arr, at(arr, inv_z))
            new = index(joint(c, known, x))
            delta = entropy(new) - entropy(c)
            assert abs(delta - u - v) < TOL
            fixed_delta = entropy(new[i] for i in loops) - entropy(c[i] for i in loops)
            assert extra <= len(loops) * fixed_delta + TOL
            assert price <= n * delta / 4 + len(loops) * fixed_delta / 2 + TOL
            t = index(joint(c, arr, b))
            rematch += matching_count(t, a)
            assert matching_count(new, a) <= matching_count(t, a)
            tau = tau_of(new, a)
            assert all(tau_of(new, other) == tau for other in subfamily)
            children.append((new, subfamily, price))
    assert rematch <= matching_count(c, a0)
    checks["rounds"] += 1
    return children


def walk(z, l, roots, c, budget):
    if len(set(c)) == len(c):
        assert len(roots) == 1 and budget >= -TOL
        return
    # Use a binary coarsening that changes under Z inside some cell.
    for label in sorted(set(c)):
        f = tuple(int(x == label) for x in c)
        if len(set(joint(c, at(f, z)))) > len(set(c)):
            break
    else:
        raise AssertionError("nondiscrete saturated partition")
    for new, subfamily, price in round_checks(z, l, roots, c, f):
        assert len(set(new)) > len(set(c))
        walk(z, l, subfamily, new, budget - price)


def verify(z, roots):
    roots = sorted(set(roots))
    n = len(z)
    ref = at(z, roots[0])
    y = at(at(ref, ref), inverse(at(ref, z)))
    l = at(inverse(z), at(y, z))
    w = at(l, z)
    d = fixed(z)
    w2 = fixed(at(w, w))
    m = n - len(fixed(y))
    r = min(m, n - len(d), n - 2 * len(d) + len(w2))
    checks["disconnected coefficients"] += not transitive(y, z)
    checks["families with Z fixed points"] += bool(d)
    groups = defaultdict(list)
    for a in roots:
        k = at(z, a)
        assert transitive(k, z) and relation(y, z, k) and a == inverse(a)
        jset = frozenset(a[i] for i in d)
        assert all(a[z[j]] == l[j] for j in jset)
        assert all(j in w2 for j in jset if w[j] in jset)
        single = fixed(a) | {z[j] for j in jset} | {l[j] for j in jset}
        assert n - len(single) <= r
        groups[fixed(a), jset, a[0]].append(a)

    for (s, jset, pin), family in groups.items():
        single = s | {z[j] for j in jset} | {l[j] for j in jset} | {0, pin}
        c = index(tuple((i if i in single else -1, i in d, i in jset) for i in range(n)))
        walk(z, l, family, c, size_entropy(r) / 4 + size_entropy(len(d)) / 2)

    # Exercise nontrivial classes also before specifying the fixed set.
    for seed in (0, 1, 3):
        parts = defaultdict(list)
        for a in roots:
            parts[a[seed]].append(a)
        for partner, family in parts.items():
            c = index(tuple((i == seed, i == partner) for i in range(n)))
            for label in sorted(set(c)):
                f = tuple(int(x == label) for x in c)
                round_checks(z, l, family, c, f)


def alternating(z, path):
    # Conjugate a six-site alternating path or circuit by the given
    # swaps of Z-pairs. These preserve Y as well in the circuit case.
    a = (1, 0, 3, 2, 5, 4) if path else (5, 2, 1, 4, 3, 0)
    pairs = [(i, j) for i, j in enumerate(z) if i < j]
    roots = []
    for bits in range(1 << len(pairs)):
        t = list(range(6))
        for b, (i, j) in enumerate(pairs):
            if bits >> b & 1:
                t[i], t[j] = t[j], t[i]
        candidate = at(t, at(a, t))
        if at(candidate, at(z, at(candidate, at(z, candidate)))) == at(a, at(z, at(a, at(z, a)))):
            roots.append(candidate)
    verify(z, roots)


def independent_switches(m):
    # The commuting ten-site switches from the relative-involutions note.
    base = (1, 0, 3, 2, 4, 6, 5, 7, 8, 9)
    switch = (3, 2, 1, 0, 7, 6, 5, 4, 8, 9)
    shift = (8, 5, 6, 9, 3, 0, 2, 1, 7, 4)
    z = tuple(10 * ((j + (i == 0)) % m) + shift[i] for j in range(m) for i in range(10))
    roots = [tuple(10 * j + base[switch[i] if mask >> j & 1 else i]
                   for j in range(m) for i in range(10)) for mask in range(1 << m)]
    verify(z, roots)


if __name__ == "__main__":
    alternating((1, 0, 3, 2, 5, 4), False)
    alternating((0, 2, 1, 4, 3, 5), True)
    verify((2, 4, 0, 7, 3, 5, 1, 6),
           [(1, 0, 3, 2, 5, 4, 7, 6), (5, 4, 7, 6, 1, 0, 3, 2)])
    independent_switches(4)
    assert checks["nonconstant table branches"] and checks["disconnected coefficients"]
    print("All checks passed.", dict(checks))
