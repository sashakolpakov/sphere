"""Finite checks for nonlocal subdivisions in the partial-surface test.

This uses only permutation tables and exact rational linear algebra.
It performs no sphere recognition and does not enumerate sphere gluings.
"""

from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations, product
from math import comb
import argparse
import json


def inverse(p):
    ans = [0] * len(p)
    for x, y in enumerate(p):
        ans[y] = x
    return ans


def cycles(p):
    seen = set()
    ans = []
    for x in range(len(p)):
        if x in seen:
            continue
        walk = []
        while x not in seen:
            seen.add(x)
            walk.append(x)
            x = p[x]
        ans.append(walk)
    return ans


def rotation(blocks):
    ans = [None] * (3 * len(blocks))
    for block in blocks:
        for x, y in zip(block, block[1:] + block[:1]):
            ans[x] = y
    return ans


def noncrossing(p, rim):
    successor = [None] * len(rim)
    for x, y in zip(rim, rim[1:] + rim[:1]):
        successor[x] = y
    inv = inverse(p)
    return len(cycles(p)) + len(cycles([inv[y] for y in successor])) == len(p) + 1


def triple_partitions(start, stop):
    if start == stop:
        return [()]
    ans = []
    for b in range(start + 1, stop, 3):
        for c in range(b + 1, stop, 3):
            for left, middle, right in product(
                    triple_partitions(start + 1, b),
                    triple_partitions(b + 1, c),
                    triple_partitions(c + 1, stop)):
                ans.append(((start, b, c),) + left + middle + right)
    return ans


def check_windows(max_q=5):
    tests = accepted = distant = 0
    for q in range(1, max_q + 1):
        n = 3 * q
        for blocks in triple_partitions(0, n):
            for block in blocks:
                for offset in range(3):
                    a, b, c = block[offset:] + block[:offset]
                    for delta in range(n):
                        db, cb = (delta - b) % n, (c - b) % n
                        prefix = {x for x in range(n) if 0 < (x - b) % n < db}
                        predicted = (0 < db <= cb and all(
                            not (set(t) & prefix) or set(t) <= prefix
                            for t in blocks if t != block))
                        ec, ea, eb = n, n + 1, n + 2
                        rim = list(range(n))
                        rim[delta:delta] = [ec, ea, eb]
                        new_blocks = [t for t in blocks if t != block]
                        new_blocks += [(a, b, ec), (ea, eb, c)]
                        actual = noncrossing(rotation(new_blocks), rim)
                        assert actual == predicted
                        tests += 1
                        accepted += actual
                        distant += actual and delta != c
    return dict(tests=tests, accepted=accepted, nonlocal_accepted=distant)


@dataclass(frozen=True)
class State:
    rim: tuple
    blocks: tuple
    sigma: tuple
    selected: frozenset


def check_state(state):
    p = rotation(state.blocks)
    inv = inverse(state.sigma)
    a = [inv[p[state.sigma[x]]] for x in range(len(p))]
    assert noncrossing(p, state.rim)
    assert noncrossing(a, state.rim)
    assert {state.sigma[x] for x in state.selected} == state.selected
    assert all(sum(x in state.selected for x in block) in (0, 2)
               for block in state.blocks)


def selected_triple(state, index):
    block = state.blocks[index]
    omitted, = [x for x in block if x not in state.selected]
    j = block.index(omitted)
    return block[(j + 1) % 3], block[(j + 2) % 3], omitted


def pair_move(state, x, y):
    a, b, c = selected_triple(state, x)
    d, e, f = selected_triple(state, y)
    inv = inverse(state.sigma)
    alpha, beta, gamma = inv[a], inv[b], inv[c]
    delta, epsilon, zeta = inv[d], inv[e], inv[f]
    n = len(state.sigma)
    ea, eb, ec, fa, fb, fc = range(n, n + 6)
    packet = {zeta: (ec, ea, eb), gamma: (fc, fa, fb)}
    rim = tuple(v for old in state.rim for v in (*packet.get(old, ()), old))
    sigma = list(state.sigma) + [None] * 6
    for old, new, successor in ((alpha, ea, a), (beta, eb, b),
                                (delta, fa, d), (epsilon, fb, e)):
        sigma[old] = new
        sigma[new] = successor
    sigma[gamma], sigma[zeta] = f, c
    sigma[ec], sigma[fc] = fc, ec
    result = State(rim, state.blocks + ((ea, eb, ec), (fa, fb, fc)),
                   tuple(sigma), state.selected | {ea, eb, fa, fb})
    same = any(c in walk and f in walk for walk in cycles(state.sigma))
    return result, same


