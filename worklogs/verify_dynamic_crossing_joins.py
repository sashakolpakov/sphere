"""Replay dynamic crossing joins with both possible sheet transitions.

python3 -B worklogs/verify_dynamic_crossing_joins.py
"""

from collections import Counter, defaultdict
from functools import reduce
from itertools import pairwise
from operator import xor
from random import Random

from verify_residue_complements import cycles, inv, mul
from verify_second_crossing_joins import closure, joins, rows
from verify_six_crossing_equations import cycle_ids, rank

rng = Random(9142)
stats = Counter()


def reverse(word):
    return tuple(-step for step in reversed(word))


def segment(width, keep, s, t):
    """Strictly between consecutive selected endpoints, one full turn if s=t."""
    word = []
    j = s
    while True:
        word.append(j + 1)
        j = (j + 1) % width
        if j == t:
            return tuple(word)
        if j in keep:
            word.append(0)  # crossing


def decode(maps, ports, parent, paid, free):
    """Read only supplied words, local maps, ports, and seed matches."""
    found = {}

    def match(a, b):
        assert a[0] != b[0]
        assert found.get(a, b) == b and found.get(b, a) == a
        found[a], found[b] = b, a

    def walk(x, word):
        for token in word:
            if not token:
                if x not in found:
                    return None
                x = found[x]
            else:
                x = maps[x, token]
        return x

    def root(x):
        for _ in range(len(parent)):
            if x is None or parent[x] is None:
                return x
            x = walk(x, ports[x][parent[x]])
        raise AssertionError("parent cycle")

    for a, b in paid:
        match(a, b)
    tasks = list(free)
    rng.shuffle(tasks)
    while True:
        old = len(found)
        for a, word in tasks:
            b = walk(a, word)
            u, v = root(a), root(b)
            if u is not None and v is not None:
                match(u, v)
        pending = list(found.items())
        rng.shuffle(pending)
        for a, b in pending:
            assert ports[a].keys() == ports[b].keys()
            for key in ports[a]:
                u, v = walk(a, ports[a][key]), walk(b, ports[b][key])
                if u is not None and v is not None:
                    match(u, v)
        if old == len(found):
            return found


