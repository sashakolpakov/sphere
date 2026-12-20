"""Verify noncrossing-decoder-for-ancestor-shuffle-prices.md."""

from itertools import chain, count, pairwise
from random import Random

from verify_permutation_crossing_coordinates import coordinates, inverse, metric, mul


def runs(word, cuts):
    result = [[]]
    for x in word:
        result[-1].append(x)
        if x in cuts:
            result.append([])
    return result


def make(n, rng, mode):
    # Leaves named by their smaller value. Internal keys are the middle gaps.
    orders, plan = {}, {}

    def build(lo, hi):
        if hi == lo + 1:
            x = 2 * lo
            orders[x] = [x, x + 1]
            return x, {x}
        mid = hi - 1 if mode == "comb" else rng.randrange(lo + 1, hi)
        v = 2 * mid - 1
        a, left = build(lo, mid)
        b, right = build(mid, hi)
        k = min(len(left), len(right))
        if mode != "comb":
            k = rng.randrange(k + 1)
        lx = set(rng.sample(sorted(left), k))
        hx = set(rng.sample(sorted(right), k))
        low = runs(orders[a], lx)
        high = runs(orders[b], hx)
        plan[v] = (a, b, k)
        orders[v] = [
            x for pair in zip(low, high, strict=True) for row in pair for x in row
        ]
        return v, (left - lx) | (right - hx)

    root, unused = build(0, n)
    return root, unused, orders, plan


def record(n, root, unused, orders, plan, rng, mode):
    names = count(1)
    slots = [{v: ([], [], []) for v in unused} for _ in range(2)]
    time = {(i, i + 1): [next(names)] for i in unused}
    value = {i: time[i, i + 1] for i in unused}
    cost = 0
    exceptions = 0
    substitutions = {}

    def visit(v, old, ancestors):
        nonlocal cost, exceptions
        if v not in plan:
            return
        a, b, k = plan[v]
        blocks = [[]]
        for x in orders[v]:
            if blocks[-1] and (x <= v) != (blocks[-1][0] <= v):
                blocks.append([])
            blocks[-1].append(x)
        low, high = blocks[::2], blocks[1::2]
        assert len(low) == len(high) == k + 1
        lp = [r[-1] for r in low[:-1]]
        hp = [r[-1] for r in high[:-1]]
        p = next(names)
        new_names = [p]
        updates = []
        parts = []
        for channel, chosen in enumerate((high, low)):
            first, last, letters, updated = [], [], [], {}
            for r in chosen:
                fresh = next(names)
                letters.append(fresh)
                new_names.append(fresh)
                x, y = old[channel][r[0]], old[channel][r[-1]]
                if mode == "prefix":
                    z = (x, y)[channel]
                elif mode == "zero" or not ancestors:
                    z = []
                elif mode == "endpoint":
                    z = rng.choice((x, y))
                else:
                    z = mul(
                        [rng.choice((-1, 1)) * rng.choice(ancestors) for _ in range(3)]
                    )
                first.append(mul(x, inverse(z)))
                last.append(mul(z, inverse(y)))
                for i in r:
                    updated[i] = mul(old[channel][i], inverse(z), [fresh])
            updates.append(updated)
            parts.append((first, last, letters))
            if mode == "prefix":
                for i in letters[1:]:
                    substitutions[i] = [letters[0], -i]
            boundary = [letters[-1], -letters[0]]
            if channel == 0:
                slots[channel][v] = (first[k], boundary, inverse(first[0]))
                cost += 2 * (metric(first) + metric(last[:-1]))
                exceptions += bool(first[k])
            else:
                slots[channel][v] = (inverse(last[k]), boundary, last[0])
                cost += 2 * (metric(first[1:]) + metric(last))
                exceptions += bool(last[0])
            for j, (l, h) in enumerate(zip(lp, hp, strict=True)):
                own, other = (h, l) if channel == 0 else (l, h)
                idx = j + channel
                slots[channel][own] = (
                    inverse(last[j]),
                    [letters[j], -letters[j + 1]],
                    inverse(first[j + 1]),
                )
                slots[channel][other] = (first[idx], [], last[idx])
        # Independently read the time and value words and their true price.
        first_d, last_d, ds = parts[0]
        first_c, last_c, cs = parts[1]
        for j in range(k + 1):
            local = [ds[j], p, -cs[j]]
            time[low[j][-1], high[j][0]] = mul(first_d[j], local, last_c[j])
            if j < k:
                turn = mul(
                    inverse(last_d[j]), [ds[j], p, -cs[j + 1]], inverse(first_c[j + 1])
                )
                time[high[j][-1], low[j + 1][0]] = inverse(turn)
                value[lp[j]] = mul(inverse(last_d[j]), local, last_c[j])
                value[hp[j]] = mul(
                    first_d[j + 1], [ds[j + 1], p, -cs[j + 1]], inverse(first_c[j + 1])
                )
        value[v] = mul(first_d[0], [ds[0], p, -cs[k]], last_c[k])
        visit(a, (old[0], updates[1]), ancestors + new_names)
        visit(b, (updates[0], old[1]), ancestors + new_names)

    empty = {x: [] for x in orders[root]}
    visit(root, (empty, empty), [])
    t = orders[root]
    z = [time[i, j] for i, j in pairwise(t)]
    q = coordinates(t, z, iter([[]] * (len(t) - 1)))[0]
    for i, w in enumerate(q):
        assert value[i] == (w if t.index(i) < t.index(i + 1) else inverse(w))
    fixed = sum(3 * (4 * k + 2) for _, _, k in plan.values()) + 2 * len(unused)
    assert metric(z) + metric(q) == cost + fixed
    if mode == "prefix":
        assert cost <= 4 * prefix_price(root, orders, plan, slots, substitutions)

    anonymous = []
    for table in slots:
        lengths, bits, stack = [], [], []
        for i in range(2 * n - 1):
            lengths.append(tuple(map(len, table[i])))
            for letter in chain.from_iterable(table[i]):
                if stack and stack[-1] == -letter:
                    stack.pop()
                    bits.append(False)
                else:
                    stack.append(letter)
                    bits.append(True)
        assert not stack
        anonymous.append((lengths, bits))
    size = sum(len(bits) for _, bits in anonymous)
    assert size == cost + sum(4 * k + 4 for _, _, k in plan.values())
    return anonymous, exceptions


