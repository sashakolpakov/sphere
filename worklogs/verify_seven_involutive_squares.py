"""Check the seven widths and recover actual face-pairing inputs. Requires Regina."""

from itertools import combinations

from verify_flag_origami_realization import decode_triangulation, flag_matchings
from verify_johansson_cube_fillings import regina
from verify_two_stem_rotation_transfers import circuits, inverse


def build(matchings):
    n = len(matchings[0])
    back = [inverse(m) for m in matchings]
    def black(change):
        return [4 * i + change[j] for i in range(n) for j in range(4)]
    def white(change):
        return [
            4 * back[change[j]][matchings[j][i]] + change[j]
            for i in range(n) for j in range(4)
        ]
    first = (2, 3, 0, 1)
    second = (3, 2, 1, 0)
    return black(first), black(second), white(first), white(second)


def recover(a, b, c, d):
    n = len(a)
    colours = {0: 0}
    queue = [0]
    for site in queue:
        for perm, exchange in ((a, 2), (b, 3), (c, 2), (d, 3)):
            new = perm[site]
            colour = colours[site] ^ exchange
            if new in colours:
                assert colours[new] == colour
            else:
                colours[new] = colour
                queue.append(new)
    assert len(queue) == n
    def orbit_names(p, q):
        names = {}
        for i in range(n):
            if i not in names:
                name = len(names) // 4
                for j in [i, p[i], q[i], p[q[i]]]:
                    assert j not in names
                    names[j] = name
        return names
    left = orbit_names(a,b)
    right = orbit_names(c,d)
    maps = [[None] * (n // 4) for _ in range(4)]
    for i, colour in colours.items():
        maps[colour][left[i]] = right[i]
    ref = inverse(maps[0])
    return tuple(tuple(ref[j] for j in m) for m in maps[1:])


def check(tri):
    old = flag_matchings(tri)
    n = len(old[0])
    a,b,c,d = build([list(range(n)), *old])
    identity = list(range(4 * n))
    grid = [[identity]*3, [identity,a,b], [identity,c,d]]
    back = [[inverse(t) for t in row] for row in grid]
    for i,k in combinations(range(3),2):
        for j,l in combinations(range(3),2):
            action = [back[i][l][grid[k][l][back[k][j][grid[i][j][x]]]] for x in identity]
            lengths = [len(cycle) for cycle in circuits(action)]
            key = i,k,j,l
            if key == (1,2,0,2):
                assert sum(t for t in lengths if t == 2) == 2 * n
                assert sum(t for t in lengths if t == 3) == 2 * n
            elif key == (1,2,1,2):
                assert sum(t for t in lengths if t == 3) >= 2 * n
            else:
                assert set(lengths) == {2}
    assert decode_triangulation(recover(a,b,c,d)).isoSig() == tri.isoSig()
    print(tri.size(), "tetrahedra;", 4*n, "edge sites; seven involutions and inverse verified")


if __name__ == "__main__":
    for item in (regina.Example3.threeSphere(), regina.Example3.lens(5, 2),
                 regina.Example3.sphereBundle(), regina.Example3.threeTorus()):
        check(item)
