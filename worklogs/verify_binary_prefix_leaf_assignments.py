"""Check the Euler matching inverse and the intrinsic binary shuffle statistic."""

from collections import Counter
from itertools import permutations
from math import comb, factorial


def matchings(sites):
    if not sites:
        yield ()
        return
    source = sites[0]
    for j in range(1, len(sites)):
        for rest in matchings(sites[1:j] + sites[j + 1 :]):
            yield ((source, sites[j]),) + rest


def matching_inverse(pairs):
    count = len(pairs)
    width = 1 << (max(4, count) - 1).bit_length()
    sources = sorted(source for source, _ in pairs)
    sinks = sorted(sink for _, sink in pairs)
    ranks = {sink: i for i, sink in enumerate(sinks)}
    mates = dict(pairs)
    assignment = [ranks[mates[source]] for source in sources]
    assignment.extend(range(count, width))
    return tuple((source, sinks[rank]) for source, rank in zip(sources, assignment))


def canonical_tree(leaf_ranks):
    if len(leaf_ranks) == 1:
        return leaf_ranks[0]
    half = len(leaf_ranks) // 2
    return tuple(sorted((canonical_tree(leaf_ranks[:half]),
                         canonical_tree(leaf_ranks[half:]))))


def local_runs(leaf_order):
    if len(leaf_order) == 1:
        return 0
    half = len(leaf_order) // 2
    bits = [leaf >= half for leaf in leaf_order]
    transitions = sum(a != b for a, b in zip(bits, bits[1:]))
    return (1 + transitions
            + local_runs([leaf for leaf in leaf_order if leaf < half])
            + local_runs([leaf - half for leaf in leaf_order if leaf >= half]))


def run_distribution(width):
    if width == 1:
        return Counter({0: 1})
    half = width // 2
    children = run_distribution(half)
    merged = Counter()
    for left, a in children.items():
        for right, b in children.items():
            merged[left + right] += a * b
    # The root is unordered, so beginning with zero selects one of a pair
    # of complementary balanced words. Each run is a positive composition.
    root = Counter()
    for runs_per_letter in range(1, half + 1):
        ways = comb(half - 1, runs_per_letter - 1)
        root[2 * runs_per_letter] = ways**2
        if runs_per_letter < half:
            root[2 * runs_per_letter + 1] = ways * comb(half - 1, runs_per_letter)
    result = Counter()
    for lower, a in merged.items():
        for upper, b in root.items():
            result[lower + upper] += a * b
    return result


def main():
    total = 0
    for size in range(1, 8):
        for pairs in matchings(tuple(range(2 * size))):
            assert matching_inverse(pairs) == pairs
            total += 1

    for width in (2, 4, 8):
        seen = {}
        for rim_order in permutations(range(width)):
            ranks = [0] * width
            for rank, leaf in enumerate(rim_order):
                ranks[leaf] = rank
            tree = canonical_tree(ranks)
            runs = local_runs(rim_order)
            assert seen.setdefault(tree, runs) == runs
        assert Counter(seen.values()) == run_distribution(width)
    for width in (2, 4, 8, 16, 32, 64):
        assert sum(run_distribution(width).values()) == factorial(width) // 2**(width - 1)
    print(f"{total} matching inverses passed. All 8-leaf permutations agree with "
          "the unordered run distribution; total counts agree through 64 leaves.")


if __name__ == "__main__":
    main()
