"""Check signed occurrence substitutions in the positive Klein cube."""

from itertools import product

from verify_batched_rotation_faces import cyclic_reduce
from verify_cross_cycle_label_exchanges import reduced_group, s3_homs
from verify_five_directed_returns import parts
from verify_uniform_eight_cycle import cycles, inv, inverse, mul, perm


# Slots are one-based in this check, with singleton 1.
def sign(i):
    return 1 if i > 0 else -1


def canonical(w):
    return min(
        (tuple(u[i:] + u[:i]) for u in (w, inverse(w)) for i in range(len(w))),
        default=(),
    )


def relations(orders, words, project):
    prev = {x: row[i - 1] for row in orders for i, x in enumerate(row)}
    key = {x: min(row) for row in orders for x in row} if project else prev
    if project:
        return [[1] * 3] + [[sign(x) * key[abs(x)] for x in row] for row in words]
    return [[prev[1], 1, 1]] + [
        row[:i] + [sign(x) * prev[abs(x)]] + row[i + 1 :]
        for row in words
        for i, x in enumerate(row)
    ]


def substitute(relators, images):
    changes = {**images, **{-x: inverse(w) for x, w in images.items()}}
    return sorted(
        canonical(z)
        for r in relators
        if (z := cyclic_reduce(y for x in r for y in changes.get(x, [x])))
    )


def merge(orders, words, pair):
    (u, v) = pair
    tails = {}
    others = []
    for row in words:
        if not any(abs(x) in pair for x in row):
            others.append(row)
            continue
        slot = next(x for x in row if abs(x) in pair)
        positive = row if slot > 0 else inverse(row)
        i = positive.index(abs(slot))
        tails[abs(slot)] = positive[i + 1 :] + positive[:i]
    b, d = tails[u], tails[v]
    new = [r for r in orders if r != pair], others + [b + inverse(d)]
    for project in (False, True):
        if project:
            key = {x: min(r) for r in orders for x in r}
            images = {min(pair): [sign(x) * key[abs(x)] for x in inverse(b)]}
        else:
            images = {u: inverse(d), v: inverse(b)}
        left = substitute(relations(orders, words, project), images)
        assert left == substitute(relations(*new, project), {})
    return new


def leaf(orders, words, u):
    row = next(r for r in words if any(abs(x) == u for x in r))
    positive = row if u in row else inverse(row)
    i = positive.index(u)
    tail = positive[i + 1 :] + positive[:i]
    drop = {abs(x) for x in row}
    images = {}
    new = []
    for r in orders:
        if u in r:
            assert r == [u]
            continue
        rest = [x for x in r if x not in drop]
        if rest:
            new.append(rest)
        # If every slot disappears, retain one common free generator.
        last = rest[-1] if rest else min(r)
        for x in r:
            if x in drop:
                images[x] = [last]
            else:
                last = x
    images[u] = [sign(x) * images[abs(x)][0] for x in inverse(tail)]
    left = substitute(relations(orders, words, False), images)
    assert left == substitute(relations(new, [r for r in words if r != row], False), {})


def profile(orders, words):
    n = sum(map(len, orders))
    assert sorted(abs(x) for row in words for x in row) == list(range(2, n + 1))
    rotation = perm(
        2 * n, *[[j - 1 + k for j in row] for row in orders for k in [0, n]]
    )
    edges = perm(
        2 * n,
        *[
            (abs(x) - 1 + n * (x < 0), abs(y) - 1 + n * (y > 0))
            for row in [[1], *words]
            for x, y in zip(row, row[1:] + row[:1])
        ],
    )
    return len(parts(rotation, edges)), cycles(rotation) - n + cycles(
        mul(rotation, edges)
    )


