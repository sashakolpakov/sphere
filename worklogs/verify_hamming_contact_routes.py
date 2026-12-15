"""Verify exclusive Hamming contacts and disjoint routing in the systematic cube."""

from collections import Counter, defaultdict
from random import Random


def xor_sum(items):
    value = 0
    for i in items:
        value ^= i
    return value


def code_vertices(d):
    h = d.bit_length() - 1
    info = [i for i in range(d) if i and i & (i - 1)]
    vertices = []
    for address in range(1 << len(info)):
        occupied = [i for j, i in enumerate(info) if address >> j & 1]
        syndrome = xor_sum(occupied)
        occupied.extend(1 << j for j in range(h) if syndrome >> j & 1)
        if len(occupied) % 2:
            occupied.append(0)
        assert len(occupied) % 2 == 0 and not xor_sum(occupied)
        vertices.append(sum(1 << i for i in occupied))
    return vertices


def choose_wheels(rng, vertices, d):
    witnesses = defaultdict(list)
    for reporter, word in enumerate(vertices):
        left = rng.sample(range(0, d, 2), d // 2)
        right = rng.sample(range(1, d, 2), d // 2)
        order = [i for pair in zip(left, right, strict=True) for i in pair]
        for i, j in zip(order, order[1:] + order[:1], strict=True):
            opposite = word ^ (1 << i) ^ (1 << j)
            witnesses[opposite].append(reporter)
    return witnesses


def path(first, last):
    different = first ^ last
    result = []
    while different:
        step = different & -different
        different ^= step
        result.append((first & ~step, step))
        first ^= step
    assert first == last
    return result


def check(d, seed, cutoff):
    vertices = code_vertices(d)
    claims = choose_wheels(Random(seed), vertices, d)
    contacts = set()
    for opposite, owners in claims.items():
        if len(owners) == 2:
            first, last = sorted(owners)
            assert (vertices[first] ^ vertices[last]).bit_count() == 4
            assert (vertices[first] ^ opposite).bit_count() == 2
            assert (vertices[last] ^ opposite).bit_count() == 2
            contacts.add((first, last))
    routes = {edge: path(*edge) for edge in sorted(contacts)}
    assert all(1 <= len(route) <= 4 for route in routes.values())
    load = Counter(e for route in routes.values() for e in route)

    class_on = defaultdict(set)
    layers = defaultdict(set)
    kept = set()
    for edge, route in routes.items():
        if any(load[e] > cutoff for e in route):
            continue
        unavailable = set().union(*(class_on[e] for e in route))
        colour = next(c for c in range(4 * cutoff) if c not in unavailable)
        for e in route:
            class_on[e].add(colour)
        layers[colour].add(edge)
        kept.add(edge)
    assert set().union(*layers.values()) == kept
    for edges in layers.values():
        disjoint = [e for contact in edges for e in routes[contact]]
        assert len(disjoint) == len(set(disjoint))
    print(f"d={d} seed={seed}: {len(vertices)} reporters, {len(routes)} contacts, "
          f"{len(kept)} retained, {len(layers)} disjoint classes")


if __name__ == "__main__":
    for dimension in (8, 16):
        for fixed_seed in (1729, 2718, 31415):
            check(dimension, fixed_seed, cutoff=4)
