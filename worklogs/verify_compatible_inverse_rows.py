"""Read inverse rows together without transmitting the row basis."""

from collections import Counter, defaultdict, deque
from random import Random

from verify_localized_returns import mask, rank


def inverse(rows):
    n = len(rows)
    p = [x | (1 << (i + n)) for i, x in enumerate(rows)]
    for i in range(n):
        k = next(j for j in range(i, n) if p[j] >> i & 1)
        p[i], p[k] = p[k], p[i]
        for j in range(n):
            if j != i and p[j] >> i & 1:
                p[j] ^= p[i]
    assert all(p[i] % (1 << n) == 1 << i for i in range(n))
    return [{j for j in range(n) if x >> (j + n) & 1} for x in p]


def decoder(turn, unused, local, mates, stats):
    free = defaultdict(set)
    for p in turn:
        if p not in unused and p not in local:
            free[p[0]].add(p)
    assert all(len(s) <= 2 for s in free.values())

    def paths():
        pairs = {}
        for s in free.values():
            for p in s:
                y = turn[p]
                while y in local:
                    y = turn[local[y]]
                pairs[p] = y
        assert all(pairs[y] == x and x != y for x, y in pairs.items())
        return pairs

    found = {}
    f = paths()
    todo = deque(sorted(f.items()))
    entries = len(todo)
    while todo:
        p, q = todo.popleft()
        if f.get(p) != q:
            continue
        x, y = p[0], q[0]
        # Only this one decision bit comes from the true pairing.
        if mates[x] != y:
            continue
        found[x], found[y] = y, x
        assert len(free[x]) == len(free[y])
        for a in (x, y):
            s = free.pop(a)
            if len(s) == 2:
                b, c = s
                local[b], local[c] = c, b
        g = paths()
        changed = [(a, b) for a, b in sorted(g.items()) if f[a] != b]
        assert len(changed) <= 4
        todo.extend(changed)
        entries += len(changed)
        stats["new paths"] += len(changed) // 2
        f = g
    assert not free and entries <= 4 * len(found)
    return found


def evaluate(words, n, rng, stats):
    basis = []
    idx = []
    for j, w in enumerate(words):
        z = mask(w)
        if rank(basis + [z]) > len(basis):
            basis.append(z)
            idx.append(j)
    if len(basis) != n:
        return
    u = inverse(basis)
    d = []
    for j in rng.sample(range(n), n):
        if all(not (u[i] & u[j]) or u[i] <= u[j] or u[i] >= u[j] for i in d):
            d.append(j)
    classes = {}
    for j in d:
        cluster = u[j].copy()
        children = [
            i for i in d if u[i] < u[j] and not any(u[i] < u[h] < u[j] for h in d)
        ]
        for child in children:
            cluster -= u[child]
        value = 0
        for i in cluster:
            assert idx[i] not in classes
            classes[idx[i]] = j
            value ^= basis[i]
        assert value == mask([j] + children)
        stats["nested"] += len(children)
        stats["branch"] += len(children) >= 2

    names = rng.sample(range(2 * n), 2 * n)
    mates = {names[j]: names[j ^ 1] for j in range(2 * n)}
    turn = {}
    unused = set()
    ties = defaultdict(list)
    count = Counter()
    for i, w in enumerate(words):
        left = []
        right = []
        for x in w:
            a = 2 * x + rng.randrange(2)
            l = (names[a], count[x])
            r = (names[a ^ 1], count[x])
            count[x] += 1
            left.append(l)
            right.append(r)
            for slot in (l, r):
                if i in classes:
                    ties[slot[0], classes[i]].append(slot)
                else:
                    unused.add(slot)
        for p, q in zip(right, left[1:] + left[:1]):
            turn[p], turn[q] = q, p
    local = {}
    for ports in ties.values():
        rng.shuffle(ports)
        while len(ports) >= 2:
            p, q = ports.pop(), ports.pop()
            local[p], local[q] = q, p
    stats["local joins"] += len(local) // 2
    got = decoder(turn, unused, local, mates, stats)
    assert got == {names[2 * j + t]: names[2 * j + 1 - t] for j in d for t in (0, 1)}
    stats["systems"] += 1
    stats["partial"] += len(d) < n
    stats["decoded"] += len(d)


def main():
    rng = Random(2377)
    stats = Counter()
    for n in range(1, 21):
        for _ in range(40):
            words = [[i] for i in range(n)]
            for j in range(1, n):
                words[rng.randrange(j)].append(j)
            words.append([0, 0] + list(range(1, n)))
            evaluate(words, n, rng, stats)
            a = rng.sample(list(range(n)) * 3, 3 * n)
            gaps = sorted(rng.sample(range(1, 3 * n), n))
            words = [a[i:j] for i, j in zip([0] + gaps, gaps + [3 * n])]
            evaluate(words, n, rng, stats)
    assert all(
        stats[k] for k in ("new paths", "branch", "partial", "nested", "local joins")
    )
    print(stats)


if __name__ == "__main__":
    main()
