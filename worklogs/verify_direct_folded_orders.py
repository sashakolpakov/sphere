"""Check the two-circuit transfer, including all adjacent gaps in the converse."""

from itertools import combinations, pairwise, permutations
from random import Random

from verify_folded_orders import cycles, noncrossing


def pairing(pairs):
    out = {}
    for a, b in pairs:
        assert a != b and a not in out and b not in out
        out[a] = b
        out[b] = a
    return out


def check(f, bit, random, template=None):
    d = len(f) - 1
    assert sorted(f.values()) == list(range(d + 1))
    assert {f[0], f[d]} == {0, d}
    n = 2 * d

    def v(i):
        return min(i, n - i)

    def u(i):
        return -i % n

    alpha = {i: (-f[v(i)] if (i > d) ^ bit[v(i)] else f[v(i)]) % n for i in range(n)}
    assert all(u(alpha[i]) == alpha[u(i)] for i in range(n))
    check_general({i: u(i) for i in range(n)}, alpha, random, template)


def check_general(first, alpha, random, template=None):
    n = len(first)
    a = len(list(cycles(first)))
    inv = {b: i for i, b in alpha.items()}
    back = {b: i for i, b in first.items()}
    assert a + len(list(cycles({i: (back[i] + 1) % n for i in range(n)}))) == n + 1
    second = {alpha[i]: alpha[first[i]] for i in range(n)}
    origin = range(2 * n)
    target = [None] * (2 * n)
    for i in range(n):
        target[2 * alpha[i]] = 2 * i
        target[2 * second[alpha[i]] + 1] = 2 * i + 1
    orders = [origin, target]
    t = {i: inv[(second[alpha[i]] + 1) % n] for i in range(n)}
    nxt = {i: (back[i] + 1) % n for i in range(n)}
    # Read the two kinds of core walk and their extra digons.
    words = []
    tied = set()
    for row in cycles(t):
        words.append([e for i in row for e in (2 * i, 2 * i + 1)])
        tied.update(row)
        tied.remove(random.choice(row))
    for row in cycles(nxt):
        words.append([e for i in row for e in (2 * ((i - 1) % n) + 1, 2 * i)])
    assert len(tied) == a - 1
    core = len(words)
    words += [[2 * i, 2 * i + 1] for i in sorted(tied)]
    assert sum(map(len, words)) == 4 * n + 2 * (a - 1)
    # Propagate actual equalities by free cancellations in the relators.
    labels = {i: i for i in origin}
    while True:
        changed = False
        for row in words:
            seq = [labels[k] for k in row]
            while len(seq) >= 2:
                same = next((i for i in range(len(seq)) if seq[i] == seq[i - 1]), None)
                if same is None:
                    break
                if same == 0:
                    seq = seq[1:-1]
                else:
                    seq = seq[: same - 1] + seq[same + 1 :]
            if len(seq) == 2:
                a, b = sorted(seq)
                assert a != b
                for pos, value in labels.items():
                    if value == b:
                        labels[pos] = a
                changed = True
        if not changed:
            break
    for row in cycles(first):
        assert all(labels[2 * i] == labels[2 * i + 1] == 2 * min(row) for i in row)
    # Read the core circuit and the same chosen digons at both ends.
    turns = [{}, {}]
    for word, w in enumerate(words):
        for i, e in enumerate(w):
            j = (i + 1) % len(w)
            s = i % 2
            turns[s][word, i] = (e, w[j], 1)
            turns[s][word, j] = (w[j], e, -1)

    if template is None:
        size = [random.randrange(5) for _ in origin]
        size[0] += sum(size) % 2
        use = [[(e, j) for j in range(size[e])] for e in origin]
        mats = [
            noncrossing(
                [t for e in order for t in (use[e] if s == 0 else reversed(use[e]))],
                random,
            )
            for s, order in enumerate(orders)
        ]
    else:
        use, mats = template
        assert max(map(len, use)) <= 6
        for s, order in enumerate(orders):
            stack = []
            for e in order:
                for token in use[e] if s == 0 else reversed(use[e]):
                    if stack and stack[-1] == mats[s][token]:
                        stack.pop()
                    else:
                        stack.append(token)
            assert not stack
    rotations = []
    for s, order in enumerate(orders):
        incidence = {e: {} for e in origin}
        partner = {}

        def at(key):
            return ("turn", *key)

        for key, (e, b, direction) in turns[s].items():
            i, j = key
            if i < core:
                assert b == order[(order.index(e) + direction) % len(order)]
                incidence[e][direction] = at(key)
            else:
                incidence[e]["tie"] = at(key)
            w = words[i]
            partner[at(key)] = at((i, (j + (1 if j % 2 == s else -1)) % len(w)))
        rot = {}
        perm = {}
        for e in order:
            ends = incidence[e]
            around = [ends[-1]]
            if "tie" in ends:
                around.append(ends["tie"])
            around.append(ends[1])
            ext = use[e] if s else reversed(use[e])
            for item in ext:
                slot = ("input", item)
                partner[slot] = ("input", mats[s][item])
                around.append(slot)
            rot[e] = around
            perm.update(zip(around, around[1:] + around[:1]))
        assert len(perm) == len(partner)
        faces = {slot: perm[partner[slot]] for slot in perm}
        assert 2 * n - len(perm) // 2 + len(list(cycles(faces))) == 2
        rotations.append(rot)
    for e in origin:
        a = rotations[0][e]
        b = rotations[1][e][::-1]
        j = b.index(a[0])
        assert b[j:] + b[:j] == a