def expand(orders, words):
    # Repeatedly cut a rainbow ear. The two new diagonal signs are opposite.
    n = sum(map(len, orders))
    triangles, diagonals = [], []
    for row in words:
        while len(row) > 3:
            for i in range(len(row)):
                t = row[i:] + row[:i]
                if sign(t[0]) != sign(t[1]):
                    continue
                e = sign(t[0])
                rest = [-e * (n + 2), *t[2:]]
                if any(sign(x) == sign(rest[j - 1]) for j, x in enumerate(rest)):
                    break
            else:
                raise AssertionError(row)
            triangles.append([t[0], t[1], e * (n + 1)])
            diagonals.append([n + 1, n + 2])
            n += 2
            row = rest
        triangles.append(row)
    positive = [row if row[0] > 0 else inverse(row) for row in triangles]
    assert all(len(r) == 3 and min(r) > 0 for r in positive)
    lifted = orders + diagonals
    shape = profile(orders, words)
    assert profile(lifted, positive) == shape
    c = perm(n, *[[i - 1 for i in r] for r in lifted])
    w = perm(n, *[[i - 1 for i in r] for r in positive])
    d = mul(inv(w), c, w)
    assert cycles(w) == cycles(c) and n == 3 * cycles(w) - 2
    assert shape == (len(parts(c, d)), 2 * cycles(c) - n + cycles(mul(c, d)))
    actual = [[inv(c)[i] + 1, w[i] + 1, w[w[i]] + 1] for i in range(n)]
    assert substitute(actual, {}) == substitute(relations(lifted, positive, False), {})
    for diagonal in diagonals:
        lifted, positive = merge(lifted, positive, diagonal)
    assert lifted == orders
    assert sorted(map(canonical, positive)) == sorted(map(canonical, words))
    return shape == (1, 2)


def cancellations(orders, words):
    tokens = {}
    goals = set(range(len(words) + 1))
    for j, row in enumerate([[1], *words]):
        # Verify (2) by substitution at each slot in a free group.
        for k, t in enumerate(row):
            x = abs(t)
            y = abs(row[(k + 1) % len(row)])
            tokens[x] = ((x, y) if t > 0 else (-y, -x), j)
            rest = row[k + 1 :] + row[:k] if j else [1, 1]
            pre = inverse(rest) if t > 0 else rest
            left, right = [x] + inverse(pre), inverse(pre) + [x]
            assert left == ([x, *rest] if t > 0 else inverse(rest + [t]))
            assert right == ([*rest, x] if t > 0 else inverse([t] + rest))
    changed = True
    while changed:
        changed = False
        for order in orders:
            for pole in range(2):
                seq = order if pole else order[::-1]
                reduced = cyclic_reduce(
                    tokens[i][0][pole] for i in seq if tokens[i][1] in goals
                )
                if len(reduced) == 1:
                    goals.remove(tokens[abs(reduced[0])][1])
                    changed = True
    return goals <= {0}


def main():
    # The example has no nonroot letter of degree one.
    orders, words = [[1, 2], [3, 5, 6], [4, 7]], [[2, 3, 4], [5, 6, 7]]
    assert profile(orders, words) == (1, 2)
    small = merge(orders, words, orders[-1])
    assert small == ([[1, 2], [3, 5, 6]], [[2, 3, -6, -5]])
    assert cancellations(*small)
    assert expand([[1, 2], [3, 4, 5]], [[2, 3, -5, -4]])
    for project in (True, False):
        raw = relations(orders, words, project)
        if project:
            phi = {1: 1, 3: 2, 4: 3}
            raw = [[phi[j] for j in row] for row in raw]
        active, rows = reduced_group(3 if project else 7, raw)
        assert s3_homs(active, rows) == 3
    for signs in product((-1, 1), repeat=4):
        leaf(
            [[1, 2, 5], [3], [4, 6], [7, 8]],
            [[x * y for x, y in zip([2, 3, 4, 5], signs)] + [7, 8], [-6]],
            3,
        )
    count = valid = proved = 0
    for size in range(3, 9):
        for signs in product((-1, 1), repeat=size):
            if sum(signs) % 3 or all(x != signs[i - 1] for i, x in enumerate(signs)):
                continue
            f = [x * (i + 2) for i, x in enumerate(signs)]
            for k in range(2, size + 1):
                slots = list(range(2, size + 2))
                for order in (slots[k - 1 :], slots[k - 1 :][::-1]):
                    orders = [[1] + slots[: k - 1], order]
                    count += 1
                    valid += expand(orders, [f])
                    if cancellations(orders, [f]):
                        proved += 1
                        a, b = reduced_group(size + 1, relations(orders, [f], False))
                        if len(a) <= 3:
                            # Project to contiguous generator numbers.
                            h = [[1, 1, 1], [sign(x) * (1 + (abs(x) > k)) for x in f]]
                            assert s3_homs(a, b) == s3_homs([1, 2], h), (
                                orders,
                                f,
                                a,
                                b,
                                h,
                                s3_homs(a, b),
                                s3_homs([1, 2], h),
                            )
    print(
        f"Checked {count} marked inverses, {valid} connected plane systems, {proved} cancellations."
    )


if __name__ == "__main__":
    main()
