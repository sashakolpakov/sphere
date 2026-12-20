"""Choose one primitive relation per alternating component, then check rotations."""

from collections import defaultdict
from itertools import product
from math import gcd

from verify_dihedral_hamilton_tables import cycles, rank


def compose(*maps):
    result = list(range(len(maps[0])))
    for m in reversed(maps):
        result = [m[x] for x in result]
    return result


def inverse(p):
    out = [None] * len(p)
    for i, j in enumerate(p):
        out[j] = i
    assert None not in out
    return out


def orbits(p):
    return cycles(dict(enumerate(p)))


def table(n):
    """Two symmetric K,M pairs. Entries and vertices are numbered from zero."""
    if n == 15:

        def output(x, y, second):
            h = 11 if {x % 5, y % 5, (-1 - x - y) % 5} == {0, 1, 3} else 1
            return (-x - y - second * h) % n

    elif n == 25:

        def output(x, y, second):
            a, b = divmod(x, 5)
            c, d = divmod(y, 5)
            e = (-a - c - second) % 5
            h = (a, c, e).count(0)
            return 5 * e + (-b - d - second * h) % 5
    else:
        raise ValueError(n)
    layers = []
    for side in range(2):
        layer = [(x, y, output(x, y, side)) for x, y in product(range(n), repeat=2)]
        for x, y, z in layer:
            assert output(y, z, side) == x and output(z, x, side) == y
        layers.append(layer)
    return layers


def edge(t, omitted, n):
    """An edge is indexed by the class missing from its two endpoints."""
    a, b = (omitted + 1) % 3, (omitted + 2) % 3
    return omitted * n**2 + t[a] * n + t[b]


def triangle(t, n):
    return [edge(t, i, n) for i in range(3)]


def side_walks(n, layers, z, phase):
    """Axes X,Y,Z are the cyclic permutation ending in class z."""
    K, M = layers
    ids = {t: i for i, t in enumerate(K)}
    x, y = (z + 1) % 3, (z + 2) % 3
    N = n * n

    def swap(axis):
        p = []
        for t in K:
            a, b = (axis + 1) % 3, (axis + 2) % 3
            u = list(t)
            u[a], u[b] = u[b], u[a]
            p.append(ids[tuple(u)])
        return p

    def addresses(axis):
        addr = {edge(t, axis, n): i for i, t in enumerate(K)}
        return [addr[edge(t, axis, n)] for t in M]

    base = inverse(addresses(z))
    R = compose(addresses(y), base)
    S = compose(addresses(x), base)
    E = swap(z)
    assert compose(E, R, E) == S
    for p in R, S, compose(S, inverse(R)):
        assert all(len(c) == n for c in orbits(p))

    X = swap(x)
    for _ in range(abs(phase)):
        X = compose(R if phase > 0 else inverse(R), X)
    Y = compose(E, X, E)
    F = compose(inverse(R), X)
    G = compose(inverse(S), Y)
    assert compose(E, F, E) == G
    assert all(compose(p, p) == list(range(N)) for p in (X, Y, E, F, G))
    main = []
    for orbit in orbits(E):
        row = []
        for t in orbit:
            row += [edge(K[t], z, n), edge(K[X[t]], y, n), edge(K[E[X[t]]], x, n)]
        main.append(row)

    choices = []
    for sector, P in enumerate((X, F)):
        left = R if sector else list(range(N))
        right = S if sector else list(range(N))
        unseen = set(range(N))
        while unseen:
            first = min(unseen)
            comp = {first}
            queue = [first]
            while queue:
                t = queue.pop()
                for u in P[t], E[t]:
                    if u not in comp:
                        comp.add(u)
                        queue.append(u)
            unseen.difference_update(comp)
            if any(t in (P[t], E[t]) for t in comp):
                continue
            p, q = [], []
            t = first
            while True:
                p.append(t)
                q.append(P[t])
                t = E[P[t]]
                if t == first:
                    break
            k = len(p)
            assert k >= 2 and len(comp) == 2 * k
            upper = [edge(K[left[p[0]]], y, n), edge(K[left[q[0]]], y, n)]
            lower = [
                [edge(K[right[q[i - 1]]], x, n), edge(K[right[p[(i + 1) % k]]], x, n)]
                for i in range(k)
            ]
            # The z and d relations use the lower circle or the first lens.
            choices.append(
                (sector, [e for part in lower for e in part], upper + lower[0][::-1])
            )
    return main, choices


def binary(w):
    r = 0
    for i in w:
        r ^= 1 << i
    return r


def pivots(rows):
    basis = {}
    for row in rows:
        while row:
            k = row.bit_length()
            if k not in basis:
                basis[k] = row
                break
            row ^= basis[k]
    return basis


def project(row, basis):
    out = 0
    while row:
        k = row.bit_length()
        if k in basis:
            row ^= basis[k]
        else:
            out ^= 1 << (k - 1)
            row ^= 1 << (k - 1)
    return out


def choose(options):
    """Augment independent representatives, verified again on the actual walks."""
    selected = {}
    while len(selected) < len(options):
        basis = {}

        def reduce_row(row, basis=basis):
            mask = 0
            while row:
                k = row.bit_length()
                if k not in basis:
                    break
                vector, used = basis[k]
                row ^= vector
                mask ^= used
            return row, mask

        for i, a in selected.items():
            v, mask = reduce_row(options[i][a])
            assert v
            basis[v.bit_length()] = (v, mask ^ (1 << i))
        pending = [
            (i, a) for i in range(len(options)) if i not in selected for a in (0, 1)
        ]
        pred = dict.fromkeys(pending)
        for current in pending:
            i, a = current
            v, mask = reduce_row(options[i][a])
            if v:
                while current is not None:
                    j, b = current
                    selected[j] = b
                    current = pred[current]
                break
            while mask:
                j = mask.bit_length() - 1
                mask ^= 1 << j
                candidate = (j, 1 - selected[j])
                if candidate not in pred:
                    pred[candidate] = current
                    pending.append(candidate)
        else:
            raise ValueError("no augmentation")
    return selected


