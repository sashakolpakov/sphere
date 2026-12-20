"""Verify fresh-support-and-relays-in-the-two-gap-decoder.md."""

from itertools import chain, count
from random import Random

from verify_ancestor_shuffle_decoder import make, runs
from verify_arbitrary_gap_cancellations import build_words, keys
from verify_permutation_crossing_coordinates import inverse


def tree(root, plan):
    ancestors, preorder = {}, []

    def visit(v, anc):
        if v not in plan:
            ancestors[v] = anc
            return
        preorder.append(v)
        a, b, _ = plan[v]
        visit(a, anc + [v])
        visit(b, anc + [v])

    visit(root, [])
    return ancestors, preorder


def slots(plan, v):
    return [(v, s) for s in range(2 * plan[v][2])]


def freshen(root, plan, owner, cells):
    """Name symbols on first use in primary words on each branch."""
    renamed, home = {}, {}

    def visit(v, names):
        if v not in plan:
            return
        names = names.copy()
        for _, s in slots(plan, v):
            ch = 1 - s % 2
            for x in cells[owner[v, s]][ch]:
                key = (ch, abs(x))
                if key not in names:
                    names[key] = i = 1 + len(home)
                    home[i] = v
        for key in slots(plan, v):
            for pos in (key, owner[key]):
                renamed[pos] = tuple(
                    [(1 if x > 0 else -1) * names[ch, abs(x)] for x in word]
                    for ch, word in enumerate(cells[pos])
                )
        for child in plan[v][:2]:
            visit(child, names)

    visit(root, {})
    return renamed, home


def layout(plan, unused, lengths):
    gen = count()
    return {
        key: tuple([next(gen) for _ in range(n)] for n in lengths[key])
        for key in keys(plan, unused)
    }


def flat(pair):
    return list(chain.from_iterable(pair))


def parity(xs):
    row = 0
    for x in xs:
        row ^= 1 << x
    return row


def pivots(rows):
    basis = {}
    for x in rows:
        while x:
            y = 1 << (x.bit_length() - 1)
            if y not in basis:
                basis[y] = x
                break
            x ^= basis[y]
    return [p.bit_length() - 1 for p in basis]


def rank_blocks(plan, preorder, ids, labels):
    """Find the Laplace partition by forcing one column at a time."""
    order = [key for v in preorder for key in slots(plan, v)]
    cols = {}
    for i, key in enumerate(order):
        for t in flat(ids[key]):
            x = labels[t]
            cols[x] = cols.get(x, 0) ^ (1 << i)
    sub = {}
    for x, col in cols.items():
        if len(pivots([*sub.values(), col])) > len(sub):
            sub[x] = col
    assert len(sub) == len(order)
    home = {}
    for v in preorder:
        mask = sum(1 << i for i, key in enumerate(order) if key[0] == v)
        for x, col in sub.items():
            if not (col & mask):
                continue
            sub[x] = col & mask
            if len(pivots(sub.values())) == len(order):
                home[x] = v
            else:
                sub[x] = col & ~mask
                assert len(pivots(sub.values())) == len(order)
    return home


def matching(ids, read):
    """Encode by cancellations, or decode from parentheses only."""
    links = {}
    for ch in range(2):
        stack = []
        for pair in ids.values():
            for i in pair[ch]:
                if read(i, stack):
                    stack.append(i)
                else:
                    j = stack.pop()
                    links[i], links[j] = j, i
        assert not stack
    return links


