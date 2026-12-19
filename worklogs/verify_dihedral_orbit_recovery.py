"""Check displacement recovery and the signed binary defect on three-bank actions."""

from random import Random

from verify_six_occurrences import binary_rank
from verify_unrestricted_dihedral_returns import (
    alternating,
    c_pair,
    cycles,
    inverse,
    mul,
    plane,
    reduced,
)


def recover(sites, first, second, seed):
    """Recover every internal unit and double step with only marked moduli."""
    adj = {i: [] for i in sites}
    for step, arrows in enumerate((first, second), 1):
        for i, j in arrows:
            adj[i].append((j, step))
            adj[j].append((i, -step))
    found = [set(), set()]
    unseen = set(sites)
    while unseen:
        root = min(unseen)
        todo = [root]
        position = {root: 0}
        for i in todo:
            for j, delta in adj[i]:
                if j not in position:
                    position[j] = position[i] + delta
                    todo.append(j)
        unseen.difference_update(todo)
        moduli = {seed[j] for j in todo if j in seed}
        assert len(moduli) <= 1
        modulus = next(iter(moduli), 2 * len(todo) + 1)
        by_pos = {v % modulus: i for i, v in position.items()}
        assert len(todo) == len(by_pos)
        for i, v in position.items():
            for step in (1, 2):
                end = (v + step) % modulus
                if end in by_pos:
                    found[step - 1].add((i, by_pos[end]))
    return found


def partial_steps():
    rng = Random(585)
    for s in range(1, 80):
        sites = list(range(s))
        rng.shuffle(sites)
        arrows = [
            [(i, sites[(j + k) % s]) for j, i in enumerate(sites)] for k in (1, 2)
        ]
        if s >= 11 and s % 2 == 1:
            known = [arrows[0][j] for j in [0, 4]]
            other = [e for j, e in enumerate(arrows[1]) if j not in (2, 3, 8)]
            assert recover(sites, known, other, {0: s}) == list(map(set, arrows))
        schedule = [(k, e) for k, bank in enumerate(arrows) for e in bank]
        rng.shuffle(schedule)
        pieces = [{i} for i in sites]
        marks = {}
        history = []
        partial = [[], []]
        for k, e in schedule:
            for part in pieces:
                if 2 * len(part) >= s and marks.keys().isdisjoint(part):
                    marks[min(part)] = s
            history.append(([x.copy() for x in partial], pieces))
            touching = [p for p in pieces if p.intersection(e)]
            pieces = [p for p in pieces if p not in touching] + [set.union(*touching)]
            partial[k].append(e)
        assert sum(marks.values()) <= 2 * s
        for revealed, parts in history:
            which = {v: i for i, part in enumerate(parts) for v in part}
            assert recover(sites, *revealed, marks) == [
                {(i, j) for i, j in bank if which[i] == which[j]} for bank in arrows
            ]


def binary_examples():
    for k in (3, 5, 9, 11):
        L, P = alternating(2 * k)
        cut = list(L)
        cut[0], cut[-1] = 0, 2 * k - 1
        for l, j, expected in ((P, L, k - 1), (P, tuple(cut), k), (L, P, 0)):
            t = mul(l, P)
            f = mul(j, inverse(mul(t, t)))
            a = mul(f, l)
            r, c = c_pair(P, l)
            assert mul(r, mul(a, r)) == inverse(a)
            assert all(plane(x, y) for x, y in ((f, P), (f, l), (a, c)))
            rows = reduced(P, l, f, 0)[2]
            dim = len(cycles(f)) - 1
            matrix = [
                [row.count(i) - row.count(-i) for i in range(1, dim + 1)]
                for row in rows
            ]
            assert dim - binary_rank(matrix) == expected


if __name__ == "__main__":
    binary_examples()
    partial_steps()
    print(
        "Recovered all internal dihedral steps and checked the binary defects on the native words."
    )
