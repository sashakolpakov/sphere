"""Check contiguous-blocks-and-the-order-of-completions.md."""

from bisect import bisect_left
from itertools import pairwise, permutations
from random import Random

from verify_isolated_three_letter_words import assert_basis, inserted, mul, variation


def events(seq, sizes):
    left = sizes.copy()
    out = []
    for x in seq:
        left[x] -= 1
        if sizes[x] == 1:
            out.append((x, "single"))
        elif left[x] == sizes[x] - 1:
            out.append((x, "open"))
        elif not left[x]:
            out.append((x, "close"))
        else:
            out.append((x, "edit"))
    assert not any(left)
    return out


def regions(m, path):
    """The start event and bounds identify each region uniquely."""
    start, end = (-1, "start"), (m, "end")
    output = {}
    front = {(-1, m): start}
    for e in [*path, end]:
        x, kind = e
        if kind == "edit":
            continue
        for (l, r), birth in list(front.items()):
            if l <= x <= r:
                output.setdefault((l, r, birth), []).append(e)
                if kind != "single":
                    del front[l, r]
        if kind == "open":
            # Recover the unique incoming interval, after removing it.
            l, r = next((l, r) for (l, r, _), row in output.items() if row[-1] == e)
            front[l, x] = front[x, r] = e
        if kind == "close":
            left = [l for (l, _, _), row in output.items() if row[-1] == e]
            right = [r for (_, r, _), row in output.items() if row[-1] == e]
            assert len(left) == len(right) == 2
            front[min(left), max(right)] = e
    assert not front
    return output


def schedule(m, queues):
    pred = {}
    for (_, _, birth), row in queues.items():
        for a, b in pairwise([birth, *row]):
            pred.setdefault(b, set()).add(a)
    done = {(-1, "start")}
    order = []
    while pred:
        e = min(e for e in pred if pred[e] <= done)
        del pred[e]
        done.add(e)
        order.append(e)
    assert order.pop() == (m, "end")
    assert queues == regions(m, order)
    return order


def slot(x, walls):
    return 2 * bisect_left(walls, x) + (x in walls)


