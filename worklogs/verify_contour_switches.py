"""Test the paired switch code on signed contours, including nonzero defect."""

from collections import Counter, deque
from itertools import combinations
from random import Random

from verify_common_runs import keep
from verify_local_return_names import join
from verify_residue_complements import cycles, from_cycles, inv
from verify_seven_site_lifts import prod
from verify_signed_dual_pair import count, cycle_names, disjoint
from verify_tight_chains import describe, recover, swap
from verify_twin_tour import orb


def expand(a, steps):
    n = len(a) // 2
    counts = Counter(i for _, s in steps for i in s)
    nxt = 2 * n
    chains = []
    for i in range(2 * n):
        z = [i]
        if counts[i % n] == 2:
            z.append(nxt)
            nxt += 1
        chains.append(z)
    mate = {}
    for i in range(n):
        for x, y in zip(chains[i], reversed(chains[i + n]), strict=True):
            mate[x], mate[y] = y, x
    rot = from_cycles([[j for i in z for j in chains[i]] for z in cycles(a)])
    first = []
    d = tuple(range(n))
    m = list(range(nxt))
    for sign, (i, j) in steps:
        # Left composition of the transposition updates all outputs.
        d = tuple(j if y == i else i if y == j else y for y in d)
        for b, idx in [(0, 0), (1, -1)]:
            x, y = sorted(chains[t + b * n].pop(idx) for t in (i, j))
            m[x], m[y] = y, x
            if b == sign:
                first.append((x, y))
    delta = disjoint(d, inv(d))
    result = prod(m, rot)
    assert keep(result, range(2 * n)) == prod(delta, a)
    assert count(result) == count(prod(delta, a))
    assert len(orb(rot, m)) == len(orb(a, delta))
    g = count(rot) + len(steps) * 2 - count(result)
    assert g % 2 == 0
    return rot, first, mate, g // 2 - count(rot) + len(orb(rot, m)), tuple(m)


def exercise(a, steps, stats):
    rot, first, mate, g, expected = expand(a, steps)
    coarse = list(cycle_names(rot))
    for x, y in first:
        assert coarse[x] == coarse[y]
        join(coarse, mate[x], mate[y])
    coarse = list(cycle_names(rot))
    queue = deque()
    marks = set(range(len(rot)))
    residual = set(first)
    recovered = list(range(len(rot)))
    cost = 0

    def apply(e, lead):
        nonlocal rot, cost
        i, j = e
        ids = cycle_names(rot)
        if not join(coarse, i, j) and ids[i] != ids[j]:
            cost += 1
        rot = swap(rot, e)
        assert recovered[i] == i and recovered[j] == j
        recovered[i], recovered[j] = j, i
        if lead:
            residual.remove(e)
            queue.append(tuple(sorted((mate[i], mate[j]))))

    while residual or queue:
        r = rot
        batch = []
        for e in sorted(residual):
            x, y = e
            ids = cycle_names(r)
            if ids[x] == ids[y]:
                r = swap(r, e)
                batch.append(e)
        if batch:
            actual = []
            for z in cycles(rot):
                es = [e for e in batch if e[0] in z]
                if not marks.intersection(z):
                    assert not es
                    continue
                rec = describe(z, es, marks, stats)
                actual.extend(tuple(sorted(e)) for e in recover(z, rec))
            assert sorted(actual) == batch
            for e in sorted(actual):
                apply(e, True)
            assert rot == r
            continue
        edge = next(
            ((x, y) for x, y in sorted(residual) if coarse[x] == coarse[y]), None
        )
        if edge is not None:
            stats["explicit"] += 1
            apply(edge, True)
        else:
            edge = queue.popleft()
            apply(edge, False)
        marks = set(edge)
    assert cost == g and tuple(recovered) == expected
    stats["cases"] += 1
    stats["internal merges"] += g


def main():
    rng = Random(937)
    stats = Counter()
    for n in (4, 9, 20, 41):
        for _ in range(100):
            a = tuple(rng.sample(range(2 * n), 2 * n))
            coarse = list(cycle_names(a))
            groups = [{i} for i in range(n)]
            steps = []
            while True:
                opts = [
                    (s, i, j)
                    for i, j in combinations(range(n), 2)
                    if groups[i].isdisjoint(groups[j])
                    and len(groups[i]) + len(groups[j]) <= 3
                    for s in (0, 1)
                    if coarse[i + s * n] == coarse[j + s * n]
                ]
                if not opts:
                    break
                s, i, j = rng.choice(opts)
                if len(groups[i]) + len(groups[j]) == 3:
                    stats["triples"] += 1
                for b in (0, n):
                    join(coarse, i + b, j + b)
                group = groups[i] | groups[j]
                for u in group:
                    groups[u] = group
                steps.append((s, (i, j)))
            exercise(a, steps, stats)
    assert stats["triples"] and stats["explicit"] and stats["internal"]
    print(dict(stats))


if __name__ == "__main__":
    main()
