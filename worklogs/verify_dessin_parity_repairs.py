"""Check selective parallel doubling and opposite-colour insertions.

PYTHONPATH=/tmp/tetra-regina-runtime python3 -B worklogs/verify_dessin_parity_repairs.py
"""

from itertools import permutations, product

from verify_alternating_johansson_pairs import compose, cycles, inverse, transitive
from verify_edge_orbit_sphere_registration import triangulation
from verify_telescopic_sphere_subgroups import normalize_curve, return_curves


def rows_from_cycles(circles, n):
    row = [None] * n
    for c in circles:
        for a, b in zip(c, c[1:] + c[:1]):
            row[a] = b
    return tuple(row)


def double_edges(r, g, modes):
    """Modes 0,1,2 mean unchanged, positive bigon, negative bigon."""
    d = len(r)
    twin = {e: d + k for k, e in enumerate(i for i, mode in enumerate(modes) if mode)}
    out = []
    for white, perm in enumerate((r, g)):
        rows = []
        for old in cycles(perm):
            c = []
            for e in old:
                group = [e, twin[e]] if e in twin else [e]
                if white and modes[e] == 1:
                    group.reverse()
                c.extend(group)
            rows.append(c)
        out.append(rows_from_cycles(rows, d + len(twin)))
    return out[0], out[1], tuple(range(d)) + tuple(twin)


def facial_words(r, g, sign, retained, project):
    """Trace actual sheet edges of the restricted ribbon and project to old edges."""

    def restrict(perm):
        out = {}
        for circle in cycles(perm):
            c = [e for e in circle if e in retained]
            out.update(zip(c, c[1:] + c[:1]))
        return out

    a, b = restrict(r), restrict(g if sign == 1 else inverse(g))
    left, words = set(retained), []
    while left:
        x, word = min(left), []
        while x in left:
            left.remove(x)
            y = a[x]
            x = b[y]
            for z in (1 + project[y], -(1 + project[x])):
                if word and word[-1] == -z:
                    word.pop()
                else:
                    word.append(z)
        while len(word) > 1 and word[0] == -word[-1]:
            word = word[1:-1]
        if word:
            words.append(normalize_curve(word))
    return sorted(words)


def native_sphere(r, g):
    sides, queue = {0: 0}, [0]
    for x in queue:
        for y in (r[x], g[x]):
            if y not in sides:
                sides[y] = 1 - sides[x]
                queue.append(y)
            assert sides[y] != sides[x]
    assert len(sides) == len(r)
    black = sorted(x for x in sides if sides[x] == 0)
    white = {x: i for i, x in enumerate(sorted(set(sides) - set(black)))}
    rows = [tuple(white[p[x]] for x in black) for p in (r, inverse(r), g, inverse(g))]
    return triangulation(rows).isSphere()


def insert_single(r, g, x, y):
    n = len(r)
    a, b = list(r) + [r[x]], list(g) + [g[y]]
    a[x] = b[y] = n
    return tuple(a), tuple(b)


def sign_double(r, g):
    return tuple(
        tuple(2 * p[x] + 1 - s for x in range(len(p)) for s in (0, 1)) for p in (r, g)
    )


def coupled_odd_socket():
    r = rows_from_cycles([[0, 1, 2], [3, 4]], 5)
    g = rows_from_cycles([[0, 3, 4], [1, 2]], 5)
    assert native_sphere(*sign_double(r, g))
    a, b = list(r) + [6, r[3]], list(g) + [g[1], 5]
    a[3], b[1] = 5, 6
    assert cycles(a) == [(0, 1, 2), (3, 5, 6, 4)]
    assert cycles(b) == [(0, 3, 4), (1, 6, 5, 2)]
    assert native_sphere(*sign_double(a, b))
    same_visits = []
    for q in (b, inverse(b)):
        c = next(c for c in cycles(compose(q, a)) if 0 in c)
        same_visits.append(inverse(a)[0] in c)
    assert same_visits == [False, True]

    rows = (a, inverse(a), b, inverse(b))
    graph = {
        2 * x + s: tuple(
            2 * p[x] + 1 - s for p in (rows if s == 0 else map(inverse, rows))
        )
        for x in range(len(a))
        for s in (0, 1)
    }
    components = []
    remaining = set(graph) - {0, 1}
    while remaining:
        start = min(remaining)
        remaining.remove(start)
        queue = [start]
        for x in queue:
            for y in graph[x]:
                if y in remaining:
                    remaining.remove(y)
                    queue.append(y)
        ports = tuple(c for c, y in enumerate(graph[0]) if y in queue)
        assert ports == tuple(c for c, y in enumerate(graph[1]) if y in queue)
        components.append((len(queue), ports))
    assert sorted(components) == [(6, (0, 3)), (6, (1, 2))]
    return sorted(components)


