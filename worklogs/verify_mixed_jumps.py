"""Check maximal jumps, cofacial links and virtual chord corrections."""

from collections import Counter, defaultdict
from itertools import combinations, pairwise
from random import Random

from verify_mixed_closure import (
    advance,
    bank,
    cycles,
    describe,
    joins,
    path,
    rank,
    recover,
    rotate,
    slots,
    swap,
)


def sample(n, rng):
    while True:
        sq = []
        basis = []
        while len(sq) < n - 1:
            q = tuple(rng.randrange(n) for _ in range(4))
            x = sum(1 << i for i in set(q) if q.count(i) % 2)
            if rank([*basis, x]) > len(basis):
                sq.append(q)
                basis.append(x)
        rots = [rotate(sq, r, rng) for r in range(2)]
        if all(rots):
            return sq, rots


def cost(ids):
    a, b, g = (len(set(i)) for i in ids)
    return len(ids[0]) - a - b + g


def next_jump(ids, sq, remaining):
    for m in range(1, len(remaining) + 1):
        for js in combinations(sorted(remaining), m):
            test = ids
            for i in js:
                test = advance(test, sq[i])
            assert cost(test) >= cost(ids) + m
            if cost(test) == cost(ids) + m:
                return js, test
    raise AssertionError("no tight continuation")


def parts(edges):
    ids = tuple(range(1 + max(max(e) for e in edges)))
    result = defaultdict(set)
    p = joins(ids, edges)
    for i, j in edges:
        result[p[i]].update((i, j))
    return {frozenset(q) for q in result.values()}


def inspect(labels, ids, js, r):
    pairs = [e for i in js for e in bank(slots(i), r)]
    block = {j: ids[labels[j]] for e in pairs for j in e}
    groups = defaultdict(set)
    for u in set(block.values()):
        other = joins(
            range(len(ids)),
            [(block[x], block[y]) for x, y in pairs if u not in (block[x], block[y])],
        )
        for x, y in pairs:
            for i, j in ((x, y), (y, x)):
                if block[i] == u:
                    key = (
                        (u, 0, min(i, j)) if block[j] == u else (u, 1, other[block[j]])
                    )
                    groups[key].add(i)
    links = {frozenset(t) for t in groups.values()}
    chords = [e for g in links for e in pairwise(sorted(g))]
    return links, parts(pairs + chords)


def plan(squares, stats):
    n = len(squares) + 1
    ids = (tuple(range(n)),) * 3
    tmp = set(range(n - 1))
    labels = sum(squares, ())
    layers = defaultdict(list)
    forests = [[], []]
    while tmp:
        js, test = next_jump(ids, squares, tmp)
        tmp.difference_update(js)
        stats["jumps"] += 1
        stats["max_jump"] = max(stats["max_jump"], len(js))
        links, pieces = zip(
            *(inspect(labels, ids[r], js, r) for r in range(2)), strict=True
        )
        merged = parts(
            [(i, i) for a in js for i in slots(a)]
            + [e for link in links for g in link for e in pairwise(sorted(g))]
        )
        expected = {
            frozenset(i for a in js for i in slots(a) if ids[2][labels[i]] == u)
            for u in set(ids[2])
        }
        expected.discard(frozenset())
        assert (
            merged == expected
            and len(merged) == len(set(ids[2])) - len(set(test[2])) + 1
        )
        times = [0]
        for r in range(2):
            for g in links[r]:
                for i, j in pairwise(sorted(g)):
                    times.extend(path(forests[r], labels[i], labels[j]))
        level = max(times) + 1
        layers[level].append((js, links, pieces, merged))
        for i in js:
            for r in range(2):
                for u, v in bank(squares[i], r):
                    if path(forests[r], u, v) is None:
                        forests[r].append((u, v, level))
        ids = test
    return layers


def double(p):
    return tuple(z for i, j in enumerate(p) for z in (2 * i + 1, 2 * j))


