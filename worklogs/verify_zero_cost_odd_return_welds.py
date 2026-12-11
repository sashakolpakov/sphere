"""Check equivariant disk sums, recovery by two-edge bonds, and local defect transfer."""

from itertools import combinations, permutations

try:
    from regina import Perm4, Triangulation3
except ImportError:
    from regina.engine import Perm4, Triangulation3


def cycles(p):
    result = []
    unused = set(range(len(p)))
    while unused:
        x = min(unused)
        cycle = []
        while x in unused:
            unused.remove(x)
            cycle.append(x)
            x = p[x]
        result.append(tuple(cycle))
    return result


def sphere(pair):
    tri = Triangulation3()
    for _ in range(2 * len(pair[0])):
        tri.newTetrahedron()
    for c, p in zip((0, 2), pair, strict=True):
        for i, j in enumerate(p):
            tri.tetrahedron(2 * i).join(c, tri.tetrahedron(2 * j + 1), Perm4())
            tri.tetrahedron(2 * i + 1).join(c + 1, tri.tetrahedron(2 * j), Perm4())
    return tri.isConnected() and tri.isSphere()


def join(left, right, colour, x, y):
    n = len(left[0])
    pair = [list(a) + [v + n for v in b] for a, b in zip(left, right, strict=True)]
    p = pair[colour]
    p[x], p[y + n] = p[y + n], p[x]
    return tuple(tuple(q) for q in pair)


def transfer(pair, colour, x):
    n = len(pair[0])
    new = [list(p) + [n] for p in pair]
    q = new[colour]
    q[x], q[n] = n, q[x]
    return tuple(tuple(p) for p in new)


def near_shore(pair, deleted, start):
    n = len(pair[0])
    adj = [[] for _ in range(n)]
    for c, p in enumerate(pair):
        for i, j in enumerate(p):
            if (c, i) not in deleted:
                adj[i].append(j)
                adj[j].append(i)
    seen = {start}
    queue = [start]
    for i in queue:
        for j in adj[i]:
            if j not in seen:
                seen.add(j)
                queue.append(j)
    return seen


def cuts(pair):
    n = len(pair[0])
    ans = {}
    for c, p in enumerate(pair):
        for loop in cycles(p):
            for x, y in combinations(loop, 2):
                ers = frozenset(((c, x), (c, y)))
                side = near_shore(pair, ers, 0)
                if len(side) < n:
                    ans[ers] = side
    return ans


def prepare_pages(pair, colour, sites):
    n = len(pair[0])
    ps = [list(p) for p in pair]
    p, q = ps[colour], ps[1 - colour]
    middle = []
    for j, i in enumerate(sites):
        a, b = n + 2 * j, n + 2 * j + 1
        old = p[i]
        p[i] = a
        p.extend((b, old))
        q.extend((b, a))
        middle.append(a)
    return ps, middle


def packet_join(a, b, colour, left, right):
    first, x = prepare_pages(a, colour, left)
    second, y = prepare_pages(b, colour, right)
    offset = len(first[0])
    allp = [
        list(p) + [offset + j for j in q] for p, q in zip(first, second, strict=True)
    ]
    p = allp[colour]
    for i, j in zip(x, reversed(y), strict=True):
        p[i], p[offset + j] = p[offset + j], p[i]
    return tuple(tuple(r) for r in allp), offset


def packet_undo(pair):
    ps = [list(p) for p in pair]
    marks = [{x for loop in cycles(p) if len(loop) == 2 for x in loop} for p in ps]
    assert not (marks[0] & marks[1])
    all_marks = set.union(*marks)
    pairs = []
    for c, p in enumerate(ps):
        marked = marks[1 - c]
        q = ps[1 - c]
        starts = {a for a in marked if p[a] in marked}
        assert len(starts) * 2 == len(marked)
        visit = set()
        for a in starts:
            if a in visit:
                continue
            b = q[a]
            bb = p[a]
            aa = q[bb]
            assert p[aa] == b and aa in starts
            pairs.append((c, a, aa))
            visit.update((a, aa))
        for a in starts:
            p[a] = q[a]
    owners = {}
    for c, p in enumerate(ps):
        for i, j in enumerate(p):
            if i in all_marks or j not in all_marks:
                continue
            owners[c, j] = i
            p[i] = p[p[j]]
            assert p[i] not in all_marks
    readout = {(c, frozenset((owners[c, a], owners[c, aa]))) for c, a, aa in pairs}
    old = set(range(len(ps[0]))) - all_marks
    return [{i: p[i] for i in old} for p in ps], readout


