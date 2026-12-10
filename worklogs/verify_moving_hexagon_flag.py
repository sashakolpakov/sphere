"""Check U-cycle donor meridians and decode entire histories from one final cube flag."""

from itertools import product

from verify_dipole_bank_moves import (
    IDENTITY,
    SPHERE_PHASES,
    compose,
    cycle_table,
    insert_donor,
    interface,
    inverse,
    relabel_pairs,
)
from verify_embedded_dipole_cube import (
    ORDERS,
    embedded_cubes,
    regina,
    seed,
    triangulate,
)
from verify_marked_hexagon_replacement import cross_maps, cut_pair, join_named

CHARTS = ((0, 2, 1), IDENTITY)
PORTS = (0, 3)
FLAG = 4
PHASE = SPHERE_PHASES[1]


def check_marked_meridian():
    donor = cycle_table(6)
    original, _ = seed()
    first, host = cut_pair(donor, PORTS)
    second, template = cut_pair(original, (0, 1))
    assert first.isSolidTorus() and second.isSolidTorus()
    joined = regina.Triangulation3(first)
    offset = joined.size()
    joined.insertTriangulation(second)
    for (c, h, i), (tet, f) in host.items():
        order = tuple(CHARTS[c][j] for j in ORDERS[i])
        other, g = template[c, h, ORDERS.index(order)]
        labels = (2, 0, 1, None) if h else (None, 0, 1, 2)
        join_named(
            joined.tetrahedron(tet.index()),
            f,
            joined.tetrahedron(offset + other.index()),
            g,
            labels,
            labels,
        )
    assert (
        joined.isValid()
        and joined.isClosed()
        and joined.homology() == regina.AbelianGroup(1)
    )


def find_donor(output, donor, flag):
    """Carry local axis charts across the connected graph of intact donor faces."""
    charts = {FLAG: (flag, IDENTITY)}
    queue = [FLAG]
    for c in queue:
        cube, axes = charts[c]
        for j, b in product(range(3), range(2)):
            d, turn = donor[c, j, b]
            if PORTS[b] in (c, d):
                continue
            adjacent, across = output[cube, axes[j], b]
            image = adjacent, compose(across, compose(axes, inverse(turn)))
            if d not in charts:
                queue.append(d)
            assert charts.setdefault(d, image) == image
    assert len(charts) == len(donor) // 6
    assert len({c for c, _ in charts.values()}) == len(charts)
    return charts


def undo(output, donor, flag):
    dh = find_donor(output, donor, flag)
    turns = {
        (p, b): compose(inverse(CHARTS[d]), compose(g, CHARTS[p]))
        for (p, b), (d, _, g) in cross_maps(PHASE).items()
    }
    # Reuse the orphan cell numbers for the two recovered host slots.
    orphans = (dh[PORTS[1]][0], dh[PORTS[0]][0])
    attached = {c for c, _ in dh.values()}
    outside = set(range(len(output) // 6)) - attached
    axes = {c: IDENTITY for c in outside}
    for p, old in enumerate(orphans):
        axes[old] = compose(dh[PORTS[1 - p]][1], turns[p, 1 - p])
    host = {}

    def register(c, j, b, target, change):
        assert target in axes
        transform = compose(inverse(axes[target]), change)
        forward = (target, transform)
        assert host.setdefault((c, j, b), forward) == forward
        reverse = (c, inverse(transform))
        assert host.setdefault((target, transform[j], b), reverse) == reverse

    for b, old in enumerate(orphans):
        for j in range(3):
            bridge = turns[b, b]
            d, turn = donor[PORTS[b], bridge[j], b]
            cube, chart = dh[d]
            to_outside = compose(chart, compose(turn, bridge))
            target, change = output[cube, to_outside[j], b]
            register(old, j, b, target, compose(change, to_outside))
    for c, chart in axes.items():
        for j, b in product(range(3), range(2)):
            if (c, j, b) in host:
                continue
            target, change = output[c, chart[j], b]
            register(c, j, b, target, compose(change, chart))

    index = {c: n for n, c in enumerate(sorted(axes))}
    recovered = {(index[c], j, b): (index[t], g) for (c, j, b), (t, g) in host.items()}
    return recovered, tuple(index[c] for c in orphans)


def check_words(q, length):
    donor = cycle_table(q)
    original, _ = seed()
    standard = interface(original, (0, 1))
    choices = range(7, q, 2)
    count = 0
    for word in product(choices, repeat=length):
        host = donor
        donor_indices = {c: c for c in range(q)}
        for t in word:
            pair = donor_indices[FLAG], donor_indices[t]
            boundary = interface(host, pair)
            assert boundary is not None and relabel_pairs(boundary, CHARTS) == standard
            host, _, donor_indices = insert_donor(
                host, pair, CHARTS, PHASE, donor, PORTS, CHARTS
            )
        tri = triangulate(host)
        assert tri.isValid() and tri.isClosed() and tri.isOrientable()
        assert len(embedded_cubes(tri)) == q + length * (q - 2)
        if count == 0:
            assert tri.isSphere()
        flag = donor_indices[FLAG]
        for j in reversed(range(length)):
            host, (flag, old_partner) = undo(host, donor, flag)
            if j:
                index = {
                    new: d for d, (new, _) in find_donor(host, donor, flag).items()
                }
            else:
                # The initial host is the full U-cycle. Its directed square maps
                # identify cube labels once the chart at cube 4 is supplied.
                index = {flag: FLAG}
                queue = [flag]
                for x in queue:
                    for axis, bit in product(range(3), range(2)):
                        y, trans = host[x, axis, bit]
                        assert trans == IDENTITY
                        d = donor[index[x], axis, bit][0]
                        if y not in index:
                            queue.append(y)
                        assert index.setdefault(y, d) == d
            assert index[old_partner] == word[j]
        count += 1
    print(
        f"U_{q}, {length} insertions: decoded {count} entire histories from the final flag"
    )


if __name__ == "__main__":
    check_marked_meridian()
    check_words(10, 3)
    check_words(12, 3)
