"""Check parent intervals and both rows in the six-return action."""

from random import Random

from verify_all_commuting_registers import invariants
from verify_all_parent_choices import shorten
from verify_neutral_letter_orders import build
from verify_one_walk_free_group import inverse, mul


def run(parents, basis=False):
    m = len(parents)
    h = m + 1
    v = [[]]
    a = [[]]
    d = [[]]
    child = [[]]
    succ = [0]
    p = [[]]
    f = [[]]
    for j, k in enumerate(parents, 1):
        left = child[k][-1] if child[k] else k
        inverse_v = mul(
            *(mul(v[t], a[t] if parents[t - 1] > k else []) for t in range(left + 1, j))
        )
        v.append(inverse(inverse_v))
        a.append(mul(inverse_v, [j]) if basis else [j])
        prev = succ[k]
        d.append(mul(d[prev], a[j]))
        f.append(p[k])
        assert v[j] == mul(inverse(d[j - 1]), inverse(f[j - 1]), f[j], d[prev])
        b = mul(d[j], inverse(d[prev]))
        for t in range(k + 1, j):
            p[t] = mul(f[j], b, inverse(f[j]), p[t])
        p.append(mul(f[j], b))
        succ.append(prev)
        succ[k] = j
        child[k].append(j)
        child.append([])
        for i in range(-1, j):
            assert mul(
                *(
                    mul(v[t], a[t] if t and parents[t - 1] > i else [])
                    for t in range(i + 1, j + 1)
                )
            ) == mul(
                *(mul(v[t], *(a[x] for x in child[t])) for t in range(i + 1, j + 1))
            )
    orig = v[1:] + a[1:]
    changed = shorten(orig, m)
    v = [[]] + changed[:m]
    a = [[]] + changed[m:]
    v[0] = inverse(mul(*(mul(x, y) for x, y in zip(v, a))))
    labels = v + a[1:]
    values = []
    slots = []
    for w in labels:
        slots.append(list(range(len(values), len(values) + len(w))))
        values.extend(w)

    def match(groups):
        row = []
        stack = []
        pairs = []
        for i, group in enumerate(groups):
            for tag in [i] + group:
                row.append(tag)
                for x in slots[tag]:
                    if stack and values[stack[-1]] == -values[x]:
                        pairs.append((stack.pop(), x))
                    else:
                        stack.append(x)
        assert not stack
        return pairs, {x: y for x, y in zip(row, row[1:] + row[:1])}

    first = [[]] + [[m + i] for i in range(1, h)]
    second = [[m + x for x in group] for group in child]
    left, P = match(first)
    right, Q = match(second)
    prev = {v: k for k, v in P.items()}
    seen = set()
    stack = []
    x = 0
    while x not in seen:
        seen.add(x)
        if x <= m:
            stack.append(x)
        else:
            assert stack.pop() == x - m
        x = prev[Q[x]]
    assert x == 0 and len(seen) == 2 * m + 1 and stack == [0]
    t, p, q, _, _, blocks = build(first, second, list(map(len, labels)), left, right)
    assert len(t) == 8 * m + 2 + len(values)
    slot = {x: i - m for i, block in enumerate(blocks) if i > m for x in block}
    unvisited = {x for block in blocks for x in block}
    rows = []
    while unvisited:
        x = next(iter(unvisited))
        row = []
        while x in unvisited:
            unvisited.remove(x)
            if x in slot:
                row.append(slot[x])
            x = q[x]
            unvisited.remove(x)
            if x in slot:
                row.append(-slot[x])
            x = p[x]
        rows.append(row)
    assert invariants(m, rows) == (0, [])
    return sum(map(len, orig)), sum(map(len, changed))


def main():
    rng = Random(45531)
    for m in [1, 2, 5, 9, 14, 21]:
        assert run([0] * m) == (m, m)
        run(list(range(m)))
        for _ in range(6):
            k = [rng.randrange(j) for j in range(1, m + 1)]
            for flag in [True, False]:
                run(k, flag)
    print(
        "Sibling intervals, inherited factors, tree traversal and six-return checks passed."
    )


if __name__ == "__main__":
    main()
