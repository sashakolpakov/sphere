"""Compare periodic cyclic lifts with first returns before and after contraction."""

from collections import Counter
from math import gcd
from random import Random

from verify_cyclic_periodic_anchor import ROLES, perimeter, return_words, tietze_trivial


def necklace(w):
    return min(tuple(w[j:] + w[:j]) for j in range(len(w)))


def lift_words(base, perms):
    n = len(perms)
    d = len(perms[0])
    profile = []
    fine = []
    for word in base:
        seen = set()
        lengths = []
        for x in range(d):
            if x in seen:
                continue
            y = x
            path = []
            order = 0
            while y not in seen:
                seen.add(y)
                order += 1
                for j in word:
                    if j == n + 1:
                        y = (y + 1) % d
                        if y == 0:
                            path.append(n * d + 1)
                    elif j == -n - 1:
                        if y == 0:
                            path.append(-n * d - 1)
                        y = (y - 1) % d
                    else:
                        assert 0 < j <= n
                        path.append(y * n + j)
                        y = perms[j - 1][y]
            assert x == y
            fine.append(path)
            lengths.append(order)
        profile.append(gcd(*lengths))
    return fine, profile


def relators(D):
    if len(D) >= 42:
        return return_words(perimeter(len(D) // 6)[3], D, True)
    if len(D) > 6:
        d = len(D) // 6
        base = [x % 6 for x in D[:6]]
        perms = [[D[6 * b + i] // 6 for b in range(d)] for i in range(6)]
        return lift_words(relators(base), perms)[0]
    ports = [3 * s + h for s, h in ROLES]
    result = []
    for a in (4, 0, 1):
        remaining = set(range(6))
        while remaining:
            root = min(remaining)
            j = root
            w = []
            while j in remaining:
                remaining.remove(j)
                w.append(ports[j] + 1)
                j = (ports.index(D[ports[j]]) - a) % 6
                if a == 1:
                    t = (2, 1, 0, -2, -1, 0)[j]
                    w.extend([7 if t > 0 else -7] * abs(t))
            result.append(w)
    return result


def check(base, perms, passes=False):
    n = len(base)
    d = len(perms[0])
    full = [perms[i][b] * n + base[i] for b in range(d) for i in range(n)]
    words = relators(base)
    fine = relators(full)
    lifted, profile = lift_words(words, perms)
    assert Counter(map(necklace, lifted)) == Counter(map(necklace, fine))
    if not passes:
        return

    from verify_nearly_involutive_three_matching_returns import regina

    e = gcd(d, *(a - i - p[0] for p in perms for i, a in enumerate(p)))
    tietze_trivial(n * d + 1, fine)
    middle = [(perms[i][b] % e) * n + base[i] for b in range(e) for i in range(n)]
    tietze_trivial(n * e + 1, relators(middle))
    orders = []
    for mult in ([1] * len(words), profile):
        group = regina.GroupPresentation(n + 1)
        for w, g in zip(words, mult):
            row = regina.GroupExpression()
            for x in w * g:
                row.addTermLast(abs(x) - 1, 1 if x > 0 else -1)
            group.addRelation(row)
        ab = group.abelianisation()
        assert ab.rank() == 0 and ab.countInvariantFactors() <= 1
        orders.append(
            int(str(ab.invariantFactor(0))) if ab.countInvariantFactors() else 1
        )
    assert orders[1] == e and e % orders[0] == 0
    for b in range(1, d + 1):
        if d % b == 0 and b % orders[0] == 0 and e % b == 0:
            proj = [(perms[i][j] % b) * n + base[i] for j in range(b) for i in range(n)]
            tietze_trivial(n * b + 1, relators(proj))
    return orders


def exchange(n, role, g):
    def index(i, j):
        s, h = ROLES[j]
        return i * 6 + 3 * s + h

    inv = [g.index(i) for i in range(n)]
    D = [None] * (6 * n)
    for i in range(n):
        for j in range(6):
            D[index(i, j)] = index((inv if j % 2 else g)[i], (role - j) % 6)
    return D


def check_domino(words):
    from verify_nearly_involutive_three_matching_returns import regina

    n = sum(1 + 2 * i for i in words)
    # A singleton, followed by the prescribed number of dominoes.
    g = list(range(n))
    j = 0
    for count in words:
        j += 1
        for _ in range(count):
            g[j], g[j + 1] = j + 1, j
            j += 2
    rows = relators(exchange(n, 5, g))
    if max(words) <= 2:
        tietze_trivial(6 * n + 1, rows)
    else:
        G = regina.GroupPresentation(6 * n + 1)
        for word in rows:
            rel = regina.GroupExpression()
            for x in word:
                rel.addTermLast(abs(x) - 1, 1 if x > 0 else -1)
            G.addRelation(rel)
        assert G.abelianisation().rank() == sum(max(i - 2, 0) for i in words)


def main():
    for case in ((1, 2), (2, 0, 1, 2), (3,), (4, 2, 1, 0), (3, 2, 3)):
        check_domino(case)
    rng = Random(201)
    for m, d in ((7, 3), (9, 4), (10, 6)):
        base = rng.sample(range(6 * m), 6 * m)
        perms = [rng.sample(range(d), d) for _ in base]
        check(base, perms)
    for m, d, role, k, f in (
        (7, 5, 1, -2, 5),
        (7, 4, 3, 1, 4),
        (8, 3, 5, 0, 1),
        (1, 11, 5, None, 1),
        (1, 15, 1, 8, 5),
        (1, 12, 3, 1, 4),
        (1, 15, 1, -2, 5),
        (1, 10, 5, 0, 1),
        (10, 3, 1, -2, 1),
    ):
        L = m * d
        y = [(i + (k or 0)) % L for i in range(L)]
        if k is None:
            y[0], y[m] = m, 0
        D = exchange(L, role, y)
        n = m * 6
        base = [a % n for a in D[:n]]
        perms = [[D[i + n * b] // n for b in range(d)] for i in range(n)]
        assert D == [perms[i][b] * n + base[i] for b in range(d) for i in range(n)]
        print(m, d, role, k, flush=True)
        assert check(base, perms, True) == [f, 1 if k is None else d]


if __name__ == "__main__":
    main()
