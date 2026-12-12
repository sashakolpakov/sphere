"""Check signed polygon reduction, the projected pivots and actual graph paths over Q."""

from collections import Counter, defaultdict, deque
from fractions import Fraction
from itertools import combinations, pairwise
from math import lcm
from random import Random

if not __debug__:
    raise RuntimeError("Run without -O to enable the regression checks.")


def independent(vectors):
    pivots, accepted = {}, []
    for name, vector in vectors.items():
        row = {edge: Fraction(value) for edge, value in vector.items() if value}
        while row:
            first = min(row)
            scale = row[first]
            if first not in pivots:
                pivots[first] = {edge: value / scale for edge, value in row.items()}
                accepted.append(name)
                break
            for edge, value in pivots[first].items():
                row[edge] = row.get(edge, 0) - scale * value
                if not row[edge]:
                    del row[edge]
    return accepted


def occurrences(columns):
    rows = defaultdict(list)
    for face, column in columns.items():
        for edge in column:
            rows[edge].append(face)
    return rows


def signed_components(columns, pairs):
    dual = defaultdict(list)
    for edge, (a, b) in pairs.items():
        dual[a].append((b, edge))
        dual[b].append((a, edge))
    signs, result = {}, []
    for root in columns:
        if root in signs:
            continue
        signs[root] = 1
        component, tree = [root], []
        for face in component:
            for other, edge in dual[face]:
                if other not in signs:
                    signs[other] = -signs[face] * columns[face][edge] * columns[other][edge]
                    tree.append((other, edge))
                    component.append(other)
        polygon = Counter()
        for face in component:
            for edge, value in columns[face].items():
                polygon[edge] += signs[face] * value
        polygon = {edge: value for edge, value in polygon.items() if value}
        assert not any(edge in polygon for _, edge in tree)
        divergence = Counter()
        for (a, b), value in polygon.items():
            divergence[a] -= value
            divergence[b] += value
        assert not any(divergence.values())
        chords = sorted(polygon.keys() & pairs.keys())
        assert all(abs(polygon[edge]) == 2 for edge in chords)
        result.append((tree, polygon, chords[0] if chords else None))
    return result


def distinct_pivots(polygons):
    owners = {}

    def assign(face, seen):
        for edge in polygons[face]:
            if edge not in seen:
                seen.add(edge)
                if edge not in owners or assign(owners[edge], seen):
                    owners[edge] = face
                    return True
        return False

    for face in polygons:
        assert assign(face, set())
    return {face: edge for edge, face in owners.items()}


def route(target, support, known):
    assert target not in known and target in support
    allowed = set(support) - {target}
    assert allowed <= known
    graph = defaultdict(list)
    for a, b in allowed:
        graph[a].append(b)
        graph[b].append(a)
    start, end = target
    queue, parent = deque([start]), {start: None}
    while end not in parent:
        assert queue, f"No route in the displayed polygon for {target}"
        v = queue.popleft()
        for other in graph[v]:
            if other not in parent:
                parent[other] = v
                queue.append(other)
    walk = [end]
    while walk[-1] != start:
        walk.append(parent[walk[-1]])
    assert all(tuple(sorted((v, w))) in known for v, w in pairwise(walk))
    known.add(tuple(sorted((walk[0], walk[-1]))))
    return len(walk) - 1


def priority_order(weights, balanced, pivots, rng=None):
    """Sample successive largest edges by a weighted race, or derandomize that race."""
    pending, available, largest = set(balanced), set(weights), []
    probabilities = {i: weights[pivots[i]] / sum(weights[e] for e in polygon)
                     for i, polygon in balanced.items()}
    common = lcm(*(w.denominator for w in weights.values()))
    while available:
        changes = {edge: sum(int(edge == pivots[i]) - probabilities[i] for i in pending if edge in balanced[i])
                   for edge in sorted(available)}
        # Edges outside an unresolved support have no effect on its race.
        assert sum(weights[edge] * gain for edge, gain in changes.items()) == 0
        if rng is None:
            edge = max(changes, key=changes.__getitem__)
            assert changes[edge] >= 0
        else:
            ticket = rng.randrange(sum(int(common * weights[edge]) for edge in available))
            for edge in changes:
                ticket -= int(common * weights[edge])
                if ticket < 0:
                    break
        largest.append(edge)
        available.remove(edge)
        pending = {i for i in pending if edge not in balanced[i]}
    return list(reversed(largest))


