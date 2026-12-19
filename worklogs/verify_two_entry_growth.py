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


def choose_u(r, c, low, preferred=None):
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
    big = max(groups, key=lambda comp: (len(comp), preferred in comp))
    if len(big) != 2:
        return big, "tree" if low else "four"
    owner = {i: j for j in low for i in c[j]}
    touched = {j: set() for j in low}
    isolated = Counter()
    multiple = []
    for j, ends in c.items():
        if len(ends) != 3 or owner.keys().isdisjoint(ends):
            continue
        w = owner.keys() & ends
        if len(w) > 1:
            multiple.append(w)
        for i in w:
            touched[owner[i]].add(j)
        for i in ends - w:
            isolated[i] += 1
    for w in multiple:
        if all(len(touched[owner[i]]) >= 2 for i in w):
            return c[owner[min(w)]], "A"
    if multiple:
        return c[owner[min(multiple[0])]], "A_ban"
    active = [j for j in low if touched[j]]
    if not active:
        return big, "all_high"
    shared = [
        j for j in active
        if any(isolated[i] >= 2 for t in touched[j] for i in c[t] - owner.keys())
    ]
    if shared:
        j = max(shared, key=lambda k: len(touched[k]))
        return c[j], "B" if len(touched[j]) >= 2 else "B_ban"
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


def step(a, preferred=None, remember=None):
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
            paths = [col] + [
                col ^ c[s] for x in col for s in r[x] - {j} if s in low
            ]
            for ends in paths:
                for t in r[min(ends)]:
                    if len(c[t]) == 3 and ends < c[t]:
                        pivot(a, min(c[t] - ends), t)
                        return 0, "contained" if ends == col else "two_edge"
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
    u, kind = choose_u(r, c, low, preferred)
    i = min(u)
    banned = {j for j in c if len(low) <= 200 and len(c[j]) != 3}
    near = set(u)
    for _ in range(8):
        near.update(*(c[j] for j in banned))
        banned.update(*(r[h] for h in near))
    opts = [j for j in c if (inv[j] >> i) & 1]
    distant = [j for j in opts if j not in banned and (len(u) >= 5 or len(c[j]) >= 3)]
    if kind in {"grow", "neutral", "C", "A_ban", "B_ban"}:
        low_rows = set().union(*(c[t] for t in low))
        ordinary = [
            j for j in distant
            if len(c[j]) == 4 or len(c[j] & low_rows) <= (kind == "A_ban")
        ]
        if not ordinary:
            # A q=1 owner permits a path of four to a participating high.
            # A participating low edge takes at most two more steps.
            near_inverse = banned & set(opts)
            for _ in range(3):
                adjacent = set().union(*(c[j] for j in near_inverse))
                near_inverse.update(*(r[h] for h in adjacent))
            assert set(opts) <= near_inverse
        distant = ordinary
    if not distant:
        pivot(a, i, min(opts))
        return 0, "bounded"
    j = min(distant)
    assert not u & c[j]
    if kind == "A" and remember is not None:
        q = {
            x: sum(len(c[t]) == 3 for y in c[l] for t in r[y])
            for l in low for x in c[l]
        }
        for target in c.values():
            w = target & q.keys()
            if (len(target) == 3 and len(w) >= 2 and w & u
                    and all(q[x] >= 2 for x in w)):
                remember.append(min(w - u))
                break
        assert remember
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
    credit = 0
    fours = 0
    prev = None
    protected = None
    preferred = None
    loss_two = False
    interval_start = 0

    def finish(end):
        assert credit >= 2 * fours
        assert 3 * (end - interval_start) <= 22 * (credit - fours)

    while a:
        size = len(a)
        before = sum(len(x) <= 2 for x in view(a)[1].values())
        remember = []
        paid, kind = step(a, preferred, remember)
        preferred = None
        cols = view(a)[1]
        after = sum(len(x) <= 2 for x in cols.values())
        seeds += paid
        m = size - len(a)
        gain = m - 5 * paid
        stats[kind] += 1
        if gain > 0:
            assert after >= before - (5 if paid else 1) * gain
            if loss_two:
                assert kind != "high"
                assert after >= before - 5 * gain + 1
                loss_two = False
            if protected is not None:
                if kind == "high":
                    assert after >= protected
                if before <= 200:
                    assert after >= protected - 2 * gain
            protected = None
            if kind == "tree" and before <= 200:
                assert after >= before - gain - 1
                assert any(len(x) % 2 == 0 for x in cols.values())
                protected = before - gain - 1
            credit += gain
            prev = None
        elif gain < 0:
            assert kind == "four" and gain == -1 and after >= 3
            assert prev is None and not loss_two and before == 0
            finish(seeds - 1)
            interval_start = seeds - 1
            credit = 0
            fours = 1
            protected = 3
        else:
            delta = {
                "grow": 2, "neutral": 1, "A": -2, "A_ban": -1,
                "B": 0, "B_ban": 0, "C": 0,
            }[kind]
            protected = before + max(0, delta) if before <= 200 else None
            assert after >= before + delta
            assert before > 200 or after >= before
            assert prev not in {"A", "A_ban"}
            if prev in {"B", "B_ban", "C"}:
                assert kind in {"A", "A_ban"}
            assert prev != "neutral" or kind != "neutral"
            if after == before - 2:
                assert kind == "A" and remember
                assert max(map(len, cols.values())) <= 4
                preferred = remember[0]
                loss_two = True
            prev = kind
            stats["fives"] += 1
    assert not loss_two
    finish(seeds)
    assert 113 * seeds <= 22 * n
    assert 41 * seeds <= 8 * n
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
        ("A_ban", [{0, 1, 2, 4}, {1, 3, 5, 6}]),
        ("B_ban", [{0, 1, 3, 4}, {1, 2, 3, 5}]),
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
            shared = 2 * m if expected in {"B", "B_ban"} else None
            if expected == "A_ban":
                columns.append({0, 2, 10})
                isolated.remove(10)
                touched = touched[2:]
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


