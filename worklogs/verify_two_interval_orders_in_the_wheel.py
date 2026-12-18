"""Construct short integer interval exchanges and check the actual wheel groups."""

from collections import Counter
from itertools import permutations, product

from regina import engine as regina

from verify_cyclic_channel_repair import common_clock, on_cycle
from verify_wheel_peripheral_quotient import wheel_group
from verify_wheel_registration_counts import compose, cycles, inverse


def interval_data(order, lengths, offset):
    packets = len(order)
    width = sum(lengths)
    starts = [sum(lengths[:i]) for i in range(packets)]
    target_lengths = [0]*packets
    for i, j in enumerate(order):
        target_lengths[j] = lengths[i]
    origins = [sum(target_lengths[:j]) for j in range(packets)]
    targets = [(offset + j) % width for j in origins]
    clock = list(range(width))
    names = list(range(width))
    for i, start in enumerate(starts):
        for phase in range(lengths[i]):
            site = start + phase
            clock[site] = (targets[order[i]] + phase) % width
            names[site] = i
    return starts, targets, origins, target_lengths, clock, names


def arc_presentation(order, lengths, offset):
    _, targets, _, _, clock, names = interval_data(order, lengths, offset)
    marked = set(targets)
    words = []
    for j, site in enumerate(targets):
        word = [names[site]]
        site = clock[site]
        while site not in marked:
            word.append(names[site])
            site = clock[site]
        if site != targets[j-1]:
            return None
        words.append(word)
    if sum(map(len, words)) != len(clock):
        return None
    group = regina.GroupPresentation(len(order))
    for word in words:
        relator = regina.GroupExpression()
        for label in word:
            relator.addTermLast(label, 1)
        group.addRelation(relator)
    group.simplify()
    return group


def native_check(order, lengths, offset):
    starts, targets, origins, target_lengths, clock, _ = interval_data(order, lengths, offset)
    width = len(clock)
    sites = 2*width
    f = on_cycle(sites, range(width))
    a0 = list(range(sites))
    s = list(range(sites))
    for i, target in enumerate(order):
        private_start = width + origins[target]
        private_interval = range(private_start, private_start + target_lengths[target])
        f = compose(f, on_cycle(sites, reversed(private_interval)))
        for phase in range(lengths[i]):
            root = starts[i] + phase
            private = private_start + phase
            s[root], s[private] = private, root
            root = (targets[target] + phase) % width
            a0[root], a0[private] = private, root
    g = on_cycle(sites, [targets[0], *reversed(targets[1:])])
    a = compose(a0, g)
    c = compose(f, a)
    b = compose(inverse(a), s)
    assert wheel_group(common_clock(a, c), a, b, c).countGenerators() == 0

    # Read the source and target packet names without the two interval schedules.
    private_id = {i:j for j,block in enumerate(cycles(f)) for i in block}
    source_names = [private_id[s[x]] for x in starts]
    target_names = [private_id[a[(x+1) % width]] for x in targets]
    assert tuple(target_names.index(x) for x in source_names) == order


def verify():
    packets = 6
    candidates = sorted(product(range(1, 4), repeat=packets), key=sum)
    areas = Counter()
    for tail in permutations(range(1, packets)):
        order = (0, *tail)
        for lengths in candidates:
            for offset in range(sum(lengths)):
                group = arc_presentation(order, lengths, offset)
                if group is not None and group.countGenerators() == 0:
                    native_check(order, lengths, offset)
                    areas[sum(lengths)] += 1
                    break
            else:
                continue
            break
        else:
            raise AssertionError(f'No verified witness for {order}.')
    assert areas == {6:1, 7:6, 8:21, 9:38, 10:35, 11:12, 12:6, 14:1}
    print(f'{sum(areas.values())} packet orders passed both presentations at width <= {max(areas)}.')

def verify_substitutions():
    checked = 0
    for packets in range(2, 8):
        for tail in permutations(range(1, packets)):
            order = (0, *tail)
            position = {label: i for i, label in enumerate(order)}
            widths = [1]*packets
            for a in reversed(range(1, packets)):
                widths[a] += sum(widths[b] for b in range(a+1, packets)
                                 if position[b] < position[a])
            lengths = tuple(widths[label] for label in order)
            offset = sum(lengths)-1
            group = arc_presentation(order, lengths, offset)
            assert group is not None and group.countGenerators() == 0
            if packets <= 6:
                native_check(order, lengths, offset)
            checked += 1
    print(f'{checked} all-order substitution witnesses checked through seven packets.')


if __name__ == '__main__':
    verify()
    verify_substitutions()
