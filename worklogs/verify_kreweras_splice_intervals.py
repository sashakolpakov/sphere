"""Exact interval criterion for complementary two-bank partition splices.

Labels 0,...,q-1 follow the common clock; c(i)=i+1.  A noncrossing
partition is represented by its blocks in that order, and K(alpha)=alpha^-1 c.
The allowed A patches refine U_A; complementary B patches refine U_B.
Thus the A choices form [L,U_A], with L=K^-1(U_B)=c U_B^-1.

For two signs, feasible disk patches exist precisely when:
  * both refinement intervals are nonempty;
  * spanning each lower block gives a FOREST on the labels, counting
    edges from the two signs separately (parallel edges form a cycle);
  * the union of the two upper equivalences is connected.

The constructive proof repeatedly merges two current same-sign blocks
containing cyclically consecutive elements of an upper block that belong
to different union-components.  A polygon-edge connection preserves NC;
the new edge joins different forest components.  Upper connectivity
ensures such a move until the label graph is a tree.  Its block/window
incidence graph is then also a tree, so the union of disk patches is a disk.

This script independently enumerates NC partitions, admissible disk pairs,
literal owner constraints, and interval choices.  It tests the greedy
construction against exhaustive existence.  Empty intervals are checked
separately; all pairs of nonempty intervals are enumerated.  Default q<=5;
--max-q 6 is a larger exhaustive regression.  The two-reflections family
is also checked for all axes through q=32.  No sampling, native mesh,
or sphere-recognition claim.  Standard library; writes no files.

Fresh-sector owner obstruction: an NC perfect matching pairs opposite
parities.  For another such matching U_B, K^-1(U_B)=c U_B preserves parity
and has q/2+1 blocks.  If q>2, it has a nonsingleton same-parity block,
which cannot refine any opposite-parity pair of U_A.  Thus the interval
is empty for ANY two NC perfect matching owners.  This concerns the
literal mandatory fresh-sector apertures, not alternative tile renewals.
"""

from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from math import comb


class UnionFind:
    def __init__(self, size):
        self.parent = list(range(size))
        self.components = size

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def join(self, a, b):
        a, b = self.find(a), self.find(b)
        if a == b:
            return False
        self.parent[b] = a
        self.components -= 1
        return True


def canonical(blocks):
    return tuple(sorted(tuple(sorted(block)) for block in blocks))


def all_partitions(q):
    def extend(labels):
        if len(labels) == q:
            yield tuple(
                tuple(i for i, x in enumerate(labels) if x == j)
                for j in range(max(labels) + 1)
            )
            return
        for j in range(max(labels) + 2):
            yield from extend(labels + [j])

    yield from extend([0])


def noncrossing(partition):
    # Two blocks cross iff their cyclic two-colour restriction has >=4 runs.
    for i, a in enumerate(partition):
        for b in partition[i + 1 :]:
            word = [int(x in b) for x in sorted(a + b)]
            if sum(x != word[j - 1] for j, x in enumerate(word)) > 2:
                return False
    return True


def refines(a, b):
    return all(any(set(block) <= set(upper) for upper in b) for block in a)


def permutation(partition, q):
    result = list(range(q))
    for block in partition:
        for i, x in enumerate(block):
            result[x] = block[(i + 1) % len(block)]
    return tuple(result)


def inverse(p):
    result = [0] * len(p)
    for i, x in enumerate(p):
        result[x] = i
    return tuple(result)


def compose(a, b):
    """Function composition a after b."""
    return tuple(a[x] for x in b)


def cycles(p):
    unused, result = set(range(len(p))), []
    while unused:
        x, block = min(unused), []
        while x in unused:
            unused.remove(x)
            block.append(x)
            x = p[x]
        result.append(tuple(block))
    return result


def label_graph(q, partitions):
    """Retain every star edge, including duplicates from different signs."""
    uf, forest, edges = UnionFind(q), True, []
    for partition in partitions:
        for block in partition:
            for x in block[1:]:
                edge = (block[0], x)
                edges.append(edge)
                if not uf.join(*edge):
                    forest = False
    return uf, forest, edges


def incidence_tree(q, a, b):
    """Independent graph: blocks are vertices, windows are its q edges."""
    uf = UnionFind(len(a) + len(b))
    forest = True
    for x in range(q):
        u = next(i for i, block in enumerate(a) if x in block)
        v = len(a) + next(i for i, block in enumerate(b) if x in block)
        if not uf.join(u, v):
            forest = False
    return forest and uf.components == 1


def boundary_walk(a, b):
    """Endpoint 2i is minus, 2i+1 is plus; walk the union's boundary."""
    bi = inverse(b)
    return tuple(x for i in range(len(a)) for x in (2 * bi[i] + 1, 2 * a[i]))


@dataclass(frozen=True)
class Interval:
    lower: tuple
    upper: tuple
    b_owner: tuple
    choices: int


