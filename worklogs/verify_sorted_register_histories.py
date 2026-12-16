"""Compare the complete labelled rotations of all short zero-net suffix histories."""

from collections import Counter
from itertools import permutations

from verify_four_pivot_packet_clock import check
from verify_signed_register_interval_cuts import SignedArray, cyclically_equal


def labelled_system(array):
    coordinate = {}
    rows = []
    ties = []
    for h, row in enumerate(array.rows):
        w = array.word(h)
        rotations = [tuple(w[i:] + w[:i]) for i in range(len(w))]
        if not rotations:
            raise ValueError("empty")
        canonical = min(rotations)
        if rotations.count(canonical) > 1:
            ties.append((h, canonical))
        i = rotations.index(canonical)
        rows.append(canonical)
        for j, s in enumerate(row[i:] + row[:i]):
            coordinate[s] = (h, j)
    ring_words = []
    for x in sorted(array.rings):
        sites = [coordinate[s] for s in array.rings[x]]
        ring_words.append(min(tuple(sites[i:] + sites[:i]) for i in range(len(sites))))
    return tuple(rows), tuple(ring_words), ties


def histories(k):
    g = 4 * k + 1
    bins = [list(range(i, g, 4)) for i in range(4)]
    bins[1].reverse()
    bins[3].reverse()

    def trial(data, back, begin, w):
        row_systems = {}
        rotation_systems = {}
        for order in permutations(range(k)):
            array = SignedArray(data)
            gaps, words, rows, end = array.linear_clock(1, w(bins[2][0]) + 1)
            processed = set()
            for index in order:
                b = words[index]
                i = bins[2][index]
                if index:
                    predecessor = gaps[index - 1]
                    assert array.cut(
                        predecessor,
                        {
                            (predecessor, 1),
                            (b, 0),
                            (b, 1),
                            (i + 1, 0),
                            (1 + g + (i - 1) % g, 1),
                        },
                    ) == (2, 7 if index == k - 1 else 8)
                zero_shore = {(v, 0) for v in gaps[index:]} | {(b, 0)}
                for h in processed:
                    if h > index:
                        j = bins[2][h]
                        zero_shore.update(
                            [
                                (words[h], 0),
                                (words[h], 1),
                                (1 + j, 0),
                                (1 + g + (j - 1) % g, 1),
                            ]
                        )
                poles = {(v, t) for v in array.rings for t in (0, 1)}
                r = array.cut(b, poles - zero_shore)
                assert r == (4, 4), r
                processed.add(index)
                assert cyclically_equal(
                    array.word(end), [words[x] for x in sorted(processed)] + [gaps[-1]]
                )
            row_words, ring_words, ties = labelled_system(array)
            assert not ties, ties
            row_systems[row_words] = row_systems.get(row_words, 0) + 1
            rotation_systems[row_words, ring_words] = (
                rotation_systems.get((row_words, ring_words), 0) + 1
            )
        assert len(row_systems) == len(rotation_systems) == 1
        print(
            k,
            "distinct labeled row systems",
            len(row_systems),
            "distinct labeled rotation systems",
            len(rotation_systems),
            "multiplicities",
            Counter(rotation_systems.values()),
            flush=True,
        )

    check(sum(bins, []), trial)


if __name__ == "__main__":
    histories(4)
    histories(5)
