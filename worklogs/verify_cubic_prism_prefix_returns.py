"""Check simultaneous cubic repairs using free prefix products and a cyclic quotient."""

from collections import defaultdict
from itertools import combinations
from random import Random

from verify_edge_orbit_sphere_registration import (
    components,
    connected_planar,
    cycles,
    dual_edges,
    flag_rows,
    inverse,
    join_tree,
    regina,
    relative,
)


def multiply_words(left, right):
    reduced = list(left)
    for letter in right:
        if reduced and reduced[-1] == -letter:
            reduced.pop()
        else:
            reduced.append(letter)
    return tuple(reduced)


def prefix_rows(ports, values, one, multiply):
    result = []
    for port in ports:
        row = [None] * len(port)
        expected = []
        for orbit in cycles(inverse(port)):
            groups = defaultdict(list)
            height = one
            for site in orbit:
                groups[height].append(site)
                height = multiply(height, values[site])
            assert height == one
            for group in groups.values():
                for source, successor in zip(group, group[1:] + group[:1]):
                    row[source] = port[successor]
                expected.append(tuple(group))
        row = tuple(row)
        assert sorted(row) == list(range(len(port)))
        got = {frozenset(c) for c in cycles(relative(port, row))}
        assert got == {frozenset(c) for c in expected}
        assert all(row[k] == k for k, value in enumerate(values) if value == one)
        result.append(row)
    return tuple(result)


def free_coordinates(ports):
    group = regina.GroupPresentation(len(ports[0]))
    for port in ports:
        for orbit in cycles(inverse(port)):
            relator = regina.GroupExpression()
            for site in orbit:
                relator.addTermLast(site, 1)
            group.addRelation(relator)
    change = group.simplify()
    assert change and group.countRelations() == 0
    values = []
    for site in range(len(ports[0])):
        value = []
        for term in change.evaluate(site).terms():
            sign = 1 if term.exponent > 0 else -1
            value.extend([sign * (term.generator + 1)] * abs(term.exponent))
        values.append(tuple(value))
    return group.countGenerators(), values


def add_words(group, letters):
    word = regina.GroupExpression()
    for letter in letters:
        if letter:
            word.addTermLast(abs(letter) - 1, 1 if letter > 0 else -1)
    group.addRelation(word)


def verify_short_presentation(ports, repair):
    size = len(ports[0])
    returns = [relative(left, right) for left, right in combinations(repair, 2)]
    parts = components(returns)
    for part in parts:
        faces = sum(
            1 for row in returns for circuit in cycles(row) if circuit[0] in part
        )
        assert faces - len(part) == 2
    roots = {min(part) for part in parts}
    slots = iter(range(1, 2 * size - len(parts) + 1))
    labels = [0 if site in roots else next(slots) for site in range(2 * size)]
    group = regina.GroupPresentation(2 * size - len(parts))
    for port, row in zip(ports, repair):
        for orbit in cycles(relative(port, row)):
            add_words(
                group,
                (z for site in orbit for z in (labels[site], -labels[size + row[site]])),
            )
    group.simplify()
    return len(parts), group


def full_prism_group(ports, repair):
    rows = (*ports, *repair)
    size = len(ports[0])
    parent = list(range(2 * size))

    def root(site):
        while parent[site] != site:
            site = parent[site]
        return site

    labels = []
    rank = 0
    for row in rows:
        edge_labels = []
        for source, white in enumerate(row):
            a, b = root(source), root(size + white)
            if a == b:
                rank += 1
                edge_labels.append(rank)
            else:
                parent[a] = b
                edge_labels.append(0)
        labels.append(edge_labels)
    pairs = [*combinations(range(3), 2), *combinations(range(3, 6), 2)]
    pairs.extend((i, i + 3) for i in range(3))
    group = regina.GroupPresentation(rank)
    for left, right in pairs:
        step = relative(rows[left], rows[right])
        for orbit in cycles(step):
            add_words(
                group,
                (z for s in orbit for z in (labels[right][s], -labels[left][step[s]])),
            )
    group.simplify()
    return group