def construct(q, intervals):
    current = [interval.lower for interval in intervals]
    uf, forest, edges = label_graph(q, current)
    assert forest
    while uf.components > 1:
        move = None
        for sign, interval in enumerate(intervals):
            for upper_block in interval.upper:
                for i, x in enumerate(upper_block):
                    y = upper_block[(i + 1) % len(upper_block)]
                    if uf.find(x) != uf.find(y):
                        move = sign, x, y
                        break
                if move is not None:
                    break
            if move is not None:
                break
        assert move is not None, "connected upper union must supply a move"
        sign, x, y = move
        a = next(block for block in current[sign] if x in block)
        b = next(block for block in current[sign] if y in block)
        assert a != b
        current[sign] = canonical(
            [block for block in current[sign] if block not in (a, b)] + [a + b]
        )
        assert noncrossing(current[sign])
        assert refines(intervals[sign].lower, current[sign])
        assert refines(current[sign], intervals[sign].upper)
        assert uf.join(x, y)
        edges.append((x, y))
    assert len(edges) == q - 1
    assert incidence_tree(q, *current)
    return tuple(current)


def set_bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask -= bit


def verify(q):
    partitions = [p for p in all_partitions(q) if noncrossing(p)]
    assert len(partitions) == comb(2 * q, q) // (q + 1)
    index = {p: i for i, p in enumerate(partitions)}
    perms = [permutation(p, q) for p in partitions]
    c = tuple((i + 1) % q for i in range(q))
    complements = [canonical(cycles(compose(inverse(p), c))) for p in perms]
    refinements = [[refines(a, b) for b in partitions] for a in partitions]
    for i, k in enumerate(complements):
        assert k in index
        assert len(k) == q + 1 - len(partitions[i])
        assert (
            canonical(cycles(compose(c, inverse(permutation(k, q))))) == partitions[i]
        )
        for j, other_k in enumerate(complements):
            assert refinements[i][j] == refines(other_k, k)

    perfect = [
        i for i, p in enumerate(partitions) if all(len(block) == 2 for block in p)
    ]
    for j in perfect:
        assert q % 2 == 0
        assert all((i - x) % 2 == 1 for i, x in enumerate(perms[j]))
        lower_perm = compose(c, perms[j])  # the matching is its own inverse
        lower = canonical(cycles(lower_perm))
        assert all((i - x) % 2 == 0 for i, x in enumerate(lower_perm))
        assert len(lower) == q // 2 + 1
        for i in perfect:
            assert refines(lower, partitions[i]) == (q == 2)

    # Every possible patch pair is tested directly on its block/window graph.
    disk_pairs = [0] * len(partitions)
    endpoint_map = tuple(x for i in range(q) for x in (2 * ((i - 1) % q) + 1, 2 * i))
    endpoint_inverse = inverse(endpoint_map)
    for i, a in enumerate(partitions):
        for j, b in enumerate(partitions):
            lower_graph, lower_forest, lower_edges = label_graph(q, (a, b))
            owner_graph, _, _ = label_graph(q, (complements[i], complements[j]))
            cycle_rank = len(lower_edges) - q + lower_graph.components
            assert cycle_rank == owner_graph.components - 1
            assert lower_forest == (owner_graph.components == 1)
            tree = incidence_tree(q, a, b)
            assert tree == (len(cycles(compose(inverse(perms[j]), perms[i]))) == 1)
            if tree:
                disk_pairs[i] |= 1 << j
                assert incidence_tree(q, complements[i], complements[j])
                old_boundary = boundary_walk(perms[i], perms[j])
                new_boundary = boundary_walk(
                    permutation(complements[i], q), permutation(complements[j], q)
                )
                assert new_boundary == compose(
                    endpoint_map, compose(inverse(old_boundary), endpoint_inverse)
                )

    intervals, empty = [], 0
    for upper_index, upper in enumerate(partitions):
        for b_owner in partitions:
            lower = canonical(cycles(compose(c, inverse(permutation(b_owner, q)))))
            lower_index = index[lower]
            literal = sum(
                1 << i
                for i in range(len(partitions))
                if refinements[i][upper_index] and refines(complements[i], b_owner)
            )
            bounded = sum(
                1 << i
                for i in range(len(partitions))
                if refinements[lower_index][i] and refinements[i][upper_index]
            )
            assert literal == bounded
            assert bool(literal) == refinements[lower_index][upper_index]
            if literal:
                intervals.append(Interval(lower, upper, b_owner, literal))
            else:
                empty += 1

    feasible = 0
    for plus in intervals:
        for minus in intervals:
            _, lower_forest, _ = label_graph(q, (plus.lower, minus.lower))
            upper_graph, _, _ = label_graph(q, (plus.upper, minus.upper))
            criterion = lower_forest and upper_graph.components == 1
            exists = any(disk_pairs[i] & minus.choices for i in set_bits(plus.choices))
            assert criterion == exists, (q, plus, minus, criterion, exists)
            if criterion:
                feasible += 1
                result = construct(q, (plus, minus))
                for interval, partition in zip((plus, minus), result):
                    i = index[partition]
                    assert interval.choices & (1 << i)
                    assert refines(complements[i], interval.b_owner)

    return {
        "q": q,
        "NC_partitions": len(partitions),
        "complement_rank_pairs": len(partitions) ** 2,
        "perfect_matching_owner_pairs": len(perfect) ** 2,
        "disk_pairs": sum(mask.bit_count() for mask in disk_pairs),
        "nonempty_intervals": len(intervals),
        "empty_intervals": empty,
        "tested_interval_pairs": len(intervals) ** 2,
        "owner_quadruples_covered": len(partitions) ** 4,
        "feasible_constructed_pairs": feasible,
    }


