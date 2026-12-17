"""Check the noncommuting height placement and its simultaneous orbit words."""

from itertools import permutations
from random import Random

from cut_registered_corner_ribbon import cut_normal_ribbon
from verify_fission_table_with_a_square_root import right_word
from verify_hidden_full_root_height_clock import build
from verify_mixed_returns_on_the_crossed_height_banks import skip_zero
from verify_private_triple_height_ribbon import entries, trace_height_returns
from verify_removed_exceptional_cycle import constellations, orbit_sets
from verify_reversing_cycle_registrations import cycles, inverse
from verify_ternary_square_triangle_test import presentation


def defect(p):
    return len(p) - len(list(cycles(p)))


def square_root(p, pair_odd=True):
    """Interleave paired equal-length cycles and root the remaining odd ones."""
    by_length = {}
    root = list(range(len(p)))
    for orbit in cycles(p):
        by_length.setdefault(len(orbit), []).append(tuple(orbit))
    for length, parts in by_length.items():
        if length % 2 == 0 and len(parts) % 2:
            return None
        singles = len(parts) % 2 if pair_odd or length % 2 == 0 else len(parts)
        for _ in range(singles):
            orbit = parts.pop()
            for j, x in enumerate(orbit):
                root[x] = orbit[(j + (length + 1) // 2) % length]
        for left, right in zip(parts[::2], parts[1::2]):
            for j, x in enumerate(left):
                root[x] = right[j]
                root[right[j]] = left[(j + 1) % length]
    assert right_word(root, root) == p
    return tuple(root)


def layer_chart(maps, shifts=None, pair_odd=True):
    m, q = len(maps[0]), len(maps)
    n = m*q
    shifts = (0,)*m if shifts is None else shifts
    k, f, movement = [], [], []
    for i in range(m):
        for phase in range(q):
            target = (phase + shifts[i]) % q
            k.append(q*i + (phase + 1) % q)
            f.append((q*i + phase + 1) % n)
            movement.append(q*maps[target][i] + target)
    k, f, movement = tuple(k), tuple(f), tuple(movement)
    v = right_word(inverse(k), movement)
    d = square_root(right_word(v, f), pair_odd=pair_odd)
    if d is None:
        return None
    phases = {"A": right_word(d, inverse(v), inverse(k)), "B": tuple(range(n)),
              "D": d, "K": k}
    return f, v, movement, phases


def verify(maps, shifts=None):
    chart = layer_chart(maps, shifts)
    if chart is None:
        return False
    f, v, movement, phases = chart
    k, n = phases["K"], len(f)
    m, q = len(maps[0]), len(maps)
    numerical = tuple((i + 1) % m for i in range(m))
    between = sum(defect(right_word(inverse(b), a)) for a, b in zip(maps, maps[1:]))
    wrap = defect(right_word(numerical, inverse(maps[0]), maps[-1]))
    kprime = right_word(inverse(v), k, v)
    assert defect(right_word(f, inverse(kprime))) == between + wrap

    assert verify_native(chart, between + wrap - (m-1))
    return True


def verify_native(chart, expected_deficit):
    f, v, movement, phases = chart
    k, n = phases["K"], len(f)
    raw, _ = build(phases)
    ports = tuple(i for i, j in enumerate(raw) if i == j)
    u, w = (constellations(raw, tuple(i ^ mask for i in range(len(raw))), ports)
            for mask in (1, 3))
    assert u is not None and w is not None
    components = len(orbit_sets([u, w]))
    euler = sum(len(list(cycles(p))) for p in (u, w, right_word(inverse(u), w))) - len(ports)
    assert components == n + 1
    assert 2*components - euler == expected_deficit
    if expected_deficit:
        return True

    table = entries()
    half = len(raw)
    keep = [table[t//(4*n), t % 4][0] not in (None, 3, 7) for t in range(half)]
    successor = skip_zero(raw, keep)
    darts = sorted(successor)
    ordinal = {t: i for i, t in enumerate(darts)}
    rotation = tuple(ordinal[successor[t]] for t in darts)
    partner = tuple(ordinal[(t+half) % (2*half)] for t in darts)
    source = inverse(phases['A'])
    positive = tuple(ordinal[half + 4*(2*n+source[x]) + 1] for x in range(n))
    retained = set(positive) | {partner[t] for t in positive}
    following = {}
    for start in retained:
        t = rotation[start]
        while t not in retained:
            t = rotation[t]
        following[start] = t
    j = right_word(f, inverse(k))
    inverse_move = inverse(movement)
    for x, t in enumerate(positive):
        assert following[t] == partner[positive[inverse_move[x]]]
        assert following[following[t]] == positive[j[x]]
    caps = [tuple(positive[x] for x in orbit) for orbit in cycles(movement)
            if all(j[x] == x for x in orbit)]
    signs = tuple(1 if i < t else -1 for i, t in enumerate(partner))
    cut_normal_ribbon(rotation, partner, signs, caps)
    return True


def geodesic(m):
    p = list(range(m))
    stages = [tuple(p)]
    for j in range(1, m):
        # Insert j directly after 0 in the negative cycle (0, j, ..., 1).
        p[0], p[j] = j, p[0]
        stages.append(tuple(p))
    return stages


def check_height_group(pi, chain):
    m = len(pi)
    stages = [right_word(pi, delta) for delta in chain]
    rows = [[(x, 1) for x in orbit] for stage in stages for orbit in cycles(stage)]
    vertices = len(list(cycles(stages[0]))) + len(list(cycles(stages[-1])))
    edges = sum(len(list(cycles(stage))) for stage in stages)
    genera = 0
    for j in range(1, len(stages)):
        jump = right_word(inverse(chain[j-1]), chain[j])
        parts = orbit_sets([stages[j-1], jump])
        vertices += len(parts)
        for part in parts:
            inside = set(part)
            counts = sum(sum(1 for orbit in cycles(p) if orbit[0] in inside)
                         for p in (jump, stages[j-1], stages[j]))
            twice_genus = 2 + len(part) - counts
            assert twice_genus >= 0 and twice_genus % 2 == 0
            genera += twice_genus // 2
    graph_rank = 1 + edges - vertices
    total_genus = (m+1-len(list(cycles(stages[0])))-len(list(cycles(stages[-1])))) // 2
    assert graph_rank + genera == total_genus
    group = presentation(m, rows)
    assert group.abelianisation().rank() == graph_rank + 2*genera
    if genera == 0:
        group.simplify()
        assert group.countGenerators() == graph_rank and group.countRelations() == 0

    return graph_rank + 2*genera


def check_all_states(maps, height_rank, pair_odd):
    _, _, _, phases = layer_chart(maps, pair_odd=pair_odd)
    d = phases['D']
    m, q = len(maps[0]), len(maps)
    # Use the literal fifteen-square presentation, adding the private height
    # relators at one copy of each internal phase cycle.
    _, rows = build(phases)
    rows += [[(q*i+j, 1) for i in orbit] for j in range(q-1)
             for orbit in cycles(maps[j])]
    full = presentation(14*len(d), rows).abelianisation()
    odd = sum(len(orbit) % 2 for orbit in cycles(d))
    even = len(list(cycles(d))) - odd
    assert full.rank() == height_rank + even
    assert full.countInvariantFactors() == odd
    assert all(str(full.invariantFactor(i)) == '2' for i in range(odd))


def two_sided_chart(pi, left, right, selection_seed=None):
    """Interpolate two phase chains, giving each specified stage private slots."""
    m = len(pi)
    identity = tuple(range(m))
    end = tuple((i-1) % m for i in range(m))
    stages = [(identity, value) for value in left]
    stages += [(value, end) for value in right[1:]]
    # The raw D² moves in source-height coordinates by pi v_(f-1) u_f^-1.
    # A transition changing one coordinate contributes either the old or new
    # stage. Complete to even multiplicity, preserving a private occurrence.
    maps = [right_word(pi, v, inverse(u)) for u, v in stages]
    multiplicity = [2]*len(stages)
    for j in range(len(stages)):
        u, v = stages[j]
        prior = stages[j-1][1]
        gamma = right_word(pi, prior, inverse(u)) if j else pi
        multiplicity[maps.index(tuple(gamma))] += 1
    # Each run already uses one transition. Its copies add values of its own.
    runs = [2 + (value % 2 == 0) for value in multiplicity]
    data = [stage for copies, stage in zip(runs, stages) for _ in range(copies)]
    q, n = len(data), len(data)*m
    f = tuple((i+1) % n for i in range(n))
    k, kp, movement = (list(range(n)) for _ in range(3))
    exact = {}
    for j, (u, v) in enumerate(data):
        unext, vnext = data[(j+1) % q]
        for i in range(m):
            source, target = q*u[i]+j, q*v[pi[i]]+j
            k[source] = q*unext[i] + (j+1) % q
            kp[q*v[i]+j] = q*vnext[i] + (j+1) % q
            movement[source] = target
            exact[source] = i
    k, kp, movement = tuple(k), tuple(kp), tuple(movement)
    transport = right_word(inverse(k), movement)
    assert right_word(inverse(transport), k, transport) == kp
    d = square_root(right_word(transport, f))
    assert d is not None
    all_maps = set(maps)
    for j in range(q):
        actual = tuple(exact[d[d[q*data[j][0][i]+j]]] for i in range(m))
        assert actual in all_maps
    phases = {"A": right_word(d, inverse(transport), inverse(k)), "B": tuple(range(n)),
              "D": d, "K": k}
    assert verify_native((f, transport, movement, phases), 0)
    if selection_seed is not None:
        kept, preserved = set(), []
        rng = Random(selection_seed)
        first = 0
        for copies in runs:
            for orbit in cycles(movement):
                if orbit[0] % q == first and (first == 0 or rng.randrange(3) == 0):
                    kept.update(orbit)
                    kept.update(x+1 for x in orbit)
                    preserved.append(tuple(orbit))
            first += copies
        check_deletion(f, k, kp, movement, kept, preserved)
    return maps


def check_deletion(f, k, kp, movement, kept, preserved):
    survivors = sorted(kept)
    ordinal = {x: i for i, x in enumerate(survivors)}
    def restricted(p):
        new = []
        for x in survivors:
            t = p[x]
            while t not in kept:
                t = p[t]
            new.append(ordinal[t])
        return tuple(new)
    clock, source, target, motion = map(restricted, (f, k, kp, movement))
    assert right_word(inverse(motion), source, motion) == target
    size = len(survivors)
    assert clock == tuple((i+1) % size for i in range(size))
    def twin(p):
        return (*p, *(i + size for i in p), 2*size)
    new_f = tuple((i + 1) % (2*size + 1) for i in range(2*size + 1))
    new_k, new_m = twin(source), twin(motion)
    new_v = right_word(inverse(new_k), new_m)
    d = square_root(right_word(new_v, new_f))
    assert d is not None
    j = right_word(new_f, inverse(new_k))
    for orbit in preserved:
        for x in orbit:
            for offset in (0, size):
                i = ordinal[x] + offset
                assert j[i] == i and new_m[i] == ordinal[movement[x]] + offset
    ph = {"A": right_word(d, inverse(new_v), inverse(new_k)), "D": d,
          "B": tuple(range(2*size + 1)), "K": new_k}
    assert verify_native((new_f, new_v, new_m, ph), 0)


if __name__ == '__main__':
    trace_height_returns()
    count = 0
    rng = Random(20261217)
    for m in (2, 3, 4, 5, 7, 11):
        chain = geodesic(m)
        middle = chain[1:][::2]
        if middle[-1] != chain[-1]:
            middle.append(chain[-1])
        phases = [chain[0], *(delta for delta in middle for _ in range(2)), chain[-1]]
        inputs = list(permutations(range(m))) if m <= 4 else (
            tuple(rng.sample(range(m), m)) for _ in range(3))
        for pi in inputs:
            check_height_group(pi, chain)
            height_rank = check_height_group(pi, [chain[0], *middle])
            maps = [right_word(pi, delta) for delta in phases]
            if m <= 3:
                for pair_odd in (False, True):
                    check_all_states(maps, height_rank, pair_odd)
            assert verify(maps)
            count += 1
            for _ in range(2):
                shifts = tuple(rng.randrange(len(maps)) for _ in range(m))
                count += verify(maps, shifts)
        for _ in range(3):
            # These may fail planarity or have no square root. Check the
            # predicted Euler deficit whenever a square root exists.
            stages = [tuple(rng.sample(range(m), m)) for _ in range(4)]
            count += verify(stages)
    for m in (3, 4, 6):
        chain = geodesic(m)
        numerical = tuple((i+1) % m for i in range(m))
        reverse_chain = [right_word(inverse(numerical), delta, numerical) for delta in chain]
        for _ in range(2):
            pi = tuple(rng.sample(range(m), m))
            two_sided_chart(pi, chain, reverse_chain, selection_seed=m+_)
            count += 1
    print(f'Checked the native Euler deficit and private height turns on {count} charts.')