class DSU:
    def __init__(self, n):
        self.parent = list(range(n))

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def join(self, x, y):
        self.parent[self.find(x)] = self.find(y)


def rational_rank(rows, width):
    matrix = [[Fraction(x) for x in row] for row in rows]
    r = 0
    for col in range(width):
        pivot = next((j for j in range(r, len(matrix)) if matrix[j][col]), None)
        if pivot is None:
            continue
        matrix[r], matrix[pivot] = matrix[pivot], matrix[r]
        z = matrix[r][col]
        matrix[r] = [x / z for x in matrix[r]]
        for j in range(len(matrix)):
            if j != r and matrix[j][col]:
                z = matrix[j][col]
                matrix[j] = [x - z * y for x, y in zip(matrix[j], matrix[r])]
        r += 1
    return r


def surface_and_residual(state):
    q = len(state.blocks)
    labels = {x: i for i, block in enumerate(state.blocks) for x in block}
    slot_cycles = cycles(state.sigma)
    words = [[labels[x] for x in walk] for walk in slot_cycles]
    chosen = [j for j, walk in enumerate(slot_cycles) if walk[0] in state.selected]
    selected_edges = {labels[x] for x in state.selected}
    dsu = DSU(2 * q)
    for j in chosen:
        word = words[j]
        for e, f in zip(word, word[1:] + word[:1]):
            dsu.join(2 * e + 1, 2 * f)
    roots = sorted({dsu.find(2 * e + bank) for e in selected_edges for bank in (0, 1)})
    number = {root: i for i, root in enumerate(roots)}
    tails = {e: number[dsu.find(2 * e)] for e in selected_edges}
    heads = {e: number[dsu.find(2 * e + 1)] for e in selected_edges}
    component = DSU(len(roots))
    for e in selected_edges:
        component.join(tails[e], heads[e])
    vertices = defaultdict(list)
    for v in range(len(roots)):
        vertices[component.find(v)].append(v)
    edge_counts = Counter(component.find(tails[e]) for e in selected_edges)
    face_counts = Counter(component.find(tails[words[j][0]]) for j in chosen)
    chi = sorted(len(vs) - edge_counts[c] + face_counts[c] for c, vs in vertices.items())
    assert all(x in (1, 2) for x in chi)
    names = {}
    for vs in vertices.values():
        for v in vs[1:]:
            names[v] = len(names)
    free = {e: len(names) + i for i, e in enumerate(sorted(set(range(q)) - selected_edges))}
    width = len(names) + len(free)
    images = []
    for e in range(q):
        row = [0] * width
        if e in selected_edges:
            if tails[e] in names:
                row[names[tails[e]]] -= 1
            if heads[e] in names:
                row[names[heads[e]]] += 1
        else:
            row[free[e]] = 1
        images.append(row)
    relations = [[sum(images[e][i] for e in word) for i in range(width)]
                 for j, word in enumerate(words) if j not in chosen]
    return chi, len(names), len(free), width - rational_rank(relations, width)


def common_circle(a, p):
    nu = list(a)
    pinv = inverse(p)
    while len(cycles(nu)) > 1:
        labels = {x: j for j, walk in enumerate(cycles(nu)) for x in walk}
        faces = cycles([pinv[x] for x in nu])
        pair = next((face[0], x) for face in faces for x in face
                    if labels[x] != labels[face[0]])
        u, v = pair
        nu[u], nu[v] = nu[v], nu[u]
    return tuple(cycles(nu)[0])


def anchor_state(rows, cube=False):
    q = len(rows[0])
    a = [3 * j + (i + 1) % 3 for j in range(q) for i in range(3)]
    transport = [3 * rows[i][j] + i for j in range(q) for i in range(3)]
    inv = inverse(transport)
    p = [inv[a[transport[x]]] for x in range(3 * q)]
    sigma = tuple(inv[x] for x in range(3 * q))
    blocks = tuple(tuple(walk) for walk in cycles(p))
    if cube:
        labels = {x: i for i, block in enumerate(blocks) for x in block}
        selected = frozenset(x for walk in cycles(sigma)
                             if {labels[y] for y in walk} <= {0, 1, 2} for x in walk)
    else:
        selected = frozenset(x for x in range(3 * q) if x % 3 in (0, 1))
    result = State(common_circle(a, p), blocks, sigma, selected)
    check_state(result)
    return result


