"""Exercise terminal-policy certificates and decode from site data alone."""

from collections import Counter, defaultdict
from itertools import combinations
from random import Random

rng = Random(44171)
stats = Counter()


def xor(values):
    v = 0
    for x in values:
        v ^= x
    return v


def binary(rows):
    return [xor(1 << j for j in row) for row in rows]


def apply(matrix, w):
    return sum(((row & w).bit_count() % 2) << i for i, row in enumerate(matrix))


def reduce_matrix(a):
    """Return a nonzero left/right null pair, or the inverse rows."""
    n = len(a)
    a = a.copy()
    b = [1 << i for i in range(n)]
    pivots = []
    for j in range(n):
        r = len(pivots)
        k = next((i for i in range(r, n) if a[i] >> j & 1), None)
        if k is None:
            continue
        a[k], a[r] = a[r], a[k]
        b[k], b[r] = b[r], b[k]
        for i in range(n):
            if i != r and (a[i] >> j) & 1:
                a[i] ^= a[r]
                b[i] ^= b[r]
        pivots.append(j)
    d = n - len(pivots)
    if d:
        f = next(j for j in range(n) if j not in pivots)
        x = (1 << f) | sum((a[i] >> f & 1) << j for i, j in enumerate(pivots))
        return d, (b[-1], x)
    return d, b


def components(rows):
    ids = list(range(len(rows)))
    for row in rows:
        for j in row:
            a, b = ids[row[0]], ids[j]
            ids = [a if k == b else k for k in ids]
    return [ids[r[0]] for r in rows]


def repair(rows):
    """Raise rank, then join components using two inverse entries."""
    while True:
        d, answer = reduce_matrix(binary(rows))
        if d:
            left, right = answer
            choices = {
                (left >> i & 1, right >> j & 1): (i, j)
                for i, row in enumerate(rows)
                for j in row
            }
            (a, b), (c, e) = next(
                (choices[x], choices[y])
                for x, y in combinations(choices, 2)
                if x[0] != y[0] and x[1] != y[1]
            )
            stats["rank repairs"] += 1
        else:
            comp = components(rows)
            if len(set(comp)) == 1:
                return rows
            a, c = 0, next(i for i, v in enumerate(comp) if v != comp[0])
            b = next(j for j in rows[a] if answer[j] >> a & 1)
            e = next(j for j in rows[c] if answer[j] >> c & 1)
            stats["joins"] += 1
        rows[a][rows[a].index(b)] = e
        rows[c][rows[c].index(e)] = b
        assert reduce_matrix(binary(rows))[0] == max(0, d - 1)
        if not d:
            assert len(set(components(rows))) == len(set(comp)) - 1


def decompose(rows):
    """Read three permutations from the regular incidence multigraph."""
    rows = [row.copy() for row in rows]
    n = len(rows)
    perms = []
    for _ in range(3):
        owner = {}

        def augment(i, seen, owner):
            for j in rows[i]:
                if j not in seen:
                    seen.add(j)
                    if j not in owner or augment(owner[j], seen, owner):
                        owner[j] = i
                        return True
            return False

        assert all(augment(i, set(), owner) for i in range(n))
        for j, i in owner.items():
            rows[i].remove(j)
        perms.append([owner[j] for j in range(n)])
    names, k, z = perms
    return [k[names.index(i)] for i in range(n)], [z[names.index(i)] for i in range(n)]


def chart(k, z):
    n = len(k)
    y = {k[z[i]]: k[k[i]] for i in range(n)}
    links = {}
    for i in range(n):
        for a, b in [
            ((i, 0), (z[i], 1)),
            ((n + i, 1), (n + y[i], 2)),
            ((i, 2), (n + i, 0)),
        ]:
            assert a not in links and b not in links
            links[a], links[b] = b, a
    mate = {i: n + k[i] for i in range(n)}
    mate.update({b: a for a, b in mate.items()})
    rows = [[i, z.index(i), k.index(i)] for i in range(n)]
    for i in range(n):
        a, slot = i, 0
        for _ in range(3):
            assert rows[min(a, mate[a])][slot] == i
            b, slot = links[a, slot]
            a = mate[b]
        assert (a, slot) == (i, 0)
    return rows, mate, links