def packet_tests():
    configs = 0
    n = 9
    p = tuple((i + 1) % n for i in range(n))
    body = (p, p)
    for k in (1, 2, 3, 4):
        for left in combinations(range(0, n, 2), k):
            for right in combinations(range(0, n, 2), k):
                out, off = packet_join(body, body, 0, left, right)
                assert sphere(out)
                old, read = packet_undo(out)
                assert read == {
                    (0, frozenset((i, off + j)))
                    for i, j in zip(left, reversed(right), strict=True)
                }
                for c in (0, 1):
                    assert old[c] == dict(enumerate(p)) | {
                        off + i: off + j for i, j in enumerate(p)
                    }
                configs += 1
    out = body
    prior = 0
    expected = [{}, {}]
    for c in (0, 1):
        expected[c].update(enumerate(p))
    pairs = set()
    for j in range(7):
        c = j % 2
        pool = (0, 2, 4, 6, 8)
        ln = 2 + j % 3
        left = tuple(prior + i for i in pool[:ln])
        right = pool[-ln:]
        out, off = packet_join(out, body, c, left, right)
        for d in (0, 1):
            expected[d].update({off + i: off + v for i, v in enumerate(p)})
        pairs.update(
            (c, frozenset((i, off + k)))
            for i, k in zip(left, reversed(right), strict=True)
        )
        prior = off
    assert sphere(out)
    old, read = packet_undo(out)
    assert old == expected and read == pairs
    print(
        f"{configs} multi-page disk sums and a seven-junction alternating chain decoded intrinsically, including every old arrow and every paired station."
    )


def ribbon_tests():
    count = 0
    for n in (5, 7, 9):
        g = tuple((i + 1) % n for i in range(n)) + tuple(
            n + (i + 1) % n for i in range(n)
        )
        for k in range(1, (n + 3) // 2):
            choices = list(combinations(range(0, n, 2), k))
            for left in choices:
                for right in choices:
                    r = list(g)
                    for i, j in zip(left, reversed(right), strict=True):
                        r[i], r[n + j] = r[n + j], r[i]
                    assert sphere((r, g))
                    mapping = {i: g.index(r[i]) for i in range(2 * n) if r[i] != g[i]}
                    assert {i: j - n for i, j in mapping.items() if i < n} == dict(
                        zip(left, reversed(right), strict=True)
                    )
                    count += 1
    for m in (3, 5, 9, 15):
        g = tuple(4 * (i // 4) + (i + 1) % 4 for i in range(4 * m))
        sigma = [None] * (4 * m)
        for i in range(m):
            j = (i + 1) % m
            for a, b in ((4 * i, 4 * j + 3), (4 * i + 1, 4 * j + 2)):
                sigma[a], sigma[b] = b, a
        r = tuple(g[sigma[i]] for i in range(4 * m))
        assert sorted(map(len, cycles(r))) == [2] * m + [m, m]
        assert sorted(map(len, cycles(tuple(g[j] for j in r)))) == [2 * m, 2 * m]
        assert sphere((r, g))
    print(
        f"{count} simultaneous zero-padding annuli and four mixed Heegaard surfaces through genus 29 passed."
    )


def run():
    examples = []
    for g in permutations(range(3)):
        pair = ((1, 2, 0), g)
        if sphere(pair):
            examples.append(pair)
    examples.extend(
        [((0, 2, 1, 4, 3), (1, 3, 0, 2, 4)), ((1, 2, 3, 4, 0), (1, 2, 3, 4, 0))]
    )
    examples = [p for p in examples if sphere(p)]
    seen = {}
    num_joins = 0
    num_transfer = 0
    for left in examples:
        nl = len(left[0])
        lc = cuts(left)
        for c, raw in enumerate(left):
            for xloop in (loop for loop in cycles(raw) if len(loop) % 2):
                for x in xloop:
                    m = transfer(left, c, x)
                    assert sphere(m)
                    num_transfer += 1
            for right in examples:
                rc = cuts(right)
                for ll in (cy for cy in cycles(raw) if len(cy) % 2):
                    for rr in (cy for cy in cycles(right[c]) if len(cy) % 2):
                        for x in ll:
                            for y in rr:
                                out = join(left, right, c, x, y)
                                if out not in seen:
                                    assert sphere(out)
                                    seen[out] = cuts(out)
                                all_cuts = seen[out]
                                true = frozenset(((c, x), (c, nl + y)))
                                assert all_cuts[true] == set(range(nl))
                                ss = (
                                    2
                                    + sum((c, x) in bond for bond in lc)
                                    + sum((c, y) in bond for bond in rc)
                                )
                                series = {
                                    edge
                                    for bond in all_cuts
                                    if (c, x) in bond
                                    for edge in bond
                                }
                                assert len(series) == ss
                                possible = [
                                    bond
                                    for bond, shore in all_cuts.items()
                                    if len(shore) == nl and nl not in shore
                                ]
                                assert all(bond <= series for bond in possible)
                                assert len(possible) <= ss
                                num_joins += 1
    print(
        f"{num_transfer} odd-to-singleton transfers and {num_joins} zero-cost welds checked, including the exact marked series class and equal-size inverse bound."
    )


if __name__ == "__main__":
    run()
    packet_tests()
    ribbon_tests()
