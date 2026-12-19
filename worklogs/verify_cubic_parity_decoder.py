"""Test the local decoder without giving the receiver any circuit or row order."""

from collections import Counter, defaultdict, deque
from itertools import combinations
from random import Random

rng = Random(71161)
stats = Counter()


def connect(d, p, q):
    assert p != q and p not in d and q not in d
    d[p], d[q] = q, p


def orient(instance):
    """Make fixed links from signed circuits and independent local slot names."""
    g = max(max(col) for col in instance if col) + 1
    sites = list(range(2 * g))
    rng.shuffle(sites)
    ends = list(zip(sites[::2], sites[1::2]))
    labelled = [[(h, rng.choice((1, -1))) for h in col] for col in instance]
    return model(ends, labelled)


def model(ends, labelled, chart=False):
    mates, slots, links, occurrences = {}, {}, {}, {}
    free = {}
    for a, b in ends:
        connect(mates, a, b)
        for i in (a, b):
            free[i] = rng.sample(range(3), 3)
    for j, col in enumerate(labelled):
        circuit = []
        for k, (h, sign) in enumerate(col):
            a, b = ends[h]
            if chart:
                p, q = (a, (0, 2, 1)[k]), (b, (0, 2, 1)[k])
            else:
                p, q = (a, free[a].pop()), (b, free[b].pop())
            connect(slots, p, q)
            occurrences[j, k] = (h, p, q)
            circuit.append((p, q) if sign == 1 else (q, p))
        for (_, p), (q, _) in zip(circuit, circuit[1:] + circuit[:1]):
            connect(links, p, q)
    assert links.keys() == slots.keys()
    # Only this constant-size crossing instruction is sent at each port.
    labels = {p: q[1] for p, q in slots.items()}
    return mates, links, labels, occurrences


def chart_example(g):
    z, k = rng.sample(range(g), g), rng.sample(range(g), g)
    y = {k[z[i]]: k[k[i]] for i in range(g)}
    ends = [(i, g + k[i]) for i in range(g)]
    labelled = [[(i, 1), (k[i], 1), (z[i], -1)] for i in range(g)]
    data = model(ends, labelled, chart=True)
    links = data[1]
    for i in range(g):
        assert links[i, 0] == (z[i], 1)
        assert links[g + i, 1] == (g + y[i], 2)
        assert links[i, 2] == (g + i, 0)
    stats["raw charts"] += 1
    return data


def histories(occ, g, inverse_block):
    # An item in a history is an individual occurrence, even if cancelled.
    columns = defaultdict(set)
    for jk in occ:
        columns[jk[0]].add(jk)
    active = set(range(g))
    seeds, front, back = set(), [], []
    while active:
        raw = {i: defaultdict(list) for i in active}
        for j, col in columns.items():
            for e in col:
                h = occ[e][0]
                if h in active:
                    raw[h][j].append(e)
        row = {i: {j for j, es in r.items() if len(es) % 2} for i, r in raw.items()}
        if inverse_block:
            # Row i of a k-block uses columns 0, 1+i, 1+(i+1 mod k).
            k = inverse_block
            x = set(range(1, k + 1))
            basis = [0, *sorted(x - {max(x, key=lambda j: len(columns[j]))})]
            witnesses = {}
            for i in range(k):
                js = next(
                    sub
                    for length in range(1, k + 1)
                    for sub in combinations(basis, length)
                    if all(
                        len(row[r].intersection(sub)) % 2 == (r == i) for r in range(k)
                    )
                )
                witnesses[i] = set.union(*(columns[j] for j in js))
            columns.pop(0)
            columns[0] = set.union(*(columns.pop(j) for j in x))
            active -= witnesses.keys()
            inverse_block = 0
            stats["inverse blocks"] += 1
        else:
            low = [i for i in sorted(active) if 1 <= len(row[i]) <= 2]
            if not low:
                singles = [(j, [i for i in active if j in row[i]]) for j in columns]
                singles = [(j, ids[0]) for j, ids in singles if len(ids) == 1]
                if singles:
                    j, i = singles[0]
                    front.append((i, columns.pop(j)))
                    stats["forward"] += 1
                else:
                    i = min(active)
                    seeds.add(i)
                active.remove(i)
                continue
            i = low[0]
            take, *rest = sorted(row[i], key=lambda j: (len(columns[j]), j))
            witnesses = {i: columns.pop(take)}
            if rest:
                columns[rest[0]] |= witnesses[i]
                stats["splices"] += 1
            elif any(len(es) == 2 for es in raw[i].values()):
                stats["two in U, one in V"] += 1
            active.remove(i)
        bypass = {}
        for h in witnesses:
            uses = [e for col in columns.values() for e in col if occ[e][0] == h]
            assert len(uses) in (0, 2)
            bypass[h] = uses
        back.append((witnesses, bypass))
    return seeds, front, back


