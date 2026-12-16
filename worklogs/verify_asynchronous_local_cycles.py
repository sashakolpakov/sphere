"""Check physical lifts of asynchronous block paths against their anchor permutations."""

from random import Random

from verify_clock_cycle_substitution import cycles, inverse


def cycle_table(parts, size):
    table = list(range(size))
    for part in parts:
        for x, y in zip(part, part[1:] + part[:1]):
            table[x] = y
    return table


def swap(table, x, y):
    table[x], table[y] = table[y], table[x]


def reduction(table, rng):
    """Random shortest factorization on the right bringing a permutation to identity."""
    pairs = []
    while (parts := [row for row in cycles(table) if len(row) > 1]):
        pair = rng.sample(rng.choice(parts), 2)
        swap(table, *pair)
        pairs.append(pair)
    return pairs


def check(parts, rng):
    d = sum(map(len, parts))
    roots = [3*d+i for i in range(len(parts))]
    size = 3*d+len(parts)
    anchor = [3*t for t in range(d)]
    q = [s+1 for s in anchor]
    w = [s+2 for s in anchor]
    initial = cycle_table([list(range(3*d))], size)
    current = initial.copy()
    owner = {t:i for i,part in enumerate(parts) for t in part}
    reached = {owner[0]}
    pending = set()
    while len(reached) < len(parts):
        t = next(t for t in range(d) if (owner[t-1 if t else d-1] in reached)
                 != (owner[t] in reached))
        reached.update((owner[(t-1) % d], owner[t]))
        pending.add(t)
        swap(current, w[t-1], anchor[t])
        assert current[anchor[t]] == anchor[t]
        swap(current, w[t-1], anchor[t])
    steps = 2*len(pending)
    links = {}
    for r, part in zip(roots, parts):
        prev = r
        for t in part:
            assert current[prev] == prev
            swap(current, w[t], prev)
            swap(current, q[t], prev)
            assert current[w[t]] == prev and current[prev] == w[t]
            links[t] = prev
            swap(current, anchor[t], q[t])
            assert current[q[t]] == q[t]
            prev = q[t]
            steps += 3
    recovered = {}
    for t in range(d):
        p = links[t]
        while p not in roots:
            p = links[(p-1)//3]
        recovered[t] = roots.index(p)
    assert recovered == owner

    # A queue item contains the physical swap and optionally its logical anchor swap.
    queues = []
    for r, part in zip(roots, parts):
        rho = cycle_table([part], d)
        to_mid = reduction(rho.copy(), rng)[::-1]
        from_mid = reduction(rho.copy(), rng)
        z = {t:q[t] for t in part}
        z[part[-1]] = r
        queue = [(anchor[i], anchor[j], (i,j)) for i,j in to_mid]
        queue += [(anchor[t], w[s], None) for t,s in zip(part, part[1:] + part[:1])]
        queue += [(z[i], z[j], (i,j)) for i,j in from_mid]
        queues.append(queue[::-1])
    expected = list(range(1,d)) + [0]
    inverse_initial = inverse(initial)

    def remaining():
        return size-len(cycles([inverse_initial[i] for i in current]))

    def check_routes():
        for t in range(d):
            cur = current[anchor[t]]
            length = 1
            while cur not in anchor:
                cur = current[cur]
                length += 1
                assert length <= 3
            assert cur == anchor[expected[t]]

    check_routes()
    old_remaining = remaining()
    while (live := [q for q in queues if q]):
        x, y, change = rng.choice(live).pop()
        swap(current, x, y)
        if change is not None:
            swap(expected, *change)
        assert remaining() == old_remaining-1
        old_remaining -= 1
        check_routes()
        steps += 1
    assert expected == list(range(1,d)) + [0]
    assert remaining() == 2*len(parts)
    for x, y in reduction([inverse_initial[i] for i in current], rng):
        swap(current, x, y)
        steps += 1
    assert current == initial and steps == 2*(size-1)


if __name__ == '__main__':
    rng = Random(4096)
    trials = 0
    for d in range(1,25):
        for k in range(1, d+1):
            order = list(range(d))
            rng.shuffle(order)
            cuts = [0]+sorted(rng.sample(range(1,d), k-1))+[d]
            parts = [order[i:j] for i,j in zip(cuts, cuts[1:])]
            check(parts, rng)
            trials += 1
    print(f'{trials} joint physical paths verified, through 24 visits')
