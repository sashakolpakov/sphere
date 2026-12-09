"""Check row-pair permutations, repeated orders, and the exact column contraction.

This is a mechanism verifier, not a census.  All lookup tests use physical
edge-link pages.  A deliberately blocked second order is retained as a
counterexample to independent replay of arbitrary orders.
"""
import argparse
import json
from collections import defaultdict
from itertools import combinations
from pathlib import Path

from measure_fresh_edge_quartet_chains import (
    Complex, PAIRS, apply, clique_seed, global_options, options, pages,
)


def seed_without_first_column(q):
    """The cyclic-polytope connected sum with B_1 contracted into B_2."""
    c = Complex.__new__(Complex)
    c.cells = []
    for cycle in (list(range(q + 4)), list(range(4)) + list(range(q + 5, 2*q + 4))):
        edges = [(cycle[i], cycle[(i + 1) % len(cycle)]) for i in range(len(cycle))]
        facets = {tuple(sorted(e + f)) for e, f in combinations(edges, 2)
                  if len(set(e + f)) == 4}
        facets.remove((0, 1, 2, 3))
        c.cells.extend(sorted(facets))
    c.mates = [[None] * 4 for _ in c.cells]
    faces = defaultdict(list)
    for t, cell in enumerate(c.cells):
        for f in range(4):
            faces[tuple(v for j, v in enumerate(cell) if j != f)].append((t, f))
    for pair in faces.values():
        assert len(pair) == 2
        c.attach(*pair)
    c.U, c.A, c.V, c.B = 0, 1, 2, 3
    c.sites = c.next_vertex = 2*q + 4
    c.cached = None
    c.source_sets, c.moves = {}, []
    return c


class State:
    def __init__(self, q, native=False, shortened=False):
        self.c = seed_without_first_column(q) if shortened else clique_seed(q)
        self.edges = {frozenset(p) for cell in self.c.cells for p in combinations(cell, 2)}
        self.native = native
        self.last = None
        self.writes = 0

    def write(self, target, axis, restart=False):
        target, axis = frozenset(target), frozenset(axis)
        choices = (global_options(self.c, self.edges, lambda p: p == target)
                   if restart else options(self.c, self.last, self.edges))
        choices = [ch for ch in choices if ch['fresh'] == target
                   and frozenset(self.c.cells[ch['axis'][0]][j]
                                 for j in ch['axis'][1:]) == axis]
        if not choices:
            return False
        self.last = apply(self.c, choices[0], self.native)
        self.edges.add(target)
        self.writes += 1
        return True

    def carrier_words(self, axis):
        axis = frozenset(axis)
        roots, seen, words = self.c.components(), set(), []
        for t, cell in enumerate(self.c.cells):
            for e, (a, b) in enumerate(PAIRS):
                root = roots[6*t + e]
                if root in seen or frozenset((cell[a], cell[b])) != axis:
                    continue
                seen.add(root)
                words.append([name for _, name in pages(self.c, (t, a, b))])
        return words

    def block(self, order, columns):
        """Two or more consecutive columns; report an actual failed turn."""
        low, high = min(columns), max(columns)
        assert list(columns) == list(range(low, high + 1))
        current = high
        assert self.write((order[0], current), (0, 1), restart=True)
        for row, a in enumerate(order):
            if row:
                axis = (0, order[0]) if row == 1 else tuple(order[row - 2:row])
                if not self.write((a, current), axis):
                    return dict(row=row, target=[a, current], axis=list(axis),
                                physical_carrier_words=self.carrier_words(axis))
            traversal = list(columns)[::-1] if row % 2 == 0 else list(columns)
            for b in traversal[1:]:
                axis = (0, current) if row == 0 else (order[row - 1], current)
                assert self.write((a, b), axis), ('missing copy', row, a, b, axis)
                current = b
        return None


def row_order(pair_order):
    return [4 + 2*p + j for p in pair_order for j in (0, 1)]


def unrooted_word(word):
    if not word:
        return ()
    return min(tuple(w[i:] + w[:i]) for w in (word, word[::-1]) for i in range(len(w)))


def old_a_carrier_table(state, q):
    """Actual A-edge daughters, retaining only the A/helper page names."""
    return {pair: sorted(unrooted_word([v for v in word if v < q + 4])
                         for word in state.carrier_words(pair))
            for pair in combinations(range(4, q + 4), 2)}


def collapse_named_edge(state, u, v):
    tri = state.c.regina()
    ids = {name: tri.tetrahedron(t).vertex(j).index()
           for t, cell in enumerate(state.c.cells) for j, name in enumerate(cell)}
    edge, = [e for e in tri.edges()
             if {e.vertex(j).index() for j in (0, 1)} == {ids[u], ids[v]}]
    degree = edge.degree()
    assert tri.hasCollapseEdge(edge) and tri.collapseEdge(edge) and tri.isSphere()
    return tri, degree


