#!/usr/bin/env python3
"""Check the exact one-track family; no sphere census or numerical recognition."""
import itertools
import json
import sys

sys.path.insert(0, "/tmp/tetra-regina-runtime")
from verify_primitive_cyclic_branch_seed import BASE_ROWS, INTEGER_VOLTAGES


def inverse(p):
    q = [0] * len(p)
    for i, j in enumerate(p):
        q[j] = i
    return q


def relative(a, b):
    inv = inverse(a)
    return [inv[x] for x in b]


def cycles(p):
    unseen, out = set(range(len(p))), []
    while unseen:
        x, word = min(unseen), []
        while x in unseen:
            unseen.remove(x)
            word.append(x)
            x = p[x]
        assert x == word[0]
        out.append(word)
    return out


def circuit_ids(p):
    return {x: j for j, word in enumerate(cycles(p)) for x in word}


def residue_parts(rows, colours):
    generators = [relative(rows[a], rows[b])
                  for a, b in itertools.combinations(colours, 2)]
    unseen, out = set(range(len(rows[0]))), []
    while unseen:
        stack = [min(unseen)]
        reached = {stack[0]}
        unseen.remove(stack[0])
        while stack:
            x = stack.pop()
            for p in generators:
                y = p[x]
                if y in unseen:
                    unseen.remove(y)
                    reached.add(y)
                    stack.append(y)
        out.append(frozenset(reached))
    return set(out)


def switch(rows, a, b):
    out = [row[:] for row in rows]
    out[1][a], out[1][b] = out[1][b], out[1][a]
    return out


def shared(rows, a, b):
    return [c for c in (0, 2, 3)
            if circuit_ids(relative(rows[c], rows[1]))[a]
            == circuit_ids(relative(rows[c], rows[1]))[b]]


def verify(d):
    slot = lambda i, s: i * d + s % d
    rows = [[slot(BASE_ROWS[c][i], s + INTEGER_VOLTAGES[c][i])
             for i in range(10) for s in range(d)] for c in range(4)]
    # This explicit transition table tests the symbolic return convention.
    transitions = {
        0: [(6, -1), (8, 0), (4, 0), (7, 1), (2, 0),
            (9, -1), (0, 0), (3, -1), (1, 0), (5, 1)],
        2: [(7, 0), (9, -1), (6, 1), (5, 0), (8, 0),
            (3, 0), (2, -1), (0, 0), (4, 0), (1, 0)],
        3: [(6, 0), (2, -1), (7, 1), (4, 0), (8, 1),
            (0, 0), (9, -1), (1, 0), (5, 0), (3, 0)],
    }
    for c, table in transitions.items():
        assert relative(rows[c], rows[1]) == [
            slot(table[i][0], s + table[i][1])
            for i in range(10) for s in range(d)]
    cut = [row[:] for row in rows]
    for s in range(d):
        u, v = slot(5, s), slot(9, s - 1)
        assert shared(cut, u, v) == [0, 3]
        cut = switch(cut, u, v)
    small = [frozenset(slot(i, s + offset) for i, offset in
                      ((1, 0), (2, -1), (3, -1), (4, -1),
                       (5, 0), (7, 0), (8, 0))) for s in range(d)]
    central = frozenset(slot(i, s) for i in (0, 6, 9) for s in range(d))
    assert residue_parts(cut, (0, 1, 3)) == set(small + [central])

    identity = list(range(d))
    cases = [identity, [(s + 1) % d for s in range(d)]]
    for a, b in ((0, 1), (0, d - 1)):
        p = identity[:]
        p[a], p[b] = p[b], p[a]
        cases.append(p)
    if d >= 4:
        p = identity[:]
        p[0], p[2], p[1], p[3] = p[2], p[0], p[3], p[1]
        cases.append(p)  # Crossing pair control.
    # Test the stronger normal form for arbitrary subsets of first cuts.
    for subset in (set(), {0}, set(range(0, d, 2)), set(range(d))):
        partial = [row[:] for row in rows]
        for s in sorted(subset):
            partial = switch(partial, slot(5, s), slot(9, s-1))
        k = len(subset)
        for sigma in cases:
            endpoint = [row[:] for row in partial]
            for s in range(d):
                endpoint[1][slot(1, s)] = partial[1][slot(1, sigma[s])]
            cs = len(cycles(sigma))
            ccs = len(cycles([(sigma[s]-1) % d for s in range(d)]))
            actual = [len(cycles(relative(endpoint[c], endpoint[1])))
                      for c in (0, 2, 3)]
            assert actual == [3*d+1+k+cs, 4*d-k+ccs, d+k+cs]
            assert len(residue_parts(endpoint, (0, 1, 2))) == 1
            assert actual[0] + actual[1] + 2*d - 10*d == 1-d+cs+ccs
    answers = []
    for sigma in cases:
        endpoint = [row[:] for row in cut]
        for s in range(d):
            endpoint[1][slot(1, s)] = cut[1][slot(1, sigma[s])]
        cs = len(cycles(sigma))
        ccs = len(cycles([(sigma[s] - 1) % d for s in range(d)]))
        actual = [len(cycles(relative(endpoint[c], endpoint[1])))
                  for c in (0, 2, 3)]
        assert actual == [4*d + 1 + cs, 3*d + ccs, 2*d + cs]
        assert len(residue_parts(endpoint, (0, 1, 2))) == 1
        assert len(residue_parts(endpoint, (0, 1, 3))) == cs + 1
        chi = actual[0] + actual[1] + 2*d - 10*d
        assert chi == 1 - d + cs + ccs
        noncrossing = cs + ccs == d + 1
        if noncrossing:
            witness = [row[:] for row in cut]
            for word in cycles(sigma):
                for x in reversed(word[1:]):
                    a, b = slot(1, word[0]), slot(1, x)
                    assert shared(witness, a, b) == [2]
                    parts = residue_parts(witness, (0, 1, 3))
                    assert not any(a in p and b in p for p in parts)
                    witness = switch(witness, a, b)
            assert witness == endpoint
        else:
            assert chi <= 0
        answers.append(dict(sigma=sigma, noncrossing=noncrossing, chi012=chi))
    return dict(degree=d, tetrahedra=20*d, cases=answers)


if __name__ == "__main__":
    print(json.dumps(dict(all_checks_passed=True,
                          fixtures=[verify(d) for d in (2, 3, 5, 8)]), indent=2))
