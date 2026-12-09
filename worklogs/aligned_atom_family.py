"""Aligned cap choices, decoded from ordinary permutations without atom marks.

This audits combinatorial invariants; it makes no material transfer-cost claim.
"""
from math import ceil, floor, log
from random import Random

from cap_merge_family import increasing_degrees


def flatten(items):
    return [x for item in items for x in item]


def merge_runs(left, right, cap, cut):
    """Two increasing runs, retaining their permanently fused atoms."""
    a, size = cut, len(left)
    assert len(right) == size and ceil(size/3) <= a <= floor(2*size/3)
    first = (left[:a-1] + [left[a-1] + [cap] + right[0]]
             + right[1:size-a])
    second = (left[a:size-1] + [left[-1] + [cap+1] + right[size-a]]
              + right[size-a+1:])
    assert len(first) == len(second) == size-1
    return first, second


def generate(height, seed=1729):
    assert height >= 1
    base, rng = 20*height, Random(seed)

    def build(level):
        if not level:
            return [[[i] for i in range(base)]]
        left, right = build(level-1), build(level-1)
        child_size = 2**(level-1)*(base+level-1)
        shift = child_size + 2**level
        right = [[[x+shift for x in atom] for atom in run] for run in right]
        size = base-level+1
        result = []
        for i, (lrun, rrun) in enumerate(zip(left, right)):
            a = rng.randrange(ceil(size/3), floor(2*size/3)+1)
            result.extend(merge_runs(lrun, rrun, child_size+2*i, a))
        return result

    runs = build(height)
    word = flatten(flatten(runs))
    return word, runs


def decode(word, height, base):
    """Recover the recursive atom partition and all cuts from the word alone."""
    if not height:
        assert word == list(range(base))
        return [[[i] for i in range(base)]], ()
    child_size = 2**(height-1)*(base+height-1)
    count, shift = 2**height, child_size+2**height
    lword = [x for x in word if x < child_size]
    rword = [x-shift for x in word if x >= shift]
    left, lc = decode(lword, height-1, base)
    right, rc = decode(rword, height-1, base)
    right = [[[x+shift for x in atom] for atom in run] for run in right]
    packets, at = [], 0
    for i in range(count):
        start = at
        while at < len(word) and word[at] < child_size:
            at += 1
        lpart = word[start:at]
        assert lpart and word[at] == child_size+i
        at += 1
        start = at
        while at < len(word) and word[at] >= shift:
            at += 1
        rpart = word[start:at]
        assert rpart
        packets.append((lpart, rpart))
    assert at == len(word)
    runs, cuts = [], []
    for i, (lrun, rrun) in enumerate(zip(left, right)):
        entries, a = 0, 0
        while entries < len(packets[2*i][0]):
            entries += len(lrun[a])
            a += 1
        assert entries == len(packets[2*i][0])
        assert flatten(lrun[:a]) == packets[2*i][0]
        assert flatten(rrun[:len(rrun)-a]) == packets[2*i][1]
        runs.extend(merge_runs(lrun, rrun, child_size+2*i, a))
        cuts.append(a)
    assert flatten(flatten(runs)) == word
    return runs, (lc, rc, tuple(cuts))


def audit(height=3, seed=1729):
    word, atoms = generate(height, seed)
    decoded, _ = decode(word, height, 20*height)
    assert decoded == atoms
    incoming, outgoing = increasing_degrees(word)
    assert max(incoming) <= 2 and max(outgoing) <= 2
    for j, value in enumerate(word):
        record = -1
        for i in range(j-1, -1, -1):
            older = word[i]
            if record < older < value:
                assert value == older+1 or j == i+1
                record = older
    sizes = [len(atom) for run in atoms for atom in run]
    assert len(sizes) == 2**height*(20*height-height)
    assert len(word) == 2**height*(20*height+height)
    assert sum(incoming) == 2**height*(20*height+3*height-2)+1
    return dict(n=len(word), height=height, atoms=len(sizes),
                squared_atom_mass=sum(s*s for s in sizes), largest_atom=max(sizes),
                log_count=2**(height-1)*sum(
                    log(floor(2*(20*height-j+1)/3)-ceil((20*height-j+1)/3)+1)
                    for j in range(1, height+1)))


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--height', type=int, default=3)
    parser.add_argument('--seed', type=int, default=1729)
    args = parser.parse_args()
    print(audit(args.height, args.seed))
