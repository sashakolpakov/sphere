"""Audit the binary row priorities by exact cofactor elimination."""

from collections import Counter
from fractions import Fraction
from random import Random


def support(bits):
    while bits:
        low = bits & -bits
        yield low.bit_length() - 1
        bits -= low


def inverse(a):
    """Use original labels, even after a row or column has been deleted."""
    pivots = {}
    for row, cols in a.items():
        x = 1 << row
        while cols:
            p = cols.bit_length() - 1
            if p not in pivots:
                pivots[p] = cols, x
                break
            b, y = pivots[p]
            cols ^= b
            x ^= y
        else:
            return None
    inv = {}
    for p in sorted(pivots):
        b, x = pivots[p]
        for j in support(b ^ (1 << p)):
            x ^= inv[j]
        inv[p] = x
    return inv


def view(a):
    r = {i: set(support(v)) for i, v in a.items()}
    c = {}
    for i, b in r.items():
        assert 1 <= len(b) <= 3
        for j in b:
            c.setdefault(j, set()).add(i)
    assert len(r) == len(c)
    return r, c


def pivot(a, i, j):
    del a[i]
    for h in a:
        a[h] &= ~(1 << j)


def reverse(a, i):
    j, *other = support(a[i])
    assert len(other) <= 1
    if other:
        for h in a:
            if a[h] >> j & 1:
                a[h] ^= 1 << other[0]
    pivot(a, i, j)


def choose_u(r, c, low):
    adj = {i: set() for i in r}
    for j in low:
        x, y = c[j]
        adj[x].add(y)
        adj[y].add(x)
    seen = set()
    groups = []
    for root, edges in adj.items():
        if root in seen or len(edges) > 1:
            continue
        order = [root]
        seen.add(root)
        sub = {root: {root}}
        for i in order:
            for v in adj[i] - seen:
                seen.add(v)
                order.append(v)
                sub[v] = {v}
        for i in reversed(order):
            for v in adj[i]:
                if v not in sub[i]:
                    sub[v].update(sub[i])
            if len(sub[i]) >= 5:
                assert len(sub[i]) <= 9
                return sub[i], "tree"
        groups.append(set(order))
    assert seen == r.keys()
    big = max(groups, key=len)
    if len(big) != 2:
        return big, "tree" if low else "four"
    owner = {i: j for j in low for i in c[j]}
    touched = {j: set() for j in low}
    isolated = {}
    for j, ends in c.items():
        if len(ends) != 3 or owner.keys().isdisjoint(ends):
            continue
        w = owner.keys() & ends
        if len(w) > 1:
            return c[owner[min(w)]], "A"
        u = owner[min(w)]
        touched[u].add(j)
        for i in ends - w:
            isolated[i] = j
    active = [j for j in low if touched[j]]
    if not active:
        return big, "all_high"
    for j in active:
        for t in touched[j]:
            if any(isolated[i] != t for i in c[t] - owner.keys()):
                return c[j], "B"
    for j in active:
        for i in c[j]:
            if any(len(c[t]) == 4 and len(c[t] & owner.keys()) >= 3 for t in r[i]):
                return c[j], "C"
    for j in active:
        if len(touched[j]) >= 3:
            return c[j], "grow"
    assert all(len(touched[j]) == 2 for j in active)
    for j in active:
        for t in touched[j]:
            if (
                sum(len(c[h]) == 3 for i in c[t] - owner.keys() for h in r[i] - {t})
                >= 3
            ):
                return c[j], "neutral"
    raise AssertionError("no two-contact choice")


def step(a):
    inv = inverse(a)
    assert inv
    r, c = view(a)
    low = {j for j in c if len(c[j]) == 2}
    for i, b in r.items():
        if len(b) < 3:
            reverse(a, i)
            return 0, "reverse"
    for j, col in c.items():
        if len(col) == 1:
            pivot(a, min(col), j)
            return 0, "singleton"
        if len(col) == 2:
            for t in r[min(col)]:
                if len(c[t]) == 3 and col < c[t]:
                    pivot(a, min(c[t] - col), t)
                    return 0, "contained"
    j = max(c, key=lambda v: len(c[v]))
    if len(c[j]) >= 5:
        supp = set(support(inv[j]))
        if len(c[j]) == 5 and supp <= c[j]:
            x = set().union(*(r[i] for i in supp)) - {j}
            assert len(x) == len(supp)
            keep = min(x)
            for i in supp:
                del a[i]
            for i in a:
                bits = r[i] & x
                a[i] = sum(1 << t for t in r[i] - x - {j}) | ((len(bits) % 2) << keep)
            return 0, "block"
        i = min(supp - c[j] or supp)
        targets = c[j] - {i}
        pivot(a, i, j)
        for h in targets:
            reverse(a, h)
        return 1, "high"
    u, kind = choose_u(r, c, low)
    i = min(u)
    banned = {j for j in c if len(low) <= 200 and len(c[j]) != 3}
    near = set(u)
    for _ in range(8):
        near.update(*(c[j] for j in banned))
        banned.update(*(r[h] for h in near))
    opts = [j for j in c if (inv[j] >> i) & 1]
    distant = [j for j in opts if j not in banned and (len(u) >= 5 or len(c[j]) >= 3)]
    if kind in {"grow", "neutral", "C"}:
        low_rows = set().union(*(c[t] for t in low))
        ordinary = [j for j in distant if len(c[j]) == 4 or c[j].isdisjoint(low_rows)]
        if not ordinary:
            # Every participating contact is at distance two from a
            # participating high column or noncontact. Low edges are a matching.
            near_inverse = banned & set(opts)
            for _ in range(2):
                adjacent = set().union(*(c[j] for j in near_inverse))
                near_inverse.update(*(r[h] for h in adjacent))
            assert set(opts) <= near_inverse
        distant = ordinary
    if not distant:
        pivot(a, i, min(opts))
        return 0, "bounded"
    j = min(distant)
    assert not u & c[j]
    pivot(a, i, j)
    known = {i}
    while u - known:
        link = next(t for t in low if len(c[t] & known) == 1 and c[t] & (u - known))
        h = min(c[link] - known)
        pivot(a, h, link)
        known.add(h)
    for h in c[j]:
        reverse(a, h)
    return 1, kind


