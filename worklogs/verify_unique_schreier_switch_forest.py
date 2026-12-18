"""Compare the unique-forest test with literal cycle-splitting orders on planar instances."""

from itertools import combinations
from random import Random

from verify_neutral_strip_seed import cycles


def components(n, edges):
    parts = list(range(n))
    for i, j in edges:
        a, b = parts[i], parts[j]
        if a != b:
            parts = [a if v == b else v for v in parts]
    return parts


def owners(rotation):
    result = [None] * len(rotation)
    for i, cycle in enumerate(cycles(rotation)):
        for j in cycle:
            result[j] = i
    return result


def check(x, delta, edges):
    n = len(x)
    p = list(range(n))
    for i, j in edges:
        p[i], p[j] = j, i
    vertex = owners(delta)
    joins = [(vertex[i], vertex[j]) for i, j in edges]
    v = max(vertex) + 1
    final_parts = components(v, joins)
    k = len(set(final_parts))
    if v + len(cycles(p)) + len(cycles([delta[j] for j in p])) != n + 2 * k:
        return
    pairs = [(i, j) for i, j in enumerate(x) if i < j]
    polygon = components(n, pairs + edges)
    open_parts = {polygon[i] for i, j in enumerate(p) if j == i}
    colours = {z for z in polygon if z not in open_parts}
    forests = 0
    for chosen in combinations(range(len(edges)), v - k):
        names = [polygon[edges[j][0]] for j in chosen]
        if len(names) != len(colours) or set(names) != colours:
            continue
        parts = components(v, [joins[j] for j in chosen])
        if len(set(parts)) == k:
            forests += 1

    # A direct order search uses only the current two cycle families.
    full = (1 << len(edges)) - 1
    seen = set()
    def has_order(a, b, mask):
        if mask == full:
            return True
        if mask in seen:
            return False
        seen.add(mask)
        first, second = owners(a), owners(b)
        for j, (u, w) in enumerate(edges):
            if mask & (1 << j) or (first[u] == first[w]) == (second[u] == second[w]):
                continue
            after_a, after_b = list(a), list(b)
            after_a[u], after_a[w] = after_a[w], after_a[u]
            after_b[u], after_b[w] = after_b[w], after_b[u]
            if has_order(after_a, after_b, mask | (1 << j)):
                return True
        return False
    assert has_order(x, delta, 0) == (forests == 1)
    return min(2, forests)


if __name__ == "__main__":
    rng = Random(762311)
    outcomes = set()
    for n in (4, 8, 12, 16):
        x = [i ^ 1 for i in range(n)]
        sites = list(range(n))
        for _ in range(400):
            rng.shuffle(sites)
            edges = list(zip(sites[::2], sites[1::2]))[:rng.randrange(n // 2 + 1)]
            delta = rng.sample(range(n), n)
            outcomes.add(check(x, delta, edges))
    assert {0, 1, 2} <= outcomes
    print("On planar inputs, the forest coefficient detects exactly the neutral switch orders.")
