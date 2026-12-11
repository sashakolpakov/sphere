"""Compare rectangle-cut weights to grid routes and independent free-basis reductions."""

from collections import defaultdict
from heapq import heappop, heappush
from itertools import combinations, permutations
from random import Random

from verify_dual_portal_cocore_words import evaluate
from verify_portal_whitehead_orbits import best_move, images_for_move
from verify_single_use_donor_prefixes import donor_words
from verify_stable_portal_word_shuffles import price
from verify_two_face_portal_word_certificates import compile_certificate


def mst(signatures):
    remaining = {
        p: (bits.bit_count(), len(signatures)) for p, bits in enumerate(signatures)
    }
    edges = []
    while remaining:
        b = min(remaining, key=remaining.get)
        weight, a = remaining.pop(b)
        edges.append((a, b, weight))
        for c, prior in remaining.items():
            remaining[c] = min(prior, ((signatures[c] ^ signatures[b]).bit_count(), b))
    return edges


def check(p, native=False):
    n = len(p)
    points = list(enumerate((v + 1 for v in p), start=1))
    queries = [(4 * t + delta, 4 * v + delta) for t, v in points for delta in (-1, 1)]

    def signature(x, y):
        return sum(
            1 << k for k, (t, v) in enumerate(queries) if 4 * x < t and 4 * y < v
        )

    bits = [signature(*point) for point in points]
    edges = mst(bits)
    weight = sum(w for _, _, w in edges)
    upper = [{j for j in range(i + 1, n) if p[j] > p[i]} for i in range(n)]
    for i, j in combinations(range(n), 2):
        assert (bits[i] ^ bits[j]).bit_count() == 2 * (
            len(upper[i] ^ upper[j]) + int(p[i] > p[j])
        )
    assert all(
        b.bit_count() == 2 * len(u) + 1 for b, u in zip(bits, upper, strict=True)
    )

    # Grow nearest-terminal regions on the embedded grid. Their shared edges
    # reconstruct the Hamming MST using only routes in disjoint vertex regions.
    points.append((n + 1, n + 1))
    queue, nearest = [], {}
    grid = {(x, y): signature(x, y) for x in range(1, n + 2) for y in range(1, n + 2)}
    neighbors = defaultdict(list)
    for (x, y), signature_here in grid.items():
        for q in ((x + 1, y), (x, y + 1)):
            if q in grid:
                cost = (signature_here ^ grid[q]).bit_count()
                neighbors[x, y].append((q, cost))
                neighbors[q].append(((x, y), cost))
    for owner, vertex in enumerate(points):
        heappush(queue, (0, 0, owner, vertex))
    while queue:
        cost, distance, owner, vertex = heappop(queue)
        if vertex in nearest:
            continue
        nearest[vertex] = cost, owner
        for q, step in neighbors[vertex]:
            if q not in nearest:
                heappush(queue, (cost + step, distance + 1, owner, q))
    candidates = set()
    for v, contacts in neighbors.items():
        cost, owner = nearest[v]
        for q, step in contacts:
            other_cost, other = nearest[q]
            if owner < other:
                candidates.add((cost + step + other_cost, owner, other))
    classes = list(range(n + 1))
    grid_weight = 0
    for cost, a, b in sorted(candidates):
        source, target = classes[a], classes[b]
        if source != target:
            grid_weight += cost
            classes = [source if c == target else c for c in classes]
    assert len(set(classes)) == 1 and grid_weight == weight

    # Even band numbers have ordinary weight one in the existing optimizer.
    words = {}
    for t in range(n):
        strict = tuple(j + 1 for j in range(t) if p[j] < p[t])
        words[4 * t] = strict
        words[4 * t + 2] = (*strict, t + 1)
    images = {j: (j,) for j in range(1, n + 1)}
    while price(words) > weight:
        _, move = best_move(words, n)
        assert move is not None
        step = images_for_move(n, *move)
        words = {k: evaluate(w, step) for k, w in words.items()}
        images = {j: evaluate(w, step) for j, w in images.items()}
    if native:
        order, bands, donors, _ = donor_words(n, p)
        change = {j: (j,) for j in range(1, len(order) + 1)}
        for i, donor in enumerate(donors, start=1):
            change[donor] = tuple(
                donors[abs(x) - 1] * (1 if x > 0 else -1) for x in images[i]
            )
        changed = {k: evaluate(w, change) for k, w in bands.items()}
        assert price(changed) <= 9 * n + 5 * weight
        compile_certificate([j + 1 for j in order], changed)


def check_inflation(depth, seed):
    rng = Random(seed)
    next_name = 0
    weight = 1
    tree = []

    def build(level):
        nonlocal next_name, weight
        if not level or rng.randrange(5) == 0:
            next_name += 1
            return [next_name], [next_name], next_name
        arity = rng.randint(2, 4)
        children = [build(level - 1) for _ in range(arity)]
        rank_order = rng.sample(range(arity), arity)
        local_rank = {child: j for j, child in enumerate(rank_order)}
        for b in range(1, arity):
            a = rng.randrange(b)
            tree.append((children[a][2], children[b][2]))
            weight += 2 * (local_rank[a] > local_rank[b])
            for j, (points, _, _) in enumerate(children):
                above_a = a < j and local_rank[a] < local_rank[j]
                above_b = b < j and local_rank[b] < local_rank[j]
                if above_a != above_b:
                    weight += 2 * len(points)
        maxima = [
            i
            for i in range(arity)
            if all(local_rank[j] < local_rank[i] for j in range(i + 1, arity))
        ]
        return (
            [x for t, _, _ in children for x in t],
            [x for j in rank_order for x in children[j][1]],
            children[rng.choice(maxima)][2],
        )

    time, ranks, root = build(depth)
    position = {x: i for i, x in enumerate(ranks)}
    upper = {
        x: {y for y in time[i + 1 :] if position[x] < position[y]}
        for i, x in enumerate(time)
    }
    assert not upper[root] and len(tree) == len(time) - 1
    actual = 1
    for a, b in tree:
        actual += len(upper[a] ^ upper[b]) + len((upper[a] | {a}) ^ (upper[b] | {b}))
    assert actual == weight


if __name__ == "__main__":
    total = native = 0
    for n in range(1, 7):
        for j, p in enumerate(permutations(range(n))):
            physical = j in (0, 2, 7) and n <= 5
            check(p, physical)
            total += 1
            native += physical
    for depth in range(1, 6):
        for seed in range(40):
            check_inflation(depth, seed)
    print(
        f"{total} Hamming trees checked on the grid and in free bases, {native} native disk compilations"
    )