def check(d):
    identity = tuple(range(d))
    perm = list(permutations(identity))
    doubles = singles = 0
    for r, g in product(perm, repeat=2):
        if not transitive(r, g):
            continue
        for modes in product(range(3), repeat=d):
            a, b, projection = double_edges(r, g, modes)
            for sign, deleted in ((1, 2), (-1, 1)):
                expected = {e for e in identity if modes[e] != deleted}
                assert facial_words(
                    a, b, sign, range(len(a)), projection
                ) == facial_words(r, g, sign, expected, identity)
            doubles += 1
        face = []
        for p in (g, inverse(g)):
            face.append({x: i for i, c in enumerate(cycles(compose(p, r))) for x in c})
        for x, y in product(identity, repeat=2):
            # r-gap x and g-gap y. In the negative ribbon the same g-gap
            # is traversed from g[y] in the reverse rotation.
            same = [
                face[0][x] == face[0][inverse(r)[y]],
                face[1][x] == face[1][inverse(r)[g[y]]],
            ]
            a, b = insert_single(r, g, x, y)
            for j, p in enumerate((b, inverse(b))):
                assert len(cycles(compose(p, a))) == len(set(face[j].values())) + (
                    1 if same[j] else -1
                )
            singles += all(same)
    return doubles, singles


def projective_grid(q):
    r, g = [], []
    for j in range(q):
        for i in range(q):
            h = i + (1 if j % 2 == 0 else -1)
            v = j + (1 if i % 2 == 0 else -1)
            r.append((j if 0 <= h < q else q - 1 - j) * q + h % q)
            g.append((v % q) * q + (i if 0 <= v < q else q - 1 - i))
    pure = len(cycles(r)) + len(cycles(g))
    positive = len(cycles(compose(g, r)))
    mixed = return_curves(r, g)[pure:]
    assert len(mixed) - q * q == 1
    assert all(sum(len(c) % 2 for c in cycles(p)) == 1 for p in (r, g))
    owners = [
        {abs(e): j for j, w in enumerate(faces) for e in w}
        for faces in (mixed[:positive], mixed[positive:])
    ]
    labels = {(owners[0][e], owners[1][e]) for e in owners[0]}
    assert len(labels) == 2 * q * q
    assert native_sphere(*sign_double(r, g))


if __name__ == "__main__":
    for d in range(1, 5):
        print("degree", d, "doublings and compatible single insertions", check(d))
    core = (1, 2, 3, 0)
    # Three pendant edges, two branching at the same new white vertex.
    r = rows_from_cycles([[0, 4, 1, 2, 3], [5], [6]], 7)
    g = rows_from_cycles([[0, 1, 2, 3], [4, 5, 6]], 7)
    assert native_sphere(core, core)
    for assignments in product((1, 2), repeat=3):
        a, b, _ = double_edges(r, g, (0,) * 4 + assignments)
        assert native_sphere(a, b)
    print("all eight double-edge assignments on the attached tree give native spheres")
    for q in (3, 5):
        projective_grid(q)
        print(
            "projective grid",
            q,
            "has singleton corner cells and a native sphere double",
        )
    print("coupled odd donor component sizes and colour ports", coupled_odd_socket())