def reflection(q, axis):
    return tuple((axis - i) % q for i in range(q))


def verify_two_reflections(max_q):
    """All q: r_a(i)=a-i, alpha=(r_a,r_(a+1)), K(r_a)=r_(a-1).

    Reflection chords are parallel, hence noncrossing.  Every block has
    size at most two; alpha_minus^-1 alpha_plus=c makes the mixed lid a
    disk.  The complements are again consecutive reflections.  For odd q
    each reflection has one fixed point; for even q their fixed-point
    counts are 0 and 2.  Thus the label-edge graph is a path, including
    the single-vertex q=1 path.  Every cyclic axis choice is tested below.
    """
    cases = 0
    for q in range(1, max_q + 1):
        c = tuple((i + 1) % q for i in range(q))
        ci = inverse(c)
        endpoint_map = tuple(
            x for i in range(q) for x in (2 * ((i - 1) % q) + 1, 2 * i)
        )
        endpoint_inverse = inverse(endpoint_map)
        for axis in range(q):
            alpha = (reflection(q, axis), reflection(q, axis + 1))
            beta = (reflection(q, axis - 1), reflection(q, axis))
            a_parts = tuple(canonical(cycles(p)) for p in alpha)
            b_parts = tuple(canonical(cycles(p)) for p in beta)
            assert all(
                noncrossing(p) and max(map(len, p)) <= 2 for p in a_parts + b_parts
            )
            assert compose(inverse(alpha[1]), alpha[0]) == c
            assert incidence_tree(q, *a_parts) and incidence_tree(q, *b_parts)
            for a, b in zip(alpha, beta):
                assert compose(inverse(a), c) == b
                # Runs precede their break: complement c*a^-1, followed
                # by the run-i -> B-break-(i-1) relabelling.
                run_complement = compose(c, inverse(a))
                assert compose(ci, compose(run_complement, c)) == b
            fixed = [sum(i == x for i, x in enumerate(p)) for p in alpha]
            assert sorted(fixed) == ([1, 1] if q % 2 else [0, 2])
            uf, forest, edges = label_graph(q, a_parts)
            assert forest and uf.components == 1 and len(edges) == q - 1
            degrees = [sum(x in edge for edge in edges) for x in range(q)]
            assert sorted(degrees) == ([0] if q == 1 else [1, 1] + [2] * (q - 2))

            old_boundary = boundary_walk(*alpha)
            new_boundary = boundary_walk(*beta)
            expected = tuple(
                x for i in range(q) for x in (2 * i + 1, 2 * ((axis - i) % q))
            )
            assert len(set(expected)) == 2 * q
            assert all(
                old_boundary[x] == expected[(i + 1) % (2 * q)]
                for i, x in enumerate(expected)
            )
            assert new_boundary == compose(
                endpoint_map, compose(inverse(old_boundary), endpoint_inverse)
            )
            assert boundary_walk(beta[1], beta[0]) == compose(
                endpoint_map, compose(old_boundary, endpoint_inverse)
            )

            # With these exact single-owner partitions both intervals are
            # singletons, so the interval construction returns alpha itself.
            bounds = tuple(Interval(a, a, b, 1) for a, b in zip(a_parts, b_parts))
            assert construct(q, bounds) == a_parts
            cases += 1
    return {"two_reflections_cases": cases, "through_q": max_q}


def main():
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("--max-q", type=int, default=5)
    parser.add_argument("--reflection-max-q", type=int, default=32)
    args = parser.parse_args()
    assert args.max_q >= 1 and args.reflection_max_q >= 1
    # Explicit multigraph regression: two copies of edge 0--1 are a cycle.
    _, forest, edges = label_graph(2, (((0, 1),), ((0, 1),)))
    assert not forest and edges == [(0, 1), (0, 1)]
    rows = []
    for q in range(1, args.max_q + 1):
        row = verify(q)
        rows.append(row)
        print(json.dumps(row, sort_keys=True), flush=True)
    print(json.dumps(verify_two_reflections(args.reflection_max_q), sort_keys=True))
    print(
        f"PASS {sum(row['tested_interval_pairs'] for row in rows)} nonempty interval pairs; "
        "all feasible constructions and empty-interval exclusions checked."
    )
    print("Exact NC/refinement/endpoint algebra only; no native mesh claim.")


if __name__ == "__main__":
    main()
