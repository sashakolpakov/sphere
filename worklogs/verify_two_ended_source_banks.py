"""Check alternating genuine source choices against the requested rank bank."""

from b_only_header_normalization import BOnlyModel
from maintained_owner_routes import forward_write, port
from radial_branch_transfer import peel
from spent_owner_far_merge import RayCarrier, tree_ids
from verify_external_cap_wrapper import promote


def replay(targets, use_right_end):
    n = len(targets)
    assert len(use_right_end) == n and sorted(targets) == list(range(n))
    car, model = RayCarrier.initial(2 * n), BOnlyModel(n)
    faces, matches, rows = set(), set(), []
    sources = list(range(n))
    for stage, (q, take_right) in enumerate(zip(targets, use_right_end)):
        source = sources.pop(-1 if take_right else 0)
        future = targets[stage + 1:]
        native_targets = [n + x for x in future]
        matches.add(frozenset((source, n + q)))
        car, faces, length, _, _ = forward_write(
            car, faces, source, n + q, sources, native_targets, stage,
            depths=[], raw_aliases=True)
        model.near_is_less = not take_right
        assert model.write(q, depths=[])[0] == length
        if future:
            def actual():
                active = {port(car, s)[0] for s in sources}
                assert len(active) == 1
                return tree_ids(car, faces, model, sources[0], future, n)
            actual()
            for header in reversed(model.last_births):
                if header.mass:
                    for child in sorted(header.children, key=lambda node: node.lo):
                        ids = actual()
                        faces, _, _ = peel(car, faces, sources[0], native_targets,
                                           ids[header], n, raw_aliases=True,
                                           child_radial=ids[child])
                        promote(header.parent, header, child)
            actual()
        rows.append((source, q, model.near_is_less, length))
    assert car.read_pairs() == matches
    assert all(t.isSphere() for t in car.tri.triangulateComponents())
    return dict(source_target_bank_and_length=rows, cells=car.tri.size())


if __name__ == '__main__':
    print(replay([2, 4, 0, 6, 1, 7, 5, 3],
                 [False, True, False, True, True, False, True, False]))
