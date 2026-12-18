"""Replay interval registrations and delete sole ternary marks on a fixed clock."""

from bisect import bisect_right
from collections import deque
from itertools import permutations

from verify_interval_exchange_marked_orbits import marked_data, native, prefix, presentation
from verify_wheel_registration_counts import compose, cycles, inverse


def interval_at(starts, site):
    return (bisect_right(starts, site) - 1) % len(starts)


def width(starts, i, n):
    return (starts[(i+1) % len(starts)] - starts[i]) % n or n


def input_data(clock, targets):
    n = len(clock)
    back = inverse(clock)
    starts = sorted(back[b] for b in targets)
    order = tuple(targets.index(clock[a]) for a in starts)
    names = [order[interval_at(starts, x)] for x in range(n)]
    mu, words, _ = marked_data(targets, clock, names)
    return starts, order, mu, words


def binary_nullity(words):
    # Eliminate rows in the square exponent matrix over the field of two elements.
    pivots = {}
    for word in words:
        row = 0
        for i in word:
            row ^= 1 << i
        while row:
            bit = row.bit_length() - 1
            if bit not in pivots:
                pivots[bit] = row
                break
            row ^= pivots[bit]
    return len(words) - len(pivots)


def replay(n, starts, targets, mu, long_starts, long_assignments):
    source_at = {x: i for i, x in enumerate(starts)}
    packed = {}
    pending = deque()
    children = [[] for _ in starts]

    def install(i, target):
        if i not in packed:
            packed[i] = target
            pending.append(i)
        else:
            assert packed[i] == target

    for j, b in enumerate(targets):
        if b in source_at:
            install(source_at[b], mu[j])
        elif j not in long_starts:
            children[interval_at(starts, b)].append(j)

    for j, source in long_assignments.items():
        install(source, mu[j])
    while pending:
        i = pending.popleft()
        for j in children[i]:
            image = (targets[packed[i]] + targets[j] - starts[i]) % n
            install(source_at[image], mu[j])
    return packed


def cyclic_components(words, mu):
    parent = {mu[j]: word[0] for j, word in enumerate(words) if len(word) == 2}
    done = set()
    count = 0
    for v in parent:
        path = set()
        while v in parent and v not in done and v not in path:
            path.add(v)
            v = parent[v]
        count += v in path
        done.update(path)
    return count


def reconstruct(n, starts, targets, pieces):
    return tuple((targets[pieces[interval_at(starts, x)]] + x
                  - starts[interval_at(starts, x)]) % n for x in range(n))


def verify_second_return(clock, targets, mu, words, order):
    n, k = len(clock), len(targets)
    shift = tuple((x + 1) % n for x in range(n))
    other = compose(shift, compose(clock, inverse(shift)))
    nu, alt, _ = marked_data(targets, other, list(range(n)))
    assert tuple(map(len, alt)) == tuple(map(len, words))
    e = tuple((j + 1) % k for j in range(k))
    assert compose(order, compose(e, inverse(order))) == compose(mu, compose(inverse(nu), e))
    weights = [len(w) for w in words]
    def totals(p):
        return sorted(sum(weights[j] for j in orbit) for orbit in cycles(p))

    assert totals(mu) == totals(nu)


def verify_deletions(clock, original, full_pass, ternary_native_needed):
    n = len(clock)
    targets = list(original)
    back = inverse(clock)
    removed = 0
    while True:
        starts, order, mu, words = input_data(clock, targets)
        if full_pass:
            assert prefix(mu, tuple((j-1) % len(mu) for j in range(len(mu))))
            assert presentation(len(mu), words).countGenerators() == 0
            if ternary_native_needed and removed:
                sizes = [width(targets, i, n) for i in range(len(targets))]
                assert native(targets, sizes, clock, mu).countGenerators() == 0
                ternary_native_needed = False
        j = next((j for j, w in enumerate(words) if len(w) == 3), None)
        if j is None or len(targets) == 1:
            break
        b = targets[j]
        assert mu[j] == j and back[(b-1) % n] == (back[b]-1) % n
        targets.pop(j)
        removed += 1
    if full_pass:
        if len(targets) == 1:
            decoded = {0: 0}
        else:
            decoded = replay(n, starts, targets, mu, set(), {})
        assert reconstruct(n, starts, targets, decoded) == clock
        recovered = sorted(inverse(clock)[b] for b in original)
        assert tuple(original.index(clock[a]) for a in recovered) == input_data(clock, original)[1]
    return removed, ternary_native_needed


def verify():
    checked = native_checks = positive_deletions = long_roots = mixed = 0
    ternary_native_needed = True
    for n in range(1, 7):
        for clock in permutations(range(n)):
            back = inverse(clock)
            necessary = {b for b in range(n) if back[(b-1) % n] != (back[b]-1) % n}
            optional = sorted(set(range(n)) - necessary)
            periods = {len(c) for c in cycles(clock)}
            for mask in range(1 << len(optional)):
                targets = sorted(necessary | {b for j, b in enumerate(optional) if mask >> j & 1})
                if not targets:
                    continue
                starts, order, mu, words = input_data(clock, targets)
                assert reconstruct(n, starts, targets, order) == clock
                verify_second_return(clock, targets, mu, words, order)
                nullity = binary_nullity(words)
                assert nullity >= cyclic_components(words, mu)
                long = {j for j, w in enumerate(words) if len(w) >= 3}
                assignments = {j: order.index(mu[j]) for j in long}
                restored = replay(n, starts, targets, mu, long, assignments)
                assert all(order[i] == target for i, target in restored.items())
                if nullity == 0:
                    assert tuple(restored[i] for i in range(len(targets))) == order
                    long_roots += bool(long)
                planar = prefix(mu, tuple((j-1) % len(mu) for j in range(len(mu))))
                passed = planar and not nullity and presentation(len(mu), words).countGenerators() == 0
                # Independently read the full eight mother words on a deterministic sample.
                if planar and (checked % 131 == 0 or (native_checks < 4 and passed)):
                    sizes = [width(targets, j, n) for j in range(len(mu))]
                    group = native(targets, sizes, clock, mu)
                    assert (group.countGenerators() == 0) == passed
                    native_checks += 1
                if max(periods) <= 3:
                    removed, ternary_native_needed = verify_deletions(
                        clock, targets, passed, ternary_native_needed)
                    positive_deletions += bool(removed and passed)
                    mixed += bool(removed and {2, 3} <= periods)
                checked += 1
    # A ternary shift on three length-two packets, beside one binary orbit.
    clock = (2, 3, 4, 5, 0, 1, 7, 6)
    targets = [0, 1, 2, 6, 7]
    _, _, mu, words = input_data(clock, targets)
    sizes = [width(targets, j, len(clock)) for j in range(len(targets))]
    assert presentation(len(mu), words).countGenerators() == 0
    assert native(targets, sizes, clock, mu).countGenerators() == 0
    removed, pending = verify_deletions(clock, targets, True, True)
    assert removed == 1 and not pending
    mixed += 1
    assert positive_deletions and native_checks and long_roots and not ternary_native_needed
    print(f'{checked} registrations, {native_checks} sampled native checks, '
          f'{positive_deletions} passing ternary reductions, '
          f'{mixed} mixed-period regression case(s).')


if __name__ == '__main__':
    verify()