def local_join(d, occ, pair):
    u, v = pair
    for p, q in zip(occ[u][1:], occ[v][1:]):
        assert p[0] == q[0]
        connect(d, p, q)


def literal(h, witness, installed, occ, links, labels):
    rows = defaultdict(list)
    for e in witness:
        rows[occ[e][0]].append(e)
    start, end = occ[rows[h].pop()][1:]
    turns = {}
    for es in rows.values():
        if es and occ[es[0]][1][0] not in installed:
            assert len(es) == 2
            local_join(turns, occ, es)
    word = []
    p = start
    for _ in range(len(witness)):
        q = links[p]
        if q == end:
            return start, word
        if q in turns:
            word.append(turns[q][1])
            p = turns[q]
        else:
            word.append(None)
            p = (installed[q[0]], labels[q])
    raise AssertionError("literal witness failed")


def read(start, word, known, links, labels):
    q = links[start]
    for action in word:
        if action is None:
            if q[0] not in known:
                return None
            p = (known[q[0]], labels[q])
        else:
            p = (q[0], action)
        q = links[p]
    return q[0]


def candidates(src, scale, dest, known, links, labels, local, budget):
    # The receiver knows neither original column numbers nor the true mates.
    seen = set()
    queue = deque([(src, budget, 0)])
    found = set()
    while queue:
        p, left, steps = queue.popleft()
        if (p, left) in seen or steps >= 2 * scale:
            continue
        seen.add((p, left))
        q = links[p]
        site = q[0]
        if site not in known and dest.get(q) == scale:
            found.add(site)
        if site in known:
            queue.append(((known[site], labels[q]), left, steps + 1))
        elif q in local:
            queue.append((local[q], left, steps + 1))
        if left:
            for slot in range(3):
                if (site, slot) in links:
                    queue.append(((site, slot), left - 1, steps + 1))
    return found