def inverse(rows):
    d, inv = reduce_matrix(binary(rows))
    assert d == 0
    return [apply(inv, 1 << i) for i in range(len(rows))]


def mark(table, p, j, row, w):
    mask = [w >> c & 1 for c in row]
    if any(mask):
        table[j][p] = mask.index(sum(mask) % 2)


def frontier(rows, order):
    """Greedy last-slot reduction, followed by interval colouring."""
    n = len(rows)
    inv, last, words = inverse(rows), {}, {}
    slots = [(t, c) for t, i in enumerate(order) for c in rows[i]]
    intervals = []
    for t, i in enumerate(order):
        w = inv[i]
        while True:
            q = max(h for h, (_, c) in enumerate(slots) if w >> c & 1)
            if q not in last:
                break
            w ^= last[q]
            stats["pivot changes"] += 1
        last[q] = words[i] = w
        intervals.append((t, q // 3, i))
    total = 0
    for t in range(n):
        b = t + 1 - (n - len({c for j, c in slots if j >= t}))
        assert sum(l <= t <= r for l, r, i in intervals) <= b
        total += b
    table, selects, active = [{} for i in rows], {}, defaultdict(set)
    for l, r, i in sorted(intervals, key=lambda iv: iv[0] - iv[1]):
        p = 1
        while any(p in active[t] for t in range(l, r + 1)):
            p += 1
        for t in range(l, r + 1):
            active[t].add(p)
            j = order[t]
            mark(table, p, j, rows[j], words[i])
        selects[i] = {p: words[i]}
    assert sum(max(d, default=0) for d in table) <= 3 * total
    return table, selects


def cyclic(rows):
    n = len(rows)
    table = [
        {p: row.index((j + (-1, 1, 0)[(j - p) % 3]) % n) for p in range(3)}
        for j, row in enumerate(rows)
    ]
    inv = inverse(rows)
    assert all(w.bit_count() == 2 * (n // 3) + 1 for w in inv)
    return table, {i: {i % 3: inv[i]} for i in range(n)}


def mixed(rows):
    """Offer original columns separately. Their XOR witnesses reuse policies."""
    table = [{} for _ in rows]
    for i, row in enumerate(rows):
        for p in set(row):
            mark(table, p, i, row, 1 << p)
    selects = {
        i: {p: 1 << p for p in range(len(rows)) if w >> p & 1}
        for i, w in enumerate(inverse(rows))
    }
    return table, selects


def certificate(rows, order, table, selects):
    m = binary(rows)
    active = (1 << len(rows)) - 1
    charges, prior = {}, defaultdict(list)
    for i in order:
        c = 0
        for p, w in selects[i].items():
            for j, row in enumerate(rows):
                if not (active >> j & 1):
                    continue
                mask = [w >> h & 1 for h in row]
                if not any(mask):
                    continue
                c += mask[table[j][p]]
                rest = [bit for t, bit in enumerate(mask) if t != table[j][p]]
                assert rest[0] == rest[1]
            y = apply(m, w)
            for v, z in prior[p]:
                assert ((apply(m, w & v) ^ (y & z)) & active) == 0
                stats["product checks"] += 1
            prior[p].append((w, y))
        assert apply(m, xor(selects[i].values())) & active == 1 << i
        assert c >= 1
        charges[i] = c
        active ^= 1 << i
    return charges


def changing_rules(rows, order):
    """Reuse one policy for all inverse words and check the edited-row exception."""
    m, inv = binary(rows), inverse(rows)
    table = [{} for _ in rows]
    prior, changes = [], 0
    active = (1 << len(rows)) - 1
    for i in order:
        w = inv[i]
        for j, row in enumerate(rows):
            if active >> j & 1:
                old = table[j].get(0)
                mark(table, 0, j, row, w)
                if old != table[j].get(0):
                    changes |= 1 << j
        active ^= 1 << i
        prior = [(v, diff | changes) for v, diff in prior]
        for v, diff in prior:
            paired = apply(m, w & v) & active
            assert not (paired & ~diff)
            stats["edited row exceptions"] += bool(paired)
        prior.append((w, 0))
        changes = 0


def contacts(known, links, rules):
    """Receiver computation. No row indices, column data or unknown mates."""
    hits = set()
    for a, rule in enumerate(rules):
        if a in known:
            continue
        for p, t in rule.items():
            b, slot = links[a, t]
            for _ in range(len(links)):
                if b in known:
                    b, slot = links[known[b], slot]
                elif p not in rules[b]:
                    break
                elif rules[b][p] == slot:
                    assert a != b
                    hits.add((p, min(a, b), max(a, b)))
                    break
                else:
                    b, slot = links[b, 3 - slot - rules[b][p]]
            else:
                raise AssertionError("free path did not end")
    return hits


def private(links, rules, *, mate=None, bits=None):
    """Encoder if mate supplied, otherwise decoder."""
    known, answers = {}, {}
    if bits is None:
        bits = []
    pos = 0
    while len(known) < len(rules):
        edges = contacts(known, links, rules)
        for edge in sorted(edges - answers.keys()):
            _p, a, b = edge
            if mate is not None:
                bits.append(mate[a] == b)
                stats["false edges"] += mate[a] != b
            answers[edge] = bits[pos]
            pos += 1
        _p, a, b = min(e for e in edges if answers[e])
        known[a], known[b] = b, a
    assert pos == len(bits) <= 3 * sum(map(len, rules))
    return bits, known


def colour_run(links, rules, radii, *, mate=None, colours=None):
    known, conflicts = {}, defaultdict(set)
    while len(known) < len(rules):
        adj = defaultdict(set)
        for p, a, b in contacts(known, links, rules):
            adj[a].add(b)
            adj[b].add(a)
        ready = []
        for a, r in enumerate(radii):
            if a in known:
                continue
            reached = {a}
            for _ in range(r):
                reached |= set().union(*(adj[b] for b in reached))
            for b in reached - {a}:
                if radii[b] != r:
                    continue
                if mate is not None:
                    if mate[a] != b:
                        conflicts[min(a, mate[a])].add(min(b, mate[b]))
                        continue
                elif colours[a] != colours[b]:
                    continue
                ready.append((a, b))
        a, b = min(ready)
        known[a], known[b] = b, a
        if mate is not None:
            stats["multiple legs"] += b not in adj[a]
    if mate is not None:
        colours = {}
        for a in sorted(mate):
            if a not in colours:
                forbidden = {colours[b] for b in conflicts[a] if b in colours}
                j = next(j for j in range(1, len(forbidden) + 2) if j not in forbidden)
                colours[a] = colours[mate[a]] = j
        stats["conflicts"] += sum(map(len, conflicts.values())) // 2
    return colours, known


def verify(k, z, *, cycle=False):
    rows, mate, links = chart(k, z)
    n = len(rows)
    order = rng.sample(range(n), n)
    changing_rules(rows, order)
    tasks = [(order, frontier(rows, order)), (order, mixed(rows))]
    if cycle:
        tasks.append((range(n), cyclic(rows)))
    for order, (table, selects) in tasks:
        charges = certificate(rows, order, table, selects)
        rules = [table[min(a, mate[a])] for a in range(2 * n)]
        if max(charges.values()) == 1:
            bits, known = private(links, rules, mate=mate)
            assert known == mate == private(links, rules, bits=bits)[1]
            stats["private records"] += 1
        else:
            radii = [charges[min(a, mate[a])] for a in range(2 * n)]
            colours, known = colour_run(links, rules, radii, mate=mate)
            assert known == mate == colour_run(links, rules, radii, colours=colours)[1]
            stats["mixed records"] += 1


if __name__ == "__main__":
    for n in (4, 7, 10, 19, 31):
        verify(
            [(i + 1) % n for i in range(n)], [(i - 1) % n for i in range(n)], cycle=True
        )
    for n in (3, 7, 13, 18):
        verify(*decompose(repair([[i] * 3 for i in range(n)])))
        for _ in range(8):
            slots = list(range(n)) * 3
            rng.shuffle(slots)
            verify(*decompose(repair([slots[i : i + 3] for i in range(0, 3 * n, 3)])))
    for key in (
        "rank repairs",
        "edited row exceptions",
        "joins",
        "private records",
        "mixed records",
        "pivot changes",
        "false edges",
        "conflicts",
        "multiple legs",
        "product checks",
    ):
        assert stats[key], key
    print("Checks passed.", dict(stats))