def prefix_price(root, orders, plan, slots, substitutions):
    gaps = [{}, {}]

    def run_word(row, channel):
        return mul(*(gaps[channel].get((x, y), []) for x, y in pairwise(row)))

    def visit(v):
        if v not in plan:
            return 0
        a, b, k = plan[v]
        blocks = [[]]
        for x in orders[v]:
            if blocks[-1] and (x <= v) != (blocks[-1][0] <= v):
                blocks.append([])
            blocks[-1].append(x)
        low, high = blocks[::2], blocks[1::2]
        prev = [[], []]
        price = 0
        for j in range(k):
            l, h = low[j][-1], high[j][-1]
            d = run_word(high[j], 0)
            c = run_word(low[j + 1], 1)
            price += len(d) + len(c)
            for channel, site in enumerate((h, l)):
                curr = [-slots[channel][site][1][1]]
                step = mul(inverse(prev[channel]), curr)
                if channel == 0:
                    gaps[channel][l, l + 1] = d
                    gaps[channel][h, h + 1] = mul(inverse(d), step)
                else:
                    gaps[channel][l, l + 1] = mul(step, inverse(c))
                    gaps[channel][h, h + 1] = c
                prev[channel] = curr
        return price + visit(a) + visit(b)

    price = visit(root)
    for table, links in zip(slots, gaps, strict=True):
        for (leaf, _), word in links.items():
            image = mul(
                *(
                    substitutions[i] if i > 0 else inverse(substitutions[-i])
                    for i in word
                )
            )
            assert image == mul(*table[leaf])
    return price


def unpack(lengths, bits):
    stack, match, owner = [], {}, {}
    for i, opening in enumerate(bits):
        if opening:
            stack.append(i)
        else:
            j = stack.pop()
            match[i], match[j] = j, i
    assert not stack
    ids = count()
    slots = []
    for v, parts in enumerate(lengths):
        slot = [[next(ids) for _ in range(n)] for n in parts]
        slots.append(slot)
        for i in slot[1]:
            owner[i] = v
    assert next(ids) == len(bits)
    return slots, match, owner


def decode(root, plan, anonymous):
    # No access to the source permutation, free generators or token signs.
    channels = [unpack(*data) for data in anonymous]
    spliced = 0

    def visit(v):
        nonlocal spliced
        if v not in plan:
            return [v, v + 1]
        a, b, k = plan[v]
        left, right = visit(a), visit(b)
        cuts = []
        for slots, match, owner in channels:
            start, end = slots[v][1]
            cursor = end
            chosen = []
            for _ in range(k):
                i = match[cursor]
                leaf = owner[i]
                assert leaf % 2 == 0 and slots[leaf][1][0] == i
                chosen.append(leaf)
                cursor = slots[leaf][1][1]
            assert match[cursor] == start
            cuts.append(chosen)
        hp, lp = cuts
        assert len(set(lp + hp)) == 2 * k
        for ch, (slots, match, _) in enumerate(channels):
            for key in [v, *lp, *hp]:
                for token in slots[key][1]:
                    if token in match:
                        mate = match.pop(token)
                        assert match.pop(mate) == token
            l, h = [slots[i] for i in lp], [slots[i] for i in hp]
            m = slots[v]
            if ch == 0:
                arms = [(x[2], y[0]) for x, y in zip(l, h, strict=True)]
                arms += [(x[0], y[2]) for x, y in zip([*l, m], [m, *h], strict=True)]
            else:
                arms = [(y[0], x[2]) for x, y in zip(l, h, strict=True)]
                arms += [(x[2], y[0]) for x, y in zip([m, *h], [*l, m], strict=True)]
            for forward, backward in arms:
                for i, j in zip(forward, reversed(backward), strict=True):
                    p, q = match.pop(i), match.pop(j)
                    if p == j:
                        assert q == i
                    else:
                        spliced += 1
                        match[p], match[q] = q, p
        low, high = runs(left, lp), runs(right, hp)
        assert [r[-1] for r in low[:-1]] == lp
        assert [r[-1] for r in high[:-1]] == hp
        return [x for pair in zip(low, high, strict=True) for run in pair for x in run]

    seq = visit(root)
    assert all(not match for _, match, _ in channels)
    return seq, spliced


def main():
    rng = Random(451)
    tests = splices = nonempty = 0
    for n in (1, 2, 4, 9, 15, 24, 35):
        for shape in ("comb", "random", "random"):
            root, unused, orders, plan = make(n, rng, shape)
            for mode in ("zero", "endpoint", "mixed", "prefix"):
                data, extra = record(n, root, unused, orders, plan, rng, mode)
                word, pairs = decode(root, plan, data)
                assert word == orders[root]
                tests += 1
                splices += pairs
                nonempty += extra
    assert splices > 0 and nonempty > 0
    print(f"{tests} decodings, {splices} redirects and {nonempty} nonempty end arms")


if __name__ == "__main__":
    main()
