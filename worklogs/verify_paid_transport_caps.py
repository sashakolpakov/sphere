"""Verify the product cap by reading every packet return and boundary path."""

from collections import Counter, defaultdict
from itertools import combinations
from random import Random


def inverse(word):
    return tuple((a, -s) for a, s in reversed(word))


def cyclic(word):
    w = tuple(word)
    return min(v[i:] + v[:i] for v in (w, inverse(w)) for i in range(len(v)))


def cells(vertices, size):
    return combinations(sorted(vertices), size)


def disk(q, rng):
    triangles = {(0, 1, 2)}
    for u in range(3, 3 + q):
        tri = rng.choice(sorted(triangles))
        triangles.remove(tri)
        triangles.update((*e, u) for e in cells(tri, 2))
    return sorted(triangles)


def test_cap(q, rng):
    triangles = disk(q, rng)
    walls = defaultdict(list)
    packet = {}
    faces = defaultdict(list)
    for t, tri in enumerate(triangles):
        for e in cells(tri, 2):
            walls[e].append(t)
        for i in range(3):
            for j in range(3):
                p = t, i, j
                vertices = [(a, i) for a in tri[: j + 1]] + [
                    (a, (i + 1) % 3) for a in tri[j:]
                ]
                packet[p] = tuple(sorted(vertices))
                for f in cells(vertices, 3):
                    faces[f].append(p)
    assert len(packet) == 9 * (2 * q + 1)
    assert len(set(packet.values())) == len(packet)
    assert len([e for e in walls if len(walls[e]) == 2]) == 3 * q

    # Read the path or cycle of packets about every edge. A wall letter
    # initially remembers its triangle port so the diagonal comparison can
    # be checked before identifying the two copies.
    graph = defaultdict(lambda: defaultdict(list))
    port = {}
    links = Counter()
    for f, inc in faces.items():
        a = inc[0]
        t, i, j = a
        if len(inc) == 1:
            b = ("port", f)
            port[b] = f
            letter = None
            sign = 0
        else:
            assert len(inc) == 2
            b = inc[1]
            u, k, h = b
            if (t, i) == (u, k):
                assert abs(j - h) == 1
                letter = None
                sign = 0
                links["pin"] += 1
            elif t == u:
                letter = ("v", t, i if k == (i + 1) % 3 else k)
                sign = 1 if k == (i + 1) % 3 else -1
                links["v"] += 1
            else:
                assert i == k and t < u
                wall = tuple(sorted(set(triangles[t]) & set(triangles[u])))
                assert walls[wall] == [t, u]
                letter = ("w", wall, i, f)
                sign = 1
                links["w"] += 1
        for e in cells(f, 2):
            graph[e][a].append((b, letter, sign))
            graph[e][b].append((a, letter, -sign))
    assert len(port) == 18
    assert links == {"pin": 6 * len(triangles), "v": 3 * len(triangles), "w": 18 * q}

    rings = {}
    boundary = {}
    for e, adj in graph.items():
        ends = sorted(x for x in adj if x in port)
        assert len(ends) in (0, 2)
        assert all(len(arcs) == (1 if p in port else 2) for p, arcs in adj.items())
        start = ends[0] if ends else min(adj)
        prev = None
        p = start
        word = []
        seen = set()
        while p not in seen:
            seen.add(p)
            if p != start and p in port:
                break
            dest, label, sign = next(l for l in adj[p] if l[0] != prev)
            if label:
                word.append((label, sign))
            prev, p = p, dest
        assert seen == set(adj)
        if ends:
            assert p == ends[1]
            boundary[e] = port[start], port[p], tuple(word)
        else:
            assert p == start
            rings[e] = tuple(word)

    def identify(word):
        return tuple((label[:3], sign) for label, sign in word)

    vertical = {}
    checked = Counter()
    for ((a, i), (b, j)), row in rings.items():
        if a == b:
            assert a >= 3 and (j - i) % 3 in (1, 2)
            k = i if j == (i + 1) % 3 else j
            assert all(x[0] == "w" and x[2] == k for x, s in row)
            assert {x[1] for x, s in row} == {e for e in walls if a in e}
            directed = [walls[x[1]][::s] for x, s in row]
            assert all(
                u[1] == v[0]
                for u, v in zip(directed, directed[1:] + directed[:1], strict=True)
            )
            form = cyclic([(x[1], s) for x, s in row])
            assert vertical.setdefault(a, form) == form
            checked["vertical"] += 1
        elif i == j:
            t, u = walls[a, b]
            old = (i - 1) % 3
            expected = [
                (("v", t, old), 1),
                (("w", (a, b), i), 1),
                (("v", u, old), -1),
                (("w", (a, b), old), -1),
            ]
            assert cyclic(identify(row)) == cyclic(expected)
            checked["horizontal"] += 1
        else:
            assert j == (i + 1) % 3
            (x, r), (y, s) = row
            assert x[:3] == y[:3] == ("w", (a, b), i) and x[3] != y[3] and r == -s
            checked["diagonal"] += 1
    assert checked == {"vertical": 3 * q, "horizontal": 9 * q, "diagonal": 9 * q}

    # Check the three types of exposed port paths before assigning
    # abelian labels. A boundary frame compares the resulting based words.
    for ((a, i), (b, j)), (f, g, row) in boundary.items():
        if a == b:
            assert a < 3
            assert all(x[0] == "w" and a in x[1] for x, s in row)
            assert {x[1] for x, s in row} == {
                e for e in walls if a in e and len(walls[e]) == 2
            }
        elif i == j:
            assert len(row) == 1 and row[0][0][0] == "v"
        else:
            assert not row
    assert len(boundary) == 27

    # Pin a wall tree. Use the complementary tree on the interior nodes and
    # one exterior node. Each empty leaf relation discards its edge, and the
    # path to the omitted face has one surviving word, up to inversion.
    tree = set()
    known = {0}
    for _ in range(len(triangles) - 1):
        e = next(
            e
            for e, pair in walls.items()
            if len(pair) == 2 and len(known.intersection(pair)) == 1
        )
        known.update(walls[e])
        tree.add(e)
    cotree = {e for e, pair in walls.items() if len(pair) == 2 and e not in tree}
    assert len(cotree) == q
    adjacency = defaultdict(list)
    for e in sorted(cotree):
        a, b = (max(2, u) for u in e)
        adjacency[a].append((b, e))
        adjacency[b].append((a, e))
    parent = {}
    todo = [2]
    for a in todo:
        for b, e in adjacency[a]:
            if b != 2 and b not in parent:
                parent[b] = (a, e)
                todo.append(b)
    assert len(parent) == q

    def frame(charge):
        adj = defaultdict(list)
        for e, (u, v, row) in sorted(boundary.items()):
            h = sum(s * charge.get(x[1], 0) for x, s in row if x[0] == "w")
            j = sum(s for x, s in row if x[0] == "v" and x[2] == 2)
            adj[u].append((v, h, j))
            adj[v].append((u, -h, -j))
        start = min(adj)
        todo = [start]
        loc = {start: (0, 0)}
        for u in todo:
            for v, h, j in adj[u]:
                if v not in loc:
                    loc[v] = loc[u][0] + h, loc[u][1] + j
                    todo.append(v)
        assert len(loc) == 18
        return tuple(
            (loc[u][0] + h - loc[v][0], loc[u][1] + j - loc[v][1])
            for u in sorted(adj)
            for v, h, j in adj[u]
        )

    full = frame({})
    assert {a for a, b in full} == {0} and {b for a, b in full} == {-1, 0, 1}
    punctured = None
    for omit in sorted(vertical):
        values = {}
        x = omit
        while x != 2:
            y, e = parent[x]
            row = dict(vertical[x])
            values[e] = row[e] * (
                int(x == omit)
                - sum(coeff * values.get(f, 0) for f, coeff in row.items())
            )
            assert abs(values[e]) == 1
            x = y
        assert all(
            sum(coeff * values.get(f, 0) for f, coeff in row) == int(x == omit)
            for x, row in vertical.items()
        )
        words = min(frame(values), frame({e: -v for e, v in values.items()}))
        assert any(abs(a * d - b * c) == 1 for (a, b), (c, d) in combinations(words, 2))
        if punctured is None:
            punctured = words
        assert words == punctured
    return full, punctured


