"""Exact independent verification of the all-path face-forest criterion."""
import itertools
import json


def cycles(p):
    seen, out = set(), []
    for x in range(len(p)):
        if x in seen:
            continue
        cycle = []
        while x not in seen:
            seen.add(x)
            cycle.append(x)
            x = p[x]
        out.append(cycle)
    return out


def connected(*perms):
    seen, stack = {0}, [0]
    while stack:
        x = stack.pop()
        for p in perms:
            if p[x] not in seen:
                seen.add(p[x])
                stack.append(p[x])
    return len(seen) == len(perms[0])


def inverses(p):
    out = [0] * len(p)
    for i, j in enumerate(p):
        out[j] = i
    return out


def involutions(n):
    p = list(range(n))
    def rec(todo):
        if not todo:
            yield p.copy()
            return
        x, *rest = todo
        yield from rec(rest)
        for i, y in enumerate(rest):
            p[x], p[y] = y, x
            yield from rec(rest[:i] + rest[i + 1:])
            p[x], p[y] = x, y
    yield from rec(list(range(n)))


def path_only(U, T):
    # Each alternating connected component is open iff it has a T-fixed end.
    unseen = set(range(len(U)))
    while unseen:
        start = min(unseen)
        stack, component = [start], {start}
        while stack:
            x = stack.pop()
            for y in (U[x], T[x]):
                if y not in component:
                    component.add(y)
                    stack.append(y)
        if not any(T[x] == x for x in component):
            return False
        unseen -= component
    return True


def face_matching(F, T):
    positions = {}
    for index, face in enumerate(cycles(F)):
        for j, x in enumerate(face):
            positions[x] = (index, j)
    chords = []
    for x, y in enumerate(T):
        if x >= y:
            continue
        f, a = positions[x]
        h, b = positions[y]
        if f != h:
            return False
        a, b = sorted((a, b))
        chords.append((f, a, b))
    for (f, a, b), (h, c, d) in itertools.combinations(chords, 2):
        if f == h and (a < c < b < d or c < a < d < b):
            return False
    return True


def test(A):
    n = len(A)
    U = [i ^ 1 for i in range(n)]
    ai = inverses(A)
    F = [ai[U[i]] for i in range(n)]
    assert connected(A, U)
    assert len(cycles(A)) + n // 2 + len(cycles(F)) - n == 2
    count = good = 0
    for T in involutions(n):
        if not path_only(U, T):
            continue
        count += 1
        C = [U[T[i]] for i in range(n)]
        assert connected(A, C)
        euler = len(cycles(A)) + len(cycles(C)) + len(cycles([ai[C[i]] for i in range(n)])) - n
        planar = euler == 2
        assert planar == face_matching(F, T), (A, T, F, euler)
        good += planar
    return count, good


def from_cycles(rows, n):
    A = list(range(n))
    for row in rows:
        for x, y in zip(row, row[1:] + row[:1]):
            A[x] = y
    return A


def main():
    result = []
    for m in range(1, 4):
        U = [i ^ 1 for i in range(2 * m)]
        charts = tested = good = 0
        for A in itertools.permutations(range(2 * m)):
            if not connected(A, U):
                continue
            ai = inverses(A)
            F = [ai[U[i]] for i in range(2 * m)]
            if len(cycles(A)) + m + len(cycles(F)) - 2 * m != 2:
                continue
            a, b = test(A)
            charts += 1
            tested += a
            good += b
        result.append({"all_plane_charts_edges": m, "charts": charts,
                       "open_candidates": tested, "planar_candidates": good})
    for m in (4, 5):
        fixtures = {
            "path": [[0]] + [[2 * i - 1, 2 * i] for i in range(1, m)] + [[2 * m - 1]],
            "star": [list(range(0, 2 * m, 2))] + [[i] for i in range(1, 2 * m, 2)],
            "cycle": [[2 * i, (2 * i - 1) % (2 * m)] for i in range(m)],
        }
        for name, rows in fixtures.items():
            a, b = test(from_cycles(rows, 2 * m))
            result.append({"fixture": name, "edges": m,
                           "open_candidates": a, "planar_candidates": b})
    # A tetrahedral plane rotation with edges 01,02,03,12,13,23.
    K4 = from_cycles([[0, 2, 4], [1, 8, 6], [3, 7, 10], [5, 11, 9]], 12)
    a, b = test(K4)
    result.append({"fixture": "tetrahedron", "edges": 6,
                   "open_candidates": a, "planar_candidates": b})
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
