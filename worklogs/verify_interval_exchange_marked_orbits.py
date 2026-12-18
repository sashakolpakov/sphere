"""Check the arc reduction against the native eight Schreier word families."""

from random import Random

from regina import engine as regina

from verify_cyclic_channel_repair import common_clock
from verify_permutation_cycle_splits import native_table
from verify_two_interval_orders_in_the_wheel import interval_data
from verify_wheel_peripheral_quotient import wheel_group
from verify_wheel_registration_counts import compose, cycles, inverse


def prefix(lower, upper):
    return (len(cycles(lower)) + len(cycles(compose(inverse(lower), upper)))
            == len(upper) + len(cycles(upper)))


def marked_data(targets, clock, names):
    target_index = {x: j for j, x in enumerate(targets)}
    mu, words = [], []
    active = set()
    for start in targets:
        i = start
        word = []
        while True:
            word.append(names[i])
            active.add(i)
            i = clock[i]
            if i in target_index:
                break
        words.append(word)
        mu.append(target_index[i])
    return tuple(mu), words, active


def presentation(k, words):
    group = regina.GroupPresentation(k)
    for word in words:
        relator = regina.GroupExpression()
        for label in word:
            relator.addTermLast(label, 1)
        group.addRelation(relator)
    group.simplify()
    return group


def difference_words(starts, targets, widths, clock):
    n = len(clock)
    ends = {(i - 1) % n for i in starts}
    path = {}
    for j, first in enumerate((b - 1) % n for b in targets):
        site = first
        while True:
            assert site not in path
            path[site] = j
            if site in ends:
                break
            site = clock[site]
    assert len(path) == n
    return [[path[(b + t) % n] for t in reversed(range(h))]
            for b, h in zip(targets, widths)]


def matching_rows(targets, target_lengths, clock, g):
    n = len(clock)
    f = [(i + 1) % n for i in range(n)] + list(range(n, 2 * n))
    for start, length in zip(targets, target_lengths):
        for j in range(length):
            i = (start + j) % n
            f[n + i] = n + (start + (j - 1) % length) % n
    s = list(range(2 * n))
    for i, j in enumerate(clock):
        s[i], s[n + j] = n + j, i
    a = list(range(n, 2 * n)) + list(range(n))
    for j, start in enumerate(targets):
        a[start] = n + targets[g[j]]
    c = compose(f, a)
    b = compose(inverse(a), s)
    return a, b, c


def native(targets, target_lengths, clock, g):
    a, b, c = matching_rows(targets, target_lengths, clock, g)
    return wheel_group(common_clock(a, c), a, b, c)


def check_direct_action():
    # Read both packet orders after forgetting the names on both shores.
    examples = [
        ((0, 2, 1), (1, 1, 2), 3),
        ((0, 1, 2), (1, 1, 1), 0),
        ((0, 2, 3, 1), (1, 1, 1, 1), 0),
        ((0, 2, 3, 1), (1, 1, 1, 3), 5),
    ]
    rng = Random(21377)
    seen = set()
    for order, lengths, offset in examples:
        k = len(order)
        _, targets, _, sizes, clock, names = interval_data(order, lengths, offset)
        mu, words, active = marked_data(targets, clock, names)
        # Remove every orbit disjoint from the marked starts.
        widths = tuple(sum(names[x] == i for x in active) for i in range(k))
        _, targets, _, sizes, clock, _ = interval_data(order, widths, sum(x < offset for x in active))
        m = len(clock)
        g = tuple((j - 1) % k for j in range(k))
        a, b, c = matching_rows(targets, sizes, clock, g)
        x = inverse(c)
        table = native_table(x, compose(a, x), compose(c, b))
        passes = prefix(mu, g) and presentation(k, words).countGenerators() == 0
        assert table.size() == 4*m and table.isSphere() == passes
        seen.add(passes)
        left, right = (tuple(rng.sample(range(2*m), 2*m)) for _ in range(2))
        renamed = [compose(right, compose(row, inverse(left)))
                   for row in (tuple(range(2*m)), inverse(a), inverse(c), b)]
        _, ar, cr, br = [compose(inverse(renamed[0]), row) for row in renamed]
        sr = compose(inverse(ar), br)
        fr = compose(inverse(cr), ar)
        labels = {site: j for j, cycle in enumerate(cycles(fr)) for site in cycle}
        root = next(cycle for cycle in cycles(fr) if len(cycle) == m)

        def runs(row):
            seq = [labels[row[i]] for i in root]
            return [seq[j] for j in range(m) if seq[j] != seq[j - 1]]

        sources, destinations = runs(sr), runs(ar)
        assert len(sources) == len(destinations) == k
        readings = set()
        for j in range(k):
            source = sources[j:] + sources[:j]
            start = destinations.index(source[0])
            readings.add(tuple((destinations.index(t) - start) % k for t in source))
        assert order in readings
    assert seen == {False, True}


def verify():
    rng = Random(82952)
    comparisons = compressed = incomparable = multi = nonmaximal = 0
    for k in range(2, 7):
        e_back = tuple((j - 1) % k for j in range(k))
        for _ in range(110):
            order = tuple(rng.sample(range(k), k))
            lengths = tuple(rng.randint(1, 3) for _ in range(k))
            offset = rng.randrange(sum(lengths))
            starts, targets, _, sizes, clock, names = interval_data(order, lengths, offset)
            mu, words, active = marked_data(targets, clock, names)
            assert set(starts) <= active
            reduced_widths = tuple(sum(names[i] == j for i in active) for j in range(k))
            reduced_offset = sum(i < offset for i in active)
            short_starts, smaller, _, short_sizes, reduced, short_names = interval_data(
                order, reduced_widths, reduced_offset)
            new_mu, new_words, short_active = marked_data(smaller, reduced, short_names)
            for j, word in enumerate(new_words):
                shift = sum(reduced[short_starts[i]] - short_starts[i] for i in word)
                assert (smaller[j] + shift) % len(reduced) == smaller[new_mu[j]]
            assert (new_mu, new_words) == (mu, words)
            assert len(short_active) == len(active) == len(reduced)
            compressed += len(active) < len(clock)

            arc_group = presentation(k, words)
            dual_words = difference_words(short_starts, smaller, short_sizes, reduced)
            dual_group = presentation(k, dual_words)
            assert dual_group.abelianisation() == arc_group.abelianisation()
            if dual_group.countGenerators() == 0 or arc_group.countGenerators() == 0:
                assert dual_group.countGenerators() == arc_group.countGenerators() == 0
            trial = tuple(rng.sample(range(k), k))
            choices = {e_back}
            choices.update(g for g in (mu, trial) if prefix(g, e_back))
            for g in choices:
                group = native(targets, sizes, clock, g)
                if prefix(mu, g):
                    assert group.abelianisation() == arc_group.abelianisation()
                    if arc_group.countGenerators() == 0:
                        assert group.countGenerators() == 0
                        multi += len(cycles(mu)) > 1
                        nonmaximal += g != e_back
                else:
                    assert group.abelianisation().rank() > 0
                    incomparable += 1
                comparisons += 1
    assert compressed and multi and nonmaximal and incomparable
    print(f'{comparisons} native comparisons, {compressed} width reductions, '
          f'{multi} trivial groups with multiple return cycles, '
          f'{nonmaximal} trivial groups with a proper prefix, '
          f'{incomparable} positive-rank failures outside the interval.')


if __name__ == '__main__':
    check_direct_action()
    verify()
