"""Verify the port-copy presentations on plane and previously copied donors."""

from itertools import combinations

from verify_three_strand_comparison_hubs import cycles, filled_betti, inverse, multiply


class Components:
    def __init__(self, n):
        self.parent = list(range(n))

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def join(self, x, y):
        self.parent[self.find(x)] = self.find(y)

    def count(self):
        return len({self.find(x) for x in range(len(self.parent))})


def orbits(*perms):
    dsu = Components(len(perms[0]))
    for p in perms:
        for x, y in enumerate(p):
            dsu.join(x, y)
    return dsu


def induced(p, marks):
    positions = {x: j for j, x in enumerate(marks)}
    ret = []
    for x in marks:
        y = p[x]
        while y not in positions:
            y = p[y]
        ret.append(positions[y])
    return ret


def cut_and_check(rows, marks):
    a, b, c = rows
    n, s = len(c), len(marks)
    f = induced(multiply(inverse(a), c), marks)
    j = induced(multiply(inverse(b), c), marks)
    h = induced(c, marks)
    z = orbits(f, j, h).count()
    end_graph = Components(2 * s)
    for p in (f, j, h):
        for v, w in enumerate(p):
            end_graph.join(v + s, w)
    old = orbits(a, b)
    for v, w in enumerate(c):
        if v not in marks:
            old.join(v, w)
    assert end_graph.count() - old.count() == z - 1

    planar_boundary = s + 2 * end_graph.count() == sum(
        len(cycles(multiply(inverse(p), q))) for p, q in ((h, f), (h, j), (f, j))
    )
    if planar_boundary:
        joint = orbits(f, j, h)
        for root in {joint.find(i) for i in range(s)}:
            points = [i for i in range(s) if joint.find(i) == root]
            assert filled_betti([induced(p, points) for p in (h, f, j)]) == 0

    new_a = a + [n + x for x in f]
    new_b = b + [n + x for x in j]
    new_c = c + list(range(n, n + s))
    for v, site in enumerate(marks):
        new_c[n + v], new_c[site] = new_c[site], new_c[n + v]
    graph = [new_a, new_b, new_c]
    assert filled_betti(graph) == 0
    assert induced(new_c, list(range(n))) == c
    old_clock = multiply(multiply(b, a), c)
    new_clock = multiply(multiply(new_b, new_a), new_c)
    assert induced(new_clock, marks) == multiply(induced(old_clock, marks), multiply(j, f))

    if orbits(f, j).count() == 1:
        components = orbits(multiply(inverse(new_a), new_c), multiply(inverse(new_b), new_c))
        faces = orbits(multiply(j, inverse(f)))
        for v, site in enumerate(marks):
            is_nonbridge = faces.find(v) != faces.find(f[v])
            assert (components.find(site) != components.find(n + v)) == is_nonbridge
    return graph


if __name__ == "__main__":
    k = 7
    ident = list(range(k))
    clock = ident[1:] + [0]
    fan = [1, 0, 3, 2, 5, 6, 4]
    donors = [
        [ident, ident, clock],
        [clock, clock, clock],
        [fan, ident, clock],
        [clock, fan, clock],
        cut_and_check([fan, ident, clock], [0, 1, 2, 4]),
    ]
    cases = 0
    for rows in donors:
        assert filled_betti(rows) == 0
        n = len(rows[0])
        for length in (1, 2, 3, min(n, 5)):
            for marks in combinations(range(n), length):
                cut_and_check(rows, list(marks))
                cases += 1
    print(f"Verified port equations, pierced components, face separation and transversal on {cases} marked donors.")
