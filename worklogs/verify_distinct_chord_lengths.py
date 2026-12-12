"""Check both directions of the disjoint-length encoding on finite permutations."""

from itertools import permutations
from math import isqrt
from random import Random


def schedule(width):
    blocks = []
    radius = 0
    remaining = width
    while remaining:
        prime = next(
            q for q in range(2 * remaining, 4 * remaining + 1)
            if all(q % d for d in range(2, isqrt(q) + 1))
        )
        blocks.append((remaining, prime, radius))
        radius += 2 * prime
        remaining //= 4
    return blocks, 4 * radius + 1


def symbols(source, target, matching):
    target_rank = {value: i for i, value in enumerate(target)}
    return [(a, target_rank[matching[x]]) for a, x in enumerate(source)]


def encode(matching):
    source = list(range(len(matching)))
    target = source.copy()
    chords = []
    stages, rim = schedule(len(matching))
    for remaining, prime, radius in stages:
        pairs = symbols(source, target, matching)
        for multiplier in range(1, prime):
            representatives = {}
            loads = {}
            collisions = 0
            for a, b in pairs:
                difference = (multiplier * b - a) % prime
                collisions += loads.get(difference, 0)
                loads[difference] = loads.get(difference, 0) + 1
                representatives.setdefault(difference, (a, b))
            if collisions <= remaining // 4:
                break
        else:
            raise AssertionError("No suitable field multiplier")
        selected = sorted(representatives.values())[:remaining - remaining // 4]
        for a, b in selected:
            chords.append((-(radius + prime - a), radius + 1 + multiplier * b % prime))
        chords.append((-(radius + 2 * prime), radius + prime + 1 + multiplier))
        used_sources = {a for a, b in selected}
        used_targets = {b for a, b in selected}
        source = [x for a, x in enumerate(source) if a not in used_sources]
        target = [y for b, y in enumerate(target) if b not in used_targets]
    lengths = [b - a for a, b in chords]
    assert all(0 < length <= rim // 2 for length in lengths)
    assert len(set(lengths)) == len(lengths)
    assert len({v for pair in chords for v in pair}) == 2 * len(chords)
    return dict(chords)


def decode(width, chords):
    stages, _ = schedule(width)
    source = list(range(width))
    target = source.copy()
    matching = [None] * width
    for remaining, prime, radius in stages:
        multiplier = chords[-(radius + 2 * prime)] - radius - prime - 1
        inverse = pow(multiplier, -1, prime)
        used_sources = set()
        used_targets = set()
        for a in range(remaining):
            key = -(radius + prime - a)
            if key in chords:
                b = (chords[key] - radius - 1) * inverse % prime
                matching[source[a]] = target[b]
                used_sources.add(a)
                used_targets.add(b)
        source = [x for a, x in enumerate(source) if a not in used_sources]
        target = [y for b, y in enumerate(target) if b not in used_targets]
    return tuple(matching)


def check_single_cycle(width, chords):
    _, rim = schedule(width)
    clock_width = 11 * rim
    xs = sorted(chords)
    order = []
    for i in range(len(xs) // 2):
        order.extend([xs[i], xs[-1 - i]])
    if len(xs) % 2:
        order.append(xs[len(xs) // 2])
    cycle = []
    for x in order:
        cycle.extend([11 * x % clock_width, 11 * chords[x] + 1, (11 * x + 3) % clock_width])
    cycle.append(6)
    assert len(cycle) == len(set(cycle))
    targets = cycle[1:] + cycle[:1]
    differences = {(b - a) % clock_width for a, b in zip(cycle, targets)}
    assert 0 not in differences and len(differences) == len(cycle)
    decoded = {a // 11 - rim: b // 11 for a, b in zip(cycle, targets) if a % 11 == 0}
    assert decoded == chords


def complete_involution(width, chords):
    _, rim = schedule(width)
    power = 7
    omega = 2
    while power < rim:
        candidates = [omega + j * power for j in range(7)]
        power *= 7
        omega = next(a for a in candidates if (a * a + a + 1) % power == 0)

    def negate(x):
        return (-x[0] % 19, -x[1] % power)

    def rotate(x):
        return (7 * x[0] % 19, omega * x[1] % power)

    action = {(0, 0): (0, 0)}

    def triple(a, b, d):
        for start, end in [(a, b), (negate(a), d), (negate(b), negate(d))]:
            assert start != end and start not in action and end not in action
            action[start], action[end] = end, start

    for x, y in chords.items():
        a, b, d = (1, x % power), (4, y % power), (3, (y - x) % power)
        for _ in range(3):
            triple(a, b, d)
            a, b, d = rotate(a), rotate(b), rotate(d)
    for residue in range(19):
        for site in range(power):
            a = (residue, site)
            if a not in action:
                d = rotate(a)
                triple(a, negate(rotate(d)), d)
    assert len(action) == 19 * power
    differences = {((u - x) % 19, (v - y) % power) for (x, y), (u, v) in action.items()}
    assert len(differences) == len(action)
    for (x, y), (u, v) in action.items():
        assert action[-x % 19, -y % power] == ((u - x) % 19, (v - y) % power)
    recovered = {x - power: y for (tag, x), (other, y) in action.items() if tag == 1 and other == 4}
    assert recovered == chords


def check_self_subtraction():
    count = 0
    for s in (3, 5, 7, 9):
        for f in permutations(range(s)):
            if len({(x - i) % s for i, x in enumerate(f)}) != s:
                continue
            if any(f[x] != i for i, x in enumerate(f)):
                continue
            h = [None] * s
            for i, x in enumerate(f):
                h[(x - i) % s] = x
            assert all(h[-i] == (x - i) % s for i, x in enumerate(h))
            g = [h.index(i) for i in range(s)]
            assert all((x - i) % s == -h[-x] % s for i, x in enumerate(g))
            count += 1
    return count


def check_one_torus():
    # Work with a four-coset macrocycle and enumerate all full-return choices
    # at the small width three, including every individual orthomorphism factor.
    from itertools import product

    r, s = 5, 3
    clock = tuple((a + 1) % s for a in range(s))
    orthos = [f for f in permutations(range(s)) if len({(y - x) % s for x, y in enumerate(f)}) == s]
    accepted = 0
    for factors in product(orthos, repeat=r - 1):
        route = list(range(s))
        for f in factors:
            route = [f[a] for a in route]
        if tuple(route) != clock:
            continue
        accepted += 1
        beta = list(range(r * s))
        for i, f in zip((1, 2, 4, 3), factors):
            for t in range(s):
                beta[i + r * t] = (2 * i % r) + r * f[t]
        active = {a for a in range(r * s) if a % r}
        assert {(beta[a] - a) % (r * s) for a in active} == active
        # The disk union alternates x_a -> z_a -> x_beta(a).
        seen = set()
        a = 1
        while a not in seen:
            seen.add(a)
            a = beta[a]
        assert seen == active and a == 1
    assert accepted * 6 >= len(orthos) ** (r - 1)
    return accepted


if __name__ == "__main__":
    count = 0
    for size in range(1, 9):
        for matching in permutations(range(size)):
            chords = encode(matching)
            assert decode(size, chords) == matching
            check_single_cycle(size, chords)
            count += 1
    rng = Random(816)
    for size in [16, 63, 64, 65, 256, 1001]:
        for _ in range(12):
            matching = rng.sample(range(size), size)
            chords = encode(matching)
            assert decode(size, chords) == tuple(matching)
            check_single_cycle(size, chords)
            count += 1
    print(f"Recovered {count} full matchings. All occupied endpoints and chord lengths were distinct.")
    for size in (1, 2, 7, 8, 19, 75):
        complete_involution(size, encode(rng.sample(range(size), size)))
    print(f"Full cyclic completions passed and {check_one_torus()} one-torus return arrays passed.")
    print(f"Difference and inverse-port identities passed for {check_self_subtraction()} starter tables.")
