"""Check paired activations using literal positive words and integer determinants."""

from itertools import permutations, product
from random import Random


def compose(p, q):
    return tuple(p[i] for i in q)


def cycles(p):
    seen = set()
    answer = []
    for i in range(len(p)):
        if i not in seen:
            answer.append([])
            while i not in seen:
                seen.add(i)
                answer[-1].append(i)
                i = p[i]
    return answer


def components(p, q):
    seen = set()
    result = []
    for i in range(len(p)):
        if i in seen:
            continue
        part = [i]
        seen.add(i)
        for j in part:
            for k in (p[j], q[j]):
                if k not in seen:
                    part.append(k)
                    seen.add(k)
        result.append(sorted(part))
    return result


def det(rows):
    a = [r.copy() for r in rows]
    n, divisor, sign = len(a), 1, 1
    for i in range(n - 1):
        j = next((j for j in range(i, n) if a[j][i]), None)
        if j is None:
            return 0
        if i != j:
            a[i], a[j] = a[j], a[i]
            sign *= -1
        for j in range(i + 1, n):
            for k in range(i + 1, n):
                a[j][k], rem = divmod(a[i][i] * a[j][k] - a[i][k] * a[j][i], divisor)
                assert not rem
        divisor = a[i][i]
    return sign * a[-1][-1]


def check_words(u, t, active):
    n = len(u)
    h = compose(t, u)
    rows = cycles(u)
    assert sorted(u) == sorted(t) == list(range(n))
    for side, block in active:
        assert side in "ht" and block in cycles(h if side == "h" else t)
    matrix = [[len(set(row) & set(c)) for _, c in active] for row in rows]
    words = {}
    for side, p in (("h", h), ("t", t)):
        for block in cycles(p):
            r = 1 + (len(block) if (side, block) in active else 0)
            for i in block:
                j, word = i, []
                for _ in range(r):
                    j = p[j]
                    word.append(j)
                assert j == p[i]
                words[side, i] = word
            for i in block:
                monodromy = words[side, i][:-1]
                assert words[side, p[i]][:-1] == monodromy[1:] + monodromy[:1]
    pairs = [(words["h", i], words["t", i]) for i in range(n)]
    for i, (left, right) in enumerate(pairs):
        assert left[-1] == t[u[i]] and right[-1] == t[i]
    literal = [[a.count(j) - b.count(j) for j in range(n)] for a, b in pairs]
    value = abs(det(literal))
    if len(active) == len(rows):
        assert value == det(matrix) ** 2
    elif len(active) < len(rows):
        assert value == 0
    return pairs, value


def batch(u, t, starts):
    """Read both marked cycles forward, testing contacts without cycle names."""
    h = compose(t, u)
    active, pairs = [], []
    for p, q in starts:
        pair = []
        for side, v, start in (("h", h, p), ("t", t, q)):
            block = next(c for c in cycles(v) if start in c)
            assert (side, block) not in active
            active.append((side, block))
            j = block.index(start)
            pair.append([(side, i) for i in block[j:] + block[:j]])
        pairs.append(pair)
    rows = cycles(u)
    assert len(active) == len(rows)
    where = {x: j for j, row in enumerate(rows) for x in row}
    marked = {(side, x) for side, c in active for x in c}
    lists = [[(s, i) for i in row for s in "th" if (s, i) in marked] for row in rows]
    for a, b in pairs:
        assert abs(len(a) - len(b)) == 1
        assert set(lists[where[a[0][1]]]) == {a[0], b[0]}
    surplus = []
    for a, b in pairs:
        size = min(len(a), len(b))
        for j, (hp, tq) in enumerate(zip(a, b)):
            row = lists[where[hp[1]]]
            i, k = row.index(hp), row.index(tq)
            forward = (i + 1) % len(row) == k
            backward = (k + 1) % len(row) == i
            assert forward or (j == size - 1 and backward)
            row.remove(hp)
            row.remove(tq)
        surplus.append(max((a, b), key=len)[-1])
    for x in surplus:
        assert lists[where[x[1]]] == [x]
    words, value = check_words(u, t, active)
    assert value == 1
    check_decoder(u, t, pairs)
    return words


