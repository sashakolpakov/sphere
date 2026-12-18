"""Check the two-interval splice, both clock decoders and the two-quartet cores."""

from collections import Counter
from itertools import permutations, product

from verify_fixed_paired_prefix_transfer import fixed_prefixes
from verify_fixed_quartet_factorization import interleave, native_passes, quartet_parts
from verify_tree_shore_positive_cycles import compose, cycles, inverse


def first_return(row, sites):
    index = {x: j for j, x in enumerate(sites)}
    image = []
    for site in sites:
        target = row[site]
        while target not in index:
            target = row[target]
        image.append(index[target])
    return tuple(image)


def assert_clock(q):
    n = len(q) // 4
    _, t = fixed_prefixes(n)
    h = [i for i in range(4 * n) if i % 4 in (0, 3)]
    roots = list(range(0, 4 * n, 4))
    clock = tuple((i + 1) % n for i in range(n))
    partition = quartet_parts(q)
    sigma = list(range(n))
    for part in partition:
        for i, j in zip(part, part[1:] + part[:1]):
            sigma[i] = j
    assert first_return(compose(t, q), roots) == compose(clock, inverse(sigma))
    if len(partition) == 1:
        t0 = tuple(4 * (i // 4) + (0, 2, 1, 3)[i % 4] for i in range(4 * n))
        g = first_return(compose(t0, q), h)
        e = tuple(i ^ 1 for i in range(2 * n))
        assert first_return(compose(e, g), list(range(0, 2 * n, 2))) == inverse(clock)


def orbit(row, x):
    block = {x}
    y = row[x]
    while y != x:
        block.add(y)
        y = row[y]
    return block


def spliced(left, right, x, y):
    split = len(left)
    row = left + tuple(split + i for i in right)
    y += split
    return tuple(y if target == x else x if target == y else target for target in row)


def counts_and_controls():
    singleton = list(permutations(range(4)))
    good = {q for q in singleton if native_passes(q)}
    t = fixed_prefixes(1)[1]
    lengths = {q: orbit(compose(t, q), 0) for q in singleton}
    assert Counter(len(lengths[q]) for q in good) == {1: 5, 2: 4, 3: 6, 4: 2}
    passing_single_switches = 0
    for left, right in product(singleton, repeat=2):
        for x, y in product(range(4), repeat=2):
            predicted = (left in good and right in good
                         and t[x] in lengths[left] and t[y] in lengths[right])
            assert native_passes(spliced(left, right, x, y)) == predicted
            passing_single_switches += predicted
    assert passing_single_switches == 1521
    counts = Counter()
    examples = []
    for q in permutations(range(8)):
        if native_passes(q):
            assert_clock(q)
            outgoing = sum(q[i] >= 4 for i in range(4))
            counts[outgoing] += 1
            if outgoing >= 2 and len(examples) < 3:
                examples.append(q)
    assert counts[0] == 289 and counts[1] == 1521
    assert sum(counts[j] for j in (2, 3, 4)) == 1700
    print(f"Checked all 9,216 single switches and all eight-slot cuts: {dict(counts)}")
    return examples, good


def multiple_gaps(core, children):
    row = core
    n = len(core) // 4
    # Insert from the right so positions of the remaining old sites do not change.
    for after, child, core_port, child_port in sorted(children, reverse=True):
        row = spliced(row, child, core_port, child_port)
        old_order = list(range(n))
        old_order.insert(after + 1, n)
        slots = tuple(4 * i + j for i in old_order for j in range(4))
        row = compose(inverse(slots), compose(row, slots))
        n += 1
    return row


def check_decorations(core, good):
    t = fixed_prefixes(2)[1]
    ts = fixed_prefixes(1)[1]
    f = compose(t, core)
    # Two different singleton rows suffice to test independent choices on both gaps.
    tips = []
    for child in sorted(good)[:2]:
        ports = orbit(compose(ts, child), 0)
        tips.extend((child, y) for y in range(4) if ts[y] in ports)
    choices = []
    for after in range(2):
        root_cycle = orbit(f, 4 * ((after + 1) % 2))
        choices.append([(after, child, x, y) for child, y in tips
                        for x in range(8) if t[x] in root_cycle])
    outputs = set()
    for a, b in product(*choices):
        # Inserting after old quartet 1 first leaves all original slot names intact.
        q = multiple_gaps(core, (a, b))
        assert q not in outputs and native_passes(q)
        assert_clock(q)
        outputs.add(q)
    crossing = interleave(((0, 2), (1, 3)), (core, core))
    assert not native_passes(crossing)
    return len(outputs)


if __name__ == "__main__":
    cores, good = counts_and_controls()
    checks = sum(check_decorations(core, good) for core in cores)
    print(f"Verified {checks} distinct two-gap decorations across three four-edge cores.")