def embed(k, choice, perm, random):
    d = 8 * k + 1
    source = [4 * (j + 1) for j in choice]
    target = [i for i in range(4, d, 4) if i not in source]
    g = {i: i for i in range(d + 1)}
    for i, j in enumerate(source):
        g[j] = target[perm[i]]
    for i, j in zip(source, target):
        g[j] = i
    f = {i: d - g[i] for i in g}
    bits = [0] * (d + 1)
    ties = []
    neutral = [u for u in range(d + 1) if u % 4 or not u or u == d]
    for u, w in pairwise(neutral):
        if w == u + 1:
            ties.append((u, w, 1, 1))
        else:
            a = int(u + 1 in source)
            bits[u] = a
            if w != d:
                bits[w] = 1 - a
            ties.append((u, w, a, 1 - a))
    for u, w in pairwise([0] + target):
        ties.append((u, w, 1, 1))

    use = [[] for _ in range(4 * d)]

    def place(u, a, b, rank, item):
        pos = (-u if a else u) % (2 * d)
        col = bits[u] ^ a ^ b
        use[2 * pos + col].append((rank, item))

    edges = []
    for idx, (u, w, a, b) in enumerate(ties):
        edges.append((("tie", idx, 0), ("tie", idx, 1)))
        place(u, a, b, (w - u) % (2 * d), edges[-1][0])
        place(w, a, b, (u - w) % (2 * d), edges[-1][1])
    counts = [random.randrange(7) for _ in range(2 * k)]
    while sum(counts) > 3 * k or (sum(counts) + 3 * k) % 2:
        if sum(counts) == 0:
            counts[0] += 1
        else:
            counts[next(i for i, c in enumerate(counts) if c)] -= 1
    data = {}
    for j, c in enumerate(counts):
        data[4 * j + 2] = c
    for u in source:
        data[u] = 3
    for u, c in data.items():
        for j in range(c):
            place(u, 0, 0, j, ("datum", u, j))
    mats = []
    for side in (0, 1):
        order = sorted(data, key=g.get if side else None)
        mat = noncrossing(
            [("datum", u, j) for u in order for j in range(data[u])], random
        )
        mat.update(pairing(edges))
        mats.append(mat)
    slots = [[t for _, t in sorted(seq)] for seq in use]
    assert sum(map(len, slots)) <= 5 * d // 2
    check(f, bits, random, (slots, mats))


def arbitrary_partition(n, random):
    # Grow nested noncrossing blocks by inserting a new singleton or
    # adding a copy next to an existing visit. Place the other list in
    # independent block order, with an independent shift on each block.
    visits = [0]
    for j in range(1, n):
        i = random.randrange(j)
        visits.insert(i, j if random.randrange(4) == 0 else visits[i])
    blocks = [
        [i for i, b in enumerate(visits) if b == label] for label in sorted(set(visits))
    ]
    first = {}
    for row in blocks:
        first.update(zip(row, row[1:] + row[:1]))
    random.shuffle(blocks)
    rev = []
    for row in blocks:
        start = random.randrange(len(row))
        rev.extend(reversed(row[start:] + row[:start]))
    alpha = {b: i for i, b in enumerate(rev)}
    check_general(first, alpha, random)


def main():
    rng = Random(7)
    total = 0
    for d in range(1, 8):
        for ends in ((0, d), (d, 0)):
            for p in permutations(range(1, d)):
                f = dict(enumerate((ends[0], *p, ends[1])))
                check(f, [rng.randrange(2) for _ in f], rng)
                total += 1
    print(total, "general slot tests passed")
    total = 0
    for k in range(1, 5):
        for choice in combinations(range(2 * k), k):
            for perm in permutations(range(k)):
                embed(k, choice, perm, rng)
                total += 1
    print(total, "embedded ordered templates passed")
    for n in range(1, 33):
        for _ in range(10):
            arbitrary_partition(n, rng)
    print("320 noncrossing partition tests passed")


if __name__ == "__main__":
    main()
