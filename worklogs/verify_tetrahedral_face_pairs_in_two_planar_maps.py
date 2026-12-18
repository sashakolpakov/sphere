"""Trace both sides of each subdivided tetrahedron edge in the two-map section."""

from verify_two_block_cubic_six_words import filled_group


def inverse(p):
    q = [0] * len(p)
    for i, j in enumerate(p):
        q[j] = i
    return q


def after(p, q):
    return [p[j] for j in q]


def components(*rows):
    pending = set(range(len(rows[0])))
    result = []
    while pending:
        todo = [next(iter(pending))]
        reached = set(todo)
        while todo:
            i = todo.pop()
            for row in rows:
                j = row[i]
                if j not in reached:
                    todo.append(j)
                    reached.add(j)
        result.append(reached)
        pending -= reached
    return result


def encode(rows):
    n = len(rows[0])
    faces = [list(range(n)), *rows]
    neighbours = [
        [n + match[t] for t in range(n)] + inverse(match)
        for match in faces
    ]
    edges = [(t, v, u) for t in range(2*n) for v in range(4) for u in range(4) if v != u]
    index = {e: i for i, e in enumerate(edges)}
    y, s, x, other = ([-1]*len(edges) for _ in range(4))
    for t in range(2*n):
        for f in range(4):
            vertices = [v for v in range(4) if v != f]
            if (f % 2) ^ (t >= n):
                vertices.reverse()
            boundary = []
            for i, v in enumerate(vertices):
                u = vertices[(i + 1) % 3]
                boundary.extend([(t, v, u), (t, u, v)])
            if t >= n:
                boundary = boundary[1:] + boundary[:1]
            for i in range(0, 6, 2):
                a, b = boundary[i:i+2]
                first, second = index[a], index[b]
                s[first] = second
                y[second] = index[boundary[(i + 2) % 6]]
                neighbour = neighbours[f][t]
                x[first] = index[(neighbour, a[1], a[2])]
                other[second] = index[(neighbour, b[1], b[2])]
    assert all(sorted(p) == list(range(len(edges))) for p in (s, y, x, other))
    d = after(y, s)
    r = after(s, after(x, after(d, inverse(s))))
    assert r == other
    assert inverse(x) == x and inverse(r) == r
    assert not any(i == x[i] or i == r[i] for i in range(len(edges)))
    assert after(x, after(inverse(s), r)) == y
    assert sorted(map(len, components(y, s))) == [12] * (2*n)
    for component in components(x, r):
        assert len({edges[i][1:] for i in component}) == 1
    return x, y, after(x, r)


def check(rows, abelian):
    source = filled_group(dict(zip("abc", rows)), ["a", "b", "c", "bA", "cA", "cB"])
    x, y, z = encode(rows)
    target = filled_group(
        {"x": x, "y": y, "z": z},
        ["x", "y", "z", "zX", "zY", "YzXyx"],
    )
    for group in (source, target):
        assert str(group.abelianisation()) == abelian
        group.simplify()
    assert (source.countGenerators() == 0) == (target.countGenerators() == 0)
    if abelian == "0":
        assert source.countGenerators() == 0


if __name__ == "__main__":
    check([(0,), (0,), (0,)], "0")
    check([(1, 0), (0, 1), (1, 0)], "0")
    check([(1, 2, 0), (2, 0, 1), (2, 1, 0)], "Z")
    print("Matched all face turns and filled groups on 24-, 48- and 72-dart tables.")
