"""Compare the three routed circuit systems with their native four-colour tables."""

from itertools import permutations
from random import Random

from verify_double_colour_black_splices import triangulation
from verify_marked_colour_return_components import first_return
from verify_tetrahedral_face_pairs_in_two_planar_maps import after, components, inverse


def closed_cycle_lists(cycles):
    rho = list(range(sum(map(len, cycles))))
    for cycle in cycles:
        for i, j in zip(cycle, cycle[1:] + cycle[:1]):
            rho[i] = j
    return rho


def sphere(returns):
    return triangulation([*[inverse(row) for row in returns],
                          list(range(len(returns[0])))]).isSphere()


def verify(rho, colours, expected=None):
    circles = len(components(rho))
    chart_count = 0
    genera = []
    returns = []
    for colour in range(3):
        switches = [(i ^ 1) if colours[i // 2] == colour else i
                    for i in range(len(rho))]
        row = after(switches, rho)
        returns.append(row)
        charts = len(components(switches, rho))
        chart_count += charts
        twice_genus = 2 * charts - circles + colours.count(colour) - len(components(row))
        assert twice_genus >= 0 and twice_genus % 2 == 0
        genera.append(twice_genus // 2)
    if len(components(*returns)) > 1:
        return
    rank = 2 * circles + 1 - chart_count
    assert rank >= 0
    passes = rank == 0 and not any(genera)
    assert sphere(returns) == passes
    if expected is not None:
        assert (rank, sum(genera)) == expected
    for edge in range(len(rho)):
        if edge // 2 == rho[edge] // 2:
            continue
        # Contract one edge between distinct binary routing sites to obtain
        # a ternary site. Each old return simply skips that edge.
        remaining = [i for i in range(len(rho)) if i != edge]
        assert sphere([first_return(row, remaining) for row in returns]) == passes
        break


def main():
    # Two monochrome triangles sharing a circle, plus an interleaved third loop.
    rho = closed_cycle_lists([[0, 6, 12, 5, 11, 13], [1, 2], [3, 4], [7, 8], [9, 10]])
    verify(rho, [0, 0, 0, 1, 1, 1, 2], (0, 0))
    # A tree of state components with a positive-genus red chart.
    verify(closed_cycle_lists([[0, 2, 1, 3]]), [0, 0], (0, 1))
    # All charts planar, with an independent incidence cycle.
    verify(closed_cycle_lists([[0, 5], [1, 2], [3, 4]]), [0, 1, 2], (1, 0))
    rng = Random(1347)
    for ports in (5, 9, 16):
        for _ in range(15):
            verify(rng.sample(range(2 * ports), 2 * ports),
                   [rng.randrange(3) for _ in range(ports)])
    # The minimal non-tree local chart still realizes an actual sphere.
    local = [list(range(4)), [1, 0, 3, 2], [2, 3, 0, 1]]
    assert sphere(local)
    costs = [sum(4 - len(components(after(row, inverse(pivot)))) for row in local)
             for pivot in permutations(range(4))]
    assert min(costs) == 4
    print("Verified the planar-tree construction, both independent defects, ternary contractions and the four-port exception.")


if __name__ == "__main__":
    main()