def record(root, plan, unused, cells, owner, mode):
    _, preorder = tree(root, plan)
    when = {v: i for i, v in enumerate(preorder)}
    if mode == "fresh":
        cells, home = freshen(root, plan, owner, cells)
    lengths = {key: tuple(map(len, cells[key])) for key in cells}
    ids = layout(plan, unused, lengths)
    signed = {
        i: x
        for key in ids
        for i, x in zip(flat(ids[key]), flat(cells[key]), strict=True)
    }
    labels = {i: abs(x) for i, x in signed.items()}
    bits = {}

    def push(i, stack):
        bits[i] = not stack or signed[stack[-1]] != -signed[i]
        return bits[i]

    links = matching(ids, push)
    loc, reg = {}, {}
    for key, leaf in owner.items():
        for a, b in zip(ids[key], ids[leaf], strict=True):
            for i, j in zip(a, reversed(b), strict=True):
                assert signed[i] == -signed[j]
                reg[i], reg[j] = j, i
                loc[i] = loc[j] = key[0]

    if mode == "circuits":
        labels = {}
        for start in signed:
            if start in labels:
                continue
            x = len(labels)
            i = start
            while i not in labels:
                labels[i] = labels[reg[i]] = x
                i = links[reg[i]]
            assert i == start
        home = rank_blocks(plan, preorder, ids, labels)
    if mode == "odd":
        home = {}
        for v in preorder:
            for key in slots(plan, v):
                row = parity(labels[i] for i in flat(ids[key]))
                for x in range(row.bit_length()):
                    if row & (1 << x):
                        home.setdefault(x, v)

    marks, delayed = set(), set()
    for i, x in labels.items():
        if x not in home:
            continue
        if home[x] == loc[i]:
            marks.add(i)
        elif when[home[x]] > when[loc[i]]:
            delayed.add(i)
    deficit = {}
    for v in preorder:
        rows = [
            parity(labels[i] for i in flat(ids[key]) if i in marks)
            for key in slots(plan, v)
        ]
        deficit[v] = len(rows) - len(pivots(rows))
    if mode == "circuits":
        assert not sum(deficit.values())
    relay = {}
    if mode == "circuits":
        relay = {i: reg[i] for i in delayed}
    else:
        for pair in ids.values():
            stack = []
            for i in flat(pair):
                if i not in delayed:
                    continue
                if stack and labels[stack[-1]] == labels[i]:
                    j = stack.pop()
                    relay[i], relay[j] = j, i
                else:
                    stack.append(i)
            rest = {}
            for i in stack:
                x = labels[i]
                if x in rest:
                    j = rest.pop(x)
                    relay[i], relay[j] = j, i
                else:
                    rest[x] = i
            assert not rest
    assert set(relay) == delayed
    tags, stack, cost = {}, [], 0
    for i in signed:
        if i in marks:
            tags[i] = "mark"
        elif i in relay:
            if relay[i] > i:
                tags[i] = "open"
                stack.append(i)
            else:
                idx = len(stack) - stack.index(relay[i])
                tags[i] = idx
                stack.pop(-idx)
                cost += idx.bit_length() - 1
        else:
            tags[i] = None
    assert not stack
    return (lengths, bits, tags), deficit, cost