def make_fixture(rank):
    source = regina.Example3.sphereBundle()
    for _ in range(1, rank):
        source.connectedSumWith(regina.Example3.sphereBundle())
    edges = dual_edges(source)
    order = list(edges)
    Random(0).shuffle(order)
    parent = list(range(source.size()))

    def root(tet):
        while parent[tet] != tet:
            tet = parent[tet]
        return tet

    tree = []
    for face in order:
        a, b = (root(tet) for tet in edges[face])
        if a != b:
            tree.append(face)
            parent[a] = b
    rows, pairs = flag_rows(source, 0)
    identity, rotation, across, current = join_tree(
        rows, [pairs[face][face % 3] for face in tree]
    )
    ports = tuple(relative(across, p) for p in (identity, rotation, current))
    assert connected_planar(ports)
    return ports


def check_partition(blocks):
    size = 2 * len(blocks)
    pair = tuple(site ^ 1 for site in range(size))
    long = tuple((site - 1) % size for site in range(size))
    values = [(sign * (block + 1),) for block in blocks for sign in (1, -1)]
    repaired = prefix_rows((long, pair, pair), values, (), multiply_words)
    assert repaired[1] == repaired[2] == pair
    expected = defaultdict(list)
    for i, group in enumerate(blocks):
        expected[group].append(i)
    groups = {frozenset(part) for part in expected.values()}
    visits = tuple(repaired[0][2 * i + 1] // 2 for i in range(len(blocks)))
    assert {frozenset(part) for part in cycles(visits)} == groups
    assert all(repaired[0][2 * i] == 2 * i + 1 for i in range(len(blocks)))



def join_ports(left, right, cut_black, cut_white):
    # Identify the old left white label and the old right black label at the seam.
    size = len(left[0])
    right_names = [
        cut_black if t == cut_white else size + t - int(t > cut_white)
        for t in range(len(right[0]))
    ]
    result = []
    for first, second in zip(left, right):
        row = list(first) + [None] * (len(second) - 1)
        for t, target in enumerate(second):
            row[right_names[t]] = first[cut_black] if target == cut_white else right_names[target]
        assert sorted(row) == list(range(len(row)))
        result.append(tuple(row))
    return tuple(result), right_names


def check_residue(rows):
    steps = [relative(left, right) for left, right in zip(rows, rows[1:] + rows[:1])]
    for part in components(steps):
        faces = sum(1 for step in steps for orbit in cycles(step) if orbit[0] in part)
        assert faces - (len(rows) - 2) * len(part) == 2


def check_connected_sum():
    seed = make_fixture(1)
    _, coordinates = free_coordinates(seed)
    cap = prefix_rows(seed, coordinates, (), multiply_words)
    identity = tuple(range(len(seed[0])))
    for triple in combinations((*seed, identity), 3):
        check_residue(triple)
    for rows in (seed, cap):
        check_residue(rows)
    for i, k in combinations(range(3), 2):
        check_residue((seed[i], seed[k], cap[k], cap[i]))
    base = next(i for i, word in enumerate(coordinates) if not word)
    ports, repair, words = seed, cap, coordinates
    for j in range(2, 5):
        ports, names = join_ports(ports, seed, base, base)
        repair, _ = join_ports(repair, cap, base, base)
        words = list(words) + [()] * (len(coordinates) - 1)
        for site, word in enumerate(coordinates):
            words[names[site]] = tuple(j * letter for letter in word)
        assert connected_planar(ports)
        assert free_coordinates(ports)[0] == j
        assert prefix_rows(ports, words, (), multiply_words) == repair
        assert full_prism_group(ports, repair).countGenerators() == 0
        print(f"Joined bank size {len(words)}, free rank {j} repaired at all three ports")

def main():
    check_partition((0, 2, 1, 0, 1, 3, 2, 2, 0))
    check_connected_sum()
    for rank in (1, 3):
        ports = make_fixture(rank)
        old_rank, free = free_coordinates(ports)
        assert rank == old_rank
        for label, values, one, product in (
            ("free", free, (), multiply_words),
            ("cyclic two", [len(w) % 2 for w in free], 0, lambda a, b: (a + b) % 2),
        ):
            repaired = prefix_rows(ports, values, one, product)
            assert len(set(repaired)) == 3
            parts, short = verify_short_presentation(ports, repaired)
            full = full_prism_group(ports, repaired)
            assert short.countRelations() == full.countRelations() == 0
            remaining = full.countGenerators()
            assert short.countGenerators() == remaining
            assert remaining == (0 if label == "free" else rank)
            print(f"{len(free)} sites, old rank {rank}, {label}: "
                  f"{parts} Q-components and residual free rank {remaining}")


if __name__ == "__main__":
    main()
