"""Decode arbitrary-basis gap slots after unsigned partial cancellations."""

from itertools import count, pairwise
from random import Random

from verify_ancestor_shuffle_decoder import make, runs
from verify_permutation_crossing_coordinates import coordinates, inverse, metric, mul


def build_words(n, root, unused, orders, plan, rng, mode):
    """Return aligned leaf slots, underlying registration, price and time words."""
    basis = [[i] for i in range(1, 2 * n)]
    rng.shuffle(basis)
    if mode in ("time-mixed", "gap-mixed") and n > 1:
        # Nielsen changes can mix unrelated nodes and the two alphabets.
        for _ in range(2 * n):
            i, j = rng.sample(range(len(basis)), 2)
            basis[i] = mul(basis[i], inverse(basis[j]))
    if mode == "conjugate":
        g = [1, -2, 1] if n > 1 else [1]
        basis = [mul(g, w, inverse(g)) for w in basis]
    letters = iter(basis)
    time = {(i, i + 1): next(letters) for i in sorted(unused)}
    value = {i: time[i, i + 1] for i in unused}
    price = metric(time.values())
    cells, owner = {}, {}
    gaps = {e: ([], []) for e in pairwise(orders[root])}

    def visit(v):
        nonlocal price
        if v not in plan:
            return
        left, right, k = plan[v]
        parts = [[]]
        for x in orders[v]:
            if parts[-1] and (x < v + 1) != (parts[-1][-1] < v + 1):
                parts.append([])
            parts[-1].append(x)
        low, high = parts[::2], parts[1::2]
        assert len(low) == len(high) == k + 1
        p = next(letters)
        price += len(p)
        central = p
        for j in range(k + 1):
            time[low[j][-1], high[j][0]] = p
            if j == k:
                break
            d = mul(*(gaps[e][0] for e in pairwise(high[j])))
            c = mul(*(gaps[e][1] for e in pairwise(low[j + 1])))
            if mode.startswith("gap"):
                g, h = next(letters), next(letters)
                r = mul(inverse(d), p, g)
                q = mul(inverse(h), r, c)
            else:
                r, q = next(letters), next(letters)
                g = mul(inverse(p), d, r)
                h = mul(r, c, inverse(q))
            assert d == mul(p, g, inverse(r)) and h == mul(r, c, inverse(q))
            l, u = low[j][-1], high[j][-1]
            assert low[j + 1][0] == l + 1 and high[j + 1][0] == u + 1
            for pos, i, words in ((l, 2 * j, (d, g)), (u, 2 * j + 1, (h, c))):
                gaps[pos, pos + 1] = words
                owner[v, i] = (pos, 0)
                cells[pos, 0] = words
                cells[v, i] = tuple(inverse(w) for w in words)
            time[u, l + 1] = inverse(r)
            value[l] = mul(inverse(d), p)
            value[u] = mul(q, inverse(c))
            price += metric([g, h, d, c, q])
            central = mul(central, g, c)
            p = q
        value[v] = central
        visit(left)
        visit(right)

    visit(root)
    assert next(letters, None) is None
    t = orders[root]
    z = [time[e] for e in pairwise(t)]
    raw = coordinates(t, z, iter([[]] * len(z)))[0]
    for i, w in enumerate(raw):
        assert value[i] == (w if t.index(i) < t.index(i + 1) else inverse(w))
    assert price >= 2 * n - 1 and sum(map(metric, cells.values())) <= 2 * price
    if mode == "time-unit":
        assert all(len(w) == 1 for w in z)
    return cells, owner


def subsequence(a, b):
    """Match D to reversed C by an unsigned longest common subsequence."""
    n, m = len(a), len(b)
    table = [[0] * (m + 1) for _ in range(n + 1)]
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            table[i + 1][j + 1] = (
                1 + table[i][j]
                if abs(x) == abs(y)
                else max(table[i][j + 1], table[i + 1][j])
            )
    tags = [0] * (n + m)
    i, j = n, m
    while i and j:
        if abs(a[i - 1]) == abs(b[j - 1]):
            tags[i - 1], tags[n + m - j] = 1, -1
            i -= 1
            j -= 1
        elif table[i - 1][j] >= table[i][j - 1]:
            i -= 1
        else:
            j -= 1
    return (False, True), [0] * n + [1] * m, tags


def local_recipe(words, rng):
    """Take any good local pairing. Optimality is not needed for the inverse."""
    best = subsequence(*words)
    for _ in range(3):
        directions = [rng.choice((False, True)) for _ in range(2)]
        shuffle = [0] * len(words[0]) + [1] * len(words[1])
        rng.shuffle(shuffle)
        rows = [
            iter(w[::-1] if flip else w)
            for w, flip in zip(words, directions, strict=True)
        ]
        tags = [0] * len(shuffle)
        stack = []
        for i, ch in enumerate(shuffle):
            symbol = abs(next(rows[ch]))
            if stack and stack[-1][0] == symbol:
                tags[stack.pop()[1]], tags[i] = 1, -1
            else:
                stack.append((symbol, i))
        if tags.count(0) <= best[2].count(0):
            best = directions, shuffle, tags
    assert best[2].count(0)
    return best


def keys(plan, unused):
    # Internal keys are odd and leaf keys are even, in tree traversal order.
    n = 1 + len(plan)
    for v in range(2 * n - 1):
        if v in plan:
            for i in reversed(range(2 * plan[v][2])):
                yield (v, i)
        elif v not in unused:
            yield (v, 0)


