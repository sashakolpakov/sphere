"""Check run cabling and the change count for midpoint splits of trie depths."""

from collections import Counter
from itertools import groupby, pairwise, product
from random import Random


def toggled_word(height, depths):
    defaults = [0] * (1 << height)
    result = []
    for depth in depths:
        vertex = 1
        for level in range(height):
            if level == depth:
                defaults[vertex] ^= 1
            vertex = 2 * vertex + defaults[vertex]
        result.append(vertex - (1 << height))
    return tuple(result)


def check(word, height):
    def prefix(position, depth):
        return word[position] >> (height - depth)

    changes = set()
    previous = {}
    for position in range(len(word)):
        for depth in range(height):
            node = (depth, prefix(position, depth))
            bit = prefix(position, depth + 1) % 2
            if node in previous and previous[node] != bit:
                changes.add((position, depth))
            previous[node] = bit

    charged = Counter()
    first_runs = 0

    def sort_runs(start, end, positions):
        nonlocal first_runs
        first_runs += 1
        parent = [
            list(run) for _, run in groupby(positions, key=lambda i: prefix(i, end))
        ]
        for left, right in pairwise(parent):
            difference = word[left[-1]] ^ word[right[0]]
            depth = height - difference.bit_length()
            charge = (right[0], depth)
            assert start <= depth < end and charge in changes
            charged[charge] += 1

        ordered = sorted(range(len(parent)), key=lambda i: prefix(parent[i][0], end))
        if end == start + 1:
            return ordered

        middle = (start + end) // 2

        def middle_prefix(run_index):
            return prefix(parent[run_index][0], middle)

        coarse = [
            list(run) for _, run in groupby(range(len(parent)), key=middle_prefix)
        ]
        stage_one = [i for j in sort_runs(start, middle, positions) for i in coarse[j]]
        result = []
        for _, grouped in groupby(stage_one, key=middle_prefix):
            group = list(grouped)
            expanded = [i for j in group for i in parent[j]]
            cable = [
                list(run)
                for _, run in groupby(group, key=lambda j: prefix(parent[j][0], end))
            ]
            for j in sort_runs(middle, end, expanded):
                result.extend(cable[j])
        assert result == ordered
        return result

    positions = list(range(len(word)))
    root = [list(run) for _, run in groupby(positions, key=word.__getitem__)]
    permutation = [i for j in sort_runs(0, height, positions) for i in root[j]]
    assert permutation == sorted(positions, key=word.__getitem__)
    assert first_runs < 2 * (1 << height)
    assert all(
        multiplicity <= 1 + (height - 1).bit_length()
        for multiplicity in charged.values()
    )
    return len(changes)


def main():
    for word in product(range(4), repeat=5):
        check(word, 2)
    for height, length in ((3, 6), (5, 6)):
        outputs = set()
        for depths in product(range(height), repeat=length):
            word = toggled_word(height, depths)
            assert check(word, height) <= length
            outputs.add(word)
        assert len(outputs) == height**length
    random = Random(20261214)
    for _ in range(100):
        height = random.randrange(1, 11)
        length = random.randrange(1, 100)
        check([random.randrange(1 << height) for _ in range(length)], height)
    print(
        "Checked 1,024 binary-pair words, 16,354 selector words, and 100 random words."
    )


if __name__ == "__main__":
    main()
