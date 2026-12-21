"""Decode anonymous dart rotations given the unordered binary rows."""

from collections import Counter, defaultdict, deque
from itertools import permutations
from random import Random

from verify_binary_four_return_rank import rank
from verify_ternary_orders import orders, tree
from verify_transport_folds import inverse, multiply, rows


def path(graph, start, targets):
    todo = deque([(start, [])])
    seen = {start}
    while todo:
        v, p = todo.popleft()
        if v in targets:
            return v, p
        for w, row in graph[v]:
            if w not in seen:
                seen.add(w)
                todo.append((w, p + [(v, row, w)]))
    raise AssertionError("missing mark or internal path")


def traverse(rot, slots, directed, maps, choose, stats):
    # choose takes a row and side, and returns the corresponding slot
    # among the indicated candidates. None identifies a root dart.
    degree = Counter(v for pair in slots for v in pair)
    known = [{}, {}]
    named = set()
    paid = 0

    def name(k, end, dart):
        now, _ = maps[k]
        v = slots[end][k]
        assert v not in named
        named.add(v)
        for _ in range(degree[v]):
            assert end not in known[k] and slots[end][k] == v
            known[k][end] = dart
            end, dart = rot[k][end], now[dart]

    for k in (0, 1):
        name(k, 0, choose(None, k, range(len(slots))))

    def ask(e, side):
        nonlocal paid
        options = [
            i for i in range(side, len(slots), 2) if slots[i] == directed[e][side]
        ]
        paid += (len(options) - 1).bit_length()
        return choose(e, side, options)

    def visit(w, e, internal=False):
        k, _ = w
        edge = directed[e]
        side = int(edge[1][k] == w)
        assert edge[side][k] == w and edge[1 - side][k] in named
        if not internal and all(p[1 - k] in named for p in edge):
            stats["both"] += 1
            arrival = ask(e, side)
            back = known[1 - k]
            dart = maps[1 - k][1][back[arrival]]
            leave = next(i for i in back if back[i] == dart)
        else:
            stats["inside" if internal else "outside"] += 1
            leave = ask(e, 1 - side)
            arrival = ask(e, side)
        name(k, arrival, maps[k][1][known[k][leave]])

    while pending := degree.keys() - named:
        target = max(sorted(pending), key=degree.get)
        internal = defaultdict(list)
        crossing = defaultdict(list)
        for e, (a, b) in directed.items():
            for x, y in zip(a, b, strict=True):
                if x in pending and y in pending:
                    internal[x].append((y, e))
                    internal[y].append((x, e))
                elif x in pending or y in pending:
                    crossing[e].append(x if x in pending else y)

        comp = {}
        for v in sorted(pending):
            if v in comp:
                continue
            q = [v]
            comp[v] = v
            for x in q:
                for y, _ in internal[x]:
                    if y not in comp:
                        comp[y] = v
                        q.append(y)

        aux = defaultdict(list)
        marks = {}
        for e, lst in crossing.items():
            if len(lst) == 1:
                marks[comp[lst[0]]] = e
            else:
                a, b = map(comp.get, lst)
                aux[a].append((b, e))
                aux[b].append((a, e))
        c, p = path(aux, comp[target], marks)
        stats["crossings"] += len(p)
        e = marks[c]
        for d, step in [(a, t) for a, t, _ in reversed(p)] + [(None, None)]:
            w = next(v for v in crossing[e] if comp[v] == c)
            visit(w, e)
            goal = (
                target if d is None else next(v for v in crossing[step] if comp[v] == c)
            )
            _, sub = path(internal, w, {goal})
            for _, j, v in sub:
                visit(v, j, True)
            c, e = d, step

    assert paid <= 3 * sum((d - 1).bit_length() for d in degree.values())
    result = []
    for k in (0, 1):
        num = inverse(tuple(known[k][i] for i in range(len(slots))))
        result.append(tuple(num[maps[k][1][known[k][i]]] for i in range(len(slots))))
    assert result[0] == result[1]
    return result[0]


def check(shape, bits, pi, rng, stats):
    n = 2 * len(pi)
    _, _, _, a, b, h, _, _ = orders(shape, bits, pi)
    rot = [
        tuple((j - 1 if j % 2 else b[j]) for j in range(n)),
        tuple((a[j] if j % 2 else inverse(b)[j]) for j in range(n)),
    ]
    owner = [{} for _ in rot]
    for k, p in enumerate(rot):
        for c in rows(p):
            for j in c:
                owner[k][j] = (k, min(c))
    slots = [(owner[0][i], owner[1][i]) for i in range(n)]
    support = {}
    binary = []
    for i in range(0, n, 2):
        row = tuple(sorted(set(slots[i]) ^ set(slots[h[i]])))
        support[row] = (i, h[i])
        binary.append(sum(1 << (k * n + j) for k, j in row))
    if rank(binary) != len(pi) - 1:
        return
    stats["rank"] += 1
    if sum(len(rows(multiply(p, h))) for p in rot) == len(pi) + 3:
        stats["plane"] += 1

    neighbours = defaultdict(set)
    for x, y in slots:
        neighbours[x].add(y)
        neighbours[y].add(x)
    candidates = Counter()
    directed = {}
    for e in sorted(support):
        ends = [[], []]
        i, j = support[e]
        for k in range(2):
            pts = [x for x in e if x[0] == k]
            if not pts:
                x, y = e
                common = neighbours[x] & neighbours[y]
                candidates[k] += len(common)
                assert slots[i][k] in common
                pts = [slots[i][k]] * 2
            if pts[0] != slots[i][k]:
                pts.reverse()
            for side in (0, 1):
                ends[side].append(pts[side])
        directed[e] = tuple(map(tuple, ends))
        assert directed[e] == (slots[i], slots[j])
    assert max(candidates.values(), default=0) <= n

    # The two copies have unrelated anonymous vertex and dart numbers.
    nums = [tuple(rng.sample(range(n), n)) for _ in rot]
    maps = [
        tuple(multiply(multiply(q, p), inverse(q)) for p in (rot[k], h))
        for k, q in enumerate(nums)
    ]
    data = []

    def send(e, k, options):
        value = nums[k][0] if e is None else support[e][k]
        data.append(options.index(value))
        return value

    assert traverse(rot, slots, directed, maps, send, stats) == h
    stream = iter(data)

    def read(e, k, options):
        return options[next(stream)]

    assert traverse(rot, slots, directed, maps, read, Counter()) == h
    assert next(stream, None) is None


def main():
    rng = Random(2411)
    stats = Counter()
    for r in (3, 5, 7, 9, 13, 21, 41):
        for _ in range(5):
            shape = tree(r - 1, rng)
            bits = rng.sample([0, 1] * ((r - 1) // 2), r - 1)
            test = (
                permutations(range(r))
                if r <= 5
                else (rng.sample(range(r), r) for _ in range(100))
            )
            for pi in test:
                check(shape, bits, pi, rng, stats)
    assert all(stats[k] for k in ("both", "outside", "inside", "crossings", "plane"))
    print("Binary row reconstruction verified", dict(stats))


if __name__ == "__main__":
    main()
