"""Exercise the coarsening, group preservation, tree and inverse on square roots."""

from collections import Counter, deque
from itertools import combinations, pairwise, product
from random import Random

from verify_commuting_tree_slope import ONE, S3
from verify_five_directed_returns import parts
from verify_shift_four_plane_pairs import rank
from verify_square_roots_one_return import sample
from verify_uniform_eight_cycle import cycles, inv, mul, perm, transitive


def labels(*gens):
    return {x: k for k, c in enumerate(parts(*gens)) for x in c}


def rows(j, z):
    return [[z[i] for i in c] for c in parts(j)]


def solutions(j, z):
    """All homomorphisms into S3, on the original signed generators."""
    words = rows(j, z)
    out = set()
    for values in product(S3, repeat=len(j) // 4):
        g = {i: p for i, p in enumerate(values, 1)}
        g.update({-i: inv(p) for i, p in enumerate(values, 1)})
        if all(mul(*(g[x] for x in word)) == ONE for word in words):
            out.add(values)
    return out


def after(word, x):
    t = word.index(x)
    return word[t + 1 :] + word[:t]


def check_redundancy(j, a, x):
    """Contract to the omitted row at x with independent opposite edge letters."""
    root = next(c for c in parts(j) if x in c)
    others = [c for c in parts(j) if x not in c]
    while True:
        i = next((t for t in root if a[t] not in root), None)
        if i is None:
            break
        word = next(c for c in others if a[i] in c)
        others.remove(word)
        root = after(root, i) + after(word, a[i])
    stack = []
    for i in root:
        if stack and stack[-1] == a[i]:
            stack.pop()
        else:
            stack.append(i)
    assert not stack


def witness(j, a, b):
    """A shortest path between the two mixed classes, recorded by sites."""
    alpha, beta = labels(j, a), labels(j, b)
    ha, hb = mul(j, a), mul(j, b)
    blocks = [parts(ha), parts(hb)]
    where = [labels(ha), labels(hb)]
    todo = deque()
    seen = set()
    for i, c in enumerate(blocks[0]):
        if len({beta[x] for x in c}) > 1:
            seen.add((0, i))
            todo.append((0, i, []))
    while todo:
        side, i, path = todo.popleft()
        c = blocks[side][i]
        if side == 1 and len({alpha[x] for x in c}) > 1:
            assert len({(alpha[x], beta[x]) for x in path}) == 1
            v, r = path[0], path[-1]
            u = next(x for x in blocks[0][where[0][v]] if beta[x] != beta[v])
            w = next(x for x in c if alpha[x] != alpha[r])
            assert alpha[u] == alpha[v] and beta[r] == beta[w]
            return u, v, r, w
        for x in c:
            pos = (1 - side, where[1 - side][x])
            if pos not in seen:
                seen.add(pos)
                todo.append((*pos, path + [x]))
    raise AssertionError("no path")


def merge(j, x, y):
    first, second = (next(c for c in parts(j) if v in c) for v in (x, y))
    assert first != second
    joined = [x] + after(first, x) + [y] + after(second, y)
    new = mul(perm(len(j), (x, y)), j)
    assert all(new[i] == k for i, k in pairwise(joined + [x]))
    return new


def choose_tree(h, a, b):
    """Replace each sum by a summand preserving full binary rank."""
    n = len(h)
    ab = mul(a, b)
    vertex = labels(h)
    pairs = [[(c[0], ab[c[0]]), (a[c[0]], b[c[0]])] for c in parts(a, b)]
    cols = [[vertex[i] + 1 for edge in q for i in edge] for q in pairs]
    assert rank(cols) == n // 4
    edges = []
    for t, q in enumerate(pairs):
        for x, y in q:
            cols[t] = [vertex[x] + 1, vertex[y] + 1]
            if rank(cols) == n // 4:
                edges.append((x, y))
                break
        else:
            raise AssertionError("no determinant summand")
    return perm(n, *edges)


def recover(j, final, a, b, left):
    """Encode an unordered partition in each final cycle plus one bit per square."""
    old = labels(j)
    pieces = []
    for c in parts(final):
        blocks = {old[x] for x in c}
        for i, t in combinations(blocks, 2):
            seq = [old[x] for x in c if old[x] in (i, t)]
            assert sum(x != y for x, y in pairwise(seq + seq[:1])) == 2
        pieces.extend([x for x in c if old[x] == i] for i in blocks)
    assert perm(len(j), *pieces) == j
    ab = mul(a, b)
    pairs = []
    for c in parts(a, b):
        i = c[0] if left[c[0]] != c[0] else a[c[0]]
        pairs.append((i, ab[i]))
    assert perm(len(j), *pairs) == left
    return mul(j, inv(mul(a, ab, left)))


def check(left, right, a, z, stats, *, order=None):
    n = len(a)
    k = n // 4
    if order is None:
        order = perm(n, list(range(n)))
    b = mul(a, left, right)
    root = mul(a, right)
    assert mul(root, root) == mul(left, right)
    assert all(z[a[i]] == z[b[i]] == -z[i] for i in order)
    assert all(len(c) == 4 for c in parts(a, b))
    j = initial = mul(order, root)
    if rank(rows(j, z)) != k:
        return
    h = len(parts(j, a)) - 1
    stats["depth", h] += 1
    solutions_before = solutions(j, z) if h and k <= 4 else None
    if solutions_before and len(solutions_before) > 1:
        stats["nontrivial"] += 1
    for t in range(h, -1, -1):
        assert cycles(j) == k + 1 + 2 * t
        assert len(parts(j, a)) == len(parts(j, b)) == 1 + t
        assert transitive(j, a, b) and transitive(mul(j, a), mul(j, b))
        assert cycles(mul(j, a)) == cycles(mul(j, b)) == k + 1
        assert rank(rows(j, z)) == k
        if solutions_before is not None:
            assert solutions(j, z) == solutions_before
        if t == 0:
            break
        u, v, r, w = witness(j, a, b)
        check_redundancy(j, b, u)
        check_redundancy(j, a, w)
        if v == r:
            stats["same site"] += 1
        elif labels(j)[v] == labels(j)[r]:
            stats["same cycle"] += 1
        else:
            stats["different cycles"] += 1
        mid = merge(j, r, w)
        assert cycles(mul(mid, a)) == k and cycles(mul(mid, b)) == k + 2
        j = merge(mid, u, v)
        stats["steps"] += 1
        if cycles(mul(j, inv(root))) > 1:
            stats["split order"] += 1
    h_final = mul(j, a)
    ll = choose_tree(h_final, a, b)
    ww = mul(ll, a, b)
    full = mul(h_final, ll)
    s = mul(a, ww)
    assert cycles(full) == 1
    assert cycles(mul(full, ll)) == cycles(mul(full, ww)) == k + 1
    assert mul(s, s) == mul(ll, ww) and mul(full, s) == j
    assert mul(s, ww) == a and mul(a, ll, ww) == b
    assert recover(initial, j, a, b, left) == order
    if left != ll:
        stats["changed split"] += 1


def packets(k, rng):
    """Nest k inverse 4-cycles into arbitrary gaps, increasing c(J) by three each time."""
    seq = []
    for t in range(k):
        i = rng.randrange(len(seq) + 1)
        seq[i:i] = range(4 * t, 4 * t + 4)
    n = 4 * k
    loc = inv(seq)
    left, right, pairs = [], [], []
    z = [0] * n
    for t in range(k):
        x, y, u, v = loc[4 * t : 4 * t + 4]
        left.append((x, u))
        right.append((y, v))
        pairs.extend([(x, v), (u, y)])
        z[x] = z[u] = t + 1
        z[y] = z[v] = -t - 1
    return perm(n, *left), perm(n, *right), perm(n, *pairs), z


def fixtures(stats):
    # A balanced C3 presentation (the two letters coincide and their cube is
    # trivial) extended with a quartet having three singleton rows.
    check(
        perm(12, (0, 3), (4, 6), (8, 10)),
        perm(12, (1, 7), (2, 5), (9, 11)),
        perm(12, (0, 2), (1, 4), (3, 5), (6, 7), (8, 11), (9, 10)),
        [2, -1, -2, 2, 1, -2, 1, -1, 3, -3, 3, -3],
        stats,
    )
    assert stats["nontrivial"]
    # Intermediate data satisfying (2) without requiring the old order to
    # stay full. Both shortest paths here have distinct first and last sites.
    for j, a, b in [
        (
            perm(12, (1, 6, 7, 3, 2, 9, 11)),
            perm(12, (0, 3), (1, 2), (4, 5), (6, 7), (8, 9), (10, 11)),
            perm(12, (0, 2), (1, 3), (4, 6), (5, 7), (8, 10), (9, 11)),
        ),
        (
            perm(16, (0, 7, 13, 15, 4, 10, 11), (1, 5), (2, 6, 3)),
            perm(
                16, (0, 6), (1, 3), (2, 5), (4, 7), (8, 9), (10, 11), (12, 13), (14, 15)
            ),
            perm(
                16, (0, 5), (1, 4), (2, 6), (3, 7), (8, 10), (9, 11), (12, 14), (13, 15)
            ),
        ),
    ]:
        ab = mul(a, b)
        n = len(j)
        z = [0] * n
        for t, (i, *_) in enumerate(parts(a, b), 1):
            z[i] = z[ab[i]] = t
            z[a[i]] = z[b[i]] = -t
        left = perm(n, *[(i, ab[i]) for i in j if i < ab[i] and z[i] > 0])
        check(left, mul(ab, left), a, z, stats, order=mul(j, a, left))
    assert stats["same cycle"] and stats["different cycles"]


if __name__ == "__main__":
    rng = Random(40115)
    stats = Counter()
    fixtures(stats)
    for k in range(1, 9):
        for _ in range(120):
            check(*sample([2] * k, rng), stats)
    for k in (1, 2, 4, 8, 16):
        check(*packets(k, rng), stats)
    assert stats["depth", 16] and stats["depth", 0]
    assert stats["changed split"] and stats["same site"] and stats["split order"]
    print("Verified calls to the double merge:", stats["steps"])
    print("Checked tree selection, noncrossing refinements and all three merge types.")
