"""Track true C flags at both old opposite cap cores across one later split."""

from verify_forced_switch_port_order import actual, switch_at
from verify_inherited_paired_toggles import temporal_chart
from verify_opposite_marked_register import mark_opposite


def shared_caps(triangulation, rows):
    vertices = actual(triangulation)
    shared = set()
    for event in (2, 4, 6, 8):
        ends = []
        for bank in (0, 1):
            cap = f'oldo{event}.L{bank}'
            flags = {(v[r.index(cap)], v[r.index('C')])
                     for v, r in zip(vertices, rows) if cap in r and 'C' in r}
            (flag,) = flags
            ends.append(flag)
        assert ends[0][0] != ends[1][0]
        if ends[0][1] == ends[1][1]:
            shared.add(event)
    return sorted(shared)


def check(cut_positions=None):
    tri, rows, arms, _ = temporal_chart((True, False, True, False), opposite=True,
                                         parity=1, cut_positions=cut_positions)
    stages = [shared_caps(tri, rows)]
    for gap in (1, 3):
        tri, rows = switch_at(tri, rows, arms, gap, marked=True)
        stages.append(shared_caps(tri, rows))
    tri, rows, _ = mark_opposite(tri, rows, arms, 2, shield=True)
    stages.append(shared_caps(tri, rows))
    all_four = [2, 4, 6, 8]
    expected = [all_four] * 4 if cut_positions is None else [all_four, [6, 8], [6], [6]]
    assert tri.isSphere() and stages == expected
    return {'shared_old_pairs': stages, 'final_size': tri.size()}


if __name__ == '__main__':
    print(check(), flush=True)
    print(check([(arm, 3) for arm in (1, 5, 7, 9)]), flush=True)
