"""Verify the local group identities and the tree-conjugator criterion."""

from itertools import permutations
from collections import Counter
from random import Random


def inverse(p):
    v = [None] * len(p)
    for i, j in enumerate(p):
        v[j] = i
    return tuple(v)


def cycles(p):
    seen = set()
    result = []
    for start in range(len(p)):
        if start in seen:
            continue
        orbit = []
        i = start
        while i not in seen:
            seen.add(i)
            orbit.append(i)
            i = p[i]
        result.append(tuple(orbit))
    return result


def conjugate(a, w):
    v = inverse(w)
    return tuple(v[a[j]] for j in w)


def transitive(a, b):
    seen, stack = {0}, [0]
    while stack:
        i = stack.pop()
        for j in (a[i], b[i]):
            if j not in seen:
                seen.add(j)
                stack.append(j)
    return len(seen) == len(a)


def tree_conjugator(a, e):
    """Peel a pendant A-cycle; all input A-cycles have length at least two."""
    ac = cycles(a)
    if len(ac) == 1:
        return tuple(range(len(a))) if a == e else None
    for c in ac:
        cs = set(c)
        for b in cycles(e):
            common = cs.intersection(b)
            if len(b) != len(c) or len(common) != len(c) - 1:
                continue
            x, = cs - common
            y, = set(b) - common
            def replace(j):
                return x if j == y else j
            if any(a[replace(j)] != replace(e[j]) for j in b):
                continue
            keep = [j for j in range(len(a)) if j not in cs]
            index = {j: i for i, j in enumerate(keep)}
            aa = tuple(index[a[j]] for j in keep)
            def reduced_e(j):
                nxt = e[x if j == y else j]
                return index[y if nxt == x else nxt]
            ee = tuple(reduced_e(j) for j in keep)
            reduced = tree_conjugator(aa, ee)
            if reduced is not None:
                w = list(range(len(a)))
                for j in keep:
                    w[j] = keep[reduced[index[j]]]
                w[x], w[y] = w[y], x
                return tuple(w)
    return None


def test_pruning():
    checks = 0
    for n in range(2, 8):
        ps = list(permutations(range(n)))
        representatives = {}
        for a in ps:
            profile = tuple(sorted(map(len, cycles(a))))
            if min(profile) >= 2:
                representatives[profile] = a
        for profile, a in representatives.items():
            targets = {conjugate(a, w) for w in ps
                       if transitive(a, w) and len(cycles(w)) + len(profile) == n + 1}
            for e in ps:
                if tuple(sorted(map(len, cycles(e)))) != profile:
                    continue
                w = tree_conjugator(a, e)
                assert (w is not None) == (e in targets)
                if w is not None:
                    assert conjugate(a, w) == e and transitive(a, w)
                    assert len(cycles(w)) + len(profile) == n + 1
                checks += 1
    return checks


def multiply(*words):
    result = []
    for word in words:
        for letter in word:
            if result and result[-1] == -letter:
                result.pop()
            else:
                result.append(letter)
    return tuple(result)


def inv(word):
    return tuple(-x for x in reversed(word))


def check_transport():
    p, q = (1,), (2,)
    for first_a in (False, True):
        previous, current = q, p
        for length in range(1, 49):
            at_a = first_a == (length % 2 == 1)
            if at_a:
                following = multiply(inv(previous), current)
            else:
                following = multiply(current, inv(previous))
            if length % 3 == 0:
                assert (current, following) == ((q, p) if length % 2 == 0
                                                else (inv(q), inv(p)))
            else:
                def exponent(w):
                    return sum(1 if letter > 0 else -1 for letter in w)
                assert abs(exponent(current) - exponent(following)) == 1
            previous, current = current, following


def cross_block(pairs, rng):
    word = [0, 1, 0, 1]
    for i in range(1, pairs):
        gap = rng.randrange(1, len(word))
        pair = [2*i, 2*i+1]
        word = pair + word[:gap] + pair + word[gap:]
    return word


def make_core(pairs, rng):
    left = cross_block(pairs, rng)
    m = max(left) + 1
    word = [m] + left + [m, m+1, m+2, m+1, m+2]
    h = len(word)//2 - 1
    slots, rotations = [], []
    for i in range(h):
        order = []
        if i:
            order.append(("back", i))
        arity = 3 if i in (0, h-1) else 2
        for _ in range(arity):
            dart = ("slot", len(slots))
            slots.append(dart)
            order.append(dart)
        if i + 1 < h:
            order.append(("forth", i))
        rotations.append(order)
    edges = [(("forth", i), ("back", i+1)) for i in range(h-1)]
    pending, special = {}, set()
    for dart, symbol in zip(slots, word, strict=True):
        if symbol in pending:
            if symbol in (0, m+1):
                special.add(len(edges))
            edges.append((pending.pop(symbol), dart))
        else:
            pending[symbol] = dart
    return rotations, edges, special