def project(p):
    out = []
    for i in range(0, len(p), 2):
        j = p[i]
        while j % 2:
            j = p[j]
        out.append(j // 2)
    assert len(cycles(out)) == len(cycles(p))
    return tuple(out)


def check(squares, rot, stats):
    labels = sum(squares, ())
    layers = plan(squares, stats)
    stats["depth"] = max(stats["depth"], max(layers))
    ids = (tuple(range(len(squares) + 1)),) * 3
    before = None
    prev = set(range(len(labels)))
    for t in range(1, max(layers) + 1):
        layer = layers[t]
        js = [i for step in layer for i in step[0]]
        names = {i for a in js for i in slots(a)}
        target = rot.copy()
        after = ids
        roots = set()
        classes = []
        for sub, _, _, groups in layer:
            stats["max_groups"] = max(stats["max_groups"], len(groups))
            assert len({after[2][labels[min(g)]] for g in groups}) == len(groups)
            for g in groups:
                assert len({after[2][labels[i]] for i in g}) == 1
            classes.append(groups)
            for i in sub:
                after = advance(after, squares[i])
                for r in (0, 1):
                    for e in bank(slots(i), r):
                        target[r] = swap(target[r], e)
        assert cost(after) == cost(ids) + len(js)
        pieces = []
        correction = []
        v = []
        todo = []
        starters = set()
        for r in (0, 1):
            links, pie = inspect(labels, ids[r], js, r)
            assert links == set().union(*(step[1][r] for step in layer))
            assert pie == set().union(*(step[2][r] for step in layer))
            pieces.append(pie)
            inv_v = list(range(len(labels)))
            mate = list(range(len(labels)))
            v.append(rot[r])
            for i in js:
                for a, b in bank(slots(i), r):
                    mate[a], mate[b] = b, a
            for g in links:
                c = next(c for c in cycles(rot[r]) if min(g) in c)
                ordered = [i for i in c if i in g]
                assert set(ordered) == g
                stats["max_class"] = max(stats["max_class"], len(g))
                for i, j in zip(ordered, ordered[1:] + ordered[:1], strict=True):
                    inv_v[i] = j
                for i, j in pairwise(ordered):
                    start = t == 1 or before[r][labels[i]] != before[r][labels[j]]
                    if start:
                        starters.add(i)
                    todo.append((r, 2 * i + 1, 2 * j, start))
            correction.append(tuple(inv_v[mate[i]] for i in range(len(labels))))
            vv = list(rot[r])
            for i, j in enumerate(inv_v):
                vv[j] = rot[r][i]
            v[r] = tuple(vv)
            rot[r] = double(rot[r])
        for groups in classes:
            assert t == 1 or any(g.intersection(starters) for g in groups)
            for g in groups:
                if not g.intersection(starters):
                    roots.add(min(g))
        marks = {2 * i + j for i in prev for j in (0, 1)}
        reached = set()
        roundno = 0
        while todo or not roundno:
            batch = (
                [e for e in todo if e[3]]
                if not roundno
                else [e for e in todo if marks.intersection(e[1:3])]
            )
            assert batch or not roundno
            for r in (0, 1):
                decoded = []
                for c in cycles(rot[r]):
                    chords = [(i, j) for h, i, j, _ in batch if h == r and i in c]
                    if chords:
                        decoded.extend(recover(c, describe(c, chords, marks, stats)))
                assert sorted(map(sorted, decoded)) == sorted(
                    sorted((i, j)) for h, i, j, _ in batch if h == r
                )
                for e in decoded:
                    rot[r] = swap(rot[r], e)
            current = {x // 2 for e in batch for x in e[1:3]}
            if not roundno:
                current.update(roots)
            marks = {2 * i + j for i in current - reached for j in (0, 1)}
            reached.update(current)
            for e in batch:
                todo.remove(e)
            roundno += 1
        stats["rounds"] = max(stats["rounds"], roundno)
        assert reached == names
        for r in (0, 1):
            rot[r] = project(rot[r])
            assert rot[r] == v[r]
            coarse = ids[r]
            for part in pieces[r]:
                stats["pieces"] += 1
                stats["max_edges"] = max(stats["max_edges"], len(part) // 2)
                assert len({ids[r][labels[i]] for i in part}) == len(
                    {coarse[labels[i]] for i in part}
                )
                contour = {i: j for j, c in enumerate(cycles(rot[r])) for i in c}
                assert len({contour[i] for i in part}) == len(part)
                for face in cycles(correction[r]):
                    if face[0] not in part:
                        continue
                    assert set(face) <= part
                    assert len({coarse[labels[i]] for i in face}) == len(face)
                step = list(rot[r])
                for i in part:
                    step[i] = rot[r][correction[r][i]]
                rot[r] = tuple(step)
                coarse = joins(coarse, [(labels[min(part)], labels[j]) for j in part])
            assert rot[r] == target[r]
        before, ids = ids, after
        prev = names


if __name__ == "__main__":
    rng = Random(27)
    stats = Counter()
    for n in range(3, 11):
        for _ in range(16):
            sq, rot = sample(n, rng)
            check(sq, rot, stats)
    print(stats)