def affine():
    # Exact a+b*lambda arithmetic with lambda^2=3*lambda-1.
    def add(x, y):
        return x[0] + y[0], x[1] + y[1]

    def mul(x, y):
        a, b = x
        c, d = y
        return a * c - b * d, a * d + b * c + 3 * b * d

    def product(*words):
        u, b = zero, one
        for v, c in words:
            u, b = add(u, mul(b, v)), mul(b, c)
        return u, b

    zero, one, lam, back = (0, 0), (1, 0), (0, 1), (3, -1)
    assert mul(lam, back) == one
    a, b = (zero, lam), (one, lam)
    A, B = (zero, back), ((-3, 1), back)
    assert product(a, A) == product(b, B) == (zero, one)
    assert product(b, A) == (one, one)
    assert product(a, B, A, b, a, B, a, b, A) == b
    # Normalizing the right coset turns traversal into z -> (z+v)/c.
    for u in (zero, one, lam, back):
        for v in (zero, one, lam, back):
            x, c = product((u, lam), (v, lam))
            assert c == mul(lam, lam)
            assert mul(x, mul(back, back)) == mul(add(mul(u, back), v), back)


def main():
    rng = Random(77083)
    reference = test_cap(1, rng)
    for q in (2, 4, 7, 13):
        assert test_cap(q, rng) == reference
    affine()
    print(
        "All packet returns and boundary labels agree for 1, 2, 4, 7 and 13 supports. Affine checks passed."
    )


if __name__ == "__main__":
    main()
