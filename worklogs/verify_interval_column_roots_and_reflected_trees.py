"""Trace the cube-root interval fixture and the reflected plane-tree registration."""

from random import Random
from itertools import permutations

from verify_wheel_registration_counts import compose, cycles, inverse, rank


def check_columns(rng, groups, offsets):
    n = 6 * groups
    pairs = list(range(n // 2))
    rng.shuffle(pairs)
    p = tuple(i ^ 1 for i in range(n))
    a = [None] * n
    for j in range(0, len(pairs), 3):
        block = [2 * i for i in pairs[j:j+3]]
        cycle = block + [i ^ 1 for i in block]
        for u, v in zip(cycle, cycle[1:] + cycle[:1]):
            a[u] = v
    q = inverse(compose(a, a))
    assert compose(compose(a, a), a) == p
    gates = [5 * i + port for i in range(n) for port in (0, 3)]
    e = list(range(5 * n))
    for i, j in zip(gates, gates[1:] + gates[:1]):
        e[i] = j
    row = []
    for i in range(n):
        s, t = (rng.randrange(2), rng.randrange(3)) if offsets else (0, 0)
        row.extend([5 * p[i]+3+(pos+s) % 2 for pos in range(2)])
        row.extend([5 * q[i]+(pos+t) % 3 for pos in range(3)])
    mu = {}
    for start in gates:
        x = row[start]
        while x not in gates:
            x = row[x]
        mu[start] = x
    nu = []
    for i in range(n):
        x = mu[5*i]
        while x % 5 == 0:
            x = mu[x+3]
        nu.append(x // 5)
    assert sorted(nu) == list(range(n))
    actual = []
    for perm in (row, compose(e, row)):
        for word in cycles(perm):
            value = 0
            for x in word:
                i, phase = divmod(x, 5)
                other = q[i] if phase >= 2 else p[i]
                value ^= (1 << i) ^ (1 << other)
            actual.append(value)
    changes = n - len(cycles(tuple((i+1) % n for i in nu)))
    assert n - groups - rank(actual) >= changes - groups + 1 >= 0
    if not offsets:
        assert all(mu[5*i] == 5*p[i]+3 and mu[5*i+3] == 5*p[i] for i in range(n))
        assert compose(q, compose(p, q)) == inverse(a) and compose(q, p) == tuple(a)


def check_tree(rng, k):
    turns = [[0]]
    edge = [0]
    for i in range(k):
        u = rng.randrange(len(turns))
        first, second = 2*i+1, 2*i+2
        turns[u].insert(rng.randrange(len(turns[u])+1), first)
        turns.append([second])
        edge.extend([second, first])
    rot = [None] * (2*k+1)
    for block in turns:
        for a, b in zip(block, block[1:] + block[:1]):
            rot[a] = b
    target = compose(rot, compose(edge, inverse(rot)))
    clock = compose(edge, target)
    assert len(cycles(clock)) == 1
    root = next(i for i, x in enumerate(target) if x == i)
    coords = [root]
    for _ in range(2 * k):
        coords.append(clock[coords[-1]])
    assert all(target[coords[i]] == coords[-i] and edge[coords[i]] == coords[1-i]
               for i in range(2*k+1))


def check_singleton_clock(rng, n):
    a = tuple(rng.sample(range(n), n))
    p_cycles = cycles(compose(a, compose(a, a)))
    potential = {i: label for label, block in enumerate(p_cycles, start=1) for i in block}
    widths = [1] + [rng.randrange(1, 5) for _ in range(rng.randrange(1, 6))]
    source = list(range(len(widths)))
    target = list(range(len(widths)))
    rng.shuffle(source)
    rng.shuffle(target)
    powers = [0] + [rng.randrange(7) for _ in source[1:]]
    size = sum(widths)
    packet = [t for t in source for _ in range(widths[t])]
    new = [t for t in target for _ in range(widths[t])]
    phase_step = [new.index(t) + j - packet.index(t) for j, t in enumerate(packet)]
    starts = {new.index(t) for t in target}

    def transport(i, t):
        if t == 0:
            return (i+1) % n
        for _ in range(powers[t]):
            i = a[i]
        return i

    row = [size*transport(i, t) + phase_step[j]
           for i in range(n) for j, t in enumerate(packet)]
    all_divisible = True
    for start in starts:
        j = start
        exponent = 0
        while True:
            t = packet[j]
            exponent += powers[t]
            j = phase_step[j]
            if j in starts:
                break
            assert t != 0
        all_divisible &= exponent % 3 == 0
        for i in range(n):
            end = row[size*i+start]
            while end % size not in starts:
                end = row[end]
            image = i
            for _ in range(exponent):
                image = a[image]
            assert end == size*((image+(t == 0)) % n)+j

    if all_divisible:
        for orbit in cycles(row):
            reduced = []
            for x in orbit:
                i, j = divmod(x, size)
                if packet[j] == 0:
                    continue
                for letter in (-potential[i], potential[row[x] // size]):
                    if reduced and reduced[-1] == -letter:
                        reduced.pop()
                    else:
                        reduced.append(letter)
            assert not reduced
    return all_divisible


def check_domino_squares():
    reverse_cases = forward_cases = 0
    for n in range(1, 9):
        columns = tuple(range(n))
        forward = columns[1:] + columns[:1]
        for a in permutations(columns):
            if compose(a, compose(a, a)) != columns:
                continue
            ca = len(cycles(a))
            for e in (forward, inverse(forward)):
                x = compose(e, a)
                square = compose(x, x)
                blocks = cycles(x)
                even = sum(len(block) % 2 == 0 for block in blocks)
                if even > ca:
                    continue
                if e == inverse(forward):
                    complement = compose(inverse(e), square)
                    if len(cycles(square)) + len(cycles(complement)) == n+1:
                        assert len(blocks) + ca + len(cycles(compose(a, x))) == n+2
                        reverse_cases += 1
                elif square == columns:
                    assert len(blocks) + ca + 1 == n+2
                    forward_cases += 1
    assert reverse_cases and forward_cases
    return reverse_cases + forward_cases


def main():
    rng = Random(77199)
    for k in range(1, 65):
        check_tree(rng, k)
    for groups in range(1, 10):
        for offsets in (False, True):
            for _ in range(12):
                check_columns(rng, groups, offsets)
    divisible = sum(check_singleton_clock(rng, n) for n in range(2, 11) for _ in range(100))
    assert 0 < divisible < 900
    domino = check_domino_squares()
    print('Checked 64 trees, 216 macro transports and 900 singleton-clock templates, '
          f'including {divisible} with full private-cycle potential cancellation; '
          f'checked both planar domino-square identities in {domino} eligible cases.')


if __name__ == '__main__':
    main()