def merge_owner(state, a, b):
    old_cells = state.c.cells[:]
    assert state.write((a, b), (0, 1), restart=True)
    tri, degree = collapse_named_edge(state, a, b)
    assert degree == 2 and tri.size() == len(old_cells)
    state.c.cells = [tuple(a if name == b else name for name in cell) for cell in old_cells]
    state.c.mates = [[(tet.adjacentTetrahedron(f).index(), tet.adjacentGluing(f)[f])
                      for f in range(4)] for tet in tri.tetrahedra()]
    state.c.cached = None
    assert state.c.regina().isoSig() == tri.isoSig()
    # The following phase deliberately allows parallel true pairs.
    state.edges = set()
    return state


def owner_seed(q, a, b, native):
    return merge_owner(State(q, native, shortened=True), a, b)


def verify(q, native):
    assert q >= 8 and q % 2 == 0
    first_pairs = [0, 2, 3, 1] + list(range(4, q // 2))
    first = row_order(first_pairs)
    state = State(q, native)
    assert state.block(first, [q + 4, q + 5]) is None
    first_cells = len(state.c.cells)

    # The common original column rail survives as ONE physical edge.
    tri = state.c.regina()
    ids = {name: tri.tetrahedron(t).vertex(j).index()
           for t, cell in enumerate(state.c.cells) for j, name in enumerate(cell)}
    rail, = [edge for edge in tri.edges()
             if {edge.vertex(j).index() for j in (0, 1)} == {ids[q + 4], ids[q + 5]}]
    degree = rail.degree()
    assert degree == 3*q + 2
    assert tri.hasCollapseEdge(rail) and tri.collapseEdge(rail) and tri.isSphere()
    assert tri.size() == q*q + 6*q

    # Independent construction after contracting the seed first: only the
    # turn pillows remain, and the whole literal table agrees up to isomorphism.
    direct = State(q, native, shortened=True)
    for row, a in enumerate(first):
        axis = (0, 1) if row == 0 else (0, first[0]) if row == 1 else first[row - 2:row]
        assert direct.write((a, q + 5), axis, restart=(row == 0))
    assert direct.c.regina().isoSig() == tri.isoSig()
    assert old_a_carrier_table(state, q) == old_a_carrier_table(direct, q)

    retired, first_spoke_degree = collapse_named_edge(direct, q + 5, first[0])
    assert first_spoke_degree == 6
    parallel = owner_seed(q, first[0], q + 5, native)
    for row in range(3, len(first)):
        assert parallel.write((first[0], first[row]), first[row - 2:row], restart=(row == 3))
    assert parallel.c.regina().isoSig() == retired.isoSig()
    assert retired.size() == q*q + 6*q - 6

    # A second retirement owner can be moved past every retained A-only
    # turn, even though its A endpoint occurs in those turn tetrahedra.
    later_owner = 6
    assert later_owner != first[0]
    merge_owner(parallel, later_owner, q + 6)
    early = owner_seed(q, first[0], q + 5, native)
    merge_owner(early, later_owner, q + 6)
    for row in range(3, len(first)):
        assert early.write((first[0], first[row]), first[row - 2:row], restart=(row == 3))
    assert early.c.regina().isoSig() == parallel.c.regina().isoSig()

    # Replaying exactly the first order has all required physical pages.
    assert state.block(first, [q + 6, q + 7]) is None
    repeated_cells = len(state.c.cells)

    # A different order with the same first pair can lose its very first
    # free jump.  Record all actual daughters of that same true carrier.
    blocked = State(q, native)
    assert blocked.block(first, [q + 4, q + 5]) is None
    second = row_order([0, 3, 2, 1] + list(range(4, q // 2)))
    failure = blocked.block(second, [q + 6, q + 7])
    assert failure is not None and failure['row'] == 2
    after_contraction_failure = direct.block(second, [q + 6, q + 7])
    assert after_contraction_failure is not None and after_contraction_failure['row'] == 2
    return dict(q=q, native_forward_checks=native, first_order=first,
                first_block_writes=2*q, first_block_tetrahedra=first_cells,
                column_rail_degree=degree, contracted_tetrahedra=tri.size(),
                contraction_equals_turn_only_table=True,
                every_a_carrier_keeps_its_original_page_partition=True,
                first_row_spoke_degree=first_spoke_degree,
                retired_row_tetrahedra=retired.size(),
                retirement_equals_early_owner_merge_and_parallel_turns=True,
                second_owner_commutes_past_all_retained_turns=True,
                same_order_second_block_tetrahedra=repeated_cells,
                alternative_order=second, blocked_turn=failure,
                blocked_turn_after_contraction=after_contraction_failure)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--q', nargs='+', type=int, default=[8, 12])
    parser.add_argument('--native', action='store_true')
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    results = [verify(q, args.native) for q in args.q]
    print(json.dumps(results, indent=2))
    if args.output:
        args.output.write_text(json.dumps(results, indent=2) + '\n')