def check_greedy_constants():
    def p(r):
        return Fraction(1, (r + 1) * (r + 2))

    mu = {1: Fraction(1, 30), 7: Fraction(0)}
    mu.update({s: (p(s) - p(s + 1)) / 2 for s in range(2, 7)})
    lam = {s: mu[s] - mu[s + 1] for s in range(1, 7)}
    assert min(lam.values()) >= 0
    for d in range(2, 8):
        saving = Fraction(7, 60) - p(d) if d >= 3 else Fraction(0)
        for r in range(1, d + 2):
            term = sum(v * ((d + s + 1 - 2 * r) * (r <= s) - (s + 1)) for s, v in lam.items())
            assert p(r) <= Fraction(1, 6) - saving / 2 + term
        if d >= 3:
            assert saving >= (1 - Fraction(1, d)) / 10
    # For d>=7, each G_s is nondecreasing in d while r<=6; otherwise it is constant.
    # For r>=7 the left-hand p(r) decreases and all G_s are constant.
    assert Fraction(7, 60) - p(7) >= Fraction(1, 10)
    greedy, polygon = Fraction(10, 11), Fraction(1, 11)
    assert polygon == greedy / 10 and greedy + polygon == 1 and greedy / 3 == Fraction(10, 33)
    # e-coefficient E -> 6*beta*E/(E+D) increases because D=7 beta−1/3>0.
    log_two_lower = 2 * (Fraction(1, 3) + Fraction(1, 81))
    assert 7 * (3 + 64 * log_two_lower) / 972 > Fraction(1, 3)
    assert Fraction(10, 33) < Fraction(5, 16) < Fraction(28, 87)


