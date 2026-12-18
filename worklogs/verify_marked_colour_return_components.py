"""Compare marked first returns with the components of direct four-colour cuts."""

from itertools import combinations

from verify_double_colour_black_splices import (
    components as cut_components, cross_polytope, triangulation,
)
from verify_schreier_cross_welds import grow
from verify_tetrahedral_face_pairs_in_two_planar_maps import (
    after, components, inverse,
)


def first_return(row, marks):
    name = {x: i for i, x in enumerate(marks)}
    result = []
    for x in marks:
        y = row[x]
        while y not in name:
            y = row[y]
        result.append(name[y])
    return result


def count(row):
    return len(components(row))


def check(rows, marked_colour, marks):
    q = len(marks)
    red = rows[marked_colour]
    returns = [first_return(after(inverse(row), red), marks)
               for c, row in enumerate(rows) if c != marked_colour]
    parts = cut_components(rows, removed_edges=[(marked_colour, x) for x in marks])
    name = {x: i for i, part in enumerate(parts) for x in part}
    tails = [name[x] for x in marks]
    heads = [name[len(red) + red[x]] for x in marks]
    assert set(tails) == set(range(len(parts)))
    for row in returns:
        assert heads == [tails[row[i]] for i in range(q)]
    orbits = components(*returns)
    for a, b in combinations(returns, 2):
        relative = after(b, inverse(a))
        assert count(a) + count(b) + count(relative) == q + 2 * len(components(a, b))
    flags = set()
    for j in range(3):
        f, g, h = returns[j:] + returns[:j]
        gf, hf = after(g, inverse(f)), after(h, inverse(f))
        minimal = components(gf, hf)
        assert all(len({tails[i] for i in cell}) == 1 for cell in minimal)
        assert len(minimal) - len(parts) == len(orbits) - 1
        for orbit in orbits:
            cells = [cell for cell in minimal if cell <= orbit]
            assert len({tails[next(iter(cell))] for cell in cells}) == len(cells)
        d = q - count(hf)
        assert count(gf) - len(minimal) <= d
        if count(f) == 1:
            assert d == count(h) - 1
            if d > 0 and count(gf) > len(parts):
                flags.add("unequal returns joining complementary classes")
        if len(orbits) > 1:
            flags.add("identifications between distinct return orbits")
        clock_inv = [(i - 1) % q for i in range(q)]
        dist = q - count(after(f, clock_inv))
        deficiency = q + 1 - count(g) - count(after(g, clock_inv))
        assert deficiency % 2 == 0 and 0 <= deficiency <= 2 * dist
        if deficiency:
            flags.add("positive genus relative to numerical clock")
    return flags


def arm_fixture():
    arms = ((0, 1, 2), (0, 3, 4), (0, 5, 6))
    rows = [list(range(7)) for _ in range(3)]
    for row, cycle in zip(rows, arms):
        for a, b in zip(cycle, cycle[1:] + cycle[:1]):
            row[a] = b
    return rows + [list(range(1, 7)) + [0]]


def check_sharpness():
    # Use independent, interlacing noncrossing blocks on the six-site clock.
    f = [1, 2, 3, 4, 5, 0]
    identity = list(range(6))
    examples = [identity, f, [2, 1, 4, 3, 0, 5], [0, 3, 2, 5, 4, 1]]
    for g in examples:
        for h in examples:
            rows = [inverse(f), inverse(g), inverse(h), identity]
            assert triangulation(rows).isSphere()
            check(rows, 3, identity)


def main():
    check_sharpness()
    melon = [[0] for _ in range(4)]
    for colour, source in ((3, 0), (3, 1), (1, 2), (0, 0), (2, 1), (3, 4)):
        grow(melon, [source if c == colour else None for c in range(4)])
    observed = set()
    cases = 0
    for rows in (cross_polytope(), melon, arm_fixture()):
        assert triangulation(rows).isSphere()
        n = len(rows[0])
        for c in range(4):
            for q in range(2, n + 1):
                for marks in combinations(range(n), q):
                    observed.update(check(rows, c, marks))
                    cases += 1
    assert len(observed) == 3, sorted(observed)
    print(f"Checked {cases} marked projections on three native sphere actions.")
    for feature in sorted(observed):
        print(feature)


if __name__ == "__main__":
    main()