def backward_code(sizes, canonical):
    """Record opening displacements only. Reconstruct from completions."""
    m = len(sizes)
    complete = []
    data = []
    walls, prev, crossed = [], m, set()
    for x, kind in reversed(canonical):
        for w in walls:
            if min(x, prev) < w < max(x, prev):
                assert x < w < prev and w not in crossed
                crossed.add(w)
        if kind == "open":
            data.append(slot(x, walls) - slot(prev, walls))
            walls.remove(x)
        else:
            data.append(None)
            complete.append(x)
            if kind == "close":
                walls = sorted([*walls, x])
        prev = x
    assert sum(abs(d or 0) for d in data) <= 5 * m
    assert not walls
    prev, rebuilt = m, []
    it = iter(complete)
    for d in data:
        if d is None:
            x = next(it)
            kind = "single" if sizes[x] == 1 else "close"
            if kind == "close":
                walls = sorted([*walls, x])
        else:
            i = slot(prev, walls) + d
            assert i % 2
            x = walls.pop(i // 2)
            kind = "open"
        rebuilt.append((x, kind))
        prev = x
    assert rebuilt[::-1] == canonical
    return complete[::-1]


def replay(m, seq, queues, d):
    """Recover the edit sequence from the cursor ranks and regional queues."""
    data, prev, walls = [], -1, []
    for x, kind in seq:
        data.append((slot(x, walls) - slot(prev, walls), kind == "edit"))
        if kind == "open":
            walls = sorted([*walls, x])
        elif kind == "close":
            walls.remove(x)
        prev = x
    assert sum(abs(a) for a, _ in data) <= 4 * d + 6 * len(seq)
    unseen = {k: iter(row) for k, row in queues.items()}
    front = [(-1, m, (-1, "start"))]
    prev, decoded = -1, []
    for delta, edit in data:
        walls = [r for _, r, _ in front[:-1]]
        pos = slot(prev, walls) + delta
        assert 0 <= pos <= 2 * len(walls)
        ix = pos // 2
        l, r, _ = front[ix]
        if pos % 2:
            e = (r, "edit" if edit else "close")
            if not edit:
                assert next(unseen[front[ix]]) == next(unseen[front[ix + 1]]) == e
                front[ix : ix + 2] = [(l, front[ix + 1][1], e)]
        else:
            e = next(unseen[front[ix]])
            if e[1] == "open":
                front[ix : ix + 1] = [(l, e[0], e), (e[0], r, e)]
            else:
                assert e[1] == "single"
        prev = e[0]
        decoded.append(e)
    assert decoded == seq


def local_order(row):
    """Encode the shape and relative rank of each available missing run."""

    def shape(xs):
        if not xs:
            return None
        return (
            xs[0],
            shape([i for i in xs if i < xs[0]]),
            shape([i for i in xs if i > xs[0]]),
        )

    def read(root, original=None, code=None):
        current = [root]
        prev, decoded, bits = -1, [], []
        while current:
            pos = bisect_left([v[0] for v in current], prev)
            if original is None:
                d = code[len(decoded)]
            else:
                d = (
                    next(
                        i
                        for i, v in enumerate(current)
                        if v[0] == original[len(decoded)]
                    )
                    - pos
                )
            i = d + pos
            prev, left, right = current[i]
            current[i : i + 1] = [v for v in [left, right] if v is not None]
            decoded.append(prev)
            bits.append(d)
        return decoded, bits

    tree = shape(row)  # Its labels are uniquely determined by inorder.
    _, encoded = read(tree, original=row)
    assert read(tree, code=encoded)[0] == row
    return sum(map(abs, encoded))


def charges(order, block, x):
    """Use actual pieces, then independently clamp to each region."""
    n, m = len(order), max(block) + 1
    ends = {i for i in range(1, n) if block[i - 1] != block[i]} | {0, n}
    source = list(pairwise(sorted(ends)))
    words = [mul(*x[a:b]) for a, b in source]
    live, complete, exposed = set(), set(), {}
    breaks = length = adjusted = all_errors = 0
    for p, q in pairwise([*order, n]):
        live.add(p)
        seg = [i for i in sorted(live) if min(p, q) <= i < max(p, q)]
        pieces = []
        for t, i in enumerate(seg):
            if t:
                u = seg[t - 1] + 1
                if u != i and not (u in ends and i in ends):
                    breaks += 1
                    pieces.append([])
            else:
                pieces.append([])
            pieces[-1] = mul(pieces[-1], x[i])
        step = sum(map(len, pieces))
        if q < n:
            length += step
        else:
            assert step <= n
        i, j = block[p], block[q] if q < n else m
        a, b = source[i]
        pre, suf = exposed.get(i, (a, b))
        old = pre - suf
        while pre in live and pre < b:
            pre += 1
        while suf > a and suf - 1 in live:
            suf -= 1
        if pre == b:
            complete.add(i)
            exposed.pop(i, None)
            error = p - a
        else:
            exposed[i] = pre, suf
            error = max(0, p - suf) if i < j else max(0, pre - p)
            assert error <= pre - suf - old
        w = 0
        for l, r in pairwise([-1, *sorted(exposed), m]):
            low, high = max(l, min(i, j)), min(r, max(i, j))
            if high <= low:
                continue
            edge = []
            if low == l and l >= 0:
                edge.extend(x[exposed[l][1] : source[l][1]])
            edge.extend(words[t] for t in range(max(0, low), high) if t in complete)
            if high == r and r < m:
                edge.extend(x[source[r][0] : exposed[r][0]])
            w += len(mul(*edge))
        assert w <= step + error
        all_errors += error
        adjusted += w
    assert all_errors <= 2 * n
    assert adjusted <= length + 3 * n
    return breaks, length, adjusted


def projected(words, seq, queues):
    m = len(words)
    start, end = (-1, "start"), (m, "end")
    prefix = {}
    complete, walls = set(), set()
    raw = 0
    for e, f in pairwise([start, *seq, end]):
        x, kind = e
        if kind == "open":
            walls.add(x)
        if kind in ("close", "single"):
            complete.add(x)
            walls.discard(x)
        prefix[e] = complete.copy()
        low, high = sorted([x, f[0]])
        cuts = sorted([low, high] + [w for w in walls if low < w < high])
        raw += sum(
            len(mul(*(words[i] for i in sorted(complete) if a <= i < b)))
            for a, b in pairwise(cuts)
        )
    target = 0
    for (_, _, birth), row in queues.items():
        for e, f in pairwise([birth, *row]):
            low, high = sorted([e[0], f[0]])
            target += len(
                mul(*(words[i] for i in sorted(prefix[e]) if low <= i < high))
            )
    return target, raw


def check(order, block, x):
    n, m = len(order), max(block) + 1
    sizes = [block.count(i) for i in range(m)]
    d, length, adjusted = charges(order, block, x)
    seq = events([block[p] for p in order], sizes)
    queues = regions(m, seq)
    canonical = schedule(m, queues)
    perm = backward_code(sizes, canonical)
    replay(m, seq, regions(m, canonical), d)
    local = sum(local_order([p for p in order if block[p] == i]) for i in range(m))
    assert local <= d + 2 * n
    words = [mul(*(x[p] for p in range(n) if block[p] == i)) for i in range(m)]
    target, _ = projected(words, [e for e in seq if e[1] != "edit"], queues)
    assert projected(words, canonical, queues) == (target, target)
    assert target <= adjusted + 3 * n <= length + 6 * n
    r = variation(inserted(perm, [words[i] for i in perm])[0])
    assert r <= target
    return int(perm != [i for i, kind in seq if kind in ("close", "single")])


def main():
    rng = Random(12873)
    tests = changed = 0
    for n in range(1, 7):
        for mask in range(1 << (n - 1)):
            block = [0]
            for i in range(n - 1):
                block.append(block[-1] + ((mask >> i) & 1))
            x = [[rng.choice((1, 2, -1, -2))] for _ in range(n)]
            for order in permutations(range(n)):
                changed += check(order, block, x)
                tests += 1
    for _ in range(100):
        m = rng.randrange(2, 32)
        block, x = [], []
        for i in range(m):
            word = [i + 1]
            for _ in range(rng.randrange(5)):
                a = rng.randint(1, max(1, i))
                word = [a, *word, -a]
            if rng.randrange(2):
                word.append(0)
            block.extend([i] * len(word))
            x.extend([v] if v else [] for v in word)
        words = [mul(*(x[j] for j in range(len(x)) if block[j] == i)) for i in range(m)]
        # Also test genuinely free labels in long partial blocks.
        assert_basis(words)
        changed += check(rng.sample(range(len(x)), len(x)), block, x)
        tests += 1
    assert changed
    print(
        f"{tests} completion inverses passed, including {changed} reordered completions."
    )


if __name__ == "__main__":
    main()
