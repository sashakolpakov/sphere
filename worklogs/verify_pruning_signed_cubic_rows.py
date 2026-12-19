"""Test the binary minor and both local reconstruction records."""

from collections import Counter, defaultdict
from random import Random

from verify_low_column_propagation import check as check_residual
from verify_seven_ninths_cubic_rows import inverse


def compose(a, b):
    return tuple(a[j] for j in b)


def independent_minor(columns):
    basis, chosen = {}, []
    for j, col in enumerate(columns):
        mask = 0
        for i in col:
            mask ^= 1 << i
        while mask:
            pivot = mask.bit_length() - 1
            if pivot not in basis:
                basis[pivot] = mask
                chosen.append(j)
                break
            mask ^= basis[pivot]
    return set(basis), chosen


def link(mapping, p, q):
    assert p not in mapping and q not in mapping and p != q
    mapping[p], mapping[q] = q, p


def crossing(turns, p, q):
    # Store slot numbers only. A crossing requires an installed partner.
    turns[p], turns[q] = ("x", q[1]), ("x", p[1])


def join(turns, p, q, kind):
    assert p[0] == q[0]
    turns[p], turns[q] = (kind, q[1]), (kind, p[1])


def splice(turns, p, q, kind):
    # p and q are at the lower-numbered site of their common row.
    join(turns, p[0], q[0], kind)
    join(turns, p[1], q[1], kind)


def next_port(turns, p, known):
    site, _ = p
    kind, slot = turns[p]
    if kind == "x":
        site = known.get(site)
    return None if site is None or kind == "t" else (site, slot)


def objects(edges, turns, known):
    """Canonical traversal of every currently complete path or circuit."""
    unused = set(turns)
    while unused:
        stack = [min(unused)]
        ports = set()
        blocked = False
        while stack:
            p = stack.pop()
            if p in ports:
                continue
            ports.add(p)
            stack.append(edges[p])
            q = next_port(turns, p, known)
            if q is not None:
                stack.append(q)
            elif turns[p][0] != "t":
                blocked = True
        unused -= ports
        if blocked:
            continue
        ends = sorted(p for p in ports if turns[p][0] == "t")
        assert len(ends) in (0, 2)
        start = ends[0] if ends else min(ports)
        p, marks, visited = start, [], set()
        while True:
            q = edges[p]
            visited.update((p, q))
            p = next_port(turns, q, known)
            if p is None:
                assert q == ends[1]
                break
            if turns[q][0] == "s":
                marks.append(q[0])
            if p == start:
                assert not ends
                break
        assert visited == ports
        yield ports, [p[0] for p in ends], marks


def decode(edges, turns, known, parens, stats):
    # No retirement order, column names or target partner names as inputs.
    while True:
        old_size = len(known)
        for _, ends, marks in objects(edges, turns, known):
            pairs = []
            if ends:
                pairs.append(ends)
            stack = []
            for i in marks:
                if parens[i]:
                    stack.append(i)
                    stats["max nesting"] = max(stats["max nesting"], len(stack))
                else:
                    pairs.append((stack.pop(), i))
            assert not stack
            for i, j in pairs:
                assert known.setdefault(i, j) == j
                assert known.setdefault(j, i) == i
        if len(known) == old_size:
            return
        stats["completed passes"] += 1


