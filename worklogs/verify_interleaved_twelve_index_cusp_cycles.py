"""Check the two mixed returns and the closed fibres after interleaving C0 and P0."""

from collections import Counter
from random import Random

from regina import engine as regina
from verify_localized_hexagon_clock import cycles, material_links, residual_words
from verify_twelve_sheet_cusp_meridian import (
    chart,
    event_table,
    free_rank,
    mul,
    neg,
    normals,
)

RUNS = (
    ("P", 1),
    ("C", 4),
    ("P", 3),
    ("C", 3),
    ("P", 1),
    ("C", 8),
    ("P", 1),
    ("C", 3),
    ("P", 12),
)
PRIVATE = (
    (-1, 2, -4, 5),
    (1, -5, 6, -11, 10, -4, 5, -8, 9, -3),
    (-2, 3, -12, 11, -6, 4),
    (4, -10, 11, -7, 8, -5),
    (-5, 6, -11, 12, -9, 8),
)
FORWARD = (-6, 5, -8, 7, -11, 12, -3)
BACKWARD = (3, -12, 11)


def register(slots, ledger, permutation):
    by_key = {key: slots[18 * j : 18 * (j + 1)] for j, key in enumerate(ledger)}
    result = []
    for key in ledger:
        side, cusp, module = key
        if cusp:
            result.extend(by_key[key])
        elif side == 0:
            streams = {
                "C": iter(by_key[key]),
                "P": iter(by_key[1, 0, permutation[module]]),
            }
            for bank, length in RUNS:
                result.extend(next(streams[bank]) for _ in range(length))
            assert not any(list(stream) for stream in streams.values())
    return result


def at(word, module):
    return tuple(a + 12 * module if a > 0 else a - 12 * module for a in word)


def cyclic(word):
    value = ()
    for letter in word:
        value = mul(value, (letter,))
    while len(value) > 1 and value[0] == -value[-1]:
        value = value[1:-1]
    if not value:
        return ()
    return min(w[j:] + w[:j] for w in (value, neg(value)) for j in range(len(w)))


def expected(permutation):
    rows = [at(w, q) for q in range(len(permutation)) for w in PRIVATE]
    for cycle in cycles(permutation):
        rows.append(tuple(x for q in cycle for x in at(FORWARD, q)))
        rows.append(tuple(x for q in reversed(cycle) for x in at(BACKWARD, q)))
    return rows


def port_gradients(permutation):
    """Each active segment gets its own height, with C0_i equal to P0_pi(i)."""
    p_triples = ((10, 6, 5), (8, 11, 2), (0, 4, 7), (3, 1, 9))
    p_class = {i: j for j, triple in enumerate(p_triples) for i in triple}
    preimage = {p: i for i, p in enumerate(permutation)}
    gradients = []
    for module in range(len(permutation)):
        for site in range(12):
            c = 1 + 7 * module + site // 3
            p = 1 + 7 * module + 3 + p_class[site]
            if p_class[site] == 0:
                p = 1 + 7 * preimage[module]
            gradients.append((-c, p) if c != p else ())
    return gradients


def check_gradients(permutation, rows):
    gradients = port_gradients(permutation)
    for row in rows:
        value = ()
        for letter in row:
            word = gradients[abs(letter) - 1]
            value = mul(value, word if letter > 0 else neg(word))
        assert not value
    neighbours = {v: set() for v in range(1, 1 + 7 * len(permutation))}
    for step in gradients:
        if step:
            a, b = -step[0], step[1]
            neighbours[a].add(b)
            neighbours[b].add(a)
    components = []
    unseen = set(neighbours)
    while unseen:
        frontier = [unseen.pop()]
        for a in frontier:
            for z in neighbours[a].intersection(unseen):
                unseen.remove(z)
                frontier.append(z)
        components.append(len(frontier))
    assert sorted(components) == sorted(7 * len(c) for c in cycles(permutation))


def check(permutation, seed, check_fibres):
    m = len(permutation)
    rng = Random(seed)
    ledger = []
    for side in (0, 1):
        for cusp in range(4):
            order = list(range(m))
            rng.shuffle(order)
            ledger.extend((side, cusp, q) for q in order)
    size, switches = event_table(m, ledger, lambda s, l: register(s, l, permutation))
    rows = residual_words(12 * m, size, switches)
    check_gradients(permutation, rows)
    recorded = Counter(cyclic(w) for w in rows)
    assert recorded == Counter(cyclic(w) for w in expected(permutation))
    orbits = cycles(permutation)
    k = len(orbits)
    assert free_rank(12 * m, rows) == 7 * m - k
    assert [material_links(size, switches, col) for col in (1, 2)] == [
        [4 * m - k],
        [3 * m - k],
    ]
    if check_fibres:
        module = {q: j + 1 for j, cycle in enumerate(orbits) for q in cycle}
        words = [() if i % 12 < 3 else (module[i // 12],) for i in range(12 * m)]
        _, surfaces = normals(m, size, switches, words)
        topology = (
            [((296 * m - 2), [(2, True, False)])]
            if k == 1
            else [
                (524 * len(cycle), [(2 - 12 * len(cycle), True, False)])
                for cycle in orbits
            ]
        )
        assert surfaces == topology
    print(
        f"{m} modules, {k} cycles, free rank {7 * m - k}, links {4 * m - k} and {3 * m - k}"
    )


def split_sphere_check(m):
    permutation = list(range(1, m)) + [0]
    ledger = [(side, cusp, j) for side in (0, 1) for cusp in range(4) for j in range(m)]
    size, switches = event_table(m, ledger, lambda s, l: register(s, l, permutation))
    clock_ids = []
    clocks = 0
    for side, cusp, _ in ledger:
        if (side, cusp) == (1, 0):
            continue
        clock_ids.extend([clocks] * (36 if (side, cusp) == (0, 0) else 18))
        clocks += 1
    assert clocks == 7 * m
    clock_slots = iter(clock_ids)
    split = []
    for bank, a, b in switches:
        if a == 0:
            j = next(clock_slots)
            if j:
                a = size + j - 1
        split.append((bank, a, b))
    assert next(clock_slots, None) is None
    adjacency, _, _ = chart(m, size + clocks - 1, split, [() for _ in range(12 * m)])
    triangulation = regina.Triangulation3()
    tets = triangulation.newTetrahedra(len(adjacency))
    for v, neighbours in enumerate(adjacency):
        for c, z in enumerate(neighbours):
            if v < z:
                tets[v].join(c, tets[z], regina.Perm4())
    assert (
        triangulation.isClosed()
        and triangulation.isValid()
        and triangulation.isConnected()
    )
    triangulation.simplify()
    assert triangulation.isSphere()
    print(f"separate clocks on a {m}-cycle give a native sphere")


if __name__ == "__main__":
    for m in (1, 2, 4, 6):
        check(list(range(1, m)) + [0], 37, True)
        if m > 1:
            check([i ^ 1 for i in range(m)], 83, True)
    for seed in range(4):
        p = list(range(13))
        Random(seed).shuffle(p)
        check(p, seed + 5, False)
    for m in (1, 2, 3):
        split_sphere_check(m)
