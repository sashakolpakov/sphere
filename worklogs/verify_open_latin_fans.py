"""Check the triangles, rotations and nonabelian elimination for open Latin fans."""

from collections import Counter, defaultdict
from random import Random


def latin(p, rng):
    rows, cols, letters = (rng.sample(range(p), p) for _ in range(3))
    return [[letters[(x + y) % p] for y in cols] for x in rows]


def build(d):
    p, s = len(d), len(d[0])
    I, X, V = range(p), range(s), range(2 * s)
    pi = [list(V)]
    for i in I:
        assert sorted(d[i]) == list(X)
        rho = [s + y for y in d[i]] + [d[i].index((y - 1) % s) for y in X]
        v, seen = 0, []
        for _ in V:
            seen.append(v)
            v = rho[v]
        assert v == 0 and sorted(seen) == list(V)
        pi.append([rho[v] for v in pi[-1]])

    edges, faces, rotation = {}, {}, {}

    def edge(u, v, *name):
        assert name not in edges
        edges[name] = (u, v)

    def face(a, b, c, *name):
        # Each signed edge uses its given direction or its inverse.
        assert name not in faces
        faces[name] = (a, b, c)

    for i in I:
        for z in "ad":
            edge(("h", i), (z, i), z, i)
            for v in V:
                edge((z, i), ("v", v), z + "v", i, v)
                face((1, z, i), (1, z + "v", i, v), (-1, "hv", i, v), z + "0", i, v)
            for j in V:
                edge(("b", j), (z, i), "b" + z, i, j)
                face((1, "bh", i, j), (1, z, i), (-1, "b" + z, i, j), z + "1", i, j)
                k = i + int(z == "d")
                face(
                    (1, "b" + z, i, j),
                    (1, z + "v", i, pi[k][j]),
                    (-1, "bv", k, j),
                    z + "2",
                    i,
                    j,
                )
        for j in V:
            edge(("b", j), ("h", i), "bh", i, j)
        for v in V:
            edge(("h", i), ("v", v), "hv", i, v)
    for k, row in enumerate(pi):
        for j in V:
            edge(("b", j), ("v", row[j]), "bv", k, j)
    for x in X:
        for i in I:
            y = d[i][x]
            t = (y + 1) % s
            for w, z in [(y, "a"), (t, "d")]:
                edge(("v", x), ("v", s + w), "u", i, x, w)
                face(
                    (1, z + "v", i, x),
                    (1, "u", i, x, w),
                    (-1, z + "v", i, s + w),
                    "t",
                    i,
                    x,
                    w,
                )
            face((1, "u", i, x, y), (1, "g", y), (-1, "u", i, x, t), "r", i, x, y)
    for y in X:
        edge(("v", s + y), ("v", s + (y + 1) % s), "g", y)

    uses = defaultdict(list)
    for f, word in faces.items():
        for _, *key in word:
            uses[tuple(key)].append(f)
    rotation.update({e: v for e, v in uses.items() if len(v) <= 2})
    for i in I:
        ring = []
        v = 0
        for _ in V:
            j = pi[i].index(v)
            ring.extend([("0", v), ("1", j)])
            v = pi[i + 1][j]
        for z in "ad":
            rotation[z, i] = [(z + w, i, j) for w, j in ring][:: 1 if z == "a" else -1]
            for v in V:
                e = z + "v", i, v
                (extra,) = [f for f in uses[e] if f[0] == "t"]
                k = i + int(z == "d")
                rotation[e] = [(z + "0", i, v), (z + "2", i, pi[k].index(v)), extra]
    for y in X:
        rotation["g", y] = [("r", i, d[i].index(y), y) for i in I]
    assert edges.keys() == rotation.keys() == uses.keys()
    assert all(Counter(uses[e]) == Counter(w) for e, w in rotation.items())
    assert len(edges) == 16 * p * s + 2 * p + 3 * s and len(faces) == 15 * p * s

    # Read the input permutations even when L to R edges repeat.
    recovered = {}
    for word in faces.values():
        a, b, c = [tuple(x[1:]) for x in word]
        if a[0] == "av" and b[0] == "u":
            _, i, x = a
            _, v = edges[b]
            assert c == ("av", i, v[1])
            recovered[i, x] = v[1] - s
    assert all(recovered[i, x] == d[i][x] for i in I for x in X)
    return edges, faces, rotation


