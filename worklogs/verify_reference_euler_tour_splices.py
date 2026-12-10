"""Realize and recover directed Euler tours using sphere beads on reference edges."""

from itertools import combinations, permutations, product

from verify_all_colour_sphere_atom_series import atom
from verify_edge_orbit_sphere_registration import triangulation
from verify_lossless_origami_mergers import crossing_factors

IDENTITY = (0, 1, 2)
FORWARD = (1, 2, 0)


def contour_step(rows, state):
    v, j = state
    k = FORWARD[j]
    return rows[k][v], k


def portal_return(rows):
    result = []
    covered = set()
    for j in range(3):
        state = (0, j)
        while True:
            covered.add(state)
            state = contour_step(rows, state)
            if state[0] == 0:
                result.append(state[1])
                break
    assert len(covered) == 3 * len(rows[0])
    return tuple(result)


def beads():
    one = ((0,),) * 3
    choices = [(), (one,), (one, one)]
    for fixed in range(3):
        two = tuple((0, 1) if j == fixed else (1, 0) for j in range(3))
        choices.append((two,))
    rules = {}
    for chain in choices:
        states = IDENTITY
        for bead in chain:
            step = portal_return(bead)
            states = tuple(step[j] for j in states)
        routing = tuple(FORWARD[j] for j in states)
        rules[routing] = chain
    assert len(rules) == 6
    return rules


def append_bead(rows, portal, bead):
    """Exchange the reference edges, then restore identity numbering for that colour."""
    n = len(rows[0])
    result = []
    for old, patch in zip(rows, bead, strict=True):
        combined = (*old, *(n + i for i in patch))
        result.append(
            tuple(n if j == portal else portal if j == n else j for j in combined)
        )
    return tuple(result)


def euler_circuit(rows, routing):
    state = (0, 0)
    visited = []
    while state not in visited:
        visited.append(state)
        v, j = state
        w = rows[j][v]
        state = w, routing[w][j]
    assert state == (0, 0)
    return len(visited) == 3 * len(rows[0])


def read_contour(rows):
    states = []
    position = {}
    state = (0, 0)
    while state not in position:
        position[state] = len(states)
        states.append(state)
        state = contour_step(rows, state)
    assert state == (0, 0) and len(states) == 3 * len(rows[0])
    record = tuple(position[v, FORWARD[j]] for v, j in states)
    return states, record


def core(rows):
    n = len(rows[0])
    neighbours = [[] for _ in range(2 * n)]
    edges = [(b, n + w) for row in (tuple(range(n)), *rows) for b, w in enumerate(row)]
    for e, (b, w) in enumerate(edges):
        neighbours[b].append((w, e))
        neighbours[w].append((b, e))
    blocks = [set(range(2 * n))]
    for e, f in combinations(range(len(edges)), 2):
        seen = {0}
        queue = [0]
        for v in queue:
            for w, edge in neighbours[v]:
                if edge not in (e, f) and w not in seen:
                    seen.add(w)
                    queue.append(w)
        if len(seen) < 2 * n:
            blocks = [
                part for old in blocks for part in (old & seen, old - seen) if part
            ]
    (large,) = (block for block in blocks if len(block) > 4)
    return large


def read_core_tour(rows, states, old_size):
    recovered = core(rows)
    n = len(rows[0])
    assert {b for b in recovered if b < n} == set(range(old_size))
    # List the original directed nonreference edges in the order of the displayed tour.
    arcs = []
    for v, phase in states:
        colour = FORWARD[phase]
        w = rows[colour][v]
        if v in recovered and n + w in recovered:
            arcs.append((v, colour, w))
    assert len(arcs) == 3 * old_size
    routing = [[None] * 3 for _ in range(old_size)]
    reference = {}
    old_rows = [[None] * old_size for _ in range(3)]
    for (v, j, w), (b, k, _) in zip(arcs, arcs[1:] + arcs[:1], strict=True):
        assert reference.setdefault(w, b) == b
        old_rows[j][v] = b
        routing[b][j] = k
    return tuple(map(tuple, old_rows)), tuple(map(tuple, routing))


def main():
    rules = beads()
    for m in (3, 4):
        shift = tuple((i + 1) % m for i in range(m))
        native = (shift, shift, tuple(range(m)))
        assert atom((tuple(range(m)), *native))
        records = set()
        for routing in product(permutations(range(3)), repeat=m):
            if not euler_circuit(native, routing):
                continue
            rows = native
            for v, order in enumerate(routing):
                for bead in rules[order]:
                    rows = append_bead(rows, v, bead)
            states, record = read_contour(rows)
            assert len(tuple(crossing_factors(record))) == 1
            assert read_core_tour(rows, states, m) == (native, routing)
            assert record not in records
            records.add(record)
            tri = triangulation((tuple(range(len(rows[0]))), *rows))
            assert tri.isValid() and tri.isClosed() and tri.isSphere()
        assert len(records) == 2 ** (2 * m - 1)
        print(f"{m} pairs: recovered all {len(records)} distinct sphere Euler tours")


if __name__ == "__main__":
    main()
