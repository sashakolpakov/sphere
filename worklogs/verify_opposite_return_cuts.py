"""Cross-check signed commutator coefficients and the reduced registrations."""

from collections import Counter, defaultdict
from random import Random

from verify_residue_complements import clock, cycles, inv, mul
from verify_signed_parallel_turns import rank
from verify_three_active_roles import ids

rng = Random(190121)
stats = Counter()


def difference(i, j):
    row = Counter([i])
    row[j] -= 1
    return row


def matrix(p, q):
    a, b = inv(p), inv(q)
    k = mul(b, a, q, p)
    rows = cycles(k)
    faces = {i: j for j, r in enumerate(rows) for i in r}
    h = [difference(faces[i], faces[b[i]]) for i in range(len(p))]
    m = []
    for i, r in enumerate(h):
        w = h[a[i]].copy()
        w.subtract(r)
        m.append(w)
    for j, orbit in enumerate(rows):
        literal = Counter()
        for i in orbit:
            literal[i] -= 1
            literal[p[i]] += 1
            literal[q[p[i]]] -= 1
            literal[a[q[p[i]]]] += 1
        assert all(m[i][j] == literal[i] for i in range(len(p)))
    return faces, h, m


def no_k4(links):
    g = defaultdict(set)
    for i, j in links:
        if i != j:
            g[i].add(j)
            g[j].add(i)
    while g:
        u = min(g, key=lambda x: len(g[x]))
        left = g.pop(u)
        assert len(left) < 3
        for v in left:
            g[v].remove(u)
            g[v].update(left - {v})


def check(p, q, mode):
    n = len(p)
    if len(set(ids(p, q))) > 1:
        return
    base = n + 1 - len(cycles(p)) - len(cycles(q))
    faces, h, m = matrix(p, q)
    b = base - rank(m)
    assert b >= 0
    cuts = set()
    rho = list(range(n))
    constraints = []
    for orbit in cycles(p):
        if len(orbit) < 3:
            continue
        if mode == 0 or mode == 2 and rng.randrange(2):
            i = rng.choice(orbit)
            constraints.append(h[i])
            cuts.add(i)
        else:
            a = inv(p)
            target = {i: i for i in orbit}
            for i in orbit:
                j = p[i]
                if target[i] == i and target[j] == j and rng.randrange(2):
                    target[i], target[j] = j, i
            for i in orbit:
                rho[i] = a[target[i]]
                constraints.append(difference(faces[i], faces[rho[i]]))
    s = base - rank(m + constraints) + rank(constraints)
    assert b <= s <= b + rank(constraints)
    if mode == 0:
        assert rank(constraints) <= len(cuts)
        if all(len(c) > 2 for c in cycles(p)):
            o = len(set(ids(q, mul(inv(p), q, p))))
            assert s == base - len(set(faces.values())) + o + rank(constraints)
            stats["orbit formula"] += 1
        if s < b + len(cuts):
            stats["savings"] += 1
        if rank(m + constraints) > rank(m):
            stats["rank refund"] += 1

    # State (i,t) denotes departure by p+,q+,p-,q- in order.
    skip = {i: 3 for i in cuts}
    skip.update({p[i]: 1 for i in cuts})
    assert len(skip) == 2 * len(cuts)
    a, z = inv(p), inv(q)
    links = []
    nxt = {}

    def half(i, t):
        if i in skip:
            return (i, 0)
        return (i, 1 if t in (0, 1) else -1)

    def site(i, t, side):
        return (side, *half(i, t))

    for i in range(n):
        for t, j in enumerate((p[rho[i]], q[i], a[i], z[i])):
            if (t == 0 and i in cuts) or (t == 2 and a[i] in cuts):
                continue
            if t % 2:
                if skip.get(i) == t:
                    continue
                while skip.get(j) == t:
                    j = (q if t == 1 else z)[j]
            u = (t + 1) % 4
            nxt[i, t] = (j, u)
            links.append((site(i, t, t % 2), site(j, u, t % 2)))
    assert set(nxt.keys()) == set(nxt.values())
    columns = []
    unseen = set(nxt)
    while unseen:
        origin = i, t = next(iter(unseen))
        col = Counter()
        while (i, t) in unseen:
            unseen.remove((i, t))
            col[half(i, t)] += 1 if t % 2 else -1
            i, t = nxt[i, t]
        assert (i, t) == origin
        columns.append(col)
    for i in set(range(n)) - skip.keys():
        for side in (0, 1):
            links.append(((side, i, 1), (side, i, -1)))
        columns.append(difference((i, 1), (i, -1)))
    no_k4(links)
    degrees = Counter(x for edge in links for x in edge)
    assert len(degrees) == 4 * n - 2 * len(skip)
    assert all(v == (2 if x[1] in skip else 3) for x, v in degrees.items())
    defect = base + n - len(skip) - rank(columns)
    assert 0 <= defect <= s, (p, q, cuts, defect, s)
    stats["split gain"] += int(defect < s)
    stats["rank passes"] += int(not b)
    stats["tests"] += 1


def main():
    for n in range(1, 19):
        for _ in range(12):
            p, q = (tuple(rng.sample(range(n), n)) for _ in (0, 1))
            for mode in range(3):
                check(p, q, mode)
                check(p, clock(n), mode)
                check(clock(n), p, mode)
    for key in ("orbit formula", "savings", "rank refund", "rank passes", "tests"):
        assert stats[key]
    print(dict(stats))


if __name__ == "__main__":
    main()