def check_pairs():
    bases = []
    for q in range(2, 8):
        ident = tuple(range(q))
        successor = tuple((x + 1) % q for x in range(q))
        bases.append(anchor_state((ident, ident, successor)))
    bases.append(anchor_state(tuple(tuple(x ^ a for x in range(4)) for a in (1, 2, 3)), True))
    counts = Counter()
    for base in bases:
        level = [base]
        for depth in range(2):
            next_level = []
            for old in level:
                old_data = surface_and_residual(old)
                eligible = [i for i, block in enumerate(old.blocks)
                            if sum(x in old.selected for x in block) == 2]
                for x, y in combinations(eligible, 2):
                    new, same = pair_move(old, x, y)
                    check_state(new)
                    new_data = surface_and_residual(new)
                    assert new_data[:1] == old_data[:1]
                    assert new_data[1] == old_data[1] + 2
                    assert new_data[2] == old_data[2]
                    delta = new_data[3] - old_data[3]
                    assert delta == 0 if same else delta in (1, 2)
                    counts['same_cycle' if same else 'different_cycle'] += 1
                    counts[f'betti_increase_{delta}'] += 1
                    if depth == 0:
                        next_level.append(new)
            level = next_level
    return dict(counts)


def endpoint_key(state, old_slots):
    """Forget fresh names, retain the rooted rim and the original-slot role."""
    rim = list(state.rim)
    start = rim.index(0)
    rim = rim[start:] + rim[:start]
    rank = {x: i for i, x in enumerate(rim)}
    p = rotation(state.blocks)
    return (tuple(rank[p[x]] for x in rim),
            tuple(rank[state.sigma[x]] for x in rim),
            tuple(rank[x] for x in range(old_slots)))


def incident_order_key(history, q):
    return tuple(tuple(edge for edge in history if x in edge) for x in range(q))


def decode_incident_orders(state, q):
    """Read event pairs and their local time orders from the final table."""
    labels = {x: i for i, block in enumerate(state.blocks) for x in block}
    owner = {}
    orders = []
    for x in range(q):
        a, b, _ = selected_triple(state, x)
        read = []
        v = state.sigma[a]
        while v != a:
            read.append(labels[v])
            v = state.sigma[v]
        other = []
        v = state.sigma[b]
        while v != b:
            other.append(labels[v])
            v = state.sigma[v]
        assert read == other
        for new_edge in read:
            assert new_edge >= q and new_edge not in owner
            owner[new_edge] = x
        orders.append(read)
    event = {}
    for walk in cycles(state.sigma):
        if walk[0] in state.selected:
            continue
        if labels[walk[0]] < q:
            assert len(walk) == 1
            continue
        assert len(walk) == 2
        e, f = (labels[v] for v in walk)
        pair = tuple(sorted((owner[e], owner[f])))
        assert pair[0] != pair[1]
        event[e] = event[f] = pair
    assert len(event) == 2 * (q - 1)
    return tuple(tuple(event[e] for e in row) for row in orders)


def check_sequential_counts(max_q=6):
    results = []
    for q in range(2, max_q + 1):
        ident = tuple(range(q))
        successor = tuple((x + 1) % q for x in range(q))
        base = anchor_state((ident, ident, successor))
        level = [(base, ())]
        for _ in range(q - 1):
            next_level = []
            for state, history in level:
                for x, y in combinations(range(q), 2):
                    new, same = pair_move(state, x, y)
                    if same:
                        next_level.append((new, history + ((x, y),)))
            level = next_level
        endpoint_to_trace = {}
        trace_to_endpoint = {}
        for state, history in level:
            check_state(state)
            decoded = decode_incident_orders(state, q)
            assert decoded == incident_order_key(history, q)
            endpoint = endpoint_key(state, 3 * q)
            assert endpoint_to_trace.setdefault(endpoint, decoded) == decoded
            assert trace_to_endpoint.setdefault(decoded, endpoint) == endpoint
        wanted = comb(3 * q - 3, q - 1) // (2 * q - 1)
        assert len(level) == q ** (q - 2)
        assert len(endpoint_to_trace) == len(trace_to_endpoint) == wanted
        results.append(dict(original_generators=q, histories=len(level),
                            endpoints=len(endpoint_to_trace),
                            final_generators=3 * q - 2,
                            nonroot_vertices=2 * q - 2))
    return results


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--count-max-q', type=int, default=6,
                        help='largest original cycle for endpoint enumeration')
    args = parser.parse_args()
    print(json.dumps({'window_checks': check_windows(), 'paired_checks': check_pairs(),
                      'sequential_counts': check_sequential_counts(args.count_max_q),
                      'result': 'PASS'}, indent=2))