def solve(root, plan, unused, data, seeds, truth=None):
    """Encoder fills seeds with truth. Decoder repeats without truth."""
    ancestors, preorder = tree(root, plan)
    lengths, bits, tags = data
    ids = layout(plan, unused, lengths)
    live = matching(ids, lambda i, _: bits[i])
    place, relay, stack = {}, {}, []
    for key, pair in ids.items():
        for i in flat(pair):
            place[i] = key
            if tags[i] == "open":
                stack.append(i)
            elif isinstance(tags[i], int):
                j = stack.pop(-tags[i])
                relay[i], relay[j] = j, i
    orders = {x: [x, x + 1] for x in ancestors}
    decoded = {}
    hops = 0
    for v in reversed(preorder):
        a, b, k = plan[v]
        seen = set()

        def visit(start, seen=seen):
            nonlocal hops
            todo = [start]
            while todo:
                key = todo.pop()
                if key in seen:
                    continue
                seen.add(key)
                for i in flat(ids[key]):
                    if tags[i] != "mark":
                        continue
                    j = live[i]
                    while j in relay:
                        hops += 1
                        j = live[relay[j]]
                    assert tags[j] == "mark"
                    todo.append(place[j])

        for key in slots(plan, v):
            visit(key)
        if truth is None:
            for x, idx in seeds.items():
                if ancestors[x][idx] == v:
                    visit((x, 0))
        else:
            for key in slots(plan, v):
                leaf = truth[key]
                if leaf not in seen:
                    x = leaf[0]
                    seeds[x] = ancestors[x].index(v)
                    visit(leaf)
        assert len(seen) == 4 * k
        cuts = {x for x, _ in seen if x not in plan}
        low, high = runs(orders[a], cuts), runs(orders[b], cuts)
        assert len(low) == len(high) == k + 1
        orders[v] = [
            x for pair in zip(low, high, strict=True) for run in pair for x in run
        ]
        for key in slots(plan, v):
            s = key[1]
            leaf = ((low, high)[s % 2][s // 2][-1], 0)
            decoded[key] = leaf
            for w, z in zip(ids[key], ids[leaf], strict=True):
                for i, j in zip(w, reversed(z), strict=True):
                    p, q = live.pop(i), live.pop(j)
                    if p != j:
                        live[p], live[q] = q, p
    assert not live
    return orders[root], decoded, hops


def case(root, plan, unused, cells, owner, expected):
    results = {}
    anc, _ = tree(root, plan)
    for mode in ("fresh", "odd", "circuits"):
        data, deficit, cost = record(root, plan, unused, cells, owner, mode)
        seeds = {}
        solve(root, plan, unused, data, seeds, truth=owner)
        for v, d in deficit.items():
            assert sum(anc[x][idx] == v for x, idx in seeds.items()) <= d
        order, decoded, hops = solve(root, plan, unused, data, seeds)
        assert (order, decoded) == (expected, owner)
        results[mode] = sum(deficit.values()), cost, len(seeds), hops
    return results


def chain_case(r):
    plan, owner, cells = {}, {}, {}
    left = 0
    order = list(range(2 * r))
    for i in range(1, 2 * r):
        v = 2 * i - 1
        plan[v] = (left, 2 * i, int(i >= r))
        left = v
        if i < r:
            continue
        a = 2 * r - i
        k = 2 * (a - 1)
        assert order.index(k + 1) == order.index(k) + 1
        assert all(order.index(x) < order.index(k) for x in range(k))
        order.insert(order.index(k) + 1, 2 * i)
        order.append(2 * i + 1)
        h = [a + 1, a, -a - 1] if a < r else [r]
        for s, x, pair in [(0, k, ([], [r + a])), (1, 2 * i, (h, []))]:
            owner[v, s] = (x, 0)
            cells[x, 0] = pair
            cells[v, s] = tuple(map(inverse, pair))
    stats = case(left, plan, set(), cells, owner, order)
    assert stats["fresh"][0] == r - 1
    assert stats["odd"][:2] == (0, 0)


def main():
    rng = Random(47135)
    for r in (1, 2, 7, 23):
        chain_case(r)
    count_cases = seeds = hops = cost = 0
    for n in (1, 2, 5, 11, 17, 30):
        for shape in ("comb", "random", "random", "random"):
            root, unused, orders, plan = make(n, rng, shape)
            for mode in (
                "time-unit",
                "time-mixed",
                "gap-unit",
                "gap-mixed",
                "conjugate",
            ):
                cells, owner = build_words(n, root, unused, orders, plan, rng, mode)
                stats = case(root, plan, unused, cells, owner, orders[root])
                for _, j, s, h in stats.values():
                    count_cases += 1
                    seeds += s
                    hops += h
                    cost += j
    assert seeds and hops and cost
    print(
        f"Four chains and {count_cases} decoding checks passed with {seeds} seeds, {hops} relay steps, J sum {cost}."
    )


if __name__ == "__main__":
    main()