def decode(u, v, initial, surplus, primary, successors, flags):
    mate = {}
    for row in cycles(v):
        stack = []
        for i in row:
            for side in "ht":
                x = (side, i)
                if x not in flags:
                    continue
                if flags[x]:
                    stack.append(x)
                else:
                    y = stack.pop()
                    mate[x], mate[y] = y, x
        assert not stack

    t, back = {}, {}
    reverse_u = {j: i for i, j in enumerate(u)}

    def install(contact, target):
        side, i = contact
        start = u[i] if side == "h" else i
        i = start
        while True:
            assert i not in t and target not in back
            t[i], back[target] = target, i
            i, target = u[i], v[target]
            if i == start:
                return

    for x in surplus:
        install(x, initial[mate[x]][1])
    pending = set(primary)
    while pending:
        before = len(pending)
        for side, i in sorted(pending):
            j = i
            while (side, j) not in successors:
                if j not in back:
                    break
                j = back[j] if side == "t" else reverse_u[back[j]]
            else:
                install((side, i), j)
                pending.remove((side, i))
        assert len(pending) < before
    return tuple(t[i] for i in range(len(u)))


def check_decoder(u, t, pairs):
    v = [None] * len(u)
    for i in range(len(u)):
        v[t[i]] = t[u[i]]
    index = {
        (side, x): 2 * j + s
        for row in cycles(v)
        for j, x in enumerate(row)
        for s, side in enumerate("ht")
    }
    initial, flags, surplus, successors = {}, {}, [], set()
    for a, b in pairs:
        short, long = sorted((a, b), key=len)
        initial[short[0]] = long[0]
        surplus.append(long[-1])
        successors.add(short[1 % len(short)])
        first, last = sorted((short[0], long[-1]), key=index.get)
        flags[first], flags[last] = True, False
    assert decode(u, v, initial, surplus, set(initial), successors, flags) == tuple(t)


def five_roles(rho, sigma):
    n = len(rho)
    u, t = [None] * (5 * n), [None] * (5 * n)
    for i in range(n):
        p, q, e, d, z = range(5 * i, 5 * i + 5)
        u[p : z + 1] = q, p, d, z, e
        t[q], t[e], t[5 * rho[i] + 4] = e, 5 * rho[i] + 4, q
        t[d], t[p] = p, 5 * sigma[i] + 3
    words = batch(u, t, [(5 * i, 5 * i + 1) for i in range(n)])
    v = [None] * len(u)
    for i in range(len(u)):
        v[t[i]] = t[u[i]]
    assert components(u, v) == [
        [5 * i + j for i in block for j in range(5)] for block in components(rho, sigma)
    ]
    assert len(cycles(compose(u, v))) == sum(
        len(cycles(p)) for p in (rho, sigma, compose(rho, sigma))
    )
    return words


def extended_pair(size, longer_h):
    # Each matched row contains a spare site between the h and t contacts.
    extra = 3 * size
    u, t = [None] * (extra + 1), [None] * (extra + 1)
    for j in range(size):
        p, d, q = 3 * j, 3 * j + 1, 3 * j + 2
        u[p : q + 1] = d, q, p
        t[d], t[q] = (p + 3) % extra, (q + 3) % extra
    for j in range(2, size):
        u[3 * j + 2] = 3 * (j - 1)
    u[5], u[extra] = extra, extra - 3
    if longer_h:
        t[extra - 2], t[extra - 3] = extra, 0
    else:
        t[extra - 1], t[extra] = extra, 2
    spare = iter(sorted(set(range(extra + 1)) - set(t)))
    for i in range(extra + 1):
        if t[i] is None:
            t[i] = next(spare)
    # The matched indices after the first share the terminal row.
    h = compose(t, u)
    lengths = []
    for p, start in ((h, 0), (t, 2)):
        block = next(b for b in cycles(p) if start in b)
        assert block[:size] == list(range(start, extra, 3))
        lengths.append(len(block))
    assert lengths == [size + int(longer_h), size + int(not longer_h)]
    return u, t


