"""Check the fixed-tip C_q*C_q handoff using actual face occurrences.

Every move after the first opens one newest internal face and one original
seed-tetrahedron face bank.  A high-rail selection is followed through a
second face of that SAME seed tetrahedron.  No true-name edge lookup is used.
"""
import argparse
import json
import random
from collections import defaultdict
from pathlib import Path

from measure_multipole_permutation_slits import Complex
from measure_time_ordered_directory import pillow, radial


def seed(q):
    c = Complex.__new__(Complex)
    c.cells = [(i, (i+1) % q, q+j, q+(j+1) % q)
               for i in range(q) for j in range(q)]
    c.mates = [[None]*4 for _ in c.cells]
    faces = defaultdict(list)
    for t, cell in enumerate(c.cells):
        for f in range(4):
            faces[tuple(sorted(cell[v] for v in range(4) if v != f))].append((t, f))
    for pair in faces.values():
        assert len(pair) == 2
        c.attach(*pair)
    c.next_vertex = 2*q
    c.cached = None
    c.moves = []
    c.source_sets = {}
    return c


def edge_ref(c, t, names):
    return (t, *(c.cells[t].index(name) for name in names))


def on_edge(c, roots, face, axis):
    t, f = face
    names = tuple(c.cells[axis[0]][v] for v in axis[1:])
    if any(name == c.cells[t][f] or name not in c.cells[t] for name in names):
        return False
    return radial(c, roots, edge_ref(c, t, names)) == radial(c, roots, axis)


def run(q, rounds, rng_seed, native_each=False):
    assert q >= 5
    c = seed(q)
    old_n = q*q
    original_cells = tuple(c.cells)
    tri = c.regina()
    assert tri.isValid() and tri.isSphere()
    rng = random.Random(rng_seed)
    k = q//2
    tip = q+k
    # Begin with an original B_k face on the A_0 A_1 rail.
    first = (k, 3)
    axis = (k, 0, 1)
    latest = None
    persistent_faces = {}
    choices = []
    trace = []
    tested_moves = 0

    def move(second):
        nonlocal first, axis, latest, tested_moves
        assert second[0] < old_n
        roots = c.components()
        assert on_edge(c, roots, first, axis)
        assert on_edge(c, roots, second, axis)
        names = tuple(c.cells[axis[0]][v] for v in axis[1:])
        assert set(names) <= set(c.cells[first[0]]) - {c.cells[first[0]][first[1]]}
        assert tip in set(c.cells[first[0]]) - {c.cells[first[0]][first[1]]}
        if latest is not None:
            assert first[0] == latest and first[1] in (0, 1)
            assert c.mates[first[0]][first[1]] == (latest+1, first[1])
            # The other newest internal face is never opened later.
            fixed = (latest, 1-first[1])
            persistent_faces[fixed] = c.mates[fixed[0]][fixed[1]]
            old_banks = (first, c.mates[first[0]][first[1]])
        else:
            old_banks = ()
        previous_n = len(c.cells)
        t = pillow(c, axis, first, second, native_each)
        assert t == previous_n and len(c.cells) == previous_n+2
        assert c.cells[t][2] == tip
        assert len(set(c.cells[t])) == 4
        for bank in old_banks:
            assert c.mates[bank[0]][bank[1]][0] in (t, t+1)
            persistent_faces[bank] = c.mates[bank[0]][bank[1]]
        for bank, mate in persistent_faces.items():
            assert c.mates[bank[0]][bank[1]] == mate
        assert tuple(c.cells[:old_n]) == original_cells
        latest = t
        tested_moves += 1
        return t

    for turn in range(rounds):
        roots = c.components()
        a0, a1 = (c.cells[axis[0]][v] for v in axis[1:])
        assert a1 == (a0+1) % q and a0 < q
        eligible = [j for j in range(q) if j not in (k, (k-1) % q)
                    and on_edge(c, roots, (a0*q+j, 3), axis)]
        assert eligible
        choices.append(len(eligible))
        j = rng.choice(eligible)
        grid_cell = a0*q+j
        t = move((grid_cell, 3))

        # The old high-A bank and this old cross bank share A_i B_j
        # inside one unchanged original tetrahedron.
        first = (t, 1)
        axis = (t, 0, 3)
        t = move((grid_cell, 1))
        first = (t, 0)
        axis = (t, 1, 3)
        assert tuple(c.cells[t][v] for v in axis[1:]) == (q+j, q+(j+1) % q)

        roots = c.components()
        eligible = [i for i in range(q)
                    if on_edge(c, roots, (i*q+j, 1), axis)]
        assert eligible
        choices.append(len(eligible))
        ell = rng.choice(eligible)
        grid_cell = ell*q+j
        t = move((grid_cell, 1))
        first = (t, 1)
        axis = (t, 0, 3)
        t = move((grid_cell, 3))
        first = (t, 0)
        axis = (t, 1, 3)
        assert tuple(c.cells[t][v] for v in axis[1:]) == (ell, (ell+1) % q)
        trace.append([a0, j, ell])

    # All individual moves were compared to Regina in the small runs.
    # Independently recognize the actual complete final face table in every run.
    final = c.regina()
    assert final.isValid() and final.isClosed() and final.isOrientable()
    assert final.isSphere()
    assert len(c.cells) == q*q+8*rounds
    assert final.countVertices() == 2*q
    return dict(q=q, rounds=rounds, seed=rng_seed, tetrahedra=len(c.cells),
                moves=tested_moves, every_move_compared_to_regina=native_each,
                final_native_sphere=True, four_distinct_true_corners=True,
                newest_internal_face_and_seed_bank=True,
                permanent_clock_faces=len(persistent_faces),
                branch_counts=choices, trace=trace,
                no_asymptotic_branching_claim=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    results = [run(5, 20, 1, True), run(7, 30, 7, True), run(11, 100, 19)]
    text = json.dumps(results, indent=2)
    if args.output:
        args.output.write_text(text+'\n')
    print(json.dumps([{k: v for k, v in result.items() if k not in ('trace', 'branch_counts')}
                      for result in results], indent=2))
