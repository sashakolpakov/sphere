"""Read the periods on the individual commutator circuits of the 288-sheet parent."""

from collections import Counter

from verify_cubic_rectangle_subgroups import native
from verify_flag_origami_realization import flag_matchings
from verify_johansson_cube_fillings import regina
from verify_seven_involutive_squares import build
from verify_two_stem_rotation_transfers import circuits, compose, inverse


def lift(old):
    n = len(old[0])
    back = [inverse(row) for row in old]
    matchings = [[] for _ in range(4)]
    for cell in range(8):
        alpha, beta, epsilon = (cell >> bit & 1 for bit in range(3))
        role = 2 * beta if epsilon == 0 else 1 + 2 * alpha
        change = (old if cell.bit_count() % 2 == 0 else back)[role]
        for i in range(n):
            for bit in range(3):
                matchings[bit].append((cell ^ (1 << bit)) * n + i)
            matchings[3].append(cell * n + change[i])
    a, b, c, d = build(matchings)
    identity = list(range(32 * n))
    return native([[identity] * 3, [identity, a, b], [identity, c, d]])


def commutator(p, q):
    return compose(p, compose(q, compose(inverse(p), inverse(q))))


def profile(old, parent, roots):
    n = len(old[0])
    p, q = lift(old)
    def project(i):
        grid, edge = divmod(i, 32 * n)
        address, colour = divmod(edge, 4)
        return 32 * grid + 4 * (address // n) + colour
    for child, base in zip((p, q), parent):
        assert all(project(child[i]) == base[project(i)] for i in range(len(child)))
    w = commutator(p, q)
    orbit_lengths = {i: Counter() for i in roots}
    for cycle in circuits(w):
        a, b = project(cycle[0]), project(cycle[1])
        assert a != b and len(cycle) % 2 == 0
        orbit_lengths[min(a, b)][len(cycle) // 2] += 1
    assert all(sum(t * count for t, count in row.items()) == n
               for row in orbit_lengths.values())
    return orbit_lengths


def main():
    parent = lift([[0]] * 4)
    base_cycles = list(circuits(commutator(*parent)))
    assert len(base_cycles) == 144 and all(len(c) == 2 for c in base_cycles)
    roots = [min(cycle) for cycle in base_cycles]
    roles = {i: [] for i in roots}
    for j in range(4):
        old = [(0, 1)] * 4
        old[j] = (1, 0)
        for i, counts in profile(old, parent, roots).items():
            if counts == {2: 1}:
                roles[i].append(j)
            else:
                assert counts == {1: 2}
    assert Counter(map(tuple, roles.values())) == {
        (): 128, (0, 2): 4, (1, 3): 4, (0, 3): 2,
        (0, 1): 2, (1, 2): 2, (2, 3): 2}
    for tri in (regina.Example3.threeSphere(), regina.Example3.lens(5, 2),
                regina.Example3.sphereBundle(), regina.Example3.threeTorus()):
        n = 12 * tri.size()
        old = [tuple(range(n)), *flag_matchings(tri)]
        a = compose(inverse(old[1]), old[2])
        b = compose(inverse(old[1]), old[3])
        t = compose(inverse(a), b)
        h = old[2]
        assert tuple(compose(h, compose(t, h))) == tuple(inverse(t))
        turns = list(circuits(t))
        assert len(turns) == 2 * tri.countEdges()
        assert all(h[cycle[0]] not in cycle for cycle in turns)
        remaining = set(range(n))
        components = 0
        while remaining:
            orbit = [remaining.pop()]
            for i in orbit:
                for row in (a, b):
                    if row[i] in remaining:
                        remaining.remove(row[i])
                        orbit.append(row[i])
            sheets = set(orbit)
            face_count = sum(cycle[0] in sheets for cycle in turns)
            assert len(orbit) // 3 + len(orbit) // 2 + face_count == len(orbit) + 2
            components += 1
        assert components == tri.countVertices()
        edges = Counter(edge.degree() for edge in tri.edges())
        physical = {degree: 2 * count for degree, count in edges.items()}
        for i, counts in profile(old, parent, roots).items():
            pair = tuple(roles[i])
            if not pair:
                expected = {1: n}
            elif pair in ((0, 2), (0, 3), (1, 3)):
                expected = {2: n // 2}
            elif pair in ((0, 1), (1, 2)):
                expected = {3: n // 3}
            else:
                assert pair == (2, 3)
                expected = physical
            assert counts == expected
    print("144 parent circuits tracked individually; fixed roles and both edge profiles agree.")


if __name__ == "__main__":
    main()