def check(a, stats):
    n = len(a)
    seeds = 0
    credit = None
    prev = None
    protected = None
    interval_start = 0
    while a:
        size = len(a)
        before = sum(len(x) == 2 for x in view(a)[1].values())
        paid, kind = step(a)
        after = sum(len(x) == 2 for x in view(a)[1].values())
        seeds += paid
        m = size - len(a)
        gain = m - 5 * paid
        stats[kind] += 1
        if gain > 0:
            if protected is not None:
                assert after >= protected - 4 * gain
            protected = None
            assert after >= before - 8 * gain
            if credit is not None:
                credit += gain
            prev = None
        elif gain < 0:
            assert kind == "four" and gain == -1 and after >= 3
            assert credit is None or credit >= 2
            assert prev is None
            if credit is not None:
                assert seeds - 1 - interval_start <= 12 * (credit - 1)
            interval_start = seeds - 1
            credit = 0
            protected = 3
        else:
            assert kind in {"grow", "neutral", "A", "B", "C"}
            delta = {"grow": 2, "neutral": 1, "A": -3, "B": -1, "C": 0}[kind]
            protected = before + max(0, delta) if before <= 200 else None
            assert after >= before + delta
            assert before > 200 or after >= before
            assert prev != "A"
            if prev in {"B", "C"}:
                assert kind == "A"
            assert prev != "neutral" or kind != "neutral"
            prev = kind
            stats["fives"] += 1
    assert credit is None or credit >= 2
    if credit is not None:
        assert seeds - interval_start <= 12 * (credit - 1)
    assert 61 * seeds <= 12 * n
    stats["matrices"] += 1


def check_matching_cases():
    # Prescribe low edges and high columns. Complete to cubic row degrees
    # by putting each remaining low endpoint with two isolated rows.
    rng = Random(12345)
    for expected, high in [
        ("neutral", [{0, 1, 2, 3}]),
        ("grow", [{0, 2, 3, 4}]),
        ("C", [{0, 1, 2, 4}, {0, 3, 5, 6}]),
        ("B", [{0, 2, 3, 4}]),
    ]:
        size = 28
        m = len(high)
        low = [{2 * i, 2 * i + 1} for i in range(m)]
        initial = low + high
        for _ in range(1000):
            columns = initial.copy()
            missing = [
                i
                for i in range(size)
                for _ in range(3 - sum(i in col for col in initial))
            ]
            touched = [i for i in missing if i < 2 * m]
            isolated = [i for i in missing if i >= 2 * m]
            shared = 2 * m if expected == "B" else None
            for k, i in enumerate(touched):
                x = 10 + 2 * k
                y = shared if shared is not None and k < 2 else x + 1
                columns.append({i, x, y})
                isolated.remove(x)
                isolated.remove(y)
            rng.shuffle(isolated)
            columns.extend(set(isolated[k : k + 3]) for k in range(0, len(isolated), 3))
            if any(len(col) != 3 for col in columns[len(initial) :]):
                continue
            a = {
                i: sum(1 << j for j, t in enumerate(columns) if i in t)
                for i in range(size)
            }
            if inverse(a):
                r, c = view(a)
                assert choose_u(r, c, set(range(m)))[1] == expected
                if expected != "B":
                    # Cross the cutoff with the same local matrix on each component.
                    copies = 200 // m + 1
                    repeated = {
                        size * s + i: mask << (size * s)
                        for s in range(copies)
                        for i, mask in a.items()
                    }
                    assert step(repeated) == (0, "bounded")
                break
        else:
            raise AssertionError(expected)


def main():
    check_matching_cases()
    rng = Random(20261219)
    stats = Counter()
    for n in range(4, 25):
        for _ in range(12):
            a = {i: sum(1 << j for j in rng.sample(range(n), 3)) for i in range(n)}
            if inverse(a):
                check(a, stats)
    for n in [37, 67, 101, 137]:
        for offsets in [(0, 1, 2), (0, 1, 3), (0, 2, 5), (0, 3, 7)]:
            a = {i: sum(1 << ((i + d) % n) for d in offsets) for i in range(n)}
            if inverse(a):
                check(a, stats)
    for f in (0, 1):
        for p in range(2 * f, 201):
            for runs in range(p + 1):
                if f and p < 17:
                    assert 12 * p <= 200
                    allowance = 8 * p - 4 * runs
                else:
                    allowance = 8 * p + 4 * runs
                max_good = (2 * (allowance - 3 * f) + runs) // 3
                s = f + max_good + 2 * runs + p
                assert s <= 12 * (p - f)
                assert 61 * s <= 12 * (5 * s + p - f)
    theta = Fraction(12, 61)
    assert theta * (1 - Fraction(347, 2405)) == Fraction(24696, 146705)
    assert 1 - theta + theta * Fraction(833, 2405) == Fraction(127841, 146705)
    assert stats["four"] and stats["fives"]
    print("Exact binary reductions and accounting passed.", dict(stats))


if __name__ == "__main__":
    main()
