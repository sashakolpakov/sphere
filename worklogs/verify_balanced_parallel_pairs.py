"""Signed local contraction and recovery of all hidden dimer positions."""

from collections import Counter
from random import Random

from verify_nine_k33_returns import cyclic_word
from verify_square_zero_tree_returns import reduce_linear


def join(p, a, b):
    assert a != b and a not in p and b not in p
    p[a], p[b] = b, a


def tracks(edge, gate, starts=()):
    """Order each circuit by crossing a gate first."""
    assert set(edge) == set(gate)
    unseen = set(edge)
    result = []
    for start in (*starts, *sorted(edge)):
        if start not in unseen:
            continue
        row = []
        p = start
        while p in unseen:
            row.append(p)
            unseen.remove(p)
            unseen.remove(gate[p])
            p = edge[gate[p]]
        assert p == start
        result.append(row)
    return result


def short(edge, gate, remove):
    """The test graphs give each inserted dimer ports 0,1 internally and 2 outside."""
    cross = {a: b for u, v in remove for a, b in ((u, v), (v, u))}
    out, links = {}, {}
    graph_marks, gate_marks, positions, names = {}, {}, {}, {}
    for p in sorted(edge):
        if p[0] in cross:
            continue
        q = edge[p]
        cuts = []
        while q[0] in cross:
            i, j = q
            assert j == 2
            cuts.append(min(i, cross[i]))
            q = edge[cross[i], j]
        out[p], graph_marks[p] = q, cuts

        q = gate[p]
        cuts = []
        path = []
        while q[0] in cross:
            i, j = q
            u = min(i, cross[i])
            path.append(u)
            if j == 2:
                cuts.append(u)
            q = gate[cross[i], j]
        links[p], gate_marks[p] = q, cuts
        if p[0] < q[0] and p[1] == 0:
            for u in path:
                assert u not in positions
                positions[u] = len(positions)
                names[u] = (u, cross[u])
    assert len(positions) == len(remove)
    assert all(out[j] == i for i, j in out.items())
    assert all(links[j] == i for i, j in links.items())
    # The surviving gates each have three paths, all with the same vertex order.
    assert all(links[i, 0][0] == j for (i, _), (j, _) in links.items())

    def hide(port):
        v, a = port
        if v not in cross:
            return (None, v, a)
        u = min(v, cross[v])
        return (positions[u], int(v != u), a)

    anonymous = [(hide(p), hide(q)) for p, q in gate.items()]
    recovered = {}
    for row in tracks(out, links):
        stack, seen = [], set()
        contour = []
        for p in row:
            contour.extend((0, positions[u]) for u in gate_marks[p])
            contour.extend((1, u) for u in graph_marks[links[p]])
        for kind, label in contour:
            key = label if kind == 0 else positions[label]
            if key not in seen:
                seen.add(key)
                stack.append((kind, label))
            else:
                other = stack.pop()
                left, right = sorted([other, (kind, label)])
                assert left[0] == 0 and right[0] == 1
                recovered[left[1]] = names[right[1]]
        assert not stack

    def read(code):
        index, direction, slot = code
        vertex = direction if index is None else recovered[index][direction]
        return vertex, slot

    assert len(recovered) == len(positions)
    assert {read(p): read(q) for p, q in anonymous} == gate
    return out, links


def drop(edge, gate, dimer):
    u, v = dimer
    a, b = gate[u, 2][0], gate[v, 2][0]
    assert a != v
    rows = tracks(edge, gate, (gate[u, 2], (v, 2)))
    assert rows[0][0] == gate[u, 2] and rows[1][0] == (v, 2)
    out, links = short(edge, gate, [dimer])
    X, Y, Z = 10001, 10002, 10003

    def word(row, matching):
        letters = []
        for p in row:
            i, j = p[0], matching[p][0]
            if {i, j} == {a, u}:
                letters.append(X if i == a else -X)
            elif {i, j} == {v, b}:
                letters.append(Y if i == v else -Y)
            elif {i, j} == {a, b}:
                letters.append(Z if i == a else -Z)
            else:
                letters.append(i + 1 if i < j else -j - 1)
        return letters

    def substitute(row, cyclic=False):
        reduce = cyclic_word if cyclic else reduce_linear
        result = reduce(
            y for x in row for y in {Y: (-X, Z), -Y: (-Z, X)}.get(x, (x,))
        )
        assert all(abs(j) != X for j in result)
        return result

    left, right, *others = [word(row, gate) for row in rows]
    assert (left[0], right[0]) == (X, Y)
    merged = (Z, *substitute(right[1:]), *substitute(left[1:]))
    before = Counter(substitute(w, cyclic=True) for w in others)
    before[cyclic_word(merged)] += 1
    after = Counter(cyclic_word(word(w, links)) for w in tracks(out, links))
    assert before == after
    return out, links


def insert(edge, gate, rng):
    rows = tracks(edge, gate)
    # Avoid subdividing either of the two internal edges of an existing dimer.
    row, t = rng.choice([(r, t) for r in rows for t in r
                         if gate[t][0] < 2 or gate[t][1] == 2])
    p = rng.choice(row)
    # The cut on the graph follows t's gate. The cut on a gate starts at p.
    e = gate[t]
    i = 1 + max(x[0] for x in edge)
    j = i + 1
    out = {q: r for q, r in edge.items() if q not in (e, edge[e])}
    join(out, e, (j, 2))
    join(out, edge[e], (i, 2))
    for z in (0, 1):
        join(out, (i, z), (j, z))
    key = p[0]
    links = {q: r for q, r in gate.items() if key not in (q[0], r[0])}
    exits = [(key, l) for l in range(3) if l != p[1]]
    rng.shuffle(exits)
    for z, q in enumerate([*exits, p]):
        join(links, q, (i, z))
        join(links, (j, z), gate[q])
    assert len(tracks(out, links)) == len(rows) + 1
    assert len(rows) == len(edge) // 6
    return out, links, (i, j)


def main():
    rng = Random(1771)
    tests = 0
    for keep_closed in (False, True):
        # Two looped vertices joined by a bridge. Its one signed word reduces to x.
        edge, gate = {}, {}
        for v in (0, 1):
            join(edge, (v, 0), (v, 1))
        join(edge, (0, 2), (1, 2))
        for j in range(3):
            join(gate, (0, j), (1, (j + 1) % 3))
        if keep_closed:
            # One self-registered representative with a unit circuit and a twist.
            del edge[0, 2], edge[1, 2]
            join(edge, (0, 2), (2, 2))
            join(edge, (1, 2), (3, 2))
            for j in (0, 1):
                join(edge, (2, j), (3, j))
            for j in range(3):
                join(gate, (2, j), (3, (2, 1, 0)[j]))
        base = edge, gate
        for length in (1, 3, 10, 32):
            edge, gate = base
            dimers = []
            for _ in range(length):
                edge, gate, new = insert(edge, gate, rng)
                dimers.append(new)
            assert short(edge, gate, dimers) == base
            rng.shuffle(dimers)
            for dimer in dimers:
                edge, gate = drop(edge, gate, dimer)
                tests += 1
            assert (edge, gate) == base
    print("Signed removals and recovery of simultaneous insertions", tests)


if __name__ == "__main__":
    main()