def expand_core(rotations, edges, special):
    h = len(rotations)
    loc = {d: i for i, rotation in enumerate(rotations) for d in rotation}
    aa, dd, tips = [], [], {}
    n = 0
    for i, (u, v) in enumerate(edges):
        first_a, last_a = loc[u] < h//2, loc[v] < h//2
        length = (6 if first_a == last_a else 3) + (2 if i in special else 0)
        tips[u], tips[v] = n, n+length-1
        for j in range(length-1):
            at_a = first_a == (j % 2 == 1)
            (aa if at_a else dd).append((n+j, n+j+1))
        n += length
    for i, rot in enumerate(rotations):
        orbit = [tips[t] for t in rot]
        (aa if i < h//2 else dd).append(orbit if i < h//2 else orbit[::-1])
    def build(parts):
        p = [None]*n
        for orbit in parts:
            for i, j in enumerate(orbit):
                assert p[j] is None
                p[j] = orbit[(i+1)%len(orbit)]
        assert None not in p
        return tuple(p)
    return build(aa), build(dd)


def check_relations(a, d):
    # Read the actual rows along every chain. Keep the two terminal equations.
    di = inverse(d)
    high_a = {j for c in cycles(a) if len(c) > 2 for j in c}
    high_d = {j for c in cycles(d) if len(c) > 2 for j in c}
    active = {j+1 for j in high_a | high_d}
    seen, rows = set(), []
    for start in sorted(high_a | high_d):
        if start in seen:
            continue
        j = start
        at_a = j in high_a
        previous = ((a[j] if at_a else di[j]) + 1,)
        current = (j+1,)
        while True:
            assert j not in seen
            seen.add(j)
            if at_a:
                following = multiply(inv(previous), current)
                k = di[j]
                terminal = j in high_d
            else:
                following = multiply(current, inv(previous))
                k = a[j]
                terminal = j in high_a
            if terminal:
                rows.extend([multiply((-(j+1),), current),
                             multiply((-(k+1),), following)])
                break
            previous, current = current, following
            j, at_a = k, not at_a
    assert len(seen) == len(a)
    while True:
        solved = None
        for row in sorted((r for r in rows if r), key=len):
            counts = Counter(map(abs, row))
            for i, x in enumerate(row):
                if counts[abs(x)] == 1:
                    tail = multiply(row[i+1:], row[:i])
                    solved = (row, abs(x), inv(tail) if x > 0 else tail)
                    break
            if solved:
                break
        if solved is None:
            assert not active and not any(rows)
            return
        row, x, sol = solved
        active.remove(x)
        rows.remove(row)
        rows = [multiply(*(sol if y == x else inv(sol) if y == -x else (y,) for y in r))
                for r in rows]


def check_six_blocks():
    # Expand all Schreier labels in the original free basis a,t.
    a, t = (1,), (2,)
    u = [(), (), t*3]
    x = [multiply(t*i, a, a, inv(t*i)) for i in range(3)]
    y = [multiply(t*i, a, t, inv(t*((i-1)%3) + a)) for i in range(3)]
    w = multiply(t, a, inv(t), a, t)
    b = [multiply(u[i], inv(y[(i+2)%3]), x[(i+2)%3], u[(i+2)%3])
         for i in range(3)]
    c = [multiply(y[i], x[(i-1)%3], inv(u[(i-2)%3]), y[(i-2)%3])
         for i in range(3)]
    for i in range(3):
        top = t*i
        bottom = top + a
        assert b[i] == multiply(top, w, inv(top))
        assert c[i] == multiply(bottom, w, inv(bottom))
        assert y[i] == multiply(x[i], u[i], inv(b[(i+1)%3]), u[(i+1)%3])


if __name__ == "__main__":
    check_six_blocks()
    check_transport()
    rng = Random(73)
    for pairs in range(1, 9):
        for _ in range(3):
            rot, edges, special = make_core(pairs, rng)
            a, d = expand_core(rot, edges, special)
            assert sorted(map(len, cycles(a))) == sorted(map(len, cycles(d)))
            assert transitive(a, d)
            e = conjugate(d, tuple(a[j] for j in d))
            assert transitive(a, e)
            check_relations(a, d)
    print("Verified 24 diagrams, both orientations through length 48, and",
          test_pruning(), "pruning decisions against complete conjugator search.")
