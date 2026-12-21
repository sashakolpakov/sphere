"""Check the rotation and local pivot of the degree-six packet argument."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
from random import Random

rng = Random(819058)
stats = Counter()


def orbits(edges):
    groups = {}
    adj = defaultdict(list)
    for x, y in edges:
        adj[x].append(y)
        adj[y].append(x)
    c = 0
    for x in adj:
        if x in groups:
            continue
        todo = [x]
        while todo:
            y = todo.pop()
            if y in groups:
                continue
            groups[y] = c
            todo.extend(adj[y])
        c += 1
    return groups, c


def edge(a, b):
    return tuple(sorted((a, b)))


def check(base, dense=False):
    # Each packet is used once with each sign.  Independently match
    # incidences of each triple with the opposite orientation.
    packets = []
    for q in base:
        a = list(q)
        rng.shuffle(a)
        packets.extend([a, [a[1], a[0], a[2], a[3]]])
    if dense:
        # Fourteen directed triples around the extra name 0. Close
        # their other triples by coning the cyclic sum to name 1.
        for i in range(7):
            for idx in ((0, 1, 3), (0, 3, 2)):
                t = [1 + (i + j) % 7 for j in idx]
                packets.append([0, *t])
                if 1 not in t:
                    packets.append([*t, 1])
    A = len(packets)
    incidence = defaultdict(list)
    corners = defaultdict(dict)
    for j, a in enumerate(packets):
        for h in range(4):
            b = a[:h] + a[h + 1 :]
            if h % 2:
                b.reverse()
            f = tuple(sorted(b))
            s = 1 if (f[0], f[1]) in zip(b, b[1:] + b[:1]) else -1
            incidence[f, s].append(j)
            for k, t in enumerate(b):
                tail = (t, edge(t, b[k - 1]))
                head = (t, edge(t, b[(k + 1) % 3]))
                assert tail not in corners[j, t]
                corners[j, t][tail] = (head, f)
    faces = {f for f, _ in incidence}
    supports = {f: frozenset(combinations(f, 2)) for f in faces}
    deg = Counter(x for u in supports.values() for x in u)
    d = len(deg)
    assert max(deg.values()) <= 6
    # The dart at a raw turn is named by its packet, triple and corner.
    rev = {}
    steps = []
    for f in faces:
        a, b = incidence[f, 1], incidence[f, -1]
        assert len(a) == len(b)
        rng.shuffle(b)
        for u, v in zip(a, b):
            for t in f:
                rev[u, f, t] = (v, f, t)
                rev[v, f, t] = (u, f, t)
            steps.extend(((u, x), (v, x)) for x in supports[f])
    label, h = orbits(steps)
    assert len(label) == 6 * A
    split = {(x, i) for (u, x), i in label.items()}
    split = Counter(x for x, i in split)
    assert sum(split.values()) == h
    pole = {}
    rot = {}
    for (j, t), tri in corners.items():
        for tail, (head, f) in tri.items():
            assert tri[tri[head][0]][0] == tail
            dart = j, f, t
            pole[dart] = t, label[j, tail[1]]
            rot[rev[dart]] = j, tri[head][1], t
    assert set(rot) == set(rot.values()) == set(rev) and len(rot) == 12 * A
    vertices, v = orbits(rot.items())
    assert v == 2 * h == len(set(pole.values()))
    assert len(set(zip(vertices.values(), (pole[d] for d in vertices)))) == v
    _, Z = orbits([*rot.items(), *rev.items()])
    g = Z - h + A
    assert g >= 0
    graph = defaultdict(set)
    for f in faces:
        for t in f:
            x, y = (u for u in supports[f] if t in u)
            graph[t, x].add((t, y))
            graph[t, y].add((t, x))
    assert all(len(graph[t, x]) == deg[x] for x in deg for t in x)
    # Test the projected-support formula by literal deletion and merger.
    weights = {}
    total_D = 0
    successful = 0
    for x in deg:
        if deg[x] != 6:
            continue
        a, b = x
        nbr = [t for f in faces if x in supports[f] for t in f if t not in x]
        Y = [edge(a, t) for t in nbr]
        Zz = [edge(b, t) for t in nbr]
        J = set()
        for i, j in combinations(range(6), 2):
            w = edge(nbr[i], nbr[j])
            if tuple(sorted((a, *w))) in faces and tuple(sorted((b, *w))) in faces:
                J.add((i, j))
        merge = dict(zip(Zz, Y))
        newset = {
            frozenset(merge.get(t, t) for t in u)
            for u in supports.values()
            if x not in u
        }
        assert all(len(u) == 3 for u in newset)
        newdeg = Counter(t for u in newset for t in u)
        D = sum(6 - deg[y] for y in Y + Zz)
        total_D += D
        for i in range(6):
            assert newdeg[Y[i]] == deg[Y[i]] + deg[Zz[i]] - 2 - sum(i in s for s in J)
        if max(newdeg[y] for y in Y) >= 7:
            stats["successful"] += 1
            successful += 1
            continue
        stats["unsuccessful"] += 1
        if split[x] > 1:
            continue
        for t, bank in ((a, Y), (b, Zz)):
            s = sum(split[y] > 1 for y in bank)
            w = max(0, Fraction(1) - Fraction(D, 6) - Fraction(2 * s, 3))
            if w == 0:
                continue
            assert s <= 1
            leaves = [i for i, y in enumerate(bank) if split[y] == 1]
            local = Counter(i for pair in J if set(pair) <= set(leaves) for i in pair)
            if s == 0:
                assert len(J) >= 10
            else:
                assert sum(local[i] < 3 for i in leaves) <= 1
            weights[t, x] = w
    e = 2 * d - len(faces)
    assert total_D <= 30 * e
    assert sum(weights.values()) <= 17 * g
    assert d - successful <= 8 * e + 5 * (h - d) + Fraction(17 * g, 2)
    stats["weighted obstructions"] += len(weights)
    stats["positive defect"] += g > 0
    stats["rotations"] += 1
    stats["darts"] += len(rot)


def ring(size):
    # Around class (0,1) a six-cycle of triangles. Give each of its
    # neighboring classes zero, two or three new distinct supports.
    base = [(0, 1, 2 + i, 2 + (i + 1) % 6) for i in range(6)]
    for a in range(2):
        for j in range(6):
            t = 8 + 3 * (6 * a + j)
            for l in range(size):
                base.append((a, 2 + j, t + l, t + l + 1))
    return base


def arithmetic():
    # Test endpoints of the two linear inequalities and the slack.
    for K in (0, 1, 101):
        for e in (0, 1, 101):
            for g in (0, K):
                b = Fraction(8 * K + 2 * e - 4 * g, 3)
                assert 8 * e + 5 * b + Fraction(17 * g, 2) <= Fraction(
                    91 * K + 68 * e, 6
                )
    assert Fraction(53, 2) / (1 - Fraction(1020, 100000)) < 27
    for a_b, f, u in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
        n = Fraction(69, 2) * a_b + 62 * f + u
        assert (
            48 * f + Fraction(117, 2) * a_b + 117 * u
            >= Fraction(3, 4) * n + Fraction(3, 2) * f
        )
    assert (117 - Fraction(3, 4)) / 750 == Fraction(31, 200)


if __name__ == "__main__":
    arithmetic()
    clique = list(combinations(range(8), 4))
    for _ in range(10):
        for size in range(3):
            check(ring(size))
        check(clique)
        check(list(combinations(range(1, 8), 4)), True)
        check(rng.sample(clique, 36))
    assert stats["successful"] and stats["unsuccessful"] and stats["positive defect"]
    assert stats["weighted obstructions"]
    print(stats)
