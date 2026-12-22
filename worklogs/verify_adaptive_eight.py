"""Check adaptive eight-site moves, reconstruction and sharp examples."""

from collections import Counter
from fractions import Fraction
from itertools import pairwise, product


def mul(*args):
    p = args[-1]
    for g in args[-2::-1]:
        p = tuple(g[i] for i in p)
    return p


def inv(p):
    return tuple(p.index(i) for i in range(len(p)))


def cycles(p):
    seen = set()
    for start in range(len(p)):
        if start in seen:
            continue
        x, c = start, []
        while x not in seen:
            seen.add(x)
            c.append(x)
            x = p[x]
        assert x == start
        yield tuple(c)


def count(p):
    return len(list(cycles(p)))


def make(n, cs):
    p = list(range(n))
    for c in cs:
        for i, j in pairwise([*c, c[0]]):
            p[i] = j
    assert len(set(p)) == n
    return tuple(p)


def rigid(d, z):
    # Sufficient here. If two out of the three entries in a row are trivial,
    # the third must also be, and each fixed point of z kills its d-image.
    known = {d[i] for i, j in enumerate(z) if i == j}
    while True:
        old = len(known)
        for i, j in enumerate(z):
            row = (i, d[i], j)
            if sum(v not in known for v in row) == 1:
                known.update(row)
        if len(known) == old:
            return len(known) == len(z)


def reduce_word(*terms):
    stack = []
    for word in terms:
        for x in word:
            if stack and stack[-1] == -x:
                stack.pop()
            else:
                stack.append(x)
    return tuple(stack)


def reverse(word):
    return tuple(-x for x in reversed(word))


def local_check(g, z, p, q, u, v, a, b, c, d):
    # Test the six eliminated words as free words on all surviving letters.
    # Both exterior targets killed here can coincide with the ports.
    cut = {p, q, u, v, a, b, c, d}
    assert len(cut) == 8
    terms = [(i + 1,) for i in range(len(z))]
    terms[g[a]] = terms[g[d]] = ()
    terms[v] = terms[d] = ()
    terms[u] = terms[z[v]]
    terms[c] = reduce_word(reverse(terms[u]), terms[z[u]])
    terms[a] = reduce_word(reverse(terms[p]), terms[u])
    terms[b] = reverse(terms[q])
    for i in cut:
        assert reduce_word(terms[i], terms[g[i]], reverse(terms[z[i]])) == ()
    internal = cut - {p, q}
    assert all(
        g[i] not in internal and z[i] not in internal
        for i in range(len(g))
        if i not in cut
    )


def moves(g, z):
    # Enumerate from the two ports, without knowing the ever-flipped set.
    for q, v in enumerate(z):
        b = g[q]
        if q == v or z[b] != b or g[b] != v:
            continue
        u = g[v]
        p = z.index(u)
        a, c = g[p], g[u]
        d = g[c]
        if len({p, q, u, v, a, b, c, d}) != 8:
            continue
        if any(z[i] != i for i in (a, c, d)):
            continue
        mode = make(len(g), [(a, v, c), (u, b, d)])
        other = mul(g, mode)
        assert (other[a], other[u], other[v], other[d], other[c]) == (u, v, d, c, g[a])
        assert other[b] == g[d]
        local_check(g, z, p, q, u, v, a, b, c, d)
        local_check(other, z, q, p, v, u, b, a, d, c)
        yield tuple(sorted((u, v))), other


def zero_pairs(g, z):
    return Counter(
        tuple(sorted((x, y))) for x, y in enumerate(g) if x != z[x] and y != z[y]
    )


def extract(g, z, pairs):
    first = {}
    order = []
    for i, j in pairs:
        assert (g[i] == j) ^ (g[j] == i)
        if g[i] != j:
            i, j = j, i
        order.append((i, j))
        anchor = z.index(i)
        assert g[g[anchor]] == i and z[g[anchor]] == g[anchor]
        first[anchor] = i, j
    removed = {x for pair in pairs for x in pair}
    assert len(removed) == 2 * len(pairs)
    roots = [i for i in range(len(g)) if z[i] != i and i not in removed]
    private, tokens = set(), {}
    for root in roots:
        stack = []
        x = root
        while x in first:
            i, j = first[x]
            f = g[j]
            assert z[f] == f
            stack.append((i, j, f))
            x = j
        y = g[g[x]]
        for i, j, f in reversed(stack):
            assert z[y] == y
            tokens[min(i, j)] = (f, y) if i < j else (y, f)
            assert not private.intersection((f, y))
            private.update((f, y))
            y = g[y]
    assert len(private) == 2 * len(pairs)
    skeleton = []
    for cycle in cycles(g):
        row = [i for i in cycle if i not in removed | private]
        k = row.index(min(row))
        skeleton.append(tuple(row[k:] + row[:k]))
    return tuple(order), (tuple(sorted(skeleton)), tokens)