def noncommuting(words):
    group = list(permutations(range(3)))
    table = [[group.index(compose(a, b)) for b in group] for a in group]

    def read(letters, word):
        value = 0
        for i in word:
            value = table[value][letters[i]]
        return value

    for y in product(range(6), repeat=len(words)):
        holds = all(read(y, a) == read(y, b) for a, b in words)
        assert holds == (not any(y))


def suffix_instance(length, size, longer_h):
    # One initial row, then one row containing all other matched and
    # unmatched contacts. The suffix order is also its row order.
    n = 3 * length + size
    u = (1, 2, 0, *range(4, n), 3)
    suffix = list(range(3 * length, n))
    h_list = list(range(0, 3 * length, 3)) + (suffix if longer_h else [])
    t_list = list(range(2, 3 * length, 3)) + ([] if longer_h else suffix)
    t = [None] * n
    for i, j in zip(h_list, h_list[1:] + h_list[:1]):
        t[u[i]] = j
    for i, j in zip(t_list, t_list[1:] + t_list[:1]):
        assert t[i] is None
        t[i] = j
    spare = iter(sorted(set(range(n)) - set(t)))
    for i in range(n):
        if t[i] is None:
            t[i] = next(spare)
    pairs, _ = check_words(u, t, [("h", h_list), ("t", t_list)])
    return pairs


def suffix_check(length, size, longer_h):
    pairs = suffix_instance(length, size, longer_h)
    group = list(permutations(range(3)))
    table = [[group.index(compose(a, b)) for b in group] for a in group]
    back = [r.index(0) for r in table]

    def mult(*args):
        out = 0
        for i in args:
            out = table[out][i]
        return out

    def holds(y):
        return all(
            mult(*(y[i] for i in a)) == mult(*(y[i] for i in b)) for a, b in pairs
        )

    solutions = set()
    nonabelian = False
    for x in product(range(6), repeat=size):
        if mult(*x) or any(
            mult(x[i - 2], x[i]) != mult(x[i - 1], x[i - 1]) for i in range(size)
        ):
            continue
        nonabelian |= any(mult(i, j) != mult(j, i) for i in x for j in x)
        w = mult(x[1], back[x[0]])
        last = back[w] if longer_h else w
        insides = []
        value = last
        for _ in range(length - 1):
            g = mult(x[0], back[value])
            insides.insert(0, g)
            value = mult(g, value, back[g])
        first = mult(last, back[mult(*insides)])
        z = [mult(last, first), first, first]
        for g in insides:
            z.extend((x[0], g, g))
        z.extend(x)
        y = [None] * len(z)
        # For active t sites, the last letter of the literal t word is ti.
        for i, (_, right) in enumerate(pairs):
            y[right[-1]] = z[i]
        assert holds(y)
        solutions.add(tuple(y))
    if size == 6:
        assert nonabelian
    if len(pairs) <= 6:
        literal = {y for y in product(range(6), repeat=len(pairs)) if holds(y)}
        assert literal == solutions


def singleton_check(n):
    u = tuple(i ^ 1 for i in range(2 * n))
    t = list(range(2 * n))
    for j in range(n - 1):
        t[2 * j], t[2 * j + 3] = 2 * j + 3, 2 * j
    v = [None] * len(u)
    for i in range(len(u)):
        v[t[i]] = t[u[i]]
    primary = {("t", i) for i in range(0, 2 * n, 2)}
    successors = {("t", t[i]) for _, i in primary}
    assert decode(u, v, {}, [], primary, successors, {}) == tuple(t)