def check_orders(n, families):
    """Check the two opposite orders, edge uses, and every actual chart."""
    ends = {}
    for i in range(3 * n**2):
        z, r = divmod(i, n**2)
        a, b = divmod(r, n)
        ends[i] = ((z + 1) % 3 * n + a, (z + 2) % 3 * n + b)
    pair = defaultdict(dict)
    orders = defaultdict(list)
    for slot, walks in enumerate(families):
        for w in walks:
            assert len(set(w)) == len(w)
            for i, e in enumerate(w):
                assert slot not in orders[e]
                orders[e].append(slot)
                f = w[i - 1]
                common = set(ends[e]).intersection(ends[f])
                assert len(common) == 1
                p = pair[common.pop()]
                assert (e, slot) not in p and (f, slot) not in p
                p[e, slot], p[f, slot] = (f, slot), (e, slot)
    assert len(pair) == 3 * n
    for v, p in pair.items():
        rotation = {}
        adjacent = [e for e in ends if v in ends[e]]
        for e in adjacent:
            order = orders[e] if v == ends[e][0] else orders[e][::-1]
            assert {0, 2, 4, 6}.issubset(order)
            for i, slot in enumerate(order):
                rotation[e, slot] = e, order[i - 1]
        assert p.keys() == rotation.keys()
        seen, pending = set(), [next(iter(p))]
        while pending:
            x = pending.pop()
            if x not in seen:
                seen.add(x)
                pending.extend((rotation[x], p[x]))
        assert len(seen) == len(p)
        faces = list(cycles({x: rotation[p[x]] for x in p}))
        assert len(adjacent) - len(p) // 2 + len(faces) == 2
    return ends


def odd_rank(ends, words, prime):
    """One bit set for each residue, holding all positions at that value."""
    basis = {}
    full = (1 << len(ends)) - 1
    for word in words:
        row = [0] * prime
        for i, e in enumerate(word):
            sign = 1 if ends[e][0] in ends[word[i - 1]] else -1
            row[sign] |= 1 << e
        row[0] = full ^ (row[1] | row[-1])
        while row[0] != full:
            bit = (row[0] ^ full).bit_length()
            scale = next(j for j in range(1, prime) if row[j].bit_length() == bit)
            if bit not in basis:
                basis[bit] = {
                    k: [
                        row[(j * scale * pow(-k, -1, prime)) % prime]
                        for j in range(prime)
                    ]
                    for k in range(1, prime)
                }
                break
            other = basis[bit][scale]
            result = [0] * prime
            for a, u in enumerate(row):
                for b, v in enumerate(other):
                    result[(a + b) % prime] |= u & v
            row = result
    return len(basis)


def construct(n, phases):
    layers = table(n)
    families = [[] for _ in range(8)]
    families[0] = [triangle(t, n) for t in layers[0]]
    families[4] = [triangle(t, n) for t in layers[1]]
    options = []
    for side, phase in enumerate(phases):
        main, choices = side_walks(n, layers, side, phase)
        families[2 + 4 * side] = main
        for sector, u, v in choices:
            slot = (1 + 2 * sector) if side == 0 else (7 - 2 * sector)
            options.append((slot, u, v))
    base = pivots(binary(w) for ws in families for w in ws)
    choices = [
        (project(binary(u), base), project(binary(v), base)) for _, u, v in options
    ]
    selected = choose(choices)
    for i, (_, u, v) in enumerate(options):
        families[options[i][0]].append((u, v)[selected[i]])
    ends = check_orders(n, families)
    words = [w for family in families for w in family]
    r = rank(binary(w) for w in words)
    assert r == 3 * n**2 - 3 * n + 1 == len(base) + len(options)
    print(
        f"n={n}, phases={phases}, binary rank={r}, choices={len(options)}, length={sum(map(len, words))}"
    )
    for prime in (3, 5):
        print(f"mod-{prime} deficiency", r - odd_rank(ends, words, prime))
    return ends, words


def folded_rank(n, shift):
    layers = [
        [(a, b, (-a - b - k) % n) for a, b in product(range(n), repeat=2)]
        for k in (0, 1)
    ]
    rows = [binary(triangle(t, n)) for layer in layers for t in layer]
    for side in (0, 1):
        main, choices = side_walks(n, layers, side, 0)
        offsets = (shift * side, -shift * side, 0)
        physical = {}
        for index in range(3 * n * n):
            k, address = divmod(index, n * n)
            a, b = divmod(address, n)
            i, j = (k + 1) % 3, (k + 2) % 3
            physical[index] = (
                k * n * n + ((a - offsets[i]) % n) * n + (b - offsets[j]) % n
            )
        for _, z, d in choices:
            main.extend((z, d))
        rows.extend(binary(physical[e] for e in w) for w in main)
    h = gcd(n, shift)
    residual = 3 * n * n - 3 * n + 1 - rank(rows)
    assert residual == (h - 1) * (h - 2) // 6
    print(f"n={n}, shift={shift}, simultaneous binary deficiency={residual}")


if __name__ == "__main__":
    construct(15, (-2, 5))
    construct(25, (-1, 5))
    folded_rank(9, 3)
    folded_rank(15, 5)
    folded_rank(21, 7)