def recover(z, order, skeleton, tokens):
    first = {z.index(i): (i, j) for i, j in order}
    cursors = {anchor for anchor in first if anchor not in {v for _, v in order}}
    blocks = {}
    for anchor in cursors:
        x, left, right = anchor, [], []
        while x in first:
            i, j = first[x]
            f, h = tokens[min(i, j)]
            if i > j:
                f, h = h, f
            left.extend((i, j, f))
            right.append(h)
            x = j
        blocks[anchor] = left + right[::-1]
    ans = list(range(len(z)))
    for row in skeleton:
        for i, j in pairwise(row + row[:1]):
            ans[i] = j
    for anchor, chain in blocks.items():
        f = ans[anchor]
        for i, j in pairwise([f] + chain + [ans[f]]):
            ans[i] = j
    return tuple(ans)


def orientation_bound(z, pairs, seen):
    # Enumerate the outer choices independently of the actual flips.
    sites = {i for pair in pairs for i in pair}
    h = len(pairs)
    outer = {i for i in sites if z[i] not in sites or z[z[i]] != i}
    ell = len(outer) // 2
    r = sum(z.index(i) not in sites for i in outer)
    assert 4 * h + 2 * r <= len(z)
    valid = 0
    outer_probs = Counter()
    for selection in product(*pairs):
        chosen = set(selection)
        if any(z[i] in chosen for i in chosen - outer):
            continue
        outer_probs[frozenset(chosen & outer)] += 1
        if all(z[i] not in chosen for i in chosen):
            valid += 1
    contacts = sum(outer_probs.values())
    assert contacts**3 <= 3 ** (h + ell)
    independent = 0
    for mask in product((0, 1), repeat=len(outer)):
        subset = {i for i, selected in zip(outer, mask) if selected}
        independent += all(z[i] not in subset for i in subset)
    fair = Fraction(independent, 2 ** len(outer))
    assert Fraction(valid, contacts) <= fair
    assert fair**6 * 3 ** (2 * ell - r) <= 1
    assert len(seen) <= valid
    assert valid**12 <= 3 ** len(z)


def check(g, z):
    y = mul(g, g, inv(z), inv(g))
    orbit = {0}
    for _ in g:
        orbit.update(y[i] for i in list(orbit))
        orbit.update(z[i] for i in list(orbit))
    assert len(orbit) == len(g)
    assert count(y) + count(z) + count(mul(inv(y), z)) == len(g) + 2
    states, known = [g], {g}
    edges = set()
    for d in states:
        assert mul(d, d) == mul(y, d, z)
        assert rigid(d, z)
        assert zero_pairs(d, z) == zero_pairs(g, z)
        for pair, other in moves(d, z):
            edges.add((d, pair, other))
            if other not in known:
                known.add(other)
                states.append(other)
    assert all((r, e, l) in edges for l, e, r in edges)
    pairs = sorted({e for _, e, _ in edges})
    _, base = extract(g, z, pairs)
    orders = set()
    for d in states:
        order, signature = extract(d, z, pairs)
        assert order not in orders
        orders.add(order)
        assert signature == base
        assert recover(z, order, *base) == d
    orientation_bound(z, pairs, orders)
    return len(known)


def sharp(m):
    n = 12 * m
    d = make(n, [list(range(i, i + 6)) for i in range(0, n, 6)])
    s = make(n, [(i, i + 6) for i in range(6, n - 6, 12)])
    z = make(
        n,
        [(i, i + 2) for i in range(0, n, 6)]
        + [(i + 3, i + 9) for i in range(0, n, 12)],
    )
    return mul(s, d), z


def nested(h):
    # Active ports can be terminal sites of other pairs. For this instance the
    # movable pairs form a chain of prerequisites of arbitrary length.
    n = 6 * h + 2
    rows = [[0, 1]]
    other = []
    for i in range(2, n, 6):
        rows.append([i + 2, i + 3, i + 1, i, i + 4, i + 5])
        other.extend([i + 2, i + 1])
        if i + 6 < n:
            other.append(i + 6)
    return make(n, rows), make(n, [[0, 2], other])


def main():
    assert check((1, 5, 7, 0, 2, 6, 4, 3), (2, 1, 0, 3, 5, 4, 6, 7)) == 2
    print("Eight-site example and its reverse pass")
    for h in range(1, 10):
        assert check(*nested(h)) == h + 1
    print("Checked nested chains through length 9")
    for m in range(1, 6):
        assert check(*sharp(m)) == 3**m
    print("Checked complete sharp components through 60 sites")


if __name__ == "__main__":
    main()