def run(a, z, rng, stats, arbitrary):
    n = len(a)
    full = dict(enumerate(a))
    row = tuple(min(i, a[i]) for i in range(n))
    rows = {i for i in range(n) if a[i] > i}
    zi = tuple(z.index(i) for i in range(n))
    k = compose(z, a)
    y = compose(compose(k, k), tuple(compose(k, z).index(i) for i in range(n)))
    l = compose(zi, compose(y, z))
    assert compose(y, y) == tuple(range(n))
    assert compose(a, compose(z, a)) == compose(l, compose(a, z))

    def signed(i):
        return [row[h] for h in (i, z[i], z[a[i]]) if h != a[h]]

    active, chosen = independent_minor([signed(i) for i in sorted(rows)])
    supplied = rows - active
    stats["singular"] += bool(supplied)
    all_columns = [sorted(rows)[j] for j in chosen]
    edges, turns, forward = {}, {}, {}
    columns = []
    for i in all_columns:
        j = a[i]
        # An edge end is (site, slot), with slots Z-out, Z-in and L.
        x, u, v = (i, 0), (z[i], 1), (a[z[i]], 2)
        y0, w, r = (j, 0), (z[j], 1), (a[z[j]], 2)
        assert l[v[0]] == r[0]
        link(edges, x, u)
        link(edges, y0, w)
        link(edges, v, r)
        col = {}
        for p, q in ((x, y0), (u, v), (w, r)):
            assert p[0] == a[q[0]]
            crossing(turns, p, q)
            col[min(p, q)] = tuple(sorted((p, q)))
        columns.append(col)

    def matrix():
        return [
            [sum(p[0] == i for p in col) % 2 for col in columns] for i in sorted(active)
        ]

    initial = matrix()
    first_d = sum(sum(r) == 3 for r in initial)
    assert inverse(initial, 2) is not None or not active
    known = {i: j for i, j in full.items() if i == j or row[i] in supplied}
    forward_rows = set()
    while active:
        rows_at = defaultdict(list)
        occurrences = []
        by_col = []
        for j, col in enumerate(columns):
            counts = Counter()
            for p in col:
                if p[0] in active:
                    rows_at[p[0]].append((j, p))
                    counts[p[0]] += 1
            occurrences.append(counts)
            odd = [i for i in counts if counts[i] % 2]
            if len(odd) == 1:
                by_col.append(("forward", odd[0], j))
        by_row = [
            ("reverse" if len(v) == 1 else "splice", i, v[0][0])
            for i, v in rows_at.items()
            if len(v) <= 2
        ]
        if not by_col and not by_row:
            break
        mode, i, j = rng.choice(by_col + by_row if arbitrary else by_col or by_row)
        stats[mode] += 1
        col = columns[j]
        if mode == "forward":
            forward_rows.add(i)
            obj = next(
                ports
                for ports, _, _ in objects(edges, turns, full)
                if min(col) in ports
            )
            temp = {p: turns[p] for p in obj}
            for h, count in occurrences[j].items():
                slots = [col[p] for p in col if p[0] == h]
                if count % 2:
                    assert i == h
                    for p in slots.pop():
                        temp[p] = ("t", None)
                if slots:
                    stats["cancellations"] += 1
                    splice(temp, *slots, "local")
            path = next(ports for ports, ends, _ in objects(edges, temp, full) if ends)
            assert not (forward.keys() & path)
            for p in path:
                kind, slot = temp[p]
                forward[p] = ("local" if kind == "s" else kind, slot)
        elif mode == "reverse":
            for p in col[rows_at[i][0][1]]:
                turns[p] = ("t", None)
        else:
            (_, p), (other, q) = rows_at[i]
            assert j < other
            splice(turns, col.pop(p), columns[other].pop(q), "s")
            columns[other].update(col)
        active.remove(i)
        columns.pop(j)
        assert len(columns) == len(active)
        if active:
            assert inverse(matrix(), 2) is not None
    if not arbitrary:
        assert len(active) <= first_d
    stats["nonempty residual"] += bool(active)

    # Encode one parenthesis bit per spliced site.
    parens = {}
    for _, _, marks in objects(edges, turns, full):
        for i in marks:
            assert i not in parens
            parens[i] = a[i] not in parens
    decode(edges, forward, known, {}, stats)
    assert all(i in known for i in forward_rows)
    assert all(a[i] == j for i, j in known.items())

    # Recover the compressed strand endpoints without residual partners.
    slots = {
        q
        for col in columns
        for p, cross in col.items()
        if p[0] in active
        for q in cross
    }
    strands = {}
    for p in slots:
        q = edges[p]
        while q not in slots:
            q = edges[next_port(turns, q, known)]
        strands[p] = q
    assert all(strands[strands[p]] == p for p in slots)
    # Check that the recovered strands with the actual residual crossings
    # have exactly the binary columns supplied to the one-fifth verifier.
    if active:
        check_residual(matrix(), 2, stats)
    known.update({i: j for i, j in full.items() if row[i] in active})
    reduced = {p: turns[p] for p in slots}
    support = Counter()
    for ports, _, _ in objects(strands, reduced, known):
        support[tuple(sum(p[0] == i for p in ports) % 2 for i in sorted(active))] += 1
    assert support == Counter(zip(*matrix()))
    decode(edges, turns, known, parens, stats)
    assert known == full
    return len(supplied)


if __name__ == "__main__":
    rng = Random(40821)
    stats = Counter()
    # Here Y=Z, the coefficients have three orbits and K,Z act transitively.
    assert run((1, 0, 3, 2, 5, 4), (5, 2, 1, 4, 3, 0), rng, stats, False) == 2
    for n in (8, 16, 24, 32, 48):
        for j in range(24):
            order = list(range(n))
            rng.shuffle(order)
            a = list(range(n))
            for i in range(0, 2 * (n // 2 - j % 4), 2):
                p, q = order[i : i + 2]
                a[p], a[q] = q, p
            rng.shuffle(order)
            for arbitrary in (False, True):
                run(tuple(a), tuple(order), rng, stats, arbitrary)
    assert all(
        stats[key]
        for key in (
            "splice",
            "reverse",
            "forward",
            "cancellations",
            "singular",
            "nonempty residual",
        )
    )
    assert stats["max nesting"] >= 3
    print("All checks passed.", dict(stats))
