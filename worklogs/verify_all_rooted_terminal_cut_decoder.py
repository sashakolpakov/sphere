"""Check the local decoder in the three-return-tree counting proof.

Exhaust all old permutation pairs on at most four slots, all two packet
gaps, and all cofacial terminal cuts killing the sole fresh generator.
This checks the local recurrence, not a census of sphere triangulations.
"""

from itertools import permutations, product


def inverse(p):
    result = [0] * len(p)
    for i, j in enumerate(p):
        result[j] = i
    return result


def insert(p, predecessor, letters):
    result = list(p) + list(range(len(p), len(p) + len(letters)))
    successor = p[predecessor]
    for letter in letters:
        result[predecessor] = letter
        predecessor = letter
    result[predecessor] = successor
    return result


def walk(p, a, distance):
    if distance < 0:
        return walk(inverse(p), a, -distance)
    for _ in range(distance):
        a = p[a]
    return a


def interval(p, a, b):
    row = [a]
    while row[-1] != b:
        next_letter = p[row[-1]]
        if next_letter == a:
            return None
        row.append(next_letter)
    return row


def cycle_size(p, a):
    size, b = 1, p[a]
    while b != a:
        size += 1
        b = p[b]
    return size


def endpoint(p, fixed, length, forward):
    if not 1 <= length <= cycle_size(p, fixed):
        return None
    return walk(p, fixed, (length - 1) * (1 if forward else -1))


def decode(U, V, p, classes, lengths):
    """Use just the corner classes and queried inclusive-child lengths.

    Tree-node lookup is addressed separately in the proof: each queried
    row node is named by an already known old corner, or the known U/Q
    root. Incorrect candidate branches may query a different node. The
    length supplied here is the actual branch's value; every branch has
    at most the same two local candidate choices for any supplied value.
    """
    n = len(U)
    x, y = n, n + 1
    a_class, b_class, d_class = classes
    Lu, Lv, Lq = lengths
    q = U[p]
    Ui = inverse(U)
    Q = [V[Ui[i]] for i in range(n)]
    Q0 = insert(Q, q, [x])
    Up = insert(U, p, [x, y])

    def matches(a, category):
        return a is not None and (a < n if category == 0 else a == n + category - 1)

    def gap_from_y_predecessor(predecessor):
        # In Q0, t=q corresponds to the y gap after x, not after q.
        if predecessor == q:
            return None
        t = q if predecessor == x else predecessor
        return Ui[t]

    def y_after_known(start, length):
        if not 2 <= length <= cycle_size(Q0, start) + 1:
            return None
        return gap_from_y_predecessor(walk(Q0, start, length - 2))

    def y_before_known(end, length):
        if not 2 <= length <= cycle_size(Q0, end) + 1:
            return None
        return gap_from_y_predecessor(walk(Q0, end, -(length - 1)))

    result = set()
    if d_class:
        d = n + d_class - 1
        a = endpoint(Up, d, Lu, False)
        if not matches(a, a_class):
            return result
        if b_class == 0:
            for removed in (0, 1):
                b = endpoint(Q0, a, Lq - removed, False)
                if not matches(b, 0):
                    continue
                r = endpoint(V, b, Lv - (2 if d == x else 1), True)
                if r is not None:
                    result.add((r, a, b, d))
        elif b_class == 2:
            r = y_before_known(a, Lq)
            if r is not None:
                result.add((r, a, y, d))
        else:
            assert a == y
            r = y_after_known(x, Lq)
            if r is not None:
                result.add((r, y, x, d))
    elif a_class == 2:
        d = endpoint(Up, y, Lu, True)
        if not matches(d, 0):
            return result
        if b_class == 0:
            for removed in (0, 2):
                b = endpoint(V, d, Lv - removed, False)
                if matches(b, 0):
                    r = y_after_known(b, Lq)
                    if r is not None:
                        result.add((r, y, b, d))
        else:
            assert b_class == 2
            old_length = Lv - 2
            if 1 <= old_length <= cycle_size(V, d):
                result.add((walk(V, d, -old_length), y, y, d))
    else:
        assert b_class == 1
        candidates = ([x] if a_class == 1 else
                      [endpoint(Q0, x, Lq - removed, True) for removed in (0, 1)])
        for a in candidates:
            if not matches(a, a_class):
                continue
            d = endpoint(Up, a, Lu, True)
            if not matches(d, 0):
                continue
            old_length = Lv - 1
            if 1 <= old_length <= cycle_size(V, d):
                result.add((walk(V, d, -old_length), a, x, d))
    assert len(result) <= 2
    return result


def main():
    total = 0
    special = {"same_gap": 0, "pivot_at_root_gap": 0,
               "a_equals_d": 0, "b_equals_d": 0}
    phases = set()
    for n in range(1, 5):
        local = 0
        x, y = n, n + 1
        for U, V in product(permutations(range(n)), repeat=2):
            Ui = inverse(U)
            Q = [V[Ui[i]] for i in range(n)]
            for p, r in product(range(n), repeat=2):
                Up = insert(U, p, [x, y])
                Vp = insert(V, r, [y, x])
                Upi = inverse(Up)
                Qp = [Vp[Upi[i]] for i in range(n + 2)]
                q, t = U[p], U[r]
                Q0 = insert(Q, q, [x])
                assert Qp == insert(Q0, x if t == q else t, [y])
                I = {(a, d): interval(Up, a, d)
                     for a, d in product(range(n + 2), repeat=2)}
                J = {(b, d): interval(Vp, b, d)
                     for b, d in product(range(n + 2), repeat=2)}
                K = {(b, a): interval(Qp, b, a)
                     for b, a in product(range(n + 2), repeat=2)}
                weight = [0] * n + [1, -1]
                for a, b, d in product(range(n + 2), repeat=3):
                    us, vs, qs = I[a, d], J[b, d], K[b, a]
                    if us is None or vs is None or qs is None:
                        continue
                    relation = sum(weight[i] for i in us) - sum(weight[i] for i in vs)
                    classes = tuple(0 if i < n else i - n + 1 for i in (a, b, d))
                    predicted = ((a != y and b != x) or (a == y and b == x)
                                 if d >= n else
                                 (a == y and b != x) or (a != y and b == x))
                    assert (abs(relation) == 1) == predicted
                    if abs(relation) != 1:
                        continue
                    phases.add(classes)
                    candidates = decode(U, V, p, classes, (len(us), len(vs), len(qs)))
                    assert (r, a, b, d) in candidates, (U, V, p, r, a, b, d, candidates)
                    local += 1
                    special["same_gap"] += p == r
                    special["pivot_at_root_gap"] += d == p
                    special["a_equals_d"] += a == d
                    special["b_equals_d"] += b == d
        total += local
        print(f"n={n}: {local} successful local cuts checked")
    print(f"PASS: {total} cuts, {len(phases)} successful corner-class patterns; {special}")


if __name__ == "__main__":
    main()
