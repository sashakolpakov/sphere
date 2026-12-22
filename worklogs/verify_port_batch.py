"""Check round rotations, simultaneous turns and sparse terminal recovery."""

from collections import Counter
from itertools import combinations, pairwise
from random import Random

from verify_path_obstruction import chain
from verify_port_connect import components, coord, rank, tree
from verify_residue_complements import cycles, inv, mul


def parts(n, links):
    out = list(range(n))
    for i, j in links:
        x, y = sorted([out[i], out[j]])
        if x != y:
            out = [x if t == y else t for t in out]
    return out


def noncrossing(p, links):
    idx = {i: (h, t) for h, row in enumerate(cycles(p)) for t, i in enumerate(row)}
    arcs = []
    for i, j in links:
        assert idx[i][0] == idx[j][0]
        arcs.append(sorted([idx[i], idx[j]]))
    for (a, b), (c, d) in combinations(arcs, 2):
        assert not (a < c < b < d or c < a < d < b)


def recover(n, h, f, terminals, rng, counts):
    # Exercise the encoding with arbitrary small connected pieces.
    links = h + f
    rng.shuffle(links)
    labels = parts(n, [])
    for i, j in links:
        if labels[i] != labels[j] and rng.random() < 0.48:
            x, y = sorted([labels[i], labels[j]])
            labels = [x if t == y else t for t in labels]
    core = [(i, j) for i, j in h if labels[i] == labels[j]]
    crossing = [(i, j) for i, j in f if labels[i] != labels[j]]
    local = [(i, j) for i, j in f if labels[i] == labels[j]]
    forest = []
    for i, j in local:
        stage = parts(n, core + forest)
        if stage[i] != stage[j]:
            forest.append((i, j))
    assert len(forest) <= len(h) - len(core)
    assert parts(n, core + forest) == labels
    loc = parts(n, local)
    marked = terminals | {v for edge in crossing for v in edge}
    decoded = parts(n, [(v, loc[v]) for v in marked] + crossing)
    real = parts(n, f)
    for i, j in combinations(sorted(terminals), 2):
        assert (decoded[i] == decoded[j]) == (real[i] == real[j])
    counts["forest chords"] += len(forest)
    counts["cross chords"] += len(crossing)


def trial(a, b, c, rng, counts):
    n = len(c)
    q = n // 2
    edges = cycles(c)
    order = rng.sample(range(q), q)
    banks = [coord(a), coord(b)]
    offset = len(cycles(a)) - 1
    own = [set(), set()]
    matrix = []

    def col(v):
        return 0 if not v else 1 << (v - 1)

    for i, j in edges:
        x, y = banks
        matrix.append((col(x[i]) ^ col(x[j]), (col(y[i]) ^ col(y[j])) << offset))
    mixed = [x ^ y for x, y in matrix]
    assert rank(mixed) == q
    for e in order:
        mixed[e] = matrix[e][0]
        side = int(rank(mixed) != q)
        mixed[e] = matrix[e][side]
        assert rank(mixed) == q
        own[side].add(e)
    paths = [tree(t, edges, s) for t, s in zip(banks, own)]
    assert all(paths)
    routes = []
    for e, (i, j) in enumerate(edges):
        bank = int(e in own[0])
        m = banks[bank]
        routes.append(paths[bank][m[i], m[j]])
    deps = [{f for f, _, _ in row} for row in routes]
    matrix = [sum(1 << f for f in row | {e}) for e, row in enumerate(deps)]

    def full(ids):
        mask = sum(1 << f for f in ids)
        return rank([matrix[e] & mask for e in ids]) == len(ids)

    for cut in range(q):
        w, u = set(order[:cut]), set(order[cut:])
        assert full(u)
        d = {e for e in w if deps[e] <= w and rng.getrandbits(1)}
        while not full(d):
            d.remove(rng.choice(sorted(d)))
        p = w - d
        current = []
        for k, rot in enumerate((a, b)):
            used = d | (p & own[k])
            t = tuple(c[i] if e in used else i for i, e in sorted(coord(c).items()))
            current.append(mul(rot, t))
        h = [(i, j) for rot in current for i, j in enumerate(rot)]
        assert len(set(parts(n, h))) == 1
        nr = sum(len(cycles(rot)) for rot in current)
        assert nr == q + 2 - len(p)
        faces = len(cycles(mul(current[0], inv(current[1]))))
        defect = n + 2 - nr - faces
        assert not defect % 2 and 0 <= defect <= 2 * len(p)
        counts["positive genus"] += bool(defect)
        counts["closed pairs"] += len(d)
        counts["rounds"] += 1
        links = [[], []]
        terminals = set()
        groups = []
        for s in components(
            [row & u if e in u else set() for e, row in enumerate(deps)]
        ):
            if not s <= u or any(deps[e] - w - s for e in s):
                continue
            assert full(s)
            groups.append({v for e in s for v in edges[e]})
            for e in rng.sample(sorted(s), rng.randint(1, len(s))):
                terminals.update(edges[e])
            for e in s:
                i, j = edges[e]
                cuts = [(e, j, i)] + [w for w in routes[e] if w[0] in s] + [(e, j, i)]
                for (_, _, x), (_, y, _) in pairwise(cuts):
                    links[int(e in own[0])].append((x, y))
        assert groups
        counts["multiple sinks"] += len(groups) > 1
        f = []
        for rot, turns in zip(current, links):
            noncrossing(rot, turns)
            labels = parts(n, turns)
            simple = []
            for row in cycles(rot):
                for label in sorted({labels[i] for i in row}):
                    simple.extend(pairwise(i for i in row if labels[i] == label))
            noncrossing(rot, simple)
            assert parts(n, simple) == labels
            f.extend(simple)
        labels = parts(n, f)
        for group in groups:
            assert group == {i for i, t in enumerate(labels) if t == min(group)}
        recover(n, h, f, terminals, rng, counts)


def main():
    rng = Random(454102)
    counts = Counter()
    for b in range(1, 7):
        for start in (0, 1):
            for _ in range(3):
                trial(*chain(b, start), rng, counts)
    assert counts["positive genus"] and counts["multiple sinks"]
    assert counts["forest chords"] and counts["cross chords"]
    print(dict(counts))


if __name__ == "__main__":
    main()
