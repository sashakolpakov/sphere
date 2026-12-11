"""Compare native fragment splits with the directly counted cap-successor losses."""
from collections import Counter, defaultdict
from itertools import chain, count, groupby, product

from single_ancestral_cut_family import generate_balanced


def check(d, groups=1, seed=1729, choices=None):
    names = count()
    paint = {}
    history = defaultdict(list)
    charges = Counter()
    charged_gaps = set()

    def observe(lo, level, side, packets, assigned, per_superleaf):
        word = list(chain.from_iterable(packets))
        cuts = {}
        index = 0
        for packet in packets[:-1]:
            index += len(packet)
            cuts[index] = word[index - 1], word[index]

        # Recover entire then-live fragments before refining by the new packets.
        index = 0
        present = set()
        for label, block_iter in groupby(word, key=paint.get):
            block = list(block_iter)
            start, index = index, index + len(block)
            if label is None:
                continue
            assert label not in present
            present.add(label)
            frame, _ = label
            marks = [j for j in range(start + 1, index) if j in cuts]
            previous = start
            for j in marks:
                a, b = cuts[j]
                assert a[0] == 'D' and a[2] == 1 and b == ('D', a[1], 2)
                assert assigned[a[1]] == level and a[1] not in charged_gaps
                charged_gaps.add(a[1])
                charges[frame] += min(j - previous, index - j)
                previous = j
            if marks:
                stops = [start, *marks, index]
                for a, b in zip(stops, stops[1:]):
                    fresh = frame, next(names)
                    for x in word[a:b]:
                        paint[x] = fresh

        if side:
            owner = {}
            for j, packet in enumerate(packets):
                c = ('C', lo, level, j)
                # The preceding frame per token independently gives the weights.
                for x in packet:
                    if x in paint:
                        label = paint[x]
                        assert owner.setdefault(label, c) == c
                    history[x].append(c)
                history[c].append(c)
                fresh = c, next(names)
                for x in [c, *packet]:
                    paint[x] = fresh

    _, _, metadata = generate_balanced(
        d, groups_per_superleaf=groups, seed=seed, choices=choices,
        packet_observer=observe,
    )
    outgoing = defaultdict(Counter)
    for path in history.values():
        for previous, nxt in zip(path, path[1:]):
            outgoing[previous][nxt] += 1
    assert len(charged_gaps) <= metadata['leaves']
    for e, successors in outgoing.items():
        assert sum(successors.values()) - max(successors.values()) <= charges[e]


if __name__ == '__main__':
    cases = 0
    for pairs in product([(1, 2), (2, 1)], repeat=4):
        check(2, choices=list(chain.from_iterable(pairs)))
        cases += 1
    for d in range(1, 8):
        for groups in (1, 2, 3):
            for seed in range(8):
                check(d, groups, seed)
                cases += 1
    print(f'{cases} balanced hierarchies checked for every outgoing frame')
