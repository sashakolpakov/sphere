"""Check cubic triangle bounds on fixed examples and synthetic incidence costs."""

from collections import Counter, defaultdict, deque
from functools import lru_cache
from itertools import product
from random import Random

from verify_relative_involutions import binary_rank, components, compose, inverse, mixed

counts = Counter()
rng = Random(1637)


def basis(rows):
    result = {}
    for v in rows:
        while v:
            p = v.bit_length()
            if p not in result:
                result[p] = v
                break
            v ^= result[p]
    return result


def in_span(v, b):
    while v:
        p = v.bit_length()
        if p not in b:
            return False
        v ^= b[p]
    return True


def bitrow(ids):
    ans = 0
    for j in ids:
        ans ^= 1 << j
    return ans


def triples(k, z):
    return [(i, u, z[i]) for i, u in enumerate(k)]


def relatives(q, k):
    return compose(inverse(q), k)


def triangle_dictionary(q, z, colors, family):
    n = len(q)
    allowed = {(i, j) for i in range(n) for j in range(n) if colors[i] == colors[j]}
    actual = set()
    for k in family:
        pi = relatives(q, k)
        actual.update(enumerate(pi))
    assert actual <= allowed
    variables = {a: 1 << i for i, a in enumerate(sorted(allowed)) if a[0] != a[1]}

    def triangles():
        for i, j, h in product(range(n), repeat=3):
            t = ((i, j), (q[j], q[h]), (z[i], z[h]))
            if all(e in allowed for e in t) and len(dict(t)) == len(set(t)) == len(
                {b for _, b in t}
            ):
                yield t

    while True:
        eqs = []
        for t in triangles():
            v = 0
            for e in t:
                v ^= variables.get(e, 0)
            eqs.append(v)
        b = basis(eqs)
        deleted = {e for e in allowed if not in_span(variables.get(e, 0), b)}
        if not deleted:
            break
        assert not deleted & actual
        counts["deleted arrows"] += len(deleted)
        allowed -= deleted
    d = defaultdict(list)
    for t in triangles():
        for role, e in enumerate(t):
            d[role, e].append(t)
    return d


def optimal(rows, costs):
    @lru_cache(None)
    def dp(mask):
        i = mask.bit_count()
        if i == len(rows):
            return 0, ()
        best = (10**8, ())
        for role, j in enumerate(rows[i]):
            if mask >> j & 1:
                continue
            val, suffix = dp(mask | 1 << j)
            best = min(best, (val + costs[i][role], (role,) + suffix))
        return best

    value, match = dp(0)
    assert len(match) == len(rows)
    rank_sum = 0
    for level in range(1, max(map(max, costs)) + 1):
        h = [
            bitrow(j for j, c in zip(row, cost) if c >= level)
            for row, cost in zip(rows, costs)
        ]
        rank_sum += len(basis(h))
    assert value <= rank_sum
    counts["rank bounds"] += 1
    counts["mixed roles"] += len(set(match)) > 1
    return match


def read(q, z, k, d, roles):
    pi = relatives(q, k)
    rows = triples(k, z)
    owners = {row[r]: (r, i) for i, (r, row) in enumerate(zip(roles, rows))}
    assert len(owners) == len(k)
    known = {0: pi[0]}
    queue = deque(known)
    while queue:
        a = queue.popleft()
        r, i = owners[a]
        options = d[r, (a, known[a])]
        t = tuple((v, pi[v]) for v in rows[i])
        for v, w in options[options.index(t)]:
            if v not in known:
                queue.append(v)
            assert known.setdefault(v, w) == w
    assert known == dict(enumerate(pi))
    counts["queue reads"] += 1


def check_partial(rows, roles, keep):
    n = len(rows)
    owners = {row[r]: i for i, (r, row) in enumerate(zip(roles, rows)) if i in keep}
    reach = [{i} for i in range(n)]
    for u, i in owners.items():
        reach[u].update(rows[i])
    for a in range(n):
        for s in reach:
            if a in s:
                s.update(reach[a])
    reps = {}
    for i, s in enumerate(reach):
        block = {j for j in s if i in reach[j]}
        reps[min(block)] = block
    deficient = set()
    bmat = [bitrow(row) for row in rows]
    for x, w in reps.items():
        mask = bitrow(w)
        b = basis(bmat[owners[i]] & mask for i in w if i in owners)
        if len(b) < len(w):
            deficient.add(x)
    chosen = {x for x in deficient if not any(x in reach[y] for y in deficient - {x})}
    assert len(chosen) <= n - len(keep)
    known = set().union(*(reach[x] for x in chosen))
    assert deficient <= known
    counts["multiple seeds"] += len(chosen) > 1
    counts["strict saving"] += len(chosen) < n - len(keep)
    while len(known) < n:
        x = next(x for x, w in reps.items() if x not in known and reach[x] <= known | w)
        w = reps[x]
        b = basis(bmat[owners[i]] & ~bitrow(known) for i in w)
        assert in_span(1 << x, b)
        known.update(reach[x])
        counts["block reads"] += 1