def check(triangles, edges, rng):
    original = {}
    for i, triangle in enumerate(triangles):
        a, b, c = sorted(triangle)
        assert a < b < c
        sign = rng.choice((-1, 1))
        original[i] = {(a, b): sign, (b, c): sign, (a, c): -sign}
    basis = independent(original)
    columns = {i: original[i] for i in basis}
    peeled = []
    while True:
        rows = occurrences(columns)
        singleton = next((edge for edge, faces in rows.items() if len(faces) == 1), None)
        if singleton is None:
            break
        face, = rows[singleton]
        peeled.append((face, singleton))
        del columns[face]
    isolated = edges - rows.keys() - {edge for _, edge in peeled}
    pairs = {edge: faces for edge, faces in rows.items() if len(faces) == 2}
    high = {edge for edge, faces in rows.items() if len(faces) >= 3}
    components = signed_components(columns, pairs)
    balanced = {i: polygon for i, (_, polygon, chord) in enumerate(components) if chord is None}
    assert all(set(polygon) <= high for polygon in balanced.values())
    assert len(independent(balanced)) == len(balanced)
    pair_columns = {i: {e: v for e, v in col.items() if e in pairs} for i, col in columns.items()}
    assert len(independent(pair_columns)) == len(columns) - len(balanced)
    pivots = distinct_pivots(balanced)
    forest = {edge for tree, _, _ in components for _, edge in tree}
    chords = {chord for _, _, chord in components if chord is not None}
    weights = {e: Fraction(1, len(rows[e]) ** 2) for e in high}
    q = sum((Fraction(1, len(rows[e])) for e in high), Fraction())
    matched = sum((Fraction(1, len(rows[e])) for e in pivots.values()), Fraction())
    mass = {i: sum(weights[e] for e in poly) for i, poly in balanced.items()}
    weighted_wins = sum((weights[pivots[i]] / mass[i] for i in balanced), Fraction())
    core_corank = len(edges) - len(basis) - len(isolated)
    assert len(high) - len(balanced) <= core_corank and q - matched <= core_corank
    assert sum(mass.values()) <= q and weighted_wins * q >= matched**2
    assert weighted_wins >= q - 2 * core_corank
    uniform = {e: Fraction(1) for e in high}
    uniform_wins = sum((Fraction(1, len(poly)) for poly in balanced.values()), Fraction())
    models = ((uniform, uniform_wins), (weights, weighted_wins))
    orders = [(priority_order(model, balanced, pivots, rng if trial else None), expected, trial)
              for model, expected in models for trial in range(6)]
    for order, expected, trial in orders:
        index = {edge: k for k, edge in enumerate(order)}
        winners = {pivots[i]: polygon for i, polygon in balanced.items() if
                   max(polygon, key=index.__getitem__) == pivots[i]}
        if trial == 0:
            assert len(winners) >= expected
        known = isolated | (pairs.keys() - forest - chords) | (high - winners.keys())
        assert len(known) == len(edges) - len(basis) + len(balanced) - len(winners)
        length = 0
        for edge in order:
            if edge in winners:
                length += route(edge, winners[edge], known)
        for _, polygon, chord in components:
            if chord is not None:
                length += route(chord, polygon, known)
        assert length <= 3 * len(columns) - 2 * len(forest)
        for tree, _, _ in components:
            for face, edge in reversed(tree):
                length += route(edge, columns[face], known)
        for face, edge in reversed(peeled):
            length += route(edge, original[face], known)
        assert known == edges and length <= 3 * len(basis)
    return len(balanced), len(chords), len(high), len(peeled), len(isolated)


def all_edges(triangles):
    return {edge for tri in triangles for edge in combinations(sorted(tri), 2)}


def fixtures(rng):
    projective = [(0, 1, 2), (0, 2, 3), (0, 3, 4), (0, 4, 5), (0, 1, 5),
                  (1, 2, 4), (2, 3, 5), (1, 3, 4), (2, 4, 5), (1, 3, 5)]
    assert check(projective, all_edges(projective), rng) == (0, 1, 0, 0, 0)
    # Cones over independent Hamiltonian polygons supply many overlapping high supports.
    polygons, triangles = {}, []
    while len(polygons) < 21:  # cycle rank of K8
        loop = [0, *rng.sample(range(1, 8), 7)]
        boundary = {tuple(sorted((a, b))): 1 if a < b else -1
                    for a, b in zip(loop, loop[1:] + loop[:1], strict=True)}
        i = len(polygons)
        polygons[i] = boundary
        if len(independent(polygons)) != i + 1:
            del polygons[i]
            continue
        triangles.extend((8 + i, a, b) for a, b in boundary)
    # Share one edge with RP2, and append a peelable wing and an isolated seed.
    rp_vertices = [0, 1, 30, 31, 32, 33]
    triangles.extend(tuple(rp_vertices[i] for i in tri) for tri in projective)
    triangles.append((0, 1, 34))
    stats = check(triangles, all_edges(triangles) | {(35, 36)}, rng)
    assert stats[0] >= 2 and stats[1] and stats[2] >= 3 and stats[3] and stats[4]
    return stats


if __name__ == "__main__":
    check_greedy_constants()
    rng = Random(347210)
    stats = fixtures(rng)
    for n in range(4, 10):
        edges = set(combinations(range(n), 2))
        for _ in range(15):
            faces = [tri for tri in combinations(range(n), 3) if rng.random() < 0.55]
            rng.shuffle(faces)
            check(faces, edges, rng)
    print(f"RP2, a mixed high-support complex {stats}, and 90 random complexes passed 12 pivot orders each; E=10/33")
