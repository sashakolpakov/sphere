"""Check run splitting and the shift collision estimate for owner-only registers."""

from collections import Counter
from itertools import product
from random import Random


def track_runs(register, side):
    sequence = [arc[side] for arc in register]
    size = len(sequence)
    start = next((i for i in range(size) if sequence[i] != sequence[i - 1]), None)
    if start is None:
        return [(sequence[0], 0, size)]
    runs = []
    for offset in range(size):
        i = (start + offset) % size
        if not runs or runs[-1][0] != sequence[i]:
            runs.append([sequence[i], i, 0])
        runs[-1][2] += 1
    return runs


def energy(registers):
    return sum(length**2 for reg in registers for side in (0, 1)
               for _, _, length in track_runs(reg, side))


def rotate(register, shift):
    return register[shift:] + register[:shift]


def join(left, right, cut, freeze):
    width = len(left)
    daughters = []
    for offset in (0, width // 2):
        indices = [(cut + offset + j) % width for j in range(int(freeze), width // 2)]
        daughters.append([(left[i][0], right[i][0]) for i in indices]
                         + [(left[i][1], right[i][1]) for i in reversed(indices)])
    return daughters


def conditioned_candidate_counts(left, right, shifts, cutoff):
    arcs = []
    for source, target, shift in zip(left, right, shifts):
        target = rotate(target, shift)
        for side in (0, 1):
            left_count = Counter(pair[side] for pair in source)
            right_count = Counter(pair[side] for pair in target)
            for source_arc, target_arc in zip(source, target):
                a, b = source_arc[side], target_arc[side]
                if left_count[a] <= cutoff and right_count[b] <= cutoff:
                    arcs.append((a, b))
    multiplicities = Counter(arcs)
    return len(arcs), sum(v * v for v in multiplicities.values())


def simulate(random, height, initial_width, warm):
    groups = [[[(seed, seed)] * initial_width] for seed in range(1 << height)]
    for level in range(height):
        new_groups = []
        for left, right in zip(groups[::2], groups[1::2]):
            width = len(left[0])
            new_group = []
            for source, target in zip(left, right):
                target = rotate(target, random.randrange(width))
                runs = [run for reg in (source, target) for side in (0, 1)
                        for run in track_runs(reg, side)]
                _, start, longest = max(runs, key=lambda run: run[2])
                cut = (start + longest // 2) % width if level < warm else random.randrange(width)
                kids = join(source, target, cut, level >= warm)
                if level >= 2:
                    savings = energy([source, target]) - energy(kids)
                    assert savings >= 0
                    if level < warm:
                        assert 2 * savings >= longest**2 - 1
                if level >= 1:
                    for kid in kids:
                        for side in (0, 1):
                            output_runs = track_runs(kid, side)
                            assert len({run[0] for run in output_runs}) == len(output_runs)
                            assert max(run[2] for run in output_runs) <= len(kid) // 2
                new_group.extend(kids)
            if level == 2 and width <= 8:
                for cutoff in (1, 2):
                    total = weighted = 0
                    for shifts in product(range(width), repeat=len(left)):
                        count, sq = conditioned_candidate_counts(left, right, shifts, cutoff)
                        total += count
                        weighted += sq
                    assert width * weighted <= (2 * cutoff * width + 2 * initial_width * cutoff) * total
            new_groups.append(new_group)
        groups = new_groups


if __name__ == "__main__":
    rng = Random(291)
    for _ in range(5):
        simulate(rng, 4, 6, 3)
    for _ in range(45):
        simulate(rng, 6, 20, 4)
    print("50 complete owner-register histories checked, including exact rotation moments.")
