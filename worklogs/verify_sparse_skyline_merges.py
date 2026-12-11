"""Check sparse bridge and skyline transfers in the induced permutation itself."""

from bisect import bisect_right
from itertools import combinations, pairwise, permutations


def upper_sets(order):
    return {
        rank: frozenset(other for other in order[index:] if other >= rank)
        for index, rank in enumerate(order)
    }


def merge(high, low, cuts):
    """Each cut is the positive number of low points used before its pair."""
    m, q = len(low), len(cuts)
    high_prefix = tuple(x + m + 2 * q for x in high)
    out = list(high_prefix)
    pairs = [(m + i + 1, m + 2 * q - i) for i in range(q)]
    by_cut = dict(zip(cuts, pairs, strict=True))
    for k, x in enumerate(low, 1):
        out.append(x)
        out.extend(by_cut.get(k, ()))
    return tuple(out), high_prefix, pairs


def check(high, low, cuts):
    order, prefix, pairs = merge(high, low, cuts)
    actual, old = upper_sets(order), upper_sets(low)
    for rank, own in upper_sets(prefix).items():
        assert actual[rank] == own
    suffixes = [
        frozenset(x for pair in pairs[i:] for x in pair) for i in range(len(pairs) + 1)
    ]
    for i, (bridge, maximum) in enumerate(pairs):
        assert actual[bridge] == suffixes[i]
        assert actual[maximum] == {maximum}
    for i, rank in enumerate(low):
        assert actual[rank] == old[rank] | suffixes[bisect_right(cuts, i)]

    for left, right in combinations(range(len(low)), 2):
        a, b = low[left], low[right]
        interior = [pairs[i][0] for i, k in enumerate(cuts) if left < k <= right]
        if interior:
            path = [a, *interior, b]
            length = sum(len(actual[u] ^ actual[v]) for u, v in pairwise(path))
            assert length - len(actual[a] ^ actual[b]) == 2 * len(old[a] & old[b])

    stripped = tuple(x for x in order if x <= len(low))
    assert stripped == low
    assert tuple(x - len(low) - 2 * len(cuts) for x in prefix) == high
    seen_low = 0
    recovered_cuts = []
    for x in order[len(high) :]:
        if x <= len(low):
            seen_low += 1
        elif x <= len(low) + len(cuts):
            recovered_cuts.append(seen_low)
    assert tuple(recovered_cuts) == cuts


if __name__ == "__main__":
    cases = 0
    for m in range(1, 5):
        for low in permutations(range(1, m + 1)):
            for h in range(1, 4):
                for high in permutations(range(1, h + 1)):
                    for count in range(1, m + 1):
                        for cuts in combinations(range(1, m + 1), count):
                            check(high, low, cuts)
                            cases += 1
    print(f"{cases} sparse skyline merges verified")
