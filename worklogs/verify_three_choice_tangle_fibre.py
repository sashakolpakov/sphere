#!/usr/bin/env python3
"""Exact finite check for exact-three-choice-fibres-of-a-fixed-tangle.md.

Run: python3 -B worklogs/verify_three_choice_tangle_fibre.py
No third-party dependency; no 3-manifold recognition is claimed by this script.
The note supplies the geometric realization and tree-cover ball certificate.
"""
from itertools import permutations
import json
from pathlib import Path

N = 6
IDENTITY = tuple(range(N))


def compose(a, b):
    return tuple(a[b[i]] for i in IDENTITY)


def inverse(a):
    return tuple(a.index(i) for i in IDENTITY)


def from_pairs(*pairs):
    a = list(IDENTITY)
    for i, j in pairs:
        a[i - 1], a[j - 1] = a[j - 1], a[i - 1]
    return tuple(a)


def evaluate(word, generators):
    a = IDENTITY
    for letter in word:
        a = compose(a, generators["xyz".index(letter)])
    return a


def conjugate(a, g):
    return compose(compose(g, a), inverse(g))


def weight(a):
    return sum(a[i] != i for i in IDENTITY) // 2


def group_order(generators):
    reached = {IDENTITY}
    queue = [IDENTITY]
    for a in queue:
        for g in generators:
            b = compose(a, g)
            if b not in reached:
                reached.add(b)
                queue.append(b)
    return len(reached)


def tree_check(generators):
    edges = [(i, j) for a in generators for i, j in enumerate(a) if i < j and a[j] == i]
    assert len(edges) == 5
    reached = {0}
    while True:
        new = reached | {j for i, j in edges if i in reached} | {i for i, j in edges if j in reached}
        if new == reached:
            break
        reached = new
    assert len(reached) == 6
    return edges


def main():
    old = (from_pairs((2, 3), (4, 5)), from_pairs((3, 4), (5, 6)), from_pairs((1, 2)))
    boundary = (from_pairs((2, 3), (4, 5)), from_pairs((1, 2), (5, 6)), from_pairs((3, 4)))
    conjugators = ("", "xzxyzxzx", "xzxyx")
    assert tuple(conjugate(old[i], evaluate(conjugators[i], old)) for i in range(3)) == boundary
    assert group_order(old) == 720
    tree_check(boundary)
    involutions = [a for a in permutations(IDENTITY) if compose(a, a) == IDENTITY]
    assert len(involutions) == 76
    double = [a for a in involutions if weight(a) == 2]
    single = [a for a in involutions if weight(a) == 1]
    assert (len(double), len(single)) == (45, 15)
    solutions = []
    tested = 0
    for y in double:
        for z in single:
            tested += 1
            generators = (boundary[0], y, z)
            images = tuple(conjugate(generators[i], evaluate(conjugators[i], generators))
                           for i in range(3))
            if images == boundary:
                edges = tree_check(generators)
                solutions.append({
                    "permutations_one_based": [[j + 1 for j in a] for a in generators],
                    "action_tree_edges_one_based": [[i + 1, j + 1] for i, j in edges],
                    "monodromy_group_order": group_order(generators),
                })
    expected = [old,
                (boundary[0], from_pairs((1, 2), (3, 4)), from_pairs((5, 6))),
                (boundary[0], from_pairs((1, 5), (2, 6)), from_pairs((2, 5)))]
    found = {tuple(tuple(j - 1 for j in a) for a in row["permutations_one_based"])
             for row in solutions}
    assert tested == 675 and found == set(expected)
    reversal = tuple(reversed(IDENTITY))
    assert all(conjugate(a, reversal) == a for a in boundary)
    assert tuple(conjugate(a, reversal) for a in old) == expected[1]
    result = {
        "complete": True, "sheet_degree": N,
        "convention": "one-based output; left actions; compose(a,b)=a after b",
        "conjugator_words": dict(zip("xyz", conjugators)),
        "boundary_permutations_one_based": [[j + 1 for j in a] for a in boundary],
        "all_involutions_count": len(involutions), "candidate_pairs_checked": tested,
        "extension_count": len(solutions), "solutions": solutions,
        "scope": "exhaustive permutation equations and tree certificate; geometric boundary realization proved in companion note",
    }
    output = Path(__file__).with_name("three-choice-tangle-fibre-verification.json")
    output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(f"Checked {tested} candidates: exactly {len(solutions)} extensions, all action graphs trees.")
    print(f"Monodromy orders: {[r['monodromy_group_order'] for r in solutions]}")
    print(f"Saved {output}")


if __name__ == "__main__":
    main()
