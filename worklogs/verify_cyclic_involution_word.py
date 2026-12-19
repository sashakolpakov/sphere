"""Test the cyclic word and decoder against direct free-product return words."""

from collections import Counter, defaultdict
from itertools import combinations, product

from verify_complementary_matching_forests import orbit_labels
from verify_matching_free_product import factors
from verify_open_alternating_face_forests import involutions
from verify_positive_tree_branch_extension import cycles, inverse
from verify_seven_block_lifts import mul


def independent(rows):
    piv = {}
    for i, v in enumerate(rows):
        while v:
            k = v.bit_length()
            if k not in piv:
                piv[k] = (v, i)
                break
            v ^= piv[k][0]
    return [i for v, i in piv.values()]


def parity(v):
    return v.bit_count() % 2


def circuit_words(d, j, edges):
    t = mul(d, d)
    other = mul(t, j, inverse(t))
    orbits = orbit_labels(j, other)
    paths = {orbits[i] for i in range(len(j)) if j[i] == i or other[i] == i}
    for b in sorted(set(orbits) - paths):
        mask = sum(1 << i for i, h in enumerate(orbits) if h == b)
        row = sum(
            1 << k
            for k, (a, _) in enumerate(edges)
            if (orbits[a] == b) ^ (orbits[t[a]] == b)
        )
        yield mask, row


def intersection(edges):
    return [
        sum(1 << i for i, (x, y) in enumerate(edges) if (a < x < b) ^ (a < y < b))
        for a, b in edges
    ]


def linear_combination(bits, rows):
    z = 0
    for i, row in enumerate(rows):
        if bits >> i & 1:
            z ^= row
    return z


def signature(s, i):
    return s[i], s[(i + 2) % len(s)]


def column(s, i):
    a, b = signature(s, i)
    return ((1 << a) ^ (1 << b)) >> 1


def form(s, r):
    x = [column(s, i) for i in range(len(s))]
    mask = [sum(1 << i for i, v in enumerate(x) if v >> k & 1) for k in range(r)]
    out = []
    for a in mask:
        row = 0
        for k, b in enumerate(mask):
            half = (a & b).bit_count()
            assert half % 2 == 0
            upper = sum((b >> (i + 1)).bit_count() for i in range(len(s)) if a >> i & 1)
            row |= ((half // 2 + upper) % 2) << k
        out.append(row)
    return out


def noncrossing(rest, remnant):
    if not rest:
        yield tuple(remnant)
        return
    i = rest[0]
    for pos in range(1, len(rest), 2):
        j = rest[pos]
        remnant[i], remnant[j] = j, i
        for _ in noncrossing(rest[1:pos], remnant):
            yield from noncrossing(rest[pos + 1 :], remnant)
        remnant[i], remnant[j] = i, j


def decode(s, marked, fixed):
    n = len(s)
    groups = defaultdict(list)
    for i in marked:
        groups[column(s, i)].append(i)
    if len(independent(groups)) != len(groups) or len(groups) != max(s):
        return
    chord = list(range(n))
    for pair in groups.values():
        if len(pair) != 2 or signature(s, pair[0]) != signature(s, pair[1]):
            return
        a, b = pair
        chord[a], chord[b] = b, a
    df = cycles(tuple((i + 1) % n for i in chord))
    if len(df) != 1:
        return
    assert all(signature(s, i) == (0, 0) for i in fixed)
    order = [i for i in df[0] if i not in fixed and i not in marked]
    stack = []
    for i in order:
        a = signature(s, i)
        if stack and stack[-1] == a:
            stack.pop()
        else:
            stack.append(a)
    if stack:
        return
    for j in noncrossing(order, chord):
        if all(signature(s, i) == signature(s, j[i]) for i in order):
            yield j


def check(j, stats):
    n = len(j)
    d = tuple(range(1, n)) + (0,)
    u = mul(d, j)
    q = mul(j, d, d, j, inverse(d), inverse(d))
    g, rows = factors(u, j, q)
    bits = [
        sum(1 << (k - 1) for k in range(1, g + 1) if sum(abs(x) == k for x in word) % 2)
        for word in rows
    ]
    passed = len(independent(bits)) == g
    edges = [(i, a) for i, a in enumerate(j) if i < a]
    m = intersection(edges)
    assert len(independent(m)) == g
    circuits = list(circuit_words(d, j, edges))
    cm = [linear_combination(row, m) for _, row in circuits]
    idx = independent(cm)
    assert passed == (len(idx) == g)
    stats["original"] += 1
    if not passed:
        return False
    s = tuple(
        sum(k + 1 for k, x in enumerate(idx) if circuits[x][0] >> i & 1)
        for i in range(n)
    )
    b = [circuits[x][1] for x in idx]
    h = [sum(parity(cm[x] & v) << k for k, v in enumerate(b)) for x in idx]
    assert h == form(s, g) and len(independent(h)) == g
    for choice in combinations(edges, g):
        marked = set(sum(choice, ()))
        if j in decode(s, marked, {i for i in range(n) if j[i] == i}):
            stats["decoded"] += 1
            stats["nonempty"] += int(g > 0)
            return True
    raise AssertionError((j, s))


def generate(n):
    # Independent positive construction for r=2.
    for s in product(range(3), repeat=n):
        if 1 not in s or 2 not in s or s.index(1) > s.index(2):
            continue
        counts = Counter(signature(s, i) for i in range(n))
        if any(t % 2 for ab, t in counts.items() if ab != (0, 0)):
            continue
        if len(independent(form(s, 2))) != 2:
            continue
        blank = {i for i in range(n) if signature(s, i) == (0, 0)}
        for marked in combinations(set(range(n)) - blank, 4):
            for k in range(len(blank) + 1):
                for fixed in combinations(blank, k):
                    yield from decode(s, set(marked), fixed)


def main():
    stats = Counter()
    for n in range(1, 11):
        passed = set()
        for raw in involutions(n):
            j = tuple(raw)
            if (
                check(j, stats)
                and len(cycles(j)) + len(cycles(tuple((i + 1) % n for i in j))) == n - 1
            ):
                passed.add(j)
        if n <= 9:
            assert set(generate(n)) == passed
            stats["generated"] += len(passed)
    print(dict(stats))


if __name__ == "__main__":
    main()
