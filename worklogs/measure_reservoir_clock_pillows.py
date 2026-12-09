"""Exploratory newest-face clock with a growing free-face reservoir.

This is an occurrence-level search, not an asymptotic counting theorem.
Each old free face bank remains free.  Packet pairing and chronological
joins are protected forever.  Native checks can be enabled independently.
"""
import argparse
import json
import math
import random
from collections import Counter
from itertools import combinations
from pathlib import Path

from measure_multipole_permutation_slits import Complex
from measure_time_ordered_directory import pillow, radial
from verify_fixed_tip_grid_handoffs import seed as grid_seed


def double_tetrahedron():
    c = Complex.__new__(Complex)
    c.cells = [(0, 1, 2, 3)]*2
    c.mates = [[None]*4 for _ in c.cells]
    for f in range(4):
        c.attach((0, f), (1, f))
    c.next_vertex = 4
    c.cached = None
    c.moves = []
    c.source_sets = {}
    return c


class Clock:
    def __init__(self, q=0, native=False):
        self.c = grid_seed(q) if q else double_tetrahedron()
        self.native = native
        self.initial = len(self.c.cells)
        self.free = {(t, f) for t in range(self.initial) for f in range(4)}
        self.protected = {}
        self.clock = (0, 3)
        mate = self.c.mates[0][3]
        self.free.remove(self.clock)
        self.free.remove(mate)
        self.packet = None
        self.history = []

    def choices(self):
        c = self.c
        roots = c.components()
        t, f = self.clock
        result = []
        for a, b in combinations([j for j in range(4) if j != f], 2):
            axis = (t, a, b)
            core = {c.cells[t][a], c.cells[t][b]}
            incoming, = set(c.cells[t]) - core - {c.cells[t][f]}
            target_root = radial(c, roots, axis)
            for second in sorted(self.free):
                u, g = second
                if second > c.mates[u][g]:
                    continue
                names = {v for j, v in enumerate(c.cells[u]) if j != g}
                if not core <= names or incoming in names:
                    continue
                aa, bb = (c.cells[u].index(v) for v in (c.cells[t][a], c.cells[t][b]))
                if radial(c, roots, (u, aa, bb)) != target_root:
                    continue
                for next_clock in (0, 1):
                    result.append((axis, second, next_clock))
        return result

    def apply(self, choice):
        axis, second, next_clock = choice
        c = self.c
        assert second in self.free and c.mates[second[0]][second[1]] in self.free
        old_clock = (self.clock, c.mates[self.clock[0]][self.clock[1]])
        if self.packet is not None:
            assert old_clock == ((self.packet, self.clock[1]), (self.packet+1, self.clock[1]))
            unused = (self.packet, 1-self.clock[1])
            assert self.protected[unused] == c.mates[unused[0]][unused[1]]
        old_second = (second, c.mates[second[0]][second[1]])
        before = len(c.cells)
        t = pillow(c, axis, self.clock, second, self.native)
        assert t == before
        for bank in old_clock:
            self.protected[bank] = c.mates[bank[0]][bank[1]]
        for bank in old_second:
            self.free.add(c.mates[bank[0]][bank[1]])
        unused = (t, 1-next_clock)
        self.protected[unused] = c.mates[t][1-next_clock]
        self.clock = (t, next_clock)
        self.packet = t
        for bank, mate in self.protected.items():
            assert c.mates[bank[0]][bank[1]] == mate
        assert all(c.mates[t][f] in self.free for t, f in self.free)
        assert len(self.free) == 4*self.initial-2+2*(len(self.history)+1)
        self.history.append(dict(axis=axis, second=second, next_clock=next_clock,
                                 quartet=c.cells[t], packet=t))


def run(q, steps, rng_seed, native):
    clock = Clock(q, native)
    rng = random.Random(rng_seed)
    degree = []
    for j in range(steps):
        choices = clock.choices()
        if not choices:
            break
        degree.append(len(choices))
        clock.apply(rng.choice(choices))
    t = clock.c.regina()
    assert t.isValid() and t.isClosed() and t.isOrientable()
    assert t.isSphere()
    return dict(q=q, requested=steps, steps=len(clock.history), seed=rng_seed,
                initial_tetrahedra=clock.initial, tetrahedra=len(clock.c.cells),
                native_each_move=native, final_native_sphere=True,
                branch_histogram=dict(sorted(Counter(degree).items())),
                mean_log_branch=sum(map(math.log, degree))/max(1, len(degree)),
                branch_counts=degree, history=clock.history,
                asymptotic_lower_bound=False)


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--q', type=int, default=0)
    p.add_argument('--steps', type=int, default=100)
    p.add_argument('--seed', type=int, default=0)
    p.add_argument('--native', action='store_true')
    p.add_argument('--output', type=Path)
    a = p.parse_args()
    r = run(a.q, a.steps, a.seed, a.native)
    if a.output:
        a.output.write_text(json.dumps(r, indent=2)+'\n')
    print(json.dumps({k: v for k, v in r.items() if k not in ('history', 'branch_counts')}, indent=2))
