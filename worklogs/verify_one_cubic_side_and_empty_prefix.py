"""Check the empty-prefix comparison with an arbitrary opposite order."""

from collections import Counter
from itertools import combinations, permutations

from verify_two_hub_rotations import c, cyc, inv, mul, orbs, plane


def cubic_cycles(names):
    if not names:
        yield ()
        return
    i = names[0]
    yield from cubic_cycles(names[1:])
    for j, l in combinations(names[1:], 2):
        for rest in cubic_cycles(tuple(x for x in names[1:] if x not in (j, l))):
            yield ((i, j, l),) + rest
            yield ((i, l, j),) + rest


def rank(rows):
    pivots = {}
    for x in rows:
        while x:
            h = x.bit_length()
            if h in pivots:
                x ^= pivots[h]
            else:
                pivots[h] = x
                break
    return len(pivots)


def recover(u, U, w):
    # Use only the split-cycle pairings and one offset on each.
    parts = orbs(U)
    where = {i: j for j, D in enumerate(parts) for i in D}
    halves = {where[D[0]]: where[D[1]] for D in orbs(u) if len(D) % 2 == 0}
    groups = orbs(U, w)
    owner = {i: j for j, G in enumerate(groups) for i in G}
    assert len(halves) == len(groups) - 1
    forest = list(range(len(groups)))
    answer = [None] * len(u)
    for j, l in halves.items():
        x = parts[j][0]
        y = u[x]
        assert where[y] == l and len(parts[j]) == len(parts[l])
        a, b = forest[owner[x]], forest[owner[y]]
        assert a != b
        forest = [a if i == b else i for i in forest]
        for _ in parts[j]:
            answer[x] = y
            answer[y] = U[x]
            x, y = U[x], U[y]
    assert len(set(forest)) == 1
    for j, D in enumerate(parts):
        if j in halves or j in halves.values():
            continue
        assert len(D) % 2 == 1
        for i, x in enumerate(D):
            answer[x] = D[(i + (len(D) + 1) // 2) % len(D)]
    return tuple(answer)


def check(T, w, stats):
    n = len(T)
    u = mul(w, T)
    pins = [i for i, j in enumerate(u) if i == j]
    if not pins:
        return
    U = mul(u, u)
    R = mul(inv(w), inv(U))
    if c(R) + c(mul(inv(T), R)) != n + 1:
        return
    stats["prefix"] += 1
    h = len(orbs(U, w))
    e = sum(len(d) % 2 == 0 for d in orbs(u))
    t = sum(len(d) % 3 == 0 for d in orbs(u))
    assert c(U) == c(u) + e and c(R) == n + 1 - c(u) - 2 * t
    assert h <= e + 1 and c(w) + e - 2 * t + 1 <= 2 * h
    # Compare the claimed kernel and the rank gained by w sums.
    rows = [(1 << i) ^ (1 << u[i]) ^ (1 << U[i]) for i in range(n)]
    assert rank(rows) == n - 2 * t
    assert rank(rows + [sum(1 << j for j in D) for D in orbs(U)]) == len(T) - 2 * t
    test = rows + [sum(1 << j for j in D) for D in orbs(w)]
    assert rank(test) <= n - 2 * t + c(w) - h
    pairs = [v ^ (1 << i) ^ (1 << w[i]) ^ (1 << w[w[i]]) for i, v in enumerate(rows)]
    for pin in pins:
        pinned = pairs.copy()
        pinned[pin] = 1 << pin
        if rank(pinned) != n:
            continue
        assert rank(test) == n and 2 * t == c(w) - h
        assert h == e + 1 and plane(U, inv(w))
        assert recover(u, U, w) == u
        stats["passes"] += 1
        stats["max_orbits"] = max(stats["max_orbits"], h)
        stats["longest_u"] = max(stats["longest_u"], max(map(len, orbs(u))))


def arbitrary_orders(stats):
    for n in range(1, 6):
        I = tuple(range(n))
        T = cyc(n, I)
        perms = list(permutations(I))
        prefixes = {P for P in perms if c(P) + c(mul(inv(P), T)) == n + 1}
        for u in perms:
            pins = [i for i in I if u[i] == i]
            if not pins:
                continue
            w = mul(u, inv(T))
            for P in prefixes:
                R = mul(w, w, P, inv(u), inv(u))
                if R not in prefixes:
                    continue
                rows = [
                    (1 << u[i]) ^ (1 << u[u[i]]) ^ (1 << w[j]) ^ (1 << w[w[j]])
                    for i, j in enumerate(P)
                ]
                if not any(
                    rank(rows[:i] + [1 << i] + rows[i + 1 :]) == n for i in pins
                ):
                    continue
                p, q = n - c(P), n - c(mul(inv(T), R))
                for x, y in ((u, w), (w, u)):
                    sx, sy = (n - c(mul(v, v, v)) for v in (x, y))
                    X = mul(x, x)
                    h = len(orbs(X, y))
                    b = c(X) - c(x) + 1 - h
                    excess = n + 2 * h - c(X) - c(y) - c(mul(X, y))
                    assert b >= 0 and excess >= 0 and excess % 2 == 0
                    middle = sx + sy + 1 - c(mul(X, y)) + min(p, q)
                    assert excess + b <= middle <= 3 * min(p, q) + 2 * sy
                    stats["quantitative"] += 1
                    stats["max_loss"] = max(stats["max_loss"], excess + b)


def main():
    stats = Counter()
    for n in range(1, 11):
        I = tuple(range(n))
        T = cyc(n, I)
        for D in cubic_cycles(I):
            check(T, cyc(n, *D), stats)
    arbitrary_orders(stats)
    print(dict(stats))


if __name__ == "__main__":
    main()