def verify(data, inverse_block=0):
    mates, links, labels, occ = data
    g = len(mates) // 2
    budget = 10 if inverse_block else 0
    seeds, front, back = histories(occ, g, inverse_block)
    ends = {h: (p[0], q[0]) for h, p, q in occ.values()}
    known, words = {}, []
    for h in seeds:
        connect(known, *ends[h])
    seed_values = known.copy()
    for h, witness in front:
        words.append(literal(h, witness, known, occ, links, labels))
        connect(known, *ends[h])
    # Forward instructions can run in any order.
    rng.shuffle(words)
    actual = seed_values.copy()
    while words:
        for start, word in words:
            v = read(start, word, actual, links, labels)
            if v is not None:
                connect(actual, start[0], v)
                words.remove((start, word))
                break
        else:
            raise AssertionError("no ready literal instruction")
    assert actual == known

    src, dest, local, batch = {}, {}, {}, {}
    for t, (witnesses, bypass) in enumerate(back):
        for h, witness in witnesses.items():
            mass = len(witness)
            m = 1 << (mass.bit_length() - 1)
            target = [e for e in witness if occ[e][0] == h]
            assert len(target) % 2 == 1
            _, p, q = occ[target.pop()]
            if rng.randrange(2):
                p, q = q, p
            src[p[0]] = (p, m)
            dest[q] = m
            batch[p[0]] = t
            if bypass[h]:
                local_join(local, occ, bypass[h])
            elif target:
                local_join(local, occ, target)
                stats["three in V"] += 1

    # Encoder pass, including all false contacts ever seen at each scale.
    conflicts = {v: set() for v in src}
    order = []
    while len(known) < 2 * g:
        pending = sorted(src.keys() - known.keys())
        latest = max(batch[v] for v in pending)
        ready = []
        for v in pending:
            p, m = src[v]
            hits = candidates(p, m, dest, known, links, labels, local, budget)
            if batch[v] == latest:
                assert mates[v] in hits
            if mates[v] in hits:
                ready.append(v)
            for w in hits - {mates[v]}:
                conflicts[v].add(mates[w])
                conflicts[mates[w]].add(v)
        v = ready[0]
        stats["early installations"] += batch[v] < latest
        order.append(v)
        connect(known, v, mates[v])

    colours = {}
    for v in sorted(src):
        forbidden = {colours[u] for u in conflicts[v] if u in colours}
        c = next(k for k in range(1, len(forbidden) + 2) if k not in forbidden)
        colours[v] = colours[mates[v]] = c
    stats["false contacts"] += sum(map(len, conflicts.values())) // 2
    for m in {m for _, m in src.values()}:
        vertices = [v for v in src if src[v][1] == m]
        assert len(vertices) <= (120 if inverse_block else 6) * g / m
        if not budget:
            assert sum(len(conflicts[v]) for v in vertices) <= 120 * g * m * m

    # Receiver pass. The comparison with the hidden order is only a check.
    decoded = []
    while len(actual) < 2 * g:
        for v in sorted(src.keys() - actual.keys()):
            p, m = src[v]
            hits = candidates(p, m, dest, actual, links, labels, local, budget)
            valid = [w for w in hits if colours[w] == colours[v]]
            if valid:
                assert len(valid) == 1
                connect(actual, v, valid[0])
                decoded.append(v)
                break
        else:
            raise AssertionError("colour decoder stuck")
    assert decoded == order and actual == mates
    stats["records"] += 1


def repeated_cuts(p):
    # Merge into a growing column U. Row 2j+1 then has two occurrences
    # in U and one in V_j. Its V_j also uses the next, still unknown row.
    u = [[] for _ in range(p + 1)]
    v = []
    for j in range(p):
        u[j].append(2 * j)
        u[j + 1].extend((2 * j, 2 * j + 1))
        u[rng.randrange(j + 1)].append(2 * j + 1)
        v.append([2 * j + 1, 2 * j + 2])
    u[0].append(2 * p)
    for col in u:
        rng.shuffle(col)
    return u + v


if __name__ == "__main__":
    verify(orient([[0, 0, 0]]))
    for k in (3, 5):
        cols = [list(range(k))] + [[i, (i - 1) % k] for i in range(k)]
        cols[1].append(k)
        for _ in range(10):
            verify(orient(cols), inverse_block=k)
    for size in (3, 9, 21, 36):
        for _ in range(6):
            verify(orient(repeated_cuts(size)))
            verify(chart_example(size))
            raw = [[] for _ in range(size)]
            for r in range(size):
                for _ in range(rng.randint(1, 3)):
                    raw[rng.randrange(size)].append(r)
            verify(orient(raw))
    for key in (
        "early installations",
        "false contacts",
        "forward",
        "two in U, one in V",
        "splices",
        "three in V",
        "raw charts",
        "inverse blocks",
    ):
        assert stats[key], key
    print("All checks passed.", dict(stats))