def check_two_losses_in_a():
    # Two blocks with specified matching contacts. Connect their ordinary
    # columns through a long cubic strip. J has three low neighbours at
    # the far end. Require that the next round really is a distant six.
    rng = Random(3592)

    def fill(initial):
        missing = [
            i for i in range(24) for _ in range(3 - sum(i in col for col in initial))
        ]
        for _ in range(1000):
            rng.shuffle(missing)
            rest = [set(missing[k:k + 3]) for k in range(0, len(missing), 3)]
            if all(len(col) == 3 for col in rest):
                return initial + rest
        raise AssertionError("could not complete the ordinary columns")

    def join(first, second):
        x = rng.choice(sorted(first[-1]))
        y = rng.choice(sorted(second[-2]))
        first[-1].remove(x)
        second[-2].remove(y)
        first[-1].add(y + len(first))
        second[-2].add(x - len(first))

    for _ in range(1500):
        start = fill([
            {0, 1}, {2, 3}, {0, 2, 4}, {1, 5, 6}, {3, 7, 8},
            {0, 2, 9, 10}, {1, 3, 11, 12},
        ])
        end = fill([
            {0, 2, 4}, {0, 1}, {2, 3}, {4, 5},
            {0, 3, 6, 7}, {2, 5, 8, 9}, {1, 4, 10, 11},
        ])
        middle = [{k, (k + 1) % 64, (k + 2) % 64} for k in range(64)]
        join(start, middle)
        start[-1], start[-2] = start[-2], start[-1]
        middle[2], middle[-2] = middle[-2], middle[2]
        join(start, middle)
        middle = middle[32:] + middle[:32]
        end[-2], end[-1] = end[-1], end[-2]
        join(middle, end)
        cols = start + [{x + 24 for x in col} for col in middle]
        cols.extend({x + 88 for x in col} for col in end)
        cols.insert(0, cols.pop(88))
        a = {
            i: sum(1 << j for j, col in enumerate(cols) if i in col)
            for i in range(112)
        }
        inv = inverse(a)
        if not inv or not inv[0] & 1:
            continue
        # The six-row direct summand has one low edge and no multiple
        # contact. Its copies put the total above the small cutoff.
        for _ in range(201):
            n = len(a)
            a.update({n + i: x << n for i, x in enumerate((7, 11, 22, 50, 44, 56))})
        remember = []
        assert sum(len(x) <= 2 for x in view(a)[1].values()) == 206
        n = len(a)
        assert step(a, remember=remember) == (1, "A")
        assert n - len(a) == 5
        _, columns = view(a)
        assert max(map(len, columns.values())) <= 4
        assert sum(len(x) <= 2 for x in columns.values()) == 204
        n = len(a)
        if step(a, preferred=remember[0]) == (1, "tree") and n - len(a) == 6:
            assert sum(len(x) <= 2 for x in view(a)[1].values()) >= 200
            assert inverse(a)
            return
    raise AssertionError("missing A loss of two followed by a seeded six")


def check_balance():
    for f in (0, 1):
        for p in range(2 * f, 300):
            for runs in range(p + 1):
                d = p - runs
                allowance = 5 * p + runs
                if f and d <= 2:
                    tail = min(3, runs)
                    assert 5 * (tail + d) + 2 * tail <= 200
                    allowance -= 4 * tail
                    if p >= 3:
                        assert 7 * d + 8 * tail >= 19
                    elif runs == 2:
                        allowance = 2 + 1
                    elif runs == 1:
                        allowance = max(4, 1 + 5, 2 + 2)
                good = (2 * (allowance - 3 * f) + runs) // 3
                if runs == 0:
                    good = 0
                s = f + good + 2 * runs + p
                assert 3 * s <= 22 * (p - f)
                assert 113 * s <= 22 * (5 * s + p - f)
    theta = Fraction(22, 113)
    assert theta * (1 - Fraction(347, 2405)) == Fraction(45276, 271765)
    assert 1 - theta + theta * Fraction(833, 2405) == Fraction(237181, 271765)
    assert Fraction(1, 6) - Fraction(45276, 271765) == Fraction(109, 1630590)


def main():
    check_matching_cases()
    check_two_losses_in_a()
    check_balance()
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
