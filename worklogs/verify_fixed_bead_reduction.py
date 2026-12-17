"""Check fixed-sheet elimination, edited pages, and reconstruction from their marks."""
from itertools import permutations

from verify_four_comparisons_for_paired_doublets import compose, cycles, inverse


def genus(y, order):
    position = {v: k for k, v in enumerate(order)}
    z = [position[y[v]] for v in order]
    return (len(order) + 1 - len(cycles(z)) - len(cycles(z[1:] + z[:1]))) // 2


def read(y, keep):
    n = len(y)
    g = [(v - 1) % n for v in y]
    f = inverse(g)
    moved = {g[k] for k in keep}
    tokens = [([g[k]] if k in keep else []) + ([k] if k not in moved else [])
              for k in range(n)]
    return f, moved, tokens


def decode(y, keep, moved, tokens, seeds):
    known = {token[-1]: k for k, token in enumerate(tokens)
             if token and token[-1] not in moved}
    known.update(seeds)
    while True:
        size = len(known)
        for j in keep:
            if j in known and y[j] in known:
                p = tokens[known[j]][0]
                old_slot = (known[y[j]] - 1) % len(y)
                assert known.setdefault(p, old_slot) == old_slot
        if size == len(known):
            return known


def branches(y, keep, f):
    reach = {j: {j} | ({f[j], f[y[j]]} & keep) for j in keep}
    for k in keep:
        for j in keep:
            if k in reach[j]:
                reach[j].update(reach[k])
    selected = set()
    for j in keep:
        degree = sum(j == v for k in reach[j] for v in (f[k], f[y[k]]) if j in reach[k])
        if degree == 2:
            selected.add(j)
    return selected


def full_rank(y, keep, f):
    pivots = {}
    for j in keep:
        row = 1 << j
        for v in (f[j], f[y[j]]):
            if v in keep:
                row ^= 1 << v
        while row and row.bit_length() in pivots:
            row ^= pivots[row.bit_length()]
        if row:
            pivots[row.bit_length()] = row
    return len(pivots) == len(keep)


def check(y, keep, bits):
    n = len(y)
    f, moved, tokens = read(y, keep)
    edited = [label for token in tokens for label in token]
    order, d = [], n
    used = {y[j] for j in range(n) if j not in keep}
    for j in range(n):
        if j in used:
            count = 1 + int((bits + j) % 3 == 0)
            order.extend(range(d, d + count))
            d += count
        order.append(j)
    old_y = list(y) + list(range(n, d))
    old_x = list(range(1, n)) + [0] + list(range(n, d))
    x = list(range(d))
    for a, b in zip(order, order[1:] + order[:1]):
        x[a] = b
    t = compose(inverse(x), old_y)
    z = compose(inverse(t), compose(old_y, t))
    assert genus(z, order) == genus(y, edited)
    dperm = compose(x, inverse(old_x))
    v = compose(inverse(old_y), compose(dperm, old_y))
    for i in range(n):
        start = v[f[i]]
        assert t[start] == i
        rhs = [j if j < n else None for j in (start, z[start])]
        assert rhs == [j if j in keep else None for j in (f[i], f[y[i]])]
    for i in range(n, d):
        assert z[v[i]] == v[i] and t[v[i]] == i

    if full_rank(y, keep, f):
        seeds = {(y[j] - 1) % n for j in branches(y, keep, f)}
        name = inverse(edited)
        page_y = [name[y[i]] for i in edited]
        renamed = [[name[j] for j in token] for token in tokens]
        slots = decode(page_y, {name[j] for j in keep}, {name[j] for j in moved},
                       renamed, {name[j]: j for j in seeds})
        assert slots == dict(enumerate(edited))


def main():
    checked = 0
    for n in range(2, 7):
        for y in permutations(range(n)):
            if any(j == i for j, i in enumerate(y)):
                continue
            for bits in range(1 << n):
                keep = {i for i in range(n) if bits >> i & 1}
                check(y, keep, bits)
                checked += 1
    for b in range(1, 15):
        y = [4*i + k for i in range(b) for k in (2, 3, 0, 1)]
        keep = set(range(0, 4*b, 4))
        f, _, tokens = read(y, keep)
        assert genus(y, list(range(4*b))) == b
        assert genus(y, sum(tokens, [])) == 0
        assert all(f[k] not in keep and f[y[k]] not in keep for k in keep)
    print(f"Verified {checked:,} core/mark pairs and the crossing-packet family.")


if __name__ == '__main__':
    main()