def check_rotations(p, s, edges, faces, rotation):
    R, J = defaultdict(dict), defaultdict(dict)
    for e, (u, v) in edges.items():
        order = rotation[e]
        for i, f in enumerate(order):
            R[u][e, f] = e, order[(i + 1) % len(order)]
            R[v][e, f] = e, order[i - 1]
    for f, word in faces.items():
        trip = [(tuple(z[1:]), edges[tuple(z[1:])][:: z[0]]) for z in word]
        for i, (e, (v, _)) in enumerate(trip):
            b, (_, w) = trip[i - 1]
            assert v == w
            J[v][e, f] = b, f
            J[v][b, f] = e, f
    assert len(R) == 3 * p + 4 * s
    for v, r in R.items():
        j = J[v]
        assert r.keys() == j.keys()
        seed = next(iter(r))
        reached = {seed}
        queue = [seed]
        for x in queue:
            for y in (r[x], j[x]):
                if y not in reached:
                    reached.add(y)
                    queue.append(y)
        assert reached == r.keys()
        done = set()
        count = 0
        for x in r:
            if x not in done:
                count += 1
                while x not in done:
                    done.add(x)
                    x = r[j[x]]
        nv = len({e for e, _ in r})
        assert nv - len(r) // 2 + count == 2
        if v[0] == "v":
            assert count == (p + 1 if v[1] < s else 2 * p - 1)


def inverse(w):
    return tuple(-x for x in w[::-1])


def reduce_word(w):
    stack = []
    for x in w:
        if stack and stack[-1] == -x:
            stack.pop()
        else:
            stack.append(x)
    return tuple(stack)


def check_group(p, s, edges, faces):
    # Pin precisely the claimed tree and leave only the proposed free
    # letters unspecified. All other edge words are deduced from triangles.
    pinned = {
        e
        for e in edges
        if e[0] in ("a", "d")
        or (e[0] == "hv" and (e[1] == 0 or e[2] == s))
        or (e[0] == "bv" and e[1] == 0)
    }
    assert len(pinned) == 3 * p + 4 * s - 1
    seen = {("h", 0)}
    while True:
        nxt = seen | {
            v for e in pinned if seen.intersection(edges[e]) for v in edges[e]
        }
        if nxt == seen:
            break
        seen = nxt
    assert len(seen) == 3 * p + 4 * s
    labels = dict.fromkeys(pinned, ())
    free = [e for e in edges if e[0] == "hv" and e[1] > 0 and e[2] < s]
    assert len(free) == s * (p - 1)
    labels.update({e: (i + 1,) for i, e in enumerate(free)})
    # The first scan in the natural order need not be the elimination
    # order. Revisit only triangles incident to newly identified edges.
    incidents = defaultdict(list)
    for f, word in faces.items():
        for z in word:
            incidents[tuple(z[1:])].append(f)
    queue = list(faces)
    for f in queue:
        row = faces[f]
        missing = [
            (i, z[0], tuple(z[1:]))
            for i, z in enumerate(row)
            if tuple(z[1:]) not in labels
        ]
        if len(missing) > 1:
            continue
        if missing:
            pos, sign, e = missing[0]
            row = row[pos + 1 :] + row[:pos]
        product = reduce_word(
            x
            for z in row
            for x in (
                labels[tuple(z[1:])] if z[0] == 1 else inverse(labels[tuple(z[1:])])
            )
        )
        if missing:
            labels[e] = inverse(product) if sign == 1 else product
            queue.extend(incidents[e])
        else:
            assert not product
    assert labels.keys() == edges.keys()
    assert all(
        not value
        for e, value in labels.items()
        if e[0] == "g" or (e[0] == "hv" and e[2] >= s)
    )


def main():
    rng = Random(904035)
    count = 0
    for p, s in [(2, 4), (3, 6), (5, 10), (7, 14), (13, 26), (3, 28), (2, 80), (5, 40)]:
        tables = [latin(s // 2, rng), latin(s // 2, rng)]
        disjoint = [
            [2 * tables[x % 2][x // 2][i] + x % 2 for x in range(s)] for i in range(p)
        ]
        for d in [
            disjoint,
            [list(range(s))] * p,
            [rng.sample(range(s), s) for _ in range(p)],
        ]:
            edges, faces, rotation = build(d)
            check_rotations(p, s, edges, faces, rotation)
            check_group(p, s, edges, faces)
            count += 1
    print(
        f"{count} systems checked. All charts connected and plane. Rank s(p-1) by free reduction."
    )


if __name__ == "__main__":
    main()
