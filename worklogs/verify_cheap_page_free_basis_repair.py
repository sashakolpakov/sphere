#!/usr/bin/env python3
"""Exact free-word checks of the cheap-page injection and orbit repair.

Enumerates permutations, not three-manifold triangulations.  For every
permutation it checks all choices of one discarded g edge per orbit.
Both inverse substitutions are verified in free groups, without using
abelianization or a finite group quotient.
"""

from __future__ import annotations

import argparse
from collections import deque
import itertools
import json
import math
from pathlib import Path

Word = tuple[int, ...]


def reduce_word(word) -> Word:
    result = []
    for letter in word:
        if result and result[-1] == -letter:
            result.pop()
        else:
            result.append(letter)
    return tuple(result)


def inverse(word: Word) -> Word:
    return tuple(-letter for letter in reversed(word))


def multiply(*words: Word) -> Word:
    return reduce_word(itertools.chain.from_iterable(words))


def substitute(word: Word, images: dict[int, Word]) -> Word:
    return multiply(*(images[letter] if letter > 0 else inverse(images[-letter])
                      for letter in word))


def cycles(permutation: tuple[int, ...]) -> list[list[int]]:
    result = []
    seen = set()
    for i in range(len(permutation)):
        if i in seen:
            continue
        orbit = []
        j = i
        while j not in seen:
            seen.add(j)
            orbit.append(j)
            j = permutation[j]
        assert j == i
        result.append(orbit)
    return result


def old_words(k: int):
    a = [()] + [(i,) for i in range(1, k)]
    b = [()] + [(k - 1 + i,) for i in range(1, k)]
    s, t = (2 * k - 1,), (2 * k,)
    return a, b, s, t


def check_folded_incoming_graph(permutation: tuple[int, ...]) -> None:
    k = len(permutation)
    a, b, s, t = old_words(k)
    a_vertex = list(range(k))
    b_vertex = [0] + list(range(k, 2 * k - 1))
    transitions = {}
    edge_count = 0

    def add_edge(source, target, letter):
        nonlocal edge_count
        for key, value in [((source, letter), target), ((target, -letter), source)]:
            assert key not in transitions, (permutation, "unfolded turn", key)
            transitions[key] = value
        edge_count += 1

    for i in range(1, k):
        add_edge(0, a_vertex[i], a[i][0])
        add_edge(0, b_vertex[i], b[i][0])
    for i in range(k):
        add_edge(a_vertex[i], b_vertex[i], s[0])
        add_edge(a_vertex[i], b_vertex[permutation[i]], t[0])
    assert edge_count - (2 * k - 1) + 1 == 2 * k
    for i in range(k):
        for word in [multiply(a[i], s, inverse(b[i])),
                     multiply(a[i], t, inverse(b[permutation[i]]))]:
            vertex = 0
            for letter in word:
                vertex = transitions[vertex, letter]
            assert vertex == 0


def check_repair(permutation: tuple[int, ...], omitted: tuple[int, ...]) -> int:
    k = len(permutation)
    orbits = cycles(permutation)
    assert len(omitted) == len(orbits)
    assert all(omitted[i] in orbit for i, orbit in enumerate(orbits))
    removed = set(omitted)
    a, b, old_s, old_t = old_words(k)

    # Each entry is a name of a new generator and its exact old-group word.
    basis = []
    for i in range(k):
        basis.append((("f", i), multiply(a[i], old_s, inverse(b[i]))))
    for i in range(k):
        if i not in removed:
            basis.append((("g", i), multiply(a[i], old_t, inverse(b[permutation[i]]))))
    basis.append((("t", 0), old_t))
    for orbit in orbits:
        if 0 not in orbit:
            root = min(orbit)
            basis.append((("root", root), a[root]))
    assert len(basis) == 2 * k
    name_to_new = {name: (i + 1,) for i, (name, _) in enumerate(basis)}
    new_to_old = {i + 1: word for i, (_, word) in enumerate(basis)}
    new_s = name_to_new["f", 0]
    new_t = name_to_new["t", 0]

    # A retained edge h=A_i u B_j^-1 can be solved in either direction.
    adjacency = {("A", i): [] for i in range(k)}
    adjacency.update({("B", i): [] for i in range(k)})

    def add_relation(i, j, h, u):
        adjacency["A", i].append((("B", j), h, u, True))
        adjacency["B", j].append((("A", i), h, u, False))

    for i in range(k):
        add_relation(i, i, name_to_new["f", i], new_s)
        if i not in removed:
            add_relation(i, permutation[i], name_to_new["g", i], new_t)

    expressions = {("A", 0): (), ("B", 0): ()}
    for orbit in orbits:
        if 0 not in orbit:
            root = min(orbit)
            expressions["A", root] = name_to_new["root", root]
    queue = deque(expressions)
    while queue:
        node = queue.popleft()
        value = expressions[node]
        for target, h, u, forward in adjacency[node]:
            # B_j=h^-1 A_i u, or A_i=h B_j u^-1.
            candidate = (multiply(inverse(h), value, u) if forward else
                         multiply(h, value, inverse(u)))
            if target in expressions:
                assert expressions[target] == candidate, (
                    permutation, omitted, "inconsistent tree propagation", target
                )
            else:
                expressions[target] = candidate
                queue.append(target)
    assert len(expressions) == 2 * k

    old_to_new = {old_s[0]: new_s, old_t[0]: new_t}
    for i in range(1, k):
        old_to_new[a[i][0]] = expressions["A", i]
        old_to_new[b[i][0]] = expressions["B", i]

    # Verify inverse homomorphisms in BOTH directions, as literal free words.
    for letter in range(1, 2 * k + 1):
        assert substitute(old_to_new[letter], new_to_old) == (letter,), (
            permutation, omitted, "old-new-old", letter
        )
        assert substitute(new_to_old[letter], old_to_new) == (letter,), (
            permutation, omitted, "new-old-new", letter
        )
    return max(map(len, old_to_new.values()))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-k", type=int, default=6)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if not 1 <= args.max_k <= 8:
        parser.error("--max-k must lie between 1 and 8")
    degrees = []
    for k in range(1, args.max_k + 1):
        permutation_count = repair_count = longest = 0
        for permutation in itertools.permutations(range(k)):
            check_folded_incoming_graph(permutation)
            orbits = cycles(permutation)
            for omitted in itertools.product(*orbits):
                longest = max(longest, check_repair(permutation, omitted))
                repair_count += 1
            permutation_count += 1
        assert permutation_count == math.factorial(k)
        degrees.append({
            "k": k,
            "permutations": permutation_count,
            "all_one_edge_per_orbit_deletions": repair_count,
            "maximum_inverse_word_length": longest,
            "folded_incoming_graph": "pass",
            "both_free_substitution_directions": "pass",
        })
    report = {
        "scope": "Exact free-group words and folded graphs; no geometric realization claim",
        "max_k": args.max_k,
        "permutations": sum(item["permutations"] for item in degrees),
        "repair_tuples": sum(item["all_one_edge_per_orbit_deletions"] for item in degrees),
        "degrees": degrees,
        "status": "pass",
    }
    output = json.dumps(report, indent=2) + "\n"
    if args.output is not None:
        args.output.write_text(output)
    print(output, end="")


if __name__ == "__main__":
    main()