def check(w, raw, width, keep_rows, two_rounds=False):
    """Use a fresh anonymous labelling. For the abstract tests each slot is private."""
    n = len(w)
    back = rng.sample(range(n), n)
    maps = {}
    ports = defaultdict(dict)
    tree = defaultdict(list)
    parent = {}
    paid, free = [], []

    def at(i, bank):
        return (1, back[i]) if bank else (0, i)

    def local(a, b, token):
        for x, y, code in ((a, b, token), (b, a, -token)):
            assert maps.setdefault((x, code), y) == y

    def eval_word(x, word):
        # Only for verifying the encoder's links.
        for token in word:
            if token:
                x = maps[x, token]
            else:
                x = at(back.index(x[1]) if x[0] else x[1], 1 - x[0])
        return x

    def link(u, v, lifts):
        p, q = len(tree[u]), len(tree[v])
        assert max(p, q) < 20
        for b, word in enumerate(lifts):
            a = at(u, b)
            dest = eval_word(a, word)
            assert dest == at(v, dest[0])
            if not b:
                swap = dest[0]
            assert dest[0] == b ^ swap
            assert p not in ports[a] and q not in ports[dest]
            ports[a][p], ports[dest][q] = word, reverse(word)
        tree[u].append((v, swap))
        tree[v].append((u, swap))
        return swap

    def join(v, keep, s, t):
        pair = [segment(len(v), keep, s, t), reverse(segment(len(v), keep, t, s))]
        # First segment starts after crossing s. Second starts before it.
        if s % 2 == 0:
            pair.reverse()
        return link(v[s], v[t], pair)

    orig = cycle_ids(w)
    first = closure(raw, orig) if two_rounds else orig
    for i, j in enumerate(w):
        for b in range(2):
            local(at(i, b), at(j, b), 7)
    for cyc in cycles(w):
        for i, j in pairwise(cyc):
            link(i, j, [(7,), (7,)])
    for v in raw:
        for j, i in enumerate(v):
            k = v[(j + 1) % len(v)]
            for b in range(2):
                if b != j % 2 or first[i] == first[k]:
                    local(at(i, b), at(k, b), j + 1)

    block = dict(orig)

    def merge(a, b):
        assert a != b
        for i, value in block.items():
            if value == b:
                block[i] = a

    if two_rounds:
        for labels in (orig, first):
            for v, s, t in joins(raw, labels):
                a, b = block[v[s]], block[v[t]]
                if a != b:
                    assert join(v, (s, t), s, t) == 0
                    merge(a, b)
                    stats["initial links"] += 1
            assert block == closure(raw, labels)
    q = len(set(block.values()))
    masks = [reduce(xor, (1 << block[v[j]] for j in keep), 0) for v, keep in keep_rows]
    assert rank(masks) == q - 1 and all(len(k) == width for _, k in keep_rows)

    def root_tree(label):
        root = rng.choice([i for i in block if block[i] == label])
        order, side = [root], {root: 0}
        for b in range(2):
            assert at(root, b) not in parent
            parent[at(root, b)] = None
        for i in order:
            for j, swap in tree[i]:
                if j in side:
                    continue
                side[j] = side[i] ^ swap
                order.append(j)
                p = tree[j].index((i, swap))
                for b in range(2):
                    parent[at(j, b)] = p
        assert set(order) == {i for i in block if block[i] == label}
        return root, side

    installed = set()

    def pay(label):
        site, _ = root_tree(label)
        installed.add(label)
        paid.append((at(site, 0), at(site, 1)))

    pay(block[0])
    used = set()
    while set(block.values()) - installed:
        for row_no, (v, keep) in enumerate(keep_rows):
            positions = [j for j in keep if block[v[j]] not in installed]
            if len(positions) % 2:
                break
        else:
            raise AssertionError("rank")
        assert row_no not in used
        used.add(row_no)
        counts = Counter(block[v[j]] for j in positions)
        d = len(counts)
        if d >= (4 if width == 6 else 3):
            singles = [j for j in positions if counts[block[v[j]]] == 1]
            s, t = singles[0], singles[-1]
            a, b = block[v[s]], block[v[t]]
            for label in counts.keys() - {a, b}:
                pay(label)
            swap = join(v, keep, s, t)
            stats["swapped" if swap else "straight"] += 1
            merge(a, b)
        else:
            target = next(label for label in counts if counts[label] % 2)
            for label in counts.keys() - {target}:
                pay(label)
            _, side = root_tree(target)
            loc = [j for j in positions if block[v[j]] == target]
            s, t = next(
                (s, t)
                for s, t in zip(loc, loc[1:] + loc[:1])
                if (s % 2 ^ side[v[s]]) == (t % 2 ^ side[v[t]])
            )
            u = at(v[s], 1 - s % 2)
            word = segment(len(v), keep, s, t)
            assert eval_word(u, word) == at(v[t], t % 2)
            if s == t:
                stats["full circuit"] += 1
            if 1 - s % 2 == t % 2:
                stats["same bank free"] += 1
                assert v[s] != v[t]
            free.append((u, word))
            installed.add(target)
    assert len(parent) == 2 * n
    assert len(paid) <= ((3 * q + 1) // 4 if width == 6 else (q + 1) // 2)
    result = decode(maps, ports, parent, paid, free)
    assert all(result[at(i, b)] == at(i, 1 - b) for i in range(n) for b in range(2))
    stats["replays"] += 1
    return len(paid)


def abstract(lines, width, skip=None):
    """Create separate occurrence sites grouped by product cycles."""
    q = 1 + max(max(row) for row in lines)
    # Extra rows put the test at full rank regardless of the chosen prefix.
    lines = list(lines) + [(j,) + (0,) * (width - 1) for j in range(1, q)]
    groups = defaultdict(list)
    data, active = [], []
    if skip is not None:
        assert width == 4
        keep = tuple(j for j in range(6) if j not in (skip, (skip + 1) % 6))
    else:
        keep = tuple(range(width))
    for v in lines:
        assert len(v) == width
        if skip is not None:
            v = tuple(v[keep.index(j)] if j in keep else 0 for j in range(6))
        base = len(data) * len(v)
        data.append(tuple(range(base, base + len(v))))
        active.append((data[-1], keep))
        for j, i in enumerate(v):
            groups[i].append(base + j)
    w = [None] * sum(map(len, data))
    for c in groups.values():
        for i, j in zip(c, c[1:] + c[:1]):
            w[i] = j
    return check(w, data, width, active)


def native():
    # The strict second-round example from the transport proof.
    y, z, k = (5, 3, 1, 2, 0, 4), (0, 2, 1, 4, 5, 3), (1, 3, 4, 0, 2, 5)
    c, w = mul(inv(y), k), mul(inv(y), z)
    assert mul(k, k) == mul(y, k, z)
    assert rank([(1 << i) ^ (1 << k[i]) ^ (1 << z[i]) for i in range(6)]) == 6
    raw = list(rows(y, z, k, c))
    assert check(w, raw, 6, [(v, range(6)) for v in raw], True) == 1
    assert stats["initial links"] == 2


def four_lists():
    lists = (
        (0, 5, 2, 1, 4, 3),
        (1, 2, 5, 8, 7, 6),
        (3, 11, 10, 9, 8, 0),
        (9, 10, 11, 4, 6, 7),
        (4, 3, 0, 8, 7, 6),
    )

    def mask(v):
        return reduce(xor, (1 << j for j in v), 0)

    assert mask(lists[0]) ^ mask(lists[1]) == mask(lists[4])
    for v in lists[:4]:
        assert set(v[1:3]) in ({2, 5}, {10, 11})
        # Check all cyclic shifts, both directions and the wrap-around pair.
        for direction in (-1, 1):
            for start in range(6):
                keep = [
                    j for j in range(6) if (start + direction * j) % 6 not in {1, 2}
                ]
                s, t = next(
                    (s, t)
                    for s, t in zip(keep, keep[1:] + keep[:1])
                    if (t - s) % 6 == 3
                )
                assert segment(6, keep, s, t) == (
                    s + 1,
                    (s + 1) % 6 + 1,
                    (s + 2) % 6 + 1,
                )
                assert s % 2 != t % 2
    for b in (1, 2, 8):
        rows = []
        for i in range(b):
            others = [1 << (1 + 4 * i + j) for j in range(4)]
            rows.extend(reduce(xor, others) ^ y ^ 1 for y in others)
        assert rank(rows) == 4 * b


if __name__ == "__main__":
    native()
    four_lists()
    # The first and last surviving singletons are joined. Both sheet
    # arrangements and a long chain of unresolved joins are exercised.
    for skip in (None, *range(6)):
        assert abstract([(0, 1, 2, 3), (1, 2, 3, 1)], 4, skip) == 2
    assert abstract([(0, 1, 2, 3, 4, 5), (1, 2, 5, 1, 0, 0)], 6) == 4
    abstract([(0, 1, 2, 3, 4, 5), (0, 1, 2, 3, 4, 5), (0, 1, 1, 2, 2, 3)], 6)
    abstract([(0, 1, 2, 3), (1, 4, 0, 5), (5, 6, 7, 0), (3, 4, 5, 1)], 4)
    abstract([(0, 1, 1, 2, 2, 3)], 6)
    for width in (4, 6):
        for q in (5, 11, 21):
            abstract(
                [(0,) + tuple(rng.choices(range(q), k=width - 1)) for _ in range(q)],
                width,
            )
    assert all(
        stats[k] for k in ("swapped", "straight", "same bank free", "full circuit")
    )
    print(dict(stats))