def record(plan, unused, cells, owner, rng):
    order = list(keys(plan, unused))
    assert set(order) == set(cells)
    bits = []
    for ch in range(2):
        stack = []
        for key in order:
            for x in cells[key][ch]:
                if stack and x == -stack[-1]:
                    stack.pop()
                    bits.append(False)
                else:
                    stack.append(x)
                    bits.append(True)
        assert not stack
    lengths = {key: tuple(map(len, cells[key])) for key in order}
    partial = {}
    for node, leaf in owner.items():
        partial[leaf] = local_recipe(cells[leaf], rng)
        partial[node] = tuple(list(part) for part in partial[leaf])
    long_nodes = sorted(v for v in owner if partial[v][2].count(0) > 2)
    long_leaves = sorted(owner[v] for v in long_nodes)
    permutation = [long_leaves.index(owner[v]) for v in long_nodes]
    return lengths, bits, partial, permutation


def anonymous_graph(plan, unused, data):
    """Use only lengths, parentheses, local recipes and exception permutation."""
    lengths, bits, partial, permutation = data
    order = list(keys(plan, unused))
    ids = count()
    slots = {key: [] for key in order}
    for ch in range(2):
        for key in order:
            row = [next(ids) for _ in range(lengths[key][ch])]
            slots[key].append(row[::-1] if key[0] in plan else row)
    assert next(ids) == len(bits)
    global_mate, remove = {}, {}
    stack = []
    for i, opening in enumerate(bits):
        if opening:
            stack.append(i)
        else:
            j = stack.pop()
            global_mate[i], global_mate[j] = j, i
    assert not stack

    remaining = {}
    for key in order:
        flips, shuffle, tags = partial[key]
        rows = [
            iter(w[::-1] if f else w) for w, f in zip(slots[key], flips, strict=True)
        ]
        remaining[key] = []
        for ch, tag in zip(shuffle, tags, strict=True):
            i = next(rows[ch])
            if tag == 1:
                stack.append(i)
            elif tag == -1:
                j = stack.pop()
                remove[i], remove[j] = j, i
            else:
                remaining[key].append(i)
        assert not stack and all(next(row, None) is None for row in rows)

    long_nodes = sorted(v for v in order if v[0] in plan and len(remaining[v]) > 2)
    long_leaves = sorted(v for v in order if v[0] not in plan and len(remaining[v]) > 2)
    decoded = {}
    for node, index in zip(long_nodes, permutation, strict=True):
        leaf = long_leaves[index]
        decoded[node] = leaf
        for i, j in zip(remaining.pop(node), remaining.pop(leaf), strict=True):
            remove[i], remove[j] = j, i

    vertex = {p: key for key, row in remaining.items() for p in row}
    links = {}
    for i in vertex:
        j = global_mate[i]
        while j in remove:
            j = global_mate[remove[j]]
        links[i] = j
    assert all(links[j] == i and i != j for i, j in links.items())

    paths = []
    todo = set(remaining)
    for start in sorted(remaining, key=lambda v: (len(remaining[v]), v)):
        if start not in todo:
            continue
        todo.remove(start)
        outgoing = remaining[start][0]
        path = [start]
        while True:
            incoming = links[outgoing]
            v = vertex[incoming]
            if v == start:
                break
            todo.remove(v)
            path.append(v)
            if len(remaining[v]) == 1:
                break
            i, j = remaining[v]
            outgoing = j if incoming == i else i
        paths.append(path)
    assert not todo
    return paths, decoded


def encode(plan, unused, cells, owner, rng):
    data = record(plan, unused, cells, owner, rng)
    paths, _ = anonymous_graph(plan, unused, data)
    labels = {**owner, **{v: v for v in owner.values()}}
    bits = []
    for path in paths:
        seen = set()
        for v in path:
            bits.append(labels[v] not in seen)
            seen.add(labels[v])
    return data, bits


def decode(root, plan, unused, data, bits):
    paths, decoded = anonymous_graph(plan, unused, data)
    it = iter(bits)
    for path in paths:
        stack = []
        for v in path:
            if next(it):
                stack.append(v)
            else:
                u = stack.pop()
                node, leaf = (u, v) if u[0] in plan else (v, u)
                assert node[0] in plan and leaf[0] not in plan
                decoded[node] = leaf
        assert not stack
    assert next(it, None) is None

    def visit(v):
        if v not in plan:
            return [v, v + 1]
        a, b, k = plan[v]
        cuts = [decoded[v, i][0] for i in range(2 * k)]
        left, right = runs(visit(a), cuts[::2]), runs(visit(b), cuts[1::2])
        assert [r[-1] for r in left[:-1]] == cuts[::2]
        assert [r[-1] for r in right[:-1]] == cuts[1::2]
        return [
            x for pair in zip(left, right, strict=True) for run in pair for x in run
        ]

    return visit(root), decoded


def main():
    rng = Random(101187)
    tests = removed = exceptions = short = 0
    for n in (1, 2, 4, 9, 16, 27):
        for shape in ("comb", "random", "random"):
            root, unused, orders, plan = make(n, rng, shape)
            for mode in (
                "time-unit",
                "gap-unit",
                "time-mixed",
                "gap-mixed",
                "conjugate",
            ):
                cells, owner = build_words(n, root, unused, orders, plan, rng, mode)
                data, bits = encode(plan, unused, cells, owner, rng)
                lengths, _, partial, perm = data
                if mode == "time-unit":
                    assert not perm and all(
                        q[2].count(0) <= 2 for q in partial.values()
                    )
                assert decode(root, plan, unused, data, bits) == (orders[root], owner)
                tests += 1
                removed += sum(sum(lengths[v]) - partial[v][2].count(0) for v in owner)
                exceptions += len(perm)
                short += len(bits) // 2
    assert removed and exceptions and short
    print(
        f"{tests} inverses, {removed} locally removed tokens, {exceptions} exceptions and {short} short pairs passed."
    )


if __name__ == "__main__":
    main()
