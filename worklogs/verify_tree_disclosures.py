"""Check isolation of complementary trees and the resulting transposition order."""

from collections import Counter
from itertools import combinations, permutations
from random import Random

from verify_all_parallel_classes import generated
from verify_forced_double_merges import BLOCK, factor
from verify_residue_complements import inv
from verify_simultaneous_forest import comp, orbits
from verify_sorted_double_merges import apply, kinds
from verify_tight_chains import path


def dependency_order(a, b, word, stats):
    ids = orbits(a), orbits(b)
    size = len(word)
    all_steps = set(range(size))

    def endpoints(k, t):
        return tuple(ids[k][i] for i in word[t])

    def tree(k, selected):
        p = set(ids[k])
        forest = [(*endpoints(k, t), t) for t in selected]
        root = next(iter(p))
        return all(path(forest, root, v) is not None for v in p)

    family = []
    for red in combinations(all_steps, len(set(ids[0])) - 1):
        x = set(red)
        if tree(0, x) and tree(1, all_steps - x):
            family.append(x)
    count = len(family)
    assert count > 0
    stats["words"] += 1
    stats["max pairs"] = max(stats["max pairs"], count)
    order = []
    while len(family) > 1:
        e = next(i for i in all_steps if len({i in x for x in family}) > 1)
        order.append(e)
        family = min(
            ([x for x in family if (e in x) == side] for side in (False, True)), key=len
        )
    assert 2 ** len(order) <= count
    paid = len(order)
    stats["disclosures"] += paid
    x = family[0]
    rem = all_steps - set(order)
    while rem:
        for e in sorted(rem):
            k = int(e in x)
            f = [(*endpoints(k, t), t) for t in order if (t in x) != (e in x)]
            if path(f, *endpoints(k, e)) is not None:
                order.append(e)
                rem.remove(e)
                break
        else:
            raise AssertionError("no available edge")
    return order, paid


def check(a, b, c, rng, stats):
    word = list(factor(inv(c), rng))
    order, paid = dependency_order(a, b, word, stats)
    rem = dict(enumerate(word))
    out = []
    for t in order:
        e = rem.pop(t)
        out.append(e)
        i, j = e
        relabel = {i: j, j: i}
        for k, edge in rem.items():
            if k < t:
                v = tuple(relabel.get(x, x) for x in edge)
                stats["changed"] += v != edge
                rem[k] = v
    assert apply(tuple(range(len(c))), out) == inv(c)
    steps = kinds(a, b, out)
    assert not any(all(s) for s in steps[paid:])
    stats["double merges"] += sum(map(all, steps))


if __name__ == "__main__":
    rng = Random(718)
    stats = Counter()
    for n in range(2, 14):
        for _ in range(10):
            check(*generated(n, rng), rng, stats)
    for p, q, r, s in permutations(BLOCK):
        for _ in range(5):
            check(comp(inv(p), q), comp(inv(p), r), comp(inv(p), s), rng, stats)
    print(dict(stats))
