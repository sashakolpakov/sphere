"""Verify the bridge selection, including arbitrary greedy choices and reserves."""

from collections import Counter
from itertools import combinations, pairwise, permutations, product
from random import Random

from verify_basis_pinned import components, independent, joined, returns
from verify_two_hub_rotations import c, inv, mul, o, orbs, plane


def arcs(lists):
    for j, row in enumerate(lists):
        seen = j
        for x in row:
            yield j, x, seen
            seen = x


def cut_test(data, n, root):
    for r in range(1, n + 1):
        for S in combinations([v for v in range(n + 1) if v != root], r):
            if sum(y in S and x not in S for x, y, _ in data) < 2:
                return False
    return True


def reachable(edges, root):
    rows = {}
    for a, b in edges:
        rows.setdefault(a, []).append(b)
    q = [root]
    seen = set(q)
    for x in q:
        for y in rows.get(x, ()):
            if y not in seen:
                q.append(y)
                seen.add(y)
    return seen


def solve(data, n, root, stats, all_choices=True):
    home = set(range(n + 1))
    assert reachable([(x, y) for x, y, _ in data], root) == home
    stack = [frozenset()]
    done = set(stack)
    count = 0
    while stack:
        blue = stack.pop()
        stats["greedy stages"] += 1
        seen = {root} | {data[i][1] for i in blue}
        if seen == home:
            assert len(blue) == n
            assert reachable([(data[i][2], data[i][1]) for i in blue], root) == home
            assert (
                reachable(
                    [(x, y) for i, (x, y, _) in enumerate(data) if i not in blue], root
                )
                == home
            )
            count += 1
            yield blue
            continue
        able = False
        for i, (_, y, z) in enumerate(data):
            if z not in seen or y in seen:
                continue
            S = blue | {i}
            if (
                reachable(
                    [(x, t) for j, (x, t, _) in enumerate(data) if j not in S], root
                )
                != home
            ):
                stats["bridge skips"] += 1
                continue
            able = True
            if S not in done:
                done.add(S)
                stack.append(S)
            if not all_choices:
                break
        assert able
    assert count


def test_all(stats):
    for n in range(4):
        for word in set(permutations(list(range(n)) * 2)):
            for cuts in combinations(range(3 * n), n):
                bounds = [0] + [i - j for j, i in enumerate(cuts)] + [2 * n]
                lists = [word[x:y] for x, y in pairwise(bounds)]
                data = list(arcs(lists))
                if not cut_test(data, n, n):
                    continue
                stats["ordered graphs"] += 1
                stats["blue sets"] += len(list(solve(data, n, n, stats)))


def parents(T, W, pin):
    z = components(orbs(W))
    parts = orbs(T)
    h = components(parts)
    words = orbs(W)
    queue = [z[pin]]
    done = set()
    chosen = set()
    for u in queue:
        for i in words[u]:
            if h[i] in done:
                continue
            done.add(h[i])
            for j in parts[h[i]]:
                if j != i:
                    assert z[j] not in queue
                    queue.append(z[j])
                    chosen.add(j)
    assert len(queue) == len(words)
    return chosen


def test_matching(a, W, stats):
    names = orbs(a)
    X = components(names)
    words = orbs(W)
    Y = components(words)
    pin = next(i for i, h in enumerate(W) if h == i)
    k = len(words) - 1
    count = 0
    for reserved in product(*words):
        if len({X[i] for i in reserved}) != k + 1:
            continue
        count += 1
        stats["perfect matchings"] += 1
        slots = [i for i in range(len(a)) if i not in reserved]
        paired = {X[i]: Y[i] for i in reserved}
        d = inv(a)
        data = [(paired[X[i]], Y[i], Y[d[i]]) for i in slots]
        assert cut_test(data, k, Y[pin])
        for chosen in solve(data, k, Y[pin], stats, all_choices=k <= 5):
            blue = {slots[i] for i in chosen}
            red = set(slots) - blue
            P = []
            for i, t in enumerate(a):
                if i in blue:
                    t = i
                else:
                    while t in blue:
                        t = a[t]
                P.append(t)
            R = mul(inv(P), a)
            assert len(a) - c(P) == len(a) - c(R) == k
            assert o(P, W) == o(R, W) == 1
            assert parents(P, W, pin) == red and parents(R, W, pin) == blue
            stats["selections"] += 1
    assert count


def check_orders(stats):
    a = (1, 0, 3, 4, 2, 7, 8, 5, 6, 13, 11, 14, 10, 15, 12, 9)
    W = tuple(range(5, 15)) + tuple(range(5)) + (15,)
    b = mul(inv(W), a, W)
    assert o(a, b) == 1 and c(mul(a, inv(b))) == 6
    X = components(orbs(a))
    Y = components(orbs(W))
    words = orbs(W)
    label = "ABCDOZ"
    assert ["".join(label[X[i]] for i in row) for row in words] == [
        "ACZ",
        "ADZ",
        "BCZ",
        "BDO",
        "BOZ",
        "O",
    ]
    tab = {}
    for S in product(*words):
        pair = {X[i]: Y[i] for i in S}
        if len(pair) != 6:
            continue
        key = "".join(label[X[i]] for i in S[:-1])
        vals = []
        for new in (False, True):
            for shift in (W, inv(W)):
                arcs = [
                    (Y[inv(a)[shift[i]]] if new else pair[X[shift[i]]], Y[i])
                    for i in S[:-1]
                ]
                vals.append(int(len(reachable(arcs, Y[15])) == 6))
        tab[key] = vals
    assert tab == {
        "ADCBZ": [0, 1, 0, 1],
        "AZCDB": [0, 0, 1, 0],
        "CABDZ": [0, 1, 0, 0],
        "CAZDB": [1, 0, 1, 0],
        "ZACDB": [1, 0, 1, 0],
    }
    test_matching(a, W, stats)


def main():
    stats = Counter()
    test_all(stats)
    check_orders(stats)
    test_matching((0,), (0,), stats)
    rng = Random(81)
    for n in range(1, 8):
        t = tuple(range(1, n)) + (0,)
        done = set()
        for _ in range(250):
            A, B, C = (tuple(rng.sample(range(n), n)) for _ in range(3))
            if any(
                o(f, g) != 1 or not plane(f, g) for f, g in ((A, B), (B, C), (C, A))
            ):
                A, B = t, t
                if not plane(A, C):
                    continue
            a, w = joined(A, B, C)
            labels = components(orbs(a))
            for selected in combinations(orbs(w), c(a)):
                if not independent([tuple(labels[i] for i in row) for row in selected]):
                    continue
                keep = sorted(i for row in selected for i in row)
                key = returns(a, keep), returns(w, keep)
                if key not in done:
                    test_matching(*key, stats)
                    done.add(key)
                if len(done) >= 25:
                    break
            if len(done) >= 25:
                break
    assert stats["bridge skips"]
    print(stats)


if __name__ == "__main__":
    main()
