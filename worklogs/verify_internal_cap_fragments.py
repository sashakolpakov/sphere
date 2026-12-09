"""Compare the one-cutoff calculation with the full chronological word."""
from bisect import bisect_left
from collections import Counter
from itertools import product

from single_ancestral_cut_family import generate_balanced
from verify_upper_run_cards import donor_stages, population_labels


def check(levels, seed=1729, choices=None):
    right_packets = {}
    assigned = []

    def observe(lo, height, side, packets, chosen, _per_leaf):
        if not assigned:
            assigned.extend(chosen)
        if side == 1:
            right_packets[lo, height] = packets

    word, roles, _ = generate_balanced(levels, seed=seed, choices=choices,
                                        packet_observer=observe)
    times = {rank: time for time, rank in enumerate(word)}
    rank_of = {}
    data = cap = 0
    for rank, role in enumerate(roles):
        if role == 'D':
            rank_of['D', data // 4, data % 4] = rank
            data += 1
            cap = 0
        else:
            boundary = data // (4 * levels)
            height = (boundary & -boundary).bit_length()
            lo = boundary - (1 << (height - 1))
            rank_of['C', lo, height, cap] = rank
            cap += 1

    checked = 0
    for (lo, height), packets in right_packets.items():
        right_turns = [s for s in range(height + 1, levels + 1)
                       if lo & (1 << (s - 1))]
        cutoff = max([height, *right_turns])
        start = rank_of['D', (lo + (1 << (height - 1))) * levels, 0]
        end = rank_of['D', (lo + (1 << height)) * levels - 1, 3]
        ordered = [[rank_of[x] for x in p] for p in packets]
        for cap in range(1, len(packets)):
            center = rank_of['C', lo, height, cap]
            for query in (center, ordered[cap][0]):
                time = times[query]
                history = word[:time]
                witnesses = [r for r in range(max(start, query + 1), end + 1)
                             if times[r] > time]
                donors = donor_stages(history, query)
                runs = {label for _, label in population_labels(history, query, witnesses)}
                actual = Counter(history[donors[r]] for r in runs if donors[r] is not None)
                predicted = Counter()
                floor = history[-1]
                ceiling = end + 1
                for i in reversed(range(cap)):
                    ranks = ordered[i]
                    first_upper = bisect_left(ranks, query)
                    suffix = ranks[first_upper:]
                    if suffix:
                        fragments = [0]
                        for token in packets[i][first_upper:-1]:
                            cut = (token[0] == 'D' and token[2] == 1
                                   and height < assigned[token[1]] <= cutoff)
                            fragments.append(fragments[-1] + int(cut))
                        hits = {fragments[bisect_left(suffix, y) - 1]
                                for y in witnesses if suffix[0] < y < ceiling}
                        predicted[floor] += len(hits)
                        ceiling = min(ceiling, suffix[0])
                    if first_upper:
                        floor = max(floor, ranks[first_upper - 1])
                    if query == center and i == cap - 1:
                        floor = rank_of['C', lo, height, cap - 1]
                assert predicted == actual, (lo, height, cap, query, predicted, actual)
                if query == center:
                    older = rank_of['C', lo, height, cap - 1]
                    all_runs = {r for _, r in population_labels(history, query, word[time + 1:])}
                    older_cards = sum(donors[r] is not None and history[donors[r]] == older
                                      for r in all_runs)
                    assert predicted[older] == older_cards
                checked += 1
    return checked


if __name__ == '__main__':
    total = 0
    for bits in product((False, True), repeat=4):
        code = [v for bit in bits for v in ((1, 2) if bit else (2, 1))]
        total += check(2, choices=code)
    total += sum(check(h, seed=s) for h in (3, 4, 5) for s in (1, 709))
    print(f'Checked {total} cap and right-neighbor queries against the full upper-run rule.')
