"""One prescribed continuation of the three-site mixed ear; no move search.

Remove the old wB copy, expose B's ear, then finish by spending C.
Run using the repo's Regina runtime; --output writes the checked result.
"""
import argparse
import json
from pathlib import Path
from verify_interleaved_two_hub_reset import point
from verify_material_chord_reset import named_edges
from verify_opposite_star_ear_archive import run_mixed


def check(stride):
    t, refs, _ = run_mixed(3, return_state=True, all_other_ears=True,
                          stride=stride)
    # refs = [U, a, V, w, dummy A, target B, target C].
    initial_size = t.size()

    def edges(i, j):
        return named_edges(t, refs[i], refs[j])

    def mutate(removed, action):
        nonlocal refs
        ids = [point(t, *ref) for ref in refs]
        fixed = [next((tet, corner) for tet in t.tetrahedra()
                      if tet.index() not in removed for corner in range(4)
                      if tet.vertex(corner).index() == name) for name in ids]
        assert action()
        refs = [(tet.index(), corner) for tet, corner in fixed]
        assert t.isValid() and t.isSphere()

    def edge_move(edge, action):
        mutate({em.simplex().index() for em in edge.embeddings()}, action)

    def snapshot():
        return {name: sorted(e.degree() for e in edges(i, j))
                for name, i, j in [('UV', 0, 2), ('aV', 1, 2),
                                   ('wB', 3, 5), ('wC', 3, 6),
                                   ('aB', 1, 5), ('aC', 1, 6)]}

    result = {'stride': stride, 'mixed_state': snapshot()}
    assert sorted(e.degree() for e in edges(3, 5)) == [2, 3]
    old, = [e for e in edges(3, 5) if e.degree() == 2]
    assert t.has20(old)
    edge_move(old, lambda: t.move20(old))
    result['after_old_copy_20'] = snapshot()
    assert len(edges(0, 2)) == 2
    ab, = edges(1, 5)
    assert ab.degree() == 3 and t.hasPachner(ab)
    edge_move(ab, lambda: t.pachner(ab))
    result['after_B_ear_32'] = snapshot()
    wb, = edges(3, 5)
    assert wb.degree() == 2 and t.has20(wb)
    assert len(edges(0, 2)) == 2 and not edges(1, 5)

    ac, = edges(1, 6)
    assert ac.degree() == 3 and t.hasPachner(ac)
    edge_move(ac, lambda: t.pachner(ac))
    wc, = edges(3, 6)
    assert wc.degree() == 1
    end = next(k for k in (0, 1)
               if wc.vertex(k).index() == point(t, *refs[3]))
    assert t.has21(wc, end)
    em = wc.embedding(0)
    tet = em.simplex()
    other = tet.adjacentTetrahedron(em.vertices()[end])
    mutate({tet.index(), other.index()}, lambda: t.move21(wc, end))
    result['after_spending_C'] = snapshot()
    assert len(edges(0, 2)) == 1
    assert len(edges(3, 5)) == 1 and not edges(3, 6)
    result.update(tetrahedra_removed=initial_size-t.size(), native_sphere=True,
                  retained_targets=['B'], consumed_targets=['A', 'C'])
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    data = json.dumps({'checks': [check(1), check(3)]}, indent=2) + '\n'
    if args.output:
        args.output.write_text(data)
    print(data, end='')