def middle_record(q, y, z, k, colors):
    n = len(k)
    zi, qi = inverse(z), inverse(q)
    a = compose(zi, k)
    assert (
        inverse(a) == a
        and inverse(y) == list(y)
        and all(i != p for i, p in enumerate(z))
    )
    cells = defaultdict(deque)

    def run(first):
        f, b = {}, {}
        queue = deque()

        def add(i, t):
            for s, w in ((i, t), (zi[t], z[i])):
                if s not in f:
                    queue.append(s)
                assert f.setdefault(s, w) == w and b.setdefault(w, s) == s

        for i in range(n):
            if a[i] == i:
                add(i, z[i])
            if k[i] == i:
                add(i, i)
        add(0, k[0])
        used = set()
        while queue:
            p = queue.popleft()
            i, v = zi[p], y[f[p]]
            if i in f or v in b:
                u = f[i] if i in f else b[v]
            else:
                cell = (colors[i], colors[f[p]])
                if first:
                    u = k[i]
                    assert (colors[qi[u]], colors[u]) == cell
                    cells[cell].append(u)
                else:
                    u = cells[cell].popleft()
                fresh = {i, zi[u], u, zi[v]}
                assert len(fresh) == 4 and not fresh.intersection(f)
                used.update(fresh)
            add(i, u)
            add(u, v)
        assert len(used) <= sum(i != a[i] for i in range(n))
        assert f == dict(enumerate(k))

    run(True)
    counts["disjoint choices"] += sum(map(len, cells.values()))
    run(False)
    assert not any(cells.values())


def verify(q, z, family, colors):
    n = len(q)
    y = compose(q, q, inverse(z), inverse(q))
    assert len(list(components(q, z))) == 1
    d = triangle_dictionary(q, z, colors, family)
    for k in family:
        assert compose(k, k) == compose(y, k, z)
        assert binary_rank(k, z) == n
        pi = relatives(q, k)
        rows = triples(k, z)
        if inverse(y) == y and all(z[i] != i for i in range(n)):
            middle_record(q, y, z, k, colors)
        costs = [
            [(len(d[r, (s, pi[s])]) - 1).bit_length() for r, s in enumerate(row)]
            for row in rows
        ]
        match = optimal(rows, costs)
        read(q, z, k, d, match)
        for _ in range(20):
            # Also use unequal costs within a repeated matrix entry.
            match = optimal(rows, [[rng.randrange(5) for _ in row] for row in rows])
            keep = {i for i in range(n) if rng.randrange(4)}
            check_partial(rows, match, keep)


def main():
    q, _, z, k = mixed((1,))
    verify(q, z, [q, k], [0] * 10)
    verify(q, z, [q, k], [0, 1, 1, 0, 2, 3, 3, 2, 4, 4])
    # Both alternating matchings give the same coefficient pair.
    q = [4, 2, 7, 0, 5, 3, 6, 1]
    z = [2, 4, 0, 7, 3, 5, 1, 6]
    k = [5, 3, 6, 1, 4, 2, 7, 0]
    verify(q, z, [q, k], [0] * 8)
    verify(q, z, [q, k], [0, 1, 2, 3] * 2)
    # Fixed-point-free pair action with a genuine four-name read.
    q = [5, 0, 7, 6, 1, 4, 3, 2]
    verify(q, [1, 2, 3, 4, 5, 6, 7, 0], [q], [0] * 8)
    for n in (4, 5, 7, 9):
        z = list(range(1, n)) + [0]
        verify(z, z, [z], [i // 2 for i in range(n)])
    for _ in range(38):
        n = rng.randrange(5, 10)
        z = list(range(1, n)) + [0]
        q = rng.sample(range(n), n)
        if binary_rank(q, z) == n:
            verify(q, z, [q], [i // 3 for i in range(n)])
    assert all(
        counts[x] > 0
        for x in (
            "mixed roles",
            "deleted arrows",
            "multiple seeds",
            "strict saving",
            "block reads",
            "disjoint choices",
        )
    )
    print("Triangle bounds checked.", dict(counts))


if __name__ == "__main__":
    main()
