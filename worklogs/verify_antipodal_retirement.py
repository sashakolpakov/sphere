"""Reconstruct an entire antipodal retirement history from final endpoint pairs."""

from itertools import product
from random import Random


def seed_registers(height, width):
    return [[[(2 * (width * seed + pos), 2 * (width * seed + pos) + 1)
              for pos in range(width)]] for seed in range(1 << height)]


def merge(left, right, start):
    width = len(left)
    half = width // 2
    assert len(right) == width and width % 2 == 0
    stops = (start, start + half)
    frozen = [arc for stop in stops for arc in (left[stop], right[stop])]
    daughters = []
    for stop in stops:
        sites = [(stop + step) % width for step in range(1, half)]
        forward = [(left[i][0], right[i][0]) for i in sites]
        backward = [(left[i][1], right[i][1]) for i in reversed(sites)]
        daughters.append(forward + backward)
    return frozen, daughters


def run(history, height, width, final=None):
    groups = seed_registers(height, width)
    frozen = []
    recovered = []
    index = 0
    for _ in range(height):
        parents = []
        for left, right in zip(groups[::2], groups[1::2]):
            registers = []
            for left_bank, right_bank in zip(left, right):
                if final is None:
                    angle = history[index]
                else:
                    hits = [i for i, arc in enumerate(left_bank) if tuple(sorted(arc)) in final]
                    others = [i for i, arc in enumerate(right_bank) if tuple(sorted(arc)) in final]
                    assert len(hits) == 2 and hits == others
                    assert hits[1] - hits[0] == len(left_bank) // 2
                    angle = hits[0]
                    recovered.append(angle)
                index += 1
                old, new = merge(left_bank, right_bank, angle)
                frozen.extend(old)
                registers.extend(new)
            parents.append(registers)
        groups = parents
    pairs = frozen + [arc for register in groups[0] for arc in register]
    matching = frozenset(tuple(sorted(pair)) for pair in pairs)
    assert len(matching) == (1 << height) * width
    assert len({p for pair in pairs for p in pair}) == 2 * len(matching)
    return tuple(recovered), matching


def check(height, width, history):
    _, matching = run(history, height, width)
    recovered, _ = run((), height, width, final=matching)
    assert recovered == history
    return matching


if __name__ == "__main__":
    # Width six still leaves two sites per final register after two rounds.
    small = list(product(range(3), range(3), range(2), range(2)))
    assert len({check(2, 6, choices) for choices in small}) == len(small)
    rng = Random(1123)
    trials = 0
    for height in range(2, 8):
        initial = 4 * height
        for _ in range(15):
            choices = tuple(rng.randrange(initial // 2 - level)
                            for level in range(height) for _ in range(1 << (height - 1)))
            check(height, initial, choices)
            trials += 1
    print(f"Recovered all {len(small)} small histories and {trials} larger circular weld histories.")