def realize(r, p, types):
    n = len(p)
    r0, p0, roles = list(r), list(p), list(types)
    chosen = []
    for block in cycles(p):
        a, b = len(r0), len(r0) + 1
        r0.extend((b, a))
        p0.extend((a, block[0]))
        p0[block[-1]] = b
        roles.extend(("t" if types[block[0]] == "h" else "h", types[block[0]]))
        chosen.append((a, b))
    u = list(r0)
    spare = {}
    for i, role in enumerate(roles):
        if role == "h":
            spare[i] = len(u)
            u.append(u[i])
            u[i] = spare[i]
    t = [None] * len(u)
    for i, role in enumerate(roles):
        j = p0[i]
        if role == "t":
            t[i] = j
        else:
            t[i], t[spare[i]] = spare[j], j
    h = compose(t, u)
    assert sorted(t) == sorted(u) == list(range(len(u)))
    for i, role in enumerate(roles):
        assert (h if role == "h" else t)[i] == p0[i]
    for i in range(n):
        step = h if roles[i] == "h" else t
        j = step[i]
        while j >= n:
            j = step[j]
        assert j == p[i]
        assert (u[i] if u[i] < n else u[u[i]]) == r[i]

    def chart(a, b):
        v = [None] * len(a)
        for i in range(len(a)):
            v[b[i]] = b[a[i]]
        return (
            len(components(a, v)),
            2 * len(cycles(a)) + len(cycles(compose(a, v))) - len(a),
        )

    assert chart(u, t) == chart(r0, p0) == chart(r, p)
    assert len(u) <= 5 * n
    active = [(roles[b[0]], b) for b in cycles(p0)]
    for side, c in active:
        assert c in cycles(h if side == "h" else t)
    check_words(u, t, active)
    return u, t, active, chosen


def mixed_solution(r, p, types):
    u, t, active, chosen = realize(r, p, types)
    pairs, _ = check_words(u, t, active)
    group = list(permutations(range(3)))
    table = [[group.index(compose(a, b)) for b in group] for a in group]
    back = [r.index(0) for r in table]

    def mult(*args):
        out = 0
        for i in args:
            out = table[out][i]
        return out

    for x in product(range(6), repeat=len(r)):
        if any(mult(x[c], x[r[p[c]]]) != mult(x[r[c]], x[p[c]]) for c in range(len(r))):
            continue
        if any(
            mult(*(x[c] if types[c] == "t" else x[r[c]] for c in block))
            for block in cycles(p)
        ):
            continue
        z = [None] * len(u)
        for i, side in enumerate(types):
            z[i] = x[i]
            if side == "h":
                z[u[i]] = x[r[i]]
        for (a, b), block in zip(chosen, cycles(p)):
            c = block[0]
            value = mult(x[r[c]], back[x[c]])
            if types[c] == "t":
                z[a], z[u[a]], z[b] = mult(value, value), value, value
            else:
                value = back[value]
                z[a], z[b], z[u[b]] = value, mult(value, value), value
        y = [None] * len(z)
        for i, j in enumerate(t):
            y[j] = z[i]
        assert all(
            mult(*(y[i] for i in left)) == mult(*(y[i] for i in right))
            for left, right in pairs
        )


def check_realization():
    rng = Random(1984)
    for n in range(1, 10):
        for _ in range(8):
            r, p = (rng.sample(range(n), n) for _ in range(2))
            roles = [None] * n
            for block in cycles(p):
                side = rng.choice("ht")
                for i in block:
                    roles[i] = side
            if n <= 4:
                mixed_solution(r, p, roles)
            else:
                realize(r, p, roles)


def main():
    noncommuting(five_roles((0,), (0,)))
    singleton_check(12)
    check_realization()
    for longer_h in (False, True):
        for length, size in ((1, 2), (1, 3), (4, 6)):
            suffix_check(length, size, longer_h)
    rng = Random(317)
    for n in (2, 3, 5, 8):
        identity = tuple(range(n))
        shift = identity[1:] + (0,)
        five_roles(identity, shift)
        five_roles(shift, identity)
        for _ in range(4):
            five_roles(*(tuple(rng.sample(identity, n)) for _ in range(2)))
    for side in (False, True):
        for size in (2, 3, 4, 8):
            batch(*extended_pair(size, side), [(0, 2)])
    for n in range(1, 13):
        for _ in range(25):
            u, t = (rng.sample(range(n), n) for _ in range(2))
            choices = [
                (s, c) for s, p in (("h", compose(t, u)), ("t", t)) for c in cycles(p)
            ]
            active = rng.sample(choices, min(len(choices), len(cycles(u))))
            check_words(u, t, active)
    print(
        "Checked contacts, decoding, determinant squares, joint orbits and noncommuting suffixes."
    )


if __name__ == "__main__":
    main()
