"""Klein squares, port reconstruction, signed rank and partial duals.

python3 -B worklogs/verify_square_parallel_duals.py
"""

from collections import Counter, defaultdict
from itertools import combinations, permutations

from verify_residue_complements import cycles, from_cycles, inv, mul
from verify_six_crossing_equations import cycle_ids

stats = Counter()


def rank(rows, p):
    """Row reduction over F_p, for the binary and signed checks."""
    pivots = {}
    for raw in rows:
        x = [a % p for a in raw]
        for i in range(len(x)):
            a = x[i]
            if not a:
                continue
            if i not in pivots:
                pivots[i] = [b * pow(a, -1, p) % p for b in x]
                break
            x = [(b - a * c) % p for b, c in zip(x, pivots[i], strict=True)]
    return len(pivots)


def defect(p, t):
    return (len(p) // 2 + 2 - len(cycles(p)) - len(cycles(mul(p, t)))) // 2


def edge_vectors(p, r):
    lab = cycle_ids(p)
    return [
        [int(j == lab[i]) - int(j == lab[r[i]]) for j in range(len(cycles(p)))]
        for i in range(len(p))
    ]


def rows(p, r, b):
    g = edge_vectors(p, r)
    out = []
    for s in range(0, len(p), 4):
        assert {s, r[s], b[s], r[b[s]]} == set(range(s, s + 4))
        assert r[b[s]] == b[r[s]]
        out.append([x - y for x, y in zip(g[s], g[b[s]], strict=True)])
    return out


def encode(p, known, hidden):
    """Hand the decoder local ranked bundles and one image per component."""
    lab = cycle_ids(p)
    slots = {}
    loops = {}
    for vertex, cyc in enumerate(cycles(p)):
        targets = [lab[hidden[i]] for i in cyc]
        for a, b, c, d in combinations(targets, 4):
            if vertex not in (a, b):
                assert not (a == c and b == d and a != b)
        groups = defaultdict(list)
        for i, other in zip(cyc, targets, strict=True):
            if vertex == other:
                loops[i] = hidden[i]
                slots[i] = (i, 0)
            else:
                groups[other].append(i)
        for other, bundle in groups.items():
            if vertex > other:
                bundle.reverse()
                origin = next(
                    j for j, i in enumerate(bundle) if slots[hidden[i]][1] == 0
                )
                bundle = bundle[origin:] + bundle[:origin]
            for j, i in enumerate(bundle):
                slots[i] = (bundle[0], j)
        for a, b, c, d in combinations([i for i in cyc if i in loops], 4):
            assert not (hidden[a] == c and hidden[b] == d)
    for i in slots:
        assert slots[hidden[i]][1] == slots[i][1]
    bundles = defaultdict(list)
    for i, (x, _) in slots.items():
        bundles[x].append(i)
    comp = {}
    for v in sorted(bundles):
        if v in comp:
            continue
        queue = [v]
        comp[v] = v
        for x in queue:
            for i in bundles[x]:
                u = slots[known[i]][0]
                if u not in comp:
                    comp[u] = v
                    queue.append(u)
    seeds = {}
    exchanged = 0
    anchored = {comp[i] for i in loops}
    for v in sorted(set(comp.values())):
        if v in anchored:
            continue
        u = slots[hidden[v]][0]
        if v <= comp[u]:
            seeds[v] = u
            exchanged += int(v != comp[u])
    return slots, loops, seeds, exchanged


def decode(known, slots, loops, seeds):
    groups = defaultdict(dict)
    for i, (v, j) in slots.items():
        groups[v][j] = i
    queue = list(loops.items()) + list(seeds.items())
    match = {}
    for v, u in queue:
        if v in match:
            assert match[v] == u
            continue
        match[v] = u
        queue.append((u, v))
        assert groups[v].keys() == groups[u].keys()
        for j, i in groups[v].items():
            a, d = slots[known[i]]
            b, e = slots[known[groups[u][j]]]
            assert d == e
            queue.append((a, b))
    return tuple(groups[match[v]][j] for v, j in (slots[i] for i in range(len(known))))


def excess(p, hidden):
    lab = cycle_ids(p)
    pairs = {
        tuple(sorted((lab[i], lab[j])))
        for i, j in enumerate(hidden)
        if lab[i] != lab[j]
    }
    return len(pairs) - len(cycles(p)) + 1


def check_match(p, known, hidden, prime):
    assert defect(p, hidden) == 0
    slots, loops, seeds, a = encode(p, known, hidden)
    assert decode(known, slots, loops, seeds) == hidden
    t = excess(p, hidden)
    assert a <= t
    if prime == 2 and len(p) // 4 == len(cycles(p)) - 1:
        assert a == t
    stats["decoders"] += 1


def switched(p, r, b, mask):
    rf = tuple(k if mask >> (j // 4) & 1 else j for j, k in enumerate(r))
    return mul(p, rf), r, mul(rf, b)


def test(p, r, b, prime):
    q = len(p) // 4
    assert defect(p, r) == defect(p, b) == 0
    assert len(cycles(p)) == q + 1
    basis = rows(p, r, b)
    assert rank(basis, prime) == q
    g = edge_vectors(p, r)
    arrows = [
        {k for k in range(q) if rank(basis[:k] + basis[k + 1 :] + [g[i]], prime) == q}
        for i in range(len(p))
    ]

    def d(mask):
        return (
            rank([row for i, row in enumerate(g) if mask >> (i // 4) & 1], prime)
            - mask.bit_count()
        )

    for mask in range(1 << q):
        a, x, y = switched(p, r, b, mask)
        v = len(cycles(a))
        delta = d(mask)
        assert delta >= 0 and v == q + 1 - 2 * delta
        assert defect(a, x) == delta + d(mask ^ ((1 << q) - 1))
        assert defect(a, y) == delta
        assert rank(rows(a, x, y), prime) == v - 1
        assert (
            rank(edge_vectors(a, x), prime) == rank(edge_vectors(a, y), prime) == v - 1
        )
        closed = all(
            mask >> k & 1
            for i, row in enumerate(arrows)
            if mask >> (i // 4) & 1
            for k in row
        )
        assert closed == (delta == 0)
        if closed:
            check_match(a, x, y, prime)
        stats["field switches"] += 1


def fixture():
    base = from_cycles([[3, 2, 9, 1, 5], [0, 8, 4, 7], [11, 6], [10]])
    saved = []
    for c, a, b, before, mask in (
        (0, 1, 3, 1, 1),
        (0, 3, 1, 0, 0),
        (1, 1, 2, 1, 4),
        (1, 2, 1, 1, 2),
        (3, 2, 3, 0, 0),
        (3, 3, 2, 1, 4),
    ):
        p = tuple(base[i ^ c] for i in range(12))
        r = tuple(i ^ a for i in range(12))
        blue = tuple(i ^ b for i in range(12))
        for prime in (2, 3):
            test(p, r, blue, prime)
        assert excess(p, blue) == before
        s, _, y = switched(p, r, blue, mask)
        assert defect(s, y) == excess(s, y) == 0
        saved.append((p, r, blue, mask))
    return saved


def join(data):
    p, r, b = zip(*(z[:3] for z in data), strict=True)

    def concat(group):
        return tuple(i * 12 + j for i, g in enumerate(group) for j in g)

    cut = tuple(
        x if x % 12 else (x + 12) % (12 * len(data)) for x in range(12 * len(data))
    )
    p, r, b = mul(cut, concat(p)), concat(r), concat(b)
    for u, v, w in permutations((p, mul(p, r), mul(p, b))):
        # u,v,w are the three rotations, so the new matchings are u^-1 v,u^-1 w.
        x, y = mul(inv(u), v), mul(inv(u), w)
        assert defect(u, x) == defect(u, y) == 0
        assert rank(rows(u, x, y), 2) == len(u) // 4
        assert excess(u, y) == 4 * (len(data) // 6)
        check_match(u, x, y, 2)
    mask = sum(entry[3] << (3 * i) for i, entry in enumerate(data))
    s, x, y = switched(p, r, b, mask)
    assert defect(s, y) == excess(s, y) == 0
    assert rank(rows(s, x, y), 2) == len(s) // 4
    check_match(s, x, y, 2)


if __name__ == "__main__":
    # This row has signed coefficients 2,-2. Its contact component is fixed.
    p = from_cycles([[0, 2], [1, 3]])
    r, b = (1, 0, 3, 2), (3, 2, 1, 0)
    assert rank(rows(p, r, b), 2) == 0
    test(p, r, b, 3)
    charts = fixture()
    join(charts)
    join(charts * 2)
    print(dict(stats))
